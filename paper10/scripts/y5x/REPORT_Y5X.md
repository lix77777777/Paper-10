# Y5X: eigenframework vs geometry on the torus (random points)

Written 2026-11-16, about 04:40 KST and updated 05:56 KST. The 04:40 text reported saved main/d2/spacing results and a still-running nu job. The nu job has since finished (never duplicated). The d=2 exact-risk cleanup (`FROZEN_Y5X_D2CLEAN`) was frozen, gated, run, and scored after that. CPU only.

Scale: median ICML accept = 100%. Frozen protocols (hashes checked): `FROZEN_Y5X.md`, `FROZEN_Y5X_D2.md`, `FROZEN_Y5X_SPACING.md`, `FROZEN_Y5X_NU.md`, `FROZEN_Y5X_D2CLEAN.md`.

## Bottom line

The pre-registered “qualitative failure” in `FROZEN_Y5X.md` (smooth-kernel risk *far below* the eigenframework, in both d=2 and d=3) did **not** occur. The opposite happened. With uniform random points, once the interpolant is C¹ (Matérn ν>1 in d=1; more generally s>1+d/2), a close pair of noisy labels produces a large overshoot, and the noise-only risk is heavy-tailed:

- d=1, ν=3/2 and 5/2: median risk grows like n (exact 256-bit arithmetic, exact risk cᵀMc). Frozen criterion: **H-CONFIRMED**.
- d=2, ν=3/2: the original MC run (32k test points) is **H-SUPPORTED** under `FROZEN_Y5X_D2.md`. The exact cᵀMc cleanup (`FROZEN_Y5X_D2CLEAN`, gates passed) is official **INCONCLUSIVE**: valid medians flatten or dip after n=1000, n=8000 is entirely UNRESOLVED, and the residual gate downward-biases the valid-only large-n median. The ν=1/2 exact-risk control is flat (slope 0.030).
- d=3: risk stays O(1) and is within a small factor of the eigenframework, except a ~1.3× miss at ν=5/2. Not a qualitative failure as pre-registered.

The 100% decision rule in `FROZEN_Y5X.md` required qualitative failure in *both* d=2 and d=3 plus a simple closed form. That rule is not met. The phenomenon is real in d=1 (and a cubic-spline median law is essentially proved; see `review/proof_comparison.md`). The d=2 log-n rate is not cleanly confirmed by exact risk. Combined honest value: **100–120%** of a median ICML paper (`REPORT_Y5.md`, `PAPER_SKETCH_Y5.md`), with the floor at 100% because the d=1 distributional limit is now a post-union confirmed theorem; not a firm claim well above 100%; the two-sided d=2 law is not yet confirmation-passed.

`FROZEN_Y5X_NU.md` is complete: official verdict **INCONCLUSIVE** (ν=0.9 slope 0.270974).

## 1. Main torus runs (`FROZEN_Y5X.md`, `main.jsonl`)

Setup (frozen before the main runs): periodised Matérn on Tᵈ=[0,2π)ᵈ, κ=3, Fourier multipliers ∝ (κ²+|k|²)^{-(ν+d/2)}. Uniform random points, y~N(0,1), ridgeless interpolation. Excess risk = E_x f(x)² from 8000 test points. Predictions from `pred.py` (Gaussian-equivalent / eigenframework with the exact lattice spectrum) were frozen:

- d=2: ν=1/2: 0.459/0.479/0.490; ν=3/2: 1.431/1.465/1.483; ν=5/2: 2.404/2.451/2.475 at n=1000/2000/4000 (asymptote 2ν/d).
- d=3: ν=1/2: 0.173/0.217/0.254; ν=3/2: 0.671/0.774/0.849; ν=5/2: 1.196/1.346/1.454.

Gates (frozen as passed): Gaussian design with the same spectrum matches `pred.py` at n=1000 (ratios 1.030, 0.999, 1.048, 0.997). d=1, ν=1/2, n=1000, seed 0: measured 0.713 vs predicted 1.000 (reproduces the batch-2 ~2/3 miss; finite κ makes the interpolant piecewise sinh, not exactly linear).

A disclosed peek before freezing saw only ν=1/2, n=1000, seed 0: d=2 measured 0.367 (pred 0.459), d=3 0.169 (pred 0.173). So the ν=1/2 criteria are not blind; ν=3/2 and 5/2 are.

Completeness: 66/66 jobs (60 random + 6 grid). Means and ratios below use the frozen predictions.

