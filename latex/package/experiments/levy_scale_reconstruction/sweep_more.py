"""Further conventions for the lost original run: per-sample child seeds as in
y5x/sharp_cubic_mc*.py, SeedSequence spawning, and chunked generation."""
import time
import numpy as np
import levy_a_core as c
from sweep_conventions import SEED, M, check

K, N = 40, 41


def main():
    out = []
    t0 = time.time()
    # (1) child seed per sample, as in sharp_cubic_mc.py: default_rng(rng.integers(0, 2**63-1))
    for hi in (2**63 - 1, 2**32, 2**31 - 1):
        rng = np.random.default_rng(SEED)
        Lm = np.empty((M, N)); Lp = np.empty((M, N))
        for i in range(M):
            r = np.random.default_rng(rng.integers(0, hi))
            Lm[i] = r.exponential(size=N); Lp[i] = r.exponential(size=N)
        check(f"child default_rng(rng.integers(0,{hi})) per sample, minus then plus", Lm, Lp, K, out)
    # (2) SeedSequence spawn: one child per side
    ss = np.random.SeedSequence(SEED)
    c1, c2 = [np.random.default_rng(s) for s in ss.spawn(2)]
    check("SeedSequence(seed).spawn(2): one Generator per side", c1.exponential(size=(M, N)), c2.exponential(size=(M, N)), K, out)
    # (3) chunked generation, sides blocked within chunk
    for B in (1000, 2000, 5000, 10000, 20000, 25000, 40000, 50000, 100000):
        for gen in ("default", "legacy"):
            rng = np.random.default_rng(SEED) if gen == "default" else np.random.RandomState(SEED)
            Lm, Lp = [], []
            for _ in range(M // B):
                Lm.append(rng.exponential(size=(B, N))); Lp.append(rng.exponential(size=(B, N)))
            check(f"chunked B={B} {gen} minus-then-plus per chunk", np.vstack(Lm), np.vstack(Lp), K, out)
    # (4) one (2,m,N) or (m,N) array where sides come from the same draw call split by sample
    rng = np.random.default_rng(SEED)
    L = rng.exponential(size=(2 * M, N))
    check("default (2m,N): first m rows minus, next m plus [=sides_blocked]", L[:M], L[M:], K, out)
    check("default (2m,N): even rows minus, odd rows plus", L[0::2], L[1::2], K, out)
    rng = np.random.RandomState(SEED)
    L = rng.exponential(size=(2 * M, N))
    check("legacy (2m,N): even rows minus, odd rows plus", L[0::2], L[1::2], K, out)
    print(f"done {len(out)} variants, matches={sum(h for h, _ in out)}, {time.time()-t0:.0f}s")


if __name__ == "__main__":
    main()
