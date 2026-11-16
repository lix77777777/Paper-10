#!/usr/bin/env python3
"""Cheap periodic-cubic Monte Carlo for R_n/n and close-pair predictors.
Ground truth is the exact periodic cubic-spline L2 risk (ratio to Matérn → 1).
Must stay light: one thread, modest seed counts. Do not touch other jobs.
"""
import json, math, sys, time
from collections import defaultdict
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.stats import spearmanr

TWO_PI = 2*math.pi

def median(xs):
    xs = np.sort(np.asarray(xs, float))
    m = len(xs)
    if m == 0:
        return float('nan')
    return float(xs[m//2] if m % 2 else 0.5*(xs[m//2-1] + xs[m//2]))

def quant(xs, q):
    xs = np.sort(np.asarray(xs, float))
    if len(xs) == 0:
        return float('nan')
    return float(np.quantile(xs, q, method='linear'))

def cubic_periodic_risk(X, y):
    X = np.asarray(X, float); y = np.asarray(y, float)
    order = np.argsort(X)
    Xs, ys = X[order], y[order]
    xx = np.concatenate([Xs, [Xs[0] + TWO_PI]])
    yy = np.concatenate([ys, [ys[0]]])
    cs = CubicSpline(xx, yy, bc_type='periodic')
    d, c, b, a = cs.c
    h = np.diff(xx)
    acc = (a*a*h + a*b*h**2 + (2*a*c + b*b)*h**3/3
           + (a*d + b*c)*h**4/2 + (2*b*d + c*c)*h**5/5
           + (c*d)*h**6/3 + (d*d)*h**7/7).sum()
    return float(acc / TWO_PI), Xs, ys, h

def predictors(ys, gaps):
    n = len(gaps)
    # adjacent-left and adjacent-right of each gap
    Lleft = np.roll(gaps, 1)
    Lright = np.roll(gaps, -1)
    dy = np.roll(ys, -1) - ys
    # closest-pair only
    j = int(np.argmin(gaps))
    unit_min = (0.5*(Lleft[j] + Lright[j]))**3 * (dy[j]**2) / (gaps[j]**2)
    # sum over all gaps of (adjacent typical length)^3 dy^2 / h^2
    # use both sides separately and also the average
    term_avg = ((0.5*(Lleft + Lright))**3) * (dy**2) / (gaps**2)
    term_left = (Lleft**3) * (dy**2) / (gaps**2)
    # spacing-process form: n^{-2} sum E_adj^3 dy^2 / E^2, with E = n h / 2π
    E = gaps * n / TWO_PI
    Eleft = Lleft * n / TWO_PI
    Eright = Lright * n / TWO_PI
    # Λ0 = sum E_Lavg^3 dy^2 / (n E)^2 = sum E_Lavg^3 dy^2 / (n^2 E^2)
    # but n E = n^2 h / 2π, that's wrong. n E_i = n * (n h_i / 2π) wait:
    # E_i := n h_i / 2π  is the Exp(1)-scale variable (approx).
    # contribution recipe without the Hermite prefactor:
    # (1/(2π n)) * L^3 dy^2 / h^2 = (1/(2π n)) * (2π E_L / n)^3 dy^2 / (2π E / n)^2
    # = E_L^3 dy^2 / (n^2 E^2)
    # MISSING: this is O(1/n^2)*sum, and sum of 1/E^2 is O(n^2). Keep it as
    phi = (Eleft**3 + Eright**3) * (dy**2) / (E**2) / (n**2)
    # wait /n^2 already in each term so sum(phi) = n^{-2} sum (E_L^3+E_R^3) dy^2 / E^2
    return dict(
        unit_min=float(unit_min),
        sum_avg=float(term_avg.sum()),
        sum_left=float(term_left.sum()),
        phi=float(phi.sum()),
        Emin=float(E.min()),
        hmin=float(gaps.min()),
        dy_min=float(dy[j]),
    )

def one_sample(n, rng):
    X = rng.uniform(0, TWO_PI, n)
    y = rng.normal(size=n)
    risk, Xs, ys, gaps = cubic_periodic_risk(X, y)
    pred = predictors(ys, gaps)
    pred['risk'] = risk
    pred['risk_over_n'] = risk / n
    return pred

def main():
    # modest design: more seeds at small n, fewer at large n
    schedule = [
        (50, 200, 0),
        (100, 200, 1),
        (200, 200, 2),
        (400, 200, 3),
        (800, 200, 4),
        (1600, 150, 5),
        (3200, 100, 6),
        (6400, 80, 7),
    ]
    out_path = '/workspace/paper10/y5x/sharp_cubic_mc.jsonl'
    recs = []
    t0 = time.time()
    with open(out_path, 'w') as f:
        for n, nseed, stream in schedule:
            t1 = time.time()
            rows = []
            rng = np.random.default_rng(20261116 + stream)
            for s in range(nseed):
                # independent seed per sample
                r = np.random.default_rng(rng.integers(0, 2**63-1))
                row = one_sample(n, r)
                row['n'] = n
                row['seed_idx'] = s
                f.write(json.dumps(row) + '\n')
                rows.append(row)
            f.flush()
            ron = np.array([r['risk_over_n'] for r in rows])
            phi = np.array([r['phi'] for r in rows])
            savg = np.array([r['sum_avg'] for r in rows])
            print(
                f"n={n:5d} k={nseed:3d}  median(R/n)={median(ron):.4f}  "
                f"q25={quant(ron,0.25):.4f} q75={quant(ron,0.75):.4f}  "
                f"q90={quant(ron,0.90):.4f} q95={quant(ron,0.95):.4f}  "
                f"max={ron.max():.3f}  "
                f"med(phi)={median(phi):.4g}  "
                f"med(R/n / phi)={median(ron/np.clip(phi,1e-300,None)):.4g}  "
                f"spearman(R/n,phi)={spearmanr(ron,phi).statistic:.3f}  "
                f"med(R / sum_avg)={median(np.array([r['risk'] for r in rows])/savg):.4g}  "
                f"dt={time.time()-t1:.1f}s",
                flush=True,
            )
    print(f'total {time.time()-t0:.1f}s  wrote {out_path}', flush=True)

if __name__ == '__main__':
    main()