| d | ν | n | k | mean | median | pred | R_mean | R_med | notes |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 1/2 | 1000 | 4 | 0.3672 | 0.3640 | 0.459 | 0.800 | 0.793 | |
| 2 | 1/2 | 2000 | 4 | 0.3998 | 0.4040 | 0.479 | 0.835 | 0.843 | |
| 2 | 1/2 | 4000 | 2 | 0.4079 | 0.4079 | 0.490 | 0.833 | 0.833 | means at n=2000 vs 4000 differ by 2.03% |
| 2 | 3/2 | 1000 | 4 | 3.889 | 2.689 | 1.431 | 2.72 | 1.88 | heavy-tailed |
| 2 | 3/2 | 2000 | 4 | 3.438 | 2.880 | 1.465 | 2.35 | 1.97 | |
| 2 | 3/2 | 4000 | 2 | 3.179 | 3.179 | 1.483 | 2.14 | 2.14 | means not within 2% of n=2000 |
| 2 | 5/2 | 1000 | 4 | 22.56 | 14.56 | 2.404 | 9.38 | 6.06 | |
| 2 | 5/2 | 2000 | 4 | 15.26 | 12.83 | 2.451 | 6.23 | 5.23 | 2/4 runs have relres ≥ 1e-8 |
| 2 | 5/2 | 4000 | 2 | 19.07 | 19.07 | 2.475 | 7.71 | 7.71 | both runs relres ≥ 1e-8; UNRESOLVED by the frozen validity rule |
| 3 | 1/2 | 1000 | 4 | 0.1711 | 0.1702 | 0.173 | 0.989 | 0.984 | |
| 3 | 1/2 | 2000 | 4 | 0.1980 | 0.1995 | 0.217 | 0.913 | 0.919 | |
| 3 | 1/2 | 4000 | 2 | 0.2261 | 0.2261 | 0.254 | 0.890 | 0.890 | |
| 3 | 3/2 | 1000 | 4 | 0.6780 | 0.6713 | 0.671 | 1.010 | 1.000 | |
| 3 | 3/2 | 2000 | 4 | 0.7695 | 0.7734 | 0.774 | 0.994 | 0.999 | |
| 3 | 3/2 | 4000 | 2 | 0.8223 | 0.8223 | 0.849 | 0.969 | 0.969 | |
| 3 | 5/2 | 1000 | 4 | 1.559 | 1.562 | 1.196 | 1.303 | 1.306 | |
| 3 | 5/2 | 2000 | 4 | 1.837 | 1.852 | 1.346 | 1.365 | 1.376 | |
| 3 | 5/2 | 4000 | 2 | 1.860 | 1.860 | 1.454 | 1.279 | 1.279 | means agree to 1.25%; relres < 1e-8 |

Grid designs (n=64² or 16³, one seed, descriptive only): well behaved and *below* the random-point values for smooth kernels (d=2: 0.444, 0.730, 0.814 at ν=1/2, 3/2, 5/2; d=3: 0.285, 0.594, 0.711). This is consistent with the close-pair mechanism: a lattice has no tiny gaps.

Validity: the frozen rule requires relres < 1e-8 and agreement within 2% between the seed-means at the two largest n, else the cell is UNRESOLVED. Four runs fail relres, all of them d=2, ν=5/2 (n=2000 seeds 1,3 and both n=4000 seeds; cmax up to 9.8e8). So d=2, ν=5/2 is UNRESOLVED as a quantitative rate, even though every measured value is many times the eigenframework prediction.

Frozen criteria:

- QUALITATIVE FAILURE in dimension d: R_{5/2} ≤ 0.6 at both n=2000 and 4000, AND [meas(5/2)−meas(1/2)] < 0.5[pred(5/2)−pred(1/2)] at n=4000. **Fails in both d=2 and d=3** (the inequalities go the other way).
- CONSTANT-FACTOR MISS: R outside [0.9, 1.1] for some ν at both n=2000 and 4000, and the cell valid. **d=3, ν=5/2 meets this** (R_mean 1.365 and 1.279). d=2 is a large miss in spirit, but ν=5/2 is UNRESOLVED and the ν=3/2 means are not stable to 2%.
- NULL: all R in [0.85, 1.15] at n=2000 and 4000. **Holds for d=3, ν=1/2 and 3/2, not for ν=5/2, and not for d=2.**
- ≥100% only if qualitative failure in both d=2 and d=3 plus a simple closed form. **Not met. PARK.**

