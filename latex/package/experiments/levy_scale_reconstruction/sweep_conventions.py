"""Try plausible RNG conventions / draw layouts for the lost original run
(K=40, m=200000, seed=20261116) and compare with the printed
ahat=0.29991370, se=0.00058770 (y5x/simulate_lambda_a.out)."""
import math, random, sys, time
import numpy as np
import levy_a_core as c

SEED, M = 20261116, 200000
TARGET_A, TARGET_SE = "0.29991370", "0.00058770"


def from_flat(x, m, n, layout):
    """x: flat stream of 2*m*n exponentials. Returns (Lminus, Lplus)."""
    if layout == "sides_blocked":      # all minus draws, then all plus draws, row-major (m,n)
        return x[:m*n].reshape(m, n), x[m*n:].reshape(m, n)
    if layout == "per_sample":         # per sample: n minus then n plus  == (m,2,n) == (m,2n)
        y = x.reshape(m, 2, n); return y[:, 0], y[:, 1]
    if layout == "sides_blocked_T":    # minus as (n,m), then plus as (n,m)
        return x[:m*n].reshape(n, m).T, x[m*n:].reshape(n, m).T
    if layout == "interleaved_T":      # (n,m,2) / (n,2,m) variants
        y = x.reshape(n, 2, m); return y[:, 0].T, y[:, 1].T
    if layout == "pair_inner":         # (m,n,2): alternating minus/plus per index
        y = x.reshape(m, n, 2); return y[..., 0], y[..., 1]
    raise ValueError(layout)


def stream(gen, total, seed):
    if gen == "default_rng.exponential":
        return np.random.default_rng(seed).exponential(size=total)
    if gen == "default_rng.standard_exponential":
        return np.random.default_rng(seed).standard_exponential(size=total)
    if gen == "default_rng.-log1p(-U)":
        return -np.log1p(-np.random.default_rng(seed).random(total))
    if gen == "default_rng.-log(U)":
        return -np.log(np.random.default_rng(seed).random(total))
    if gen == "default_rng.inv_cdf_std_exp":
        return np.random.default_rng(seed).standard_exponential(size=total, method="inv")
    if gen == "RandomState.exponential":
        return np.random.RandomState(seed).exponential(size=total)
    if gen == "RandomState.-log(1-U)":
        return -np.log1p(-np.random.RandomState(seed).random_sample(total))
    if gen == "Generator(MT19937).exponential":
        return np.random.Generator(np.random.MT19937(seed)).exponential(size=total)
    if gen == "Generator(Philox).exponential":
        return np.random.Generator(np.random.Philox(seed)).exponential(size=total)
    if gen == "Generator(SFC64).exponential":
        return np.random.Generator(np.random.SFC64(seed)).exponential(size=total)
    if gen == "python_random.expovariate":
        r = random.Random(seed); ev = r.expovariate
        return np.fromiter((ev(1.0) for _ in range(total)), float, count=total)
    raise ValueError(gen)


def check(tag, Lm, Lp, K, out):
    A = c.side_energy(np.ascontiguousarray(Lm)) + c.side_energy(np.ascontiguousarray(Lp))
    a, se, _ = c.summary(np.sqrt(A), K, M, SEED)
    hit = f"{a:.8f}" == TARGET_A and f"{se:.8f}" == TARGET_SE
    line = f"{tag:80s} ahat={a:.8f} se={se:.8f} {'MATCH' if hit else '-'}"
    print(line, flush=True); out.append((hit, line))
    return hit


def main():
    gens = sys.argv[1].split(",") if len(sys.argv) > 1 else [
        "default_rng.exponential", "default_rng.standard_exponential",
        "default_rng.-log1p(-U)", "default_rng.-log(U)", "default_rng.inv_cdf_std_exp",
        "RandomState.exponential", "RandomState.-log(1-U)",
        "Generator(MT19937).exponential", "Generator(Philox).exponential",
        "Generator(SFC64).exponential", "python_random.expovariate"]
    layouts = ["sides_blocked", "per_sample", "sides_blocked_T", "interleaved_T", "pair_inner"]
    out = []
    t0 = time.time()
    for K in (40,):
        for nint in (K + 1, K, K + 2):
            for g in gens:
                x = stream(g, 2 * M * nint, SEED)
                for lay in layouts:
                    Lm, Lp = from_flat(x, M, nint, lay)
                    check(f"K={K} n_lengths={nint} gen={g} layout={lay}", Lm, Lp, K if nint == K + 1 else nint - 1, out)
    print(f"done {len(out)} variants, matches={sum(h for h, _ in out)}, {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
