"""Recompute the twelve replication streams (seeds 1..12, layout of
package/experiments/r6_checks/levy_a_mc.py: all minus-side draws, then all
plus-side draws) with the independently written levy_a_core.side_energy."""
import numpy as np
import levy_a_core as c

K, M = 40, 200000
for seed in range(1, 13):
    rng = np.random.default_rng(seed)
    A = c.side_energy(rng.exponential(size=(M, K + 1))) + c.side_energy(rng.exponential(size=(M, K + 1)))
    a, se, _ = c.summary(np.sqrt(A), K, M, seed, ddof=1)
    print(f"seed={seed} ahat={a:.8f} se={se:.8f}", flush=True)