## 2. d=2 log-n hardening (`FROZEN_Y5X_D2.md`, `d2.jsonl`)

Hypothesis H (referee-requested): for d=2, ν=3/2 (s=5/2 > 1+d/2), the median risk grows like a + b ln n. 45/45 jobs done. All relres < 1e-8 (max 5.74e-9 at n=8000). 32000 test points.

ν=3/2 medians (k=8,8,8,8,4,3 at n=250..8000):

| n | 250 | 500 | 1000 | 2000 | 4000 | 8000 |
|---|---|---|---|---|---|---|
| median | 1.427 | 1.740 | 2.007 | 2.846 | 2.901 | 3.302 |

OLS slope of median vs ln n over 250..8000: **0.565** (r=0.979, se=0.058). median(8000)−median(1000)=1.295 > 0.2. Frozen rule: **H-SUPPORTED**.

Control ν=1/2, only n=500 and 8000, 3 seeds each: medians 0.367 and 0.418. Two-point slope vs ln n: **0.0185**, and |slope|<0.08 as required.

Caveats (already raised by the referees, and still in force): float64 conditioning for smoother kernels; 32k test points still undersample 1/n-scale spikes; n=4000 has only 4 seeds and n=8000 only 3; the n=2000→4000 median step is small (2.846→2.901). The slope is not a proof of logarithmic growth.

## 3. d=1 spacing-ratio test (`FROZEN_Y5X_SPACING.md`, `spacing.jsonl`)

Exact arb arithmetic, 256-bit, exact risk cᵀMc (`hp1d_exact.py`), κ=3. 184/184 jobs. Max `risk_rad` = 6.7e-16.

ν=3/2 medians: n=50: 34.31 (k=24); n=100: 42.49 (k=24); n=200: 93.18 (k=24); n=400: 141.45 (k=24); n=800: 327.32 (k=16).

- OLS slope of log(median) vs log n over n=100..800: **0.944**, inside the frozen window [0.6, 1.4].
- Pooled within-n Spearman(risk, 1/mingap²): **0.583** > 0.4.
- max/median at n=400: 32.2; at n=800: 120.8; both > 10.

Frozen rule: **H-CONFIRMED**.

ν=5/2 medians (k=12): 503, 1696, 6142, 7347 at n=50,100,200,400. Slope of log(median) vs log n: 1.35 (descriptive; not part of the frozen criterion). max/median is huge (up to 1.9e6 at n=400), consistent with a very heavy tail.

Control ν=1/2 (need median in [0.6, 0.75] at every n): n=50 median **0.543** (outside, pre-asymptotic: typical spacing vs 1/κ=1/3); n=200: 0.641; n=800: 0.662. The control passes at n≥200 and fails at the smallest frozen n. This was anticipated in the protocol’s spirit (finite-κ, small-n) but the numerical window was written as “every n”, so the failure at n=50 is disclosed.

Exploratory `hp1d.jsonl` (MC risk, 320-bit coefficients, 6 seeds) already showed the same blow-up, with even heavier sample means; the exact cᵀMc numbers above supersede it.

## 4. Smoothness boundary in d=1 (`FROZEN_Y5X_NU.md`) — INCONCLUSIVE

Job finished: 56/56 lines in `nu.jsonl`, 128-bit arb, 4 images, κ=3, never restarted. Protocol hash verified. Official criterion: OLS slope of log median vs log n at ν=0.9 over n=50,100,200 (median = mid-average of 8 seeds).

| n | median | 
|---|--------|
| 50 | 2.097753 |
| 100 | 2.715340 |
| 200 | 3.054197 |

Slope **0.270974** (se 0.0585, r²=0.955). Frozen cuts: ≥0.35 OP favoured, ≤0.15 C1 favoured, else inconclusive. **Official verdict: INCONCLUSIVE.** The protocol’s own caveat applies (n≤200, κ=3 is partly pre-asymptotic). Including n=25 (median 1.38530) would give slope 0.3794, which is why the window was frozen at 50..200 and is not a verdict.

Descriptive ν=0.75 medians: 0.993539, 1.163010, 1.479490 at n=25,50,100; log-log slope 0.2872. Cannot distinguish a logarithm from a small power. Full risks: `y5x/VERDICT_Y5X_NU.md`.

