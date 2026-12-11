#!/usr/bin/env python3
"""Reconstruction of the lost y5x/simulate_lambda_a.py (0-byte file).

Recurrence (42)-(43), window K=40, m=200000 i.i.d. copies, seed 20261116.
RNG convention that reproduces the archived stdout y5x/simulate_lambda_a.out:
numpy.random.default_rng(20261116).exponential(size=(m, 2, K+1)), i.e. per
sample the K+1 lengths L_0..L_K of one half-line followed by the K+1 lengths
of the other half-line.  Standard deviation with ddof=0 (numpy default).
Prints the same eight lines as the original run.  The header uses the neutral
label of the distributed copy (digest 0d90099d... in package/experiments/
REDACTIONS.md); "--header-from FILE" copies line 1 of FILE verbatim instead,
which allows a byte comparison with the original stdout (digest de1a9204...).
"""
import sys
import numpy as np
import levy_a_core as c

K, M, SEED = 40, 200000, 20261116


def main():
    rng = np.random.default_rng(SEED)
    L = rng.exponential(size=(M, 2, K + 1))
    A = c.side_energy(L[:, 0, :]) + c.side_energy(L[:, 1, :])
    kw = {}
    if "--header-from" in sys.argv:
        with open(sys.argv[sys.argv.index("--header-from") + 1]) as fh:
            kw["label"] = fh.readline().rstrip("\n")
    a, se, text = c.summary(np.sqrt(A), K, M, SEED, ddof=0, **kw)  # np.std default; matches line 8
    print(text)
    if "--loop-check" in sys.argv:
        # same convention written as an explicit per-sample loop of draw calls
        rng = np.random.default_rng(SEED)
        Lm = np.empty((M, K + 1)); Lp = np.empty((M, K + 1))
        for i in range(M):
            Lm[i] = rng.exponential(size=K + 1)
            Lp[i] = rng.exponential(size=K + 1)
        A2 = c.side_energy(Lm) + c.side_energy(Lp)
        print(f"# loop-check: max|A_loop - A_vec| = {np.max(np.abs(A2 - A)):.3e}", file=sys.stderr)


if __name__ == "__main__":
    main()
