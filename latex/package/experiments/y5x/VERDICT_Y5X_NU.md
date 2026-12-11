# Verdict: FROZEN_Y5X_NU (recorded 2026-11-16, about 04:52 KST)

Protocol hash (verified): `68e8d5c24012d33947b37622206ba4b2ede851cc8dac30e8ea738d0550687e2c` = `FROZEN_Y5X_NU.md` / `.sha256`.
Source: `/workspace/paper10/y5x/nu.jsonl` produced by the already-running frozen job
`hp1d_gen.py < nujobs.txt` (128-bit arb, 4 images, κ=3). That job was not restarted or duplicated.
All 32 ν=0.9 cells finished (8 seeds × 4 n-values). All `risk_rad` are ≤ 1e-6 (typical 1e-18 to 1e-12; worst n=200 seed 603 is 9.3e-7). Median is the average of the 4th and 5th order statistics among 8 seeds.

## Official criterion (ν=0.9, OLS slope of log median vs log n over n=50,100,200)

| n | 8 risks (sorted) | median |
|---|------------------|--------|
| 50 | 0.859557, 1.07838, 1.50149, 1.81551, 2.37999, 2.56256, 4.32424, 4.98060 | 2.097753 |
| 100 | 1.92749, 1.94712, 1.95509, 2.41396, 3.01672, 6.12936, 7.48658, 11.4788 | 2.715340 |
| 200 | 1.81520, 2.20369, 2.66207, 2.87843, 3.22997, 3.54747, 4.51697, 7.01960 | 3.054197 |

OLS: slope **0.270974**, intercept −0.295783, r²=0.9555, se=0.05849 (natural logs; slope is base-invariant).

Frozen thresholds: ≥0.35 OP favoured; ≤0.15 C1 favoured; in between inconclusive.

**Official verdict: INCONCLUSIVE.**

The slope sits between the two pre-registered cuts, slightly closer to the OP cut (0.35) than to the C1 cut (0.15), and well below the dipole point prediction 4ν−3=0.6. The protocol’s own caveat applies: n≤200 with κ=3 is partly pre-asymptotic (typical spacing 0.03–0.25 vs 1/κ=1/3).

## Descriptive (not used for the frozen decision)

- n=25, ν=0.9, 8 seeds, median 1.38530 (risks 0.496381, 0.540662, 0.598532, 1.34938, 1.42121, 1.50789, 2.29473, 3.43385).
- OLS slope of log median vs log n over n=25..200 is 0.3794, which would have crossed the OP cut. This is why the protocol froze the window at n=50..200, and it is **not** a verdict.
- Same-seed designs are nested prefixes of `default_rng(seed).uniform(0,2π,n)` then `normal(size=n)`, so medians at different n are weakly dependent. This is how the frozen generator works, not a post-hoc deviation.
- ν=0.75 (n in {25,50,100}, seeds 700–707) was still running at the time of this official ν=0.9 verdict. It is not part of the frozen criterion; medians will be recorded when the job finishes.


## ν=0.75 (descriptive only; not in the frozen criterion)

Job finished: all 8 seeds at n=25,50,100 (seeds 700–707). All risk_rad ≤ 3.4e-12.

| n | 8 risks (sorted) | median |
|---|------------------|--------|
| 25 | 0.606029, 0.702535, 0.843580, 0.896237, 1.09084, 1.24082, 1.39654, 2.03210 | 0.993539 |
| 50 | 0.641984, 0.933002, 0.978370, 1.13335, 1.19267, 1.31065, 1.57740, 1.79226 | 1.163010 |
| 100 | 0.911396, 0.945676, 1.27073, 1.41222, 1.54676, 1.63129, 2.26014, 3.36069 | 1.479490 |

OLS slope of log median vs log n over n=25,50,100: **0.2872** (se=0.0346). Slope of median vs ln n: 0.3505. OP predicted a log-type law at ν=0.75 (and n^{0.6} at ν=0.9). These three points cannot distinguish a logarithm from a small power; they are recorded only as descriptive context. The official ν=0.9 verdict above is unchanged: **INCONCLUSIVE**.

The nu job is complete: 56/56 lines in `nu.jsonl`. It was never restarted or duplicated.