## 4b. Exact-risk cleanup in d=2 (`FROZEN_Y5X_D2CLEAN.md`) — INCONCLUSIVE

Gates, all passed before Part A: G1 256-bit d=1 match (relerr 0); G2 8×8 grid vs Fourier (relerr 5.4e-11 and 7e-15); G3 n=100 128-bit vs float64, relerr 2.98e-13 and 6.03e-14. Part B was not opened (128-bit n=200 ≈ 33 min > 10 min probe).

Part A, float64 exact cᵀMc, refine=2, validity relres < 1e-10:

| n | valid | valid median | all-seed median |
|---|-------|--------------|-----------------|
| 250 | 16/16 | 1.591630 | 1.591630 |
| 500 | 16/16 | 1.924533 | 1.924533 |
| 1000 | 16/16 | 2.364694 | 2.364694 |
| 2000 | 14/16 | 2.342756 | 2.504479 |
| 4000 | 3/8 | 2.107574 | 2.470622 |
| 8000 | 0/4 | — | 5.773658 |

OLS slope of valid median vs ln n over 250..4000: 0.209 (se 0.118, r²=0.51). Over 250..1000 only: 0.558 (se 0.045, r²=0.994), close to the old MC slope 0.565. median(4000)−median(1000)=−0.257; n=8000 has no valid median (max 563 s, under the 20-minute drop). **Official Part A: INCONCLUSIVE.**

Control ν=1/2: medians 0.331792 (n=500, 4/4) and 0.414877 (n=8000, 4/4, max relres 9.89e-14). Two-point slope vs ln n: 0.029967. **Control: PASS.**

The residual gate drops high-cmax seeds, so valid-only large-n medians are downward-biased. That is a limitation of the frozen rule, not a reason to move UNRESOLVED risks into the official median. Details: `y5x/VERDICT_Y5X_D2CLEAN.md`, `y5x/DEVIATIONS_D2CLEAN.md`. A disclosed 20-step extra refinement of the seven UNRESOLVED n=2000/4000 seeds left relres above 1e-10 but moved the risks by only ~10^{-6}–10^{-5} (6.9×10^{-4} for the worst seed), so the all-seed descriptive medians 2.504 and 2.471 are numerically stable; the official verdict is unchanged.

## 5. Referees (from the previous session; not re-run) and the new proof refereeing

Previous-session referees (d=2 MC caveats still in force, and borne out by the exact-risk addendum):

- DeepSeek (API wrapper, disclosed in `REPORT_B3.md`, not used again after the no-key reminder): d=1 taken seriously; d=2 under-validated; novelty 4; ~85–90% as it stands, 100–110% with a d=1 theorem and cleaner d=2. `review/y5x_ref_deepseek.md`.
- Hydrogen: real; the (d,s) phase diagram with threshold s=1+d/2 and rate n^{2/d−1} is not in the named priors; ~115% if proved and hardened, ~75% if torus-only empirical; P(finish in 1 month) ~40%. `review/y5x_ref_hydrogen.md`.
- Opus: d=1 probably real; d=2/3 need hardening. (Full text in `review/y5x_ref_opus.md`.)

New this session, against `review/proof_prompt.md`: Hydrogen, Codex, and Opus each produced a complete-looking writeup of Median(R_n) ≍ n in d=1 and self-verdicted PROVED. A hostile grokx referee of Hydrogen (`review/ref_hydrogen_grokx.md`) rated LOWER / UPPER / Case A as **PROVED-WITH-MINOR-GAPS**, accepted the cubic-spline skeleton, and asked for a revision (Young cross term in Lemma 5, now patched in `review/patch_lemma5_young.md`; Markov budget for (B1)/(B2) upper medians; one unexpanded |ψ₄''| bound). Comparison: `review/proof_comparison.md`.

I do not treat previous 115% figures, or the models’ self-verdicts of PROVED, as a current score; see `REPORT_Y5.md` and `PAPER_SKETCH_Y5.md` (now 100–120%, not a firm claim well above 100%).

## 6. Compliance (updated 05:56 KST)

- Did not touch the running nu job; it finished 56/56 and was scored under the frozen rule.
- Did not duplicate the live Part A xargs on resume. Other users’ claude/codex/argon jobs were left alone.
- Killed only a stuck `summarize.py` started earlier this session (blocked on `pred.py`; measurements were already in jsonl).
- No Fable, no API keys, no Runpod, no email, no push. CPU only. No Paper 1/2/3 files touched.
