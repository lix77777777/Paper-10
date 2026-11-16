# d=3, ν=3/2 cheap exact-risk supplement (16 Nov 2026)

**Status.** Disclosed CPU-only supplement, not an official frozen cell and not a proof. Official `main.jsonl` rows at n=1000,2000,4000 were produced by `torus.py` (Monte Carlo risk, T=8000). New rows below use `exact_risk.risk_float64` (cᵀMc). Do not pool the 16³ grid n=4096 design='grid' rows with these.

## Code and resources
- Script: `y5x/d3_o1_median.py`, one thread, nice-19, seeds 8000–8007 (disjoint from official 0–3).
- Calibration of official n=1000 seeds 0–3 at exact risk: `y5x/d3_o1_official_exact.py`.
- Kernel and κ=3, ν=3/2 as in the official driver. Predictions from `pred.py` (eigenframework).

## Exact medians (seeds 8000–8007, k=8, all relres ≤ 4.5e-15)

| n | pred | exact median | ratio | range |
|---:|-----:|-------------:|------:|------:|
| 125 | 0.266415 | 0.247232 | 0.9280 | 0.1985–0.3149 |
| 250 | 0.400249 | 0.342595 | 0.8560 | 0.3121–0.4820 |
| 500 | 0.542376 | 0.494657 | 0.9120 | 0.4514–0.5242 |
| 750 | 0.620268 | 0.589618 | 0.9506 | 0.4779–0.6184 |

A reproduction of official n=1000 seed 0 by the exact solver gave 0.713916 (relres 9.08e-15, 20.3 s), versus the official MC value 0.706177 (absolute difference 0.00774). That difference is a Monte Carlo / exact discrepancy, not a failed reproduction of the design: both use `default_rng(seed)` on [0, 2π)³. Full official-seed exact calibration is in `d3_o1_official_exact.jsonl` when that job finishes.

## Official MC table (unchanged, T=8000)

| n | k | pred | MC median | ratio |
|---:|--:|-----:|----------:|------:|
| 1000 | 4 | 0.670890 | 0.671274 | 1.0006 |
| 2000 | 4 | 0.773580 | 0.773389 | 0.9998 |
| 4000 | 2 | 0.848938 | 0.822296 | 0.9686 |

## Reading
The exact small-n medians rise (0.25, 0.34, 0.49, 0.59) and sit within about 5–15% of the eigenframework, which itself is still rising toward 1. Together with the official large-n MC medians, this is consistent with an O(1) median (a constant of order one, approached through the finite-n eigenframework) and is not consistent with a log n or positive power of n at these sizes. It is not a proof. The n=250 ratio 0.856 is the weakest of the four new medians; with eight seeds the range is wide, and the later exact and official ratios return closer to 1. ν=5/2 and ν=1/2 are not re-run here (they were already known not to match this H³ scaling as cleanly).

## Official n=1000 exact calibration (seeds 0-3, finished 12:50 KST)

Same designs as main.jsonl (default_rng(seed) on [0, 2π)³). All relres ≤ 1.1e-14. About 20 s per seed.

| seed | exact c^T Mc | official MC T=8000 | exact − MC |
|-----:|-------------:|-------------------:|-----------:|
| 0 | 0.713916 | 0.706177 | +0.007738 |
| 1 | 0.663135 | 0.666396 | −0.003261 |
| 2 | 0.674876 | 0.676151 | −0.001274 |
| 3 | 0.661194 | 0.663103 | −0.001909 |

Exact median 0.669006, official MC median 0.671274, eigenframework pred 0.670890 (exact ratio 0.9972, MC ratio 1.0006). The official Monte Carlo table is consistent with the exact risk at this n, to a few thousandths. Source: `d3_o1_official_exact.jsonl`.
