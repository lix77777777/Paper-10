#!/usr/bin/env python3
"""Higher-precision exact-risk rerun for Paper 10 d=2 Part A unresolved seeds.

Does not change the pre-registered residual gate (relres < 1e-10).
Does not drop samples. Does not edit the v9 tex/pdf.

Kernel matrices K and M are assembled with the same float64 formulas as
package/experiments/y5x/exact_risk.py (periodised Matérn, same image set).
The linear solve uses mixed-precision iterative refinement:
  - float64 Cholesky of K as a preconditioner / initial factor
  - residual y-Kc and the quadratic form c^T M c accumulated in
    double-double (numba), which is enough to see past the float64
    residual floor ~ eps * cmax caused by close-pair cancellation.
If float64-factor IR stalls above the gate, a blocked double-double
Cholesky of the same float64 K is used as a fallback.

relres is always reported as ||y-Kc||_2 / ||y||_2 from the accurate residual.
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from pathlib import Path

import numpy as np
from numba import njit, prange
from scipy.linalg import cho_factor, cho_solve, LinAlgError
from scipy.special import kv, gamma

# Official kernel helpers (identical formulas)
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "y5x"))
from exact_risk import (  # type: ignore
    TWO_PI,
    A_pref,
    matern_norm,
    images,
    wrap,
    KM_matrices,
    risk_float64,
)

GATE = 1e-10
OUTDIR = HERE


# ---------------------------------------------------------------------------
# Double-double residual / quadratic form (Dekker / QD)
# ---------------------------------------------------------------------------
@njit(cache=True)
def _two_sum(a, b):
    s = a + b
    v = s - a
    e = (a - (s - v)) + (b - v)
    return s, e


@njit(cache=True)
def _split(a):
    # Dekker splitter, 2**27+1 for float64
    t = 134217729.0 * a
    ah = t - (t - a)
    al = a - ah
    return ah, al


@njit(cache=True)
def _two_prod(a, b):
    p = a * b
    ah, al = _split(a)
    bh, bl = _split(b)
    err = ((ah * bh - p) + ah * bl + al * bh) + al * bl
    return p, err


@njit(cache=True)
def _dd_add(ahi, alo, bhi, blo):
    s, e = _two_sum(ahi, bhi)
    e = e + alo + blo
    hi = s + e
    lo = e - (hi - s)
    return hi, lo


@njit(cache=True)
def _dd_add_d(ahi, alo, b):
    s, e = _two_sum(ahi, b)
    e = e + alo
    hi = s + e
    lo = e - (hi - s)
    return hi, lo


@njit(cache=True)
def _dd_mul_d(ahi, alo, b):
    p, e = _two_prod(ahi, b)
    e = e + alo * b
    hi = p + e
    lo = e - (hi - p)
    return hi, lo


@njit(parallel=True, cache=True)
def residual_dd(K, c, y):
    """Accurate r = y - K c, one double-double acc per row."""
    n = K.shape[0]
    r = np.empty(n, dtype=np.float64)
    for i in prange(n):
        hi, lo = 0.0, 0.0
        row = K[i]
        for j in range(n):
            p, pe = _two_prod(row[j], c[j])
            hi, lo = _dd_add(hi, lo, p, pe)
        # y[i] - (hi+lo)
        hi, lo = _dd_add_d(-hi, -lo, y[i])
        r[i] = hi + lo
    return r


@njit(parallel=True, cache=True)
def residual_dd_c(K, chi, clo, y):
    """Accurate r = y - K (chi+clo) with DD coefficients."""
    n = K.shape[0]
    r = np.empty(n, dtype=np.float64)
    for i in prange(n):
        hi, lo = 0.0, 0.0
        row = K[i]
        for j in range(n):
            p, pe = _two_prod(row[j], chi[j])
            pe = pe + row[j] * clo[j]
            hi, lo = _dd_add(hi, lo, p, pe)
        hi, lo = _dd_add_d(-hi, -lo, y[i])
        r[i] = hi + lo
    return r


@njit(parallel=True, cache=True)
def matvec_dd_c(A, chi, clo):
    n = A.shape[0]
    out_hi = np.empty(n, dtype=np.float64)
    out_lo = np.empty(n, dtype=np.float64)
    for i in prange(n):
        hi, lo = 0.0, 0.0
        row = A[i]
        for j in range(n):
            p, pe = _two_prod(row[j], chi[j])
            pe = pe + row[j] * clo[j]
            hi, lo = _dd_add(hi, lo, p, pe)
        out_hi[i] = hi
        out_lo[i] = lo
    return out_hi, out_lo


@njit(cache=True)
def add_vec_dd(ahi, alo, b):
    n = ahi.shape[0]
    for i in range(n):
        ahi[i], alo[i] = _dd_add_d(ahi[i], alo[i], b[i])
    return ahi, alo


@njit(cache=True)
def quad_form_dd_c(chi, clo, mhi, mlo):
    n = chi.shape[0]
    hi, lo = 0.0, 0.0
    for i in range(n):
        p, pe = _two_prod(chi[i], mhi[i])
        pe = pe + chi[i] * mlo[i] + clo[i] * mhi[i]
        hi, lo = _dd_add(hi, lo, p, pe)
    return hi + lo


@njit(parallel=True, cache=True)
def matvec_dd(A, x):
    n = A.shape[0]
    out = np.empty(n, dtype=np.float64)
    for i in prange(n):
        hi, lo = 0.0, 0.0
        row = A[i]
        for j in range(n):
            p, pe = _two_prod(row[j], x[j])
            hi, lo = _dd_add(hi, lo, p, pe)
        out[i] = hi + lo
    return out


@njit(cache=True)
def quad_form_dd(c, Mc):
    """Accurate c · Mc in double-double."""
    n = c.shape[0]
    hi, lo = 0.0, 0.0
    for i in range(n):
        p, pe = _two_prod(c[i], Mc[i])
        hi, lo = _dd_add(hi, lo, p, pe)
    return hi + lo


@njit(cache=True)
def norm2(x):
    s = 0.0
    for i in range(x.shape[0]):
        s += x[i] * x[i]
    return math.sqrt(s)


# ---------------------------------------------------------------------------
# Tiled KM assembly (same math as official, lower peak memory than full D)
# ---------------------------------------------------------------------------
def KM_matrices_tiled(X, nu, kap=3.0, tile=512):
    X = np.asarray(X, dtype=float)
    if X.ndim == 1:
        X = X[:, None]
    n, d = X.shape
    nu_M = 2 * nu + d / 2
    A = A_pref(d, nu, kap)
    B = A_pref(d, nu_M, kap)
    C = A * A / (B * (TWO_PI) ** d)
    IM = images(d, kap)
    K = np.zeros((n, n), dtype=np.float64)
    Mv = np.zeros((n, n), dtype=np.float64)
    for i0 in range(0, n, tile):
        i1 = min(n, i0 + tile)
        Xi = X[i0:i1]
        for j0 in range(0, n, tile):
            j1 = min(n, j0 + tile)
            Xj = X[j0:j1]
            D = wrap(Xi[:, None, :] - Xj[None, :, :])
            Kt = np.zeros((i1 - i0, j1 - j0))
            Mt = np.zeros_like(Kt)
            for m in IM:
                r = np.linalg.norm(D + m, axis=-1)
                u = kap * r
                Kt += matern_norm(nu, u)
                Mt += matern_norm(nu_M, u)
            K[i0:i1, j0:j1] = Kt
            Mv[i0:i1, j0:j1] = Mt
            del D, Kt, Mt
    M = C * Mv
    meta = dict(A=A, B=B, C=C, n_images=len(IM), nu_M=nu_M)
    return K, M, meta


# ---------------------------------------------------------------------------
# Close-pair diagnostics (torus distances)
# ---------------------------------------------------------------------------
def torus_pair_stats(X, thresholds=(1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6)):
    X = np.asarray(X, float)
    n = X.shape[0]
    # pairwise min via tiles to keep memory modest
    tile = 1024
    min_d = np.full(n, np.inf)
    global_min = np.inf
    closest = (-1, -1)
    counts = {t: 0 for t in thresholds}
    for i0 in range(0, n, tile):
        i1 = min(n, i0 + tile)
        Xi = X[i0:i1]
        for j0 in range(i0, n, tile):
            j1 = min(n, j0 + tile)
            Xj = X[j0:j1]
            D = wrap(Xi[:, None, :] - Xj[None, :, :])
            r = np.linalg.norm(D, axis=-1)
            if i0 == j0:
                np.fill_diagonal(r, np.inf)
            else:
                # also the other direction is covered later? we only do j0>=i0
                pass
            # counts: each unordered pair once
            iu, ju = np.where(np.isfinite(r))
            # When i0==j0, upper triangle only to avoid double count
            if i0 == j0:
                mask = np.triu(np.ones_like(r, dtype=bool), 1)
            else:
                mask = np.ones_like(r, dtype=bool)
            rr = r[mask]
            for t in thresholds:
                counts[t] += int(np.count_nonzero(rr < t))
            # mins
            # for rows in this tile, include all columns j>=? For min_d we need all j != i
            # We only have j>=i0 starting at j0>=i0, so we miss j<i. We'll do a second pass
            # easier: compute global min here (all unordered pairs once) and fill both ends.
            k = int(np.argmin(rr)) if rr.size else -1
            if k >= 0 and rr[k] < global_min:
                global_min = float(rr[k])
                # recover indices
                idx = np.flatnonzero(mask.ravel())[k]
                ii, jj = divmod(int(idx), r.shape[1])
                closest = (i0 + ii, j0 + jj)
            # per-point min, both ways for pairs we have
            rowmin = r.min(axis=1)
            colmin = r.min(axis=0)
            min_d[i0:i1] = np.minimum(min_d[i0:i1], rowmin)
            min_d[j0:j1] = np.minimum(min_d[j0:j1], colmin)
            del D, r
    return dict(
        min_dist=float(global_min),
        closest_pair=closest,
        n_pairs_below={str(t): int(counts[t]) for t in thresholds},
        median_nn=float(np.median(min_d)),
        min_nn=float(min_d.min()),
    )


# ---------------------------------------------------------------------------
# Solvers
# ---------------------------------------------------------------------------
def _relres_dd(K, c, y):
    r = residual_dd(K, c, y)
    ny = float(np.linalg.norm(y))
    return float(np.linalg.norm(r) / (ny + 1e-300)), r


def _relres_dd_c(K, chi, clo, y):
    r = residual_dd_c(K, chi, clo, y)
    ny = float(np.linalg.norm(y))
    return float(np.linalg.norm(r) / (ny + 1e-300)), r


def solve_ir_float64_factor(K, y, refine_init=2, max_extra=30, gate=GATE, log=None):
    """Float64 Cholesky + IR, with c accumulated in double-double.

    Close-pair coefficients can exceed 1e8, so a float64 vector c cannot
    even store a solution with residual below ~eps*cmax. Extra bits in c
    are required for those seeds; the matrix K itself remains float64.
    """
    t0 = time.time()
    cf = cho_factor(K, lower=True, check_finite=False)
    c = cho_solve(cf, y, check_finite=False)
    for _ in range(refine_init):
        c = c + cho_solve(cf, y - K @ c, check_finite=False)
    rel_f64 = float(np.linalg.norm(y - K @ c) / (np.linalg.norm(y) + 1e-300))
    chi = np.array(c, dtype=np.float64, copy=True)
    clo = np.zeros_like(chi)
    rel, r = _relres_dd_c(K, chi, clo, y)
    hist = [dict(step=0, relres_dd=rel, relres_f64=rel_f64, sec=time.time() - t0)]
    if log:
        log(f"  after official refine={refine_init}: relres_f64={rel_f64:.6e} relres_dd={rel:.6e}")
    step = 0
    stalled = 0
    prev = rel
    while rel >= gate and step < max_extra:
        step += 1
        dc = cho_solve(cf, r.astype(np.float64), check_finite=False)
        chi, clo = add_vec_dd(chi, clo, dc)
        rel, r = _relres_dd_c(K, chi, clo, y)
        hist.append(dict(step=step, relres_dd=rel, sec=time.time() - t0))
        if log:
            log(f"  IR-DDc step {step}: relres_dd={rel:.6e}")
        if rel > 0.5 * prev:
            stalled += 1
        else:
            stalled = 0
        prev = rel
        if stalled >= 5:
            if log:
                log("  IR-DDc stalled; stopping this method")
            break
    return (chi, clo), rel, hist, "ir_f64_factor_ddc"


@njit(cache=True)
def _chol_dd_unblocked(K):
    """Simple left-looking DD Cholesky, lower triangle stored in Lhi,Llo.
    Returns info=0 on success, or 1-based pivot index on failure."""
    n = K.shape[0]
    Lhi = np.zeros((n, n), dtype=np.float64)
    Llo = np.zeros((n, n), dtype=np.float64)
    for j in range(n):
        # diag: K[j,j] - sum_{k<j} L[j,k]^2
        hi, lo = K[j, j], 0.0
        for k in range(j):
            p, pe = _two_prod(Lhi[j, k], Lhi[j, k])
            # also 2*Lhi*Llo + Llo^2 ≈ 2*Lhi*Llo
            pe = pe + 2.0 * Lhi[j, k] * Llo[j, k]
            hi, lo = _dd_add(hi, lo, -p, -pe)
        if hi <= 0.0:
            return Lhi, Llo, j + 1
        # sqrt in DD (one Newton step from sqrt(hi))
        s = math.sqrt(hi)
        # (s + lo_corr)^2 ≈ hi+lo => 2 s lo_corr ≈ lo + (hi-s^2) but hi-s^2 is in lo mostly
        # more carefully: two_prod(s,s) vs (hi,lo)
        sh2, sh2e = _two_prod(s, s)
        rhi, rlo = _dd_add(hi, lo, -sh2, -sh2e)
        # (s + e)^2 = s^2 + 2 s e, e = (rhi+rlo)/(2s)
        e = (rhi + rlo) / (2.0 * s)
        Lhi[j, j] = s + e
        Llo[j, j] = e - (Lhi[j, j] - s)
        invs_hi, invs_lo = _dd_mul_d(Lhi[j, j], Llo[j, j], 0.0)  # placeholder
        # 1 / Ljj in DD
        inv = 1.0 / Lhi[j, j]
        # Newton: inv * (2 - L*inv) roughly; use inv - inv^2 * Llo
        invs_hi = inv
        invs_lo = -inv * inv * Llo[j, j]
        for i in range(j + 1, n):
            hi, lo = K[i, j], 0.0
            for k in range(j):
                p, pe = _two_prod(Lhi[i, k], Lhi[j, k])
                pe = pe + Lhi[i, k] * Llo[j, k] + Llo[i, k] * Lhi[j, k]
                hi, lo = _dd_add(hi, lo, -p, -pe)
            # * inverse of Ljj
            p, pe = _two_prod(hi, invs_hi)
            pe = pe + hi * invs_lo + lo * invs_hi
            Lhi[i, j] = p + pe
            Llo[i, j] = pe - (Lhi[i, j] - p)
    return Lhi, Llo, 0


@njit(cache=True)
def _solve_chol_dd(Lhi, Llo, b):
    """Solve L L^T x = b with DD forward/back sub; return float64 x (hi+lo)."""
    n = b.shape[0]
    # forward L z = b
    zhi = np.empty(n, dtype=np.float64)
    zlo = np.empty(n, dtype=np.float64)
    for i in range(n):
        hi, lo = b[i], 0.0
        for k in range(i):
            p, pe = _two_prod(Lhi[i, k], zhi[k])
            pe = pe + Lhi[i, k] * zlo[k] + Llo[i, k] * zhi[k]
            hi, lo = _dd_add(hi, lo, -p, -pe)
        inv = 1.0 / Lhi[i, i]
        invs_hi = inv
        invs_lo = -inv * inv * Llo[i, i]
        p, pe = _two_prod(hi, invs_hi)
        pe = pe + hi * invs_lo + lo * invs_hi
        zhi[i] = p + pe
        zlo[i] = pe - (zhi[i] - p)
    # back L^T x = z
    xhi = np.empty(n, dtype=np.float64)
    xlo = np.empty(n, dtype=np.float64)
    for i in range(n - 1, -1, -1):
        hi, lo = zhi[i], zlo[i]
        for k in range(i + 1, n):
            # L[k,i] is lower, so L^T[i,k] = L[k,i]
            p, pe = _two_prod(Lhi[k, i], xhi[k])
            pe = pe + Lhi[k, i] * xlo[k] + Llo[k, i] * xhi[k]
            hi, lo = _dd_add(hi, lo, -p, -pe)
        inv = 1.0 / Lhi[i, i]
        invs_hi = inv
        invs_lo = -inv * inv * Llo[i, i]
        p, pe = _two_prod(hi, invs_hi)
        pe = pe + hi * invs_lo + lo * invs_hi
        xhi[i] = p + pe
        xlo[i] = pe - (xhi[i] - p)
    return xhi + xlo


def solve_dd_chol(K, y, c0=None, max_extra=8, gate=GATE, log=None):
    """Double-double Cholesky of the float64 matrix K, then optional IR."""
    t0 = time.time()
    n = K.shape[0]
    if log:
        log(f"  starting DD Cholesky n={n}")
    Lhi, Llo, info = _chol_dd_unblocked(K)
    if info != 0:
        raise LinAlgError(f"DD Cholesky failed at pivot {info}, diag<=0")
    if log:
        log(f"  DD Cholesky done in {time.time()-t0:.1f}s")
    c = _solve_chol_dd(Lhi, Llo, y)
    rel, r = _relres_dd(K, c, y)
    hist = [dict(step=0, relres_dd=rel, sec=time.time() - t0, method="dd_chol")]
    if log:
        log(f"  DD solve relres_dd={rel:.6e}")
    step = 0
    while rel >= gate and step < max_extra:
        step += 1
        dc = _solve_chol_dd(Lhi, Llo, r)
        c = c + dc
        rel, r = _relres_dd(K, c, y)
        hist.append(dict(step=step, relres_dd=rel, sec=time.time() - t0, method="dd_chol_ir"))
        if log:
            log(f"  DD IR step {step}: relres_dd={rel:.6e}")
    return c, rel, hist, "dd_chol"


def risk_from_c(M, c):
    Mc = matvec_dd(M, c)
    return float(quad_form_dd(c, Mc))


def risk_from_c_dd(M, chi, clo):
    mhi, mlo = matvec_dd_c(M, chi, clo)
    return float(quad_form_dd_c(chi, clo, mhi, mlo))


def solve_seed(n, nu, seed, kap=3.0, tile=512, log=print, skip_official_cmp=False):
    rec = dict(d=2, n=int(n), nu=float(nu), seed=int(seed), kap=float(kap), gate=GATE)
    rng = np.random.default_rng(seed)
    X = rng.uniform(0, TWO_PI, (n, 2))
    y = rng.normal(size=n)
    stats = torus_pair_stats(X)
    rec["pair_stats"] = stats
    log(f"n={n} seed={seed} nu={nu} min_dist={stats['min_dist']:.6e} "
        f"pairs<1e-3={stats['n_pairs_below']['0.001']} "
        f"pairs<1e-4={stats['n_pairs_below']['0.0001']}")

    t_asm = time.time()
    cache = OUTDIR / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    cache_path = cache / f"KM_n{n}_nu{nu}_seed{seed}.npz"
    use_cache = os.environ.get("P10_FROMCACHE") == "1" and cache_path.exists()
    if use_cache:
        z = np.load(cache_path)
        K, M = z["K"], z["M"]
        if z["y"].shape != y.shape or np.max(np.abs(z["y"] - y)) != 0:
            raise RuntimeError("cache y mismatch; rng split is not identical")
        rec["assembler"] = "cache"
        rec["C"] = float(z["C"]) if "C" in z.files else None
        meta = dict(C=rec["C"], n_images=None, nu_M=2*nu+1)
        log(f"  loaded cache {cache_path} K.shape={K.shape}")
    elif n <= 2500:
        K, M, meta = KM_matrices(X, nu, kap)
        rec["assembler"] = "official_KM_matrices"
    else:
        K, M, meta = KM_matrices_tiled(X, nu, kap, tile=tile)
        rec["assembler"] = "tiled"
        # cheap consistency: periodised diagonal is translation-invariant
        diag_span = float(np.max(K.diagonal()) - np.min(K.diagonal()))
        rec["K_diag_span"] = diag_span
    rec["assemble_sec"] = time.time() - t_asm
    rec["n_images"] = int(meta["n_images"])
    rec["C"] = float(meta["C"])
    log(f"  assembled {rec['assembler']} in {rec['assemble_sec']:.2f}s, n_images={meta['n_images']}")

    # cache assembled matrices so a failed solve can be retried without 8min assembly
    cache = OUTDIR / "cache"
    cache.mkdir(parents=True, exist_ok=True)
    cache_path = cache / f"KM_n{n}_nu{nu}_seed{seed}.npz"
    np.savez(cache_path, K=K, M=M, y=y, X=X, C=meta["C"])
    rec["cache"] = str(cache_path)

    t_sol = time.time()
    method = None
    chi = clo = None
    try:
        (chi, clo), rel, hist, method = solve_ir_float64_factor(K, y, refine_init=2, max_extra=30, log=log)
        rec["ir_f64"] = dict(relres_dd=rel, steps=len(hist) - 1, hist=hist, method=method)
        if rel >= GATE:
            if n <= 1500:
                log("  IR-DDc did not reach gate; trying DD Cholesky (small n only)")
                c_s, rel, hist2, method = solve_dd_chol(K, y, log=log)
                chi = np.array(c_s, dtype=np.float64, copy=True)
                clo = np.zeros_like(chi)
                rec["dd_chol"] = dict(relres_dd=rel, steps=len(hist2) - 1, hist=hist2, method=method)
            else:
                log("  IR-DDc did not reach gate; skipping unblocked DD Cholesky at this n")
    except LinAlgError as e:
        rec["f64_factor_error"] = repr(e)
        log(f"  float64 Cholesky failed: {e}")
        if n <= 1500:
            log("  trying DD Cholesky (small n only)")
            c_s, rel, hist2, method = solve_dd_chol(K, y, log=log)
            chi = np.array(c_s, dtype=np.float64, copy=True)
            clo = np.zeros_like(chi)
            rec["dd_chol"] = dict(relres_dd=rel, steps=len(hist2) - 1, hist=hist2, method=method)
        else:
            rel = float("nan")
            method = "failed"
            chi = np.zeros(n)
            clo = np.zeros(n)

    rec["solve_sec"] = time.time() - t_sol
    rec["relres"] = float(rel)
    rec["method"] = method
    rec["status"] = "ok" if (rel == rel and rel < GATE) else "UNRESOLVED"
    rec["cmax"] = float(np.max(np.abs(chi + clo)))
    rec["cmax_hi"] = float(np.max(np.abs(chi)))
    rec["risk"] = risk_from_c_dd(M, chi, clo)
    rec["sec"] = rec["assemble_sec"] + rec["solve_sec"]
    c_collapse = chi + clo
    rec["relres_f64_of_collapsed_c"] = float(
        np.linalg.norm(y - K @ c_collapse) / (np.linalg.norm(y) + 1e-300)
    )
    rec["relres_dd_of_collapsed_c"] = _relres_dd(K, c_collapse, y)[0]
    log(f"  DONE status={rec['status']} risk={rec['risk']:.10f} relres_dd={rel:.6e} "
        f"relres_f64_collapsed={rec['relres_f64_of_collapsed_c']:.6e} cmax={rec['cmax']:.6e} "
        f"sec={rec['sec']:.1f} method={method}")
    return rec, (chi, clo)


UNRESOLVED = [
    (2000, 1.5, 805),
    (2000, 1.5, 809),
    (4000, 1.5, 800),
    (4000, 1.5, 801),
    (4000, 1.5, 803),
    (4000, 1.5, 805),
    (4000, 1.5, 806),
    (8000, 1.5, 800),
    (8000, 1.5, 801),
    (8000, 1.5, 802),
    (8000, 1.5, 803),
]


def main():
    args = sys.argv[1:]
    outpath = OUTDIR / "rerun.jsonl"
    if args and args[0] == "diag":
        # pairwise stats only, all unresolved + a few ok controls
        jobs = list(UNRESOLVED)
        for n, seed in [(2000, 800), (4000, 802), (4000, 804), (250, 812)]:
            jobs.append((n, 1.5, seed))
        outp = OUTDIR / "pair_stats.jsonl"
        with open(outp, "w") as f:
            for n, nu, seed in jobs:
                rng = np.random.default_rng(seed)
                X = rng.uniform(0, TWO_PI, (n, 2))
                st = torus_pair_stats(X)
                rec = dict(n=n, nu=nu, seed=seed, **st)
                print(json.dumps(rec), flush=True)
                f.write(json.dumps(rec) + "\n")
        print("wrote", outp)
        return

    # jobs from argv: n nu seed, or "all", or "n=2000"
    jobs = []
    if not args or args[0] == "all":
        jobs = list(UNRESOLVED)
    elif args[0].startswith("n="):
        nwant = int(args[0].split("=")[1])
        jobs = [j for j in UNRESOLVED if j[0] == nwant]
    elif args[0] == "fromcache":
        # reuse saved KM; remaining args are n nu seed triples
        rest = args[1:]
        if len(rest) % 3 != 0:
            raise SystemExit("usage: hp_solver.py fromcache n nu seed ...")
        for i in range(0, len(rest), 3):
            jobs.append((int(rest[i]), float(rest[i + 1]), int(rest[i + 2])))
        # mark via env
        import os as _os
        _os.environ["P10_FROMCACHE"] = "1"
    else:
        # triples
        if len(args) % 3 != 0:
            raise SystemExit("usage: hp_solver.py [all|diag|n=2000|n nu seed ...]")
        for i in range(0, len(args), 3):
            jobs.append((int(args[i]), float(args[i + 1]), int(args[i + 2])))

    OUTDIR.mkdir(parents=True, exist_ok=True)
    with open(outpath, "a") as f:
        for n, nu, seed in jobs:
            def flog(msg=""):
                print(msg, flush=True)
            rec, _ = solve_seed(n, nu, seed, log=flog)
            f.write(json.dumps(rec) + "\n")
            f.flush()
            print("RECORDED", rec["status"], rec["n"], rec["seed"], rec["risk"], rec["relres"], flush=True)


if __name__ == "__main__":
    main()
