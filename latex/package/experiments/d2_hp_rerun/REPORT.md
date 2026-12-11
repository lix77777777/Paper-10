# Paper 10 — 2D exact-risk high-precision rerun (2026-11-19, Asia/Seoul)

Follow-up to the official `FROZEN_Y5X_D2CLEAN` Part A cell (`d=2`, periodised Matérn `ν=3/2`, `κ=3`, seeds `800+`). This is a post hoc, exploratory follow-up. It does not change the pre-registered residual gate (`relres < 1e-10`), does not drop any planned seeds, and does not replace the official 16 November 2026 INCONCLUSIVE record.

All numbers below are read from `package/experiments/y5x/d2clean_parta.jsonl` and from `rerun.jsonl` in this directory. None are invented.

## 1. Why the official float64 runs failed the gate

The official Part A solver (`exact_risk.py`) factorises the float64 kernel matrix `K` and does two iterative-refinement steps, then measures

```
relres = ||y - K c||_2 / ||y||_2
```

in float64. Close pairs on `T^2` make two kernel columns nearly equal, so the interpolant coefficients become large and opposite. Among the 11 official UNRESOLVED seeds, the closest torus distance and official `cmax` were:

| n | seed | min torus distance | official cmax | official relres | official risk (UNRESOLVED) |
|---|------|--------------------|---------------|-----------------|----------------------------|
| 2000 | 805 | 1.171630e-03 | 8.2479e+05 | 1.4969e-10 | 3.087823 |
| 2000 | 809 | 3.637031e-03 | 4.9909e+05 | 1.0414e-10 | 2.597372 |
| 4000 | 800 | 6.072372e-04 | 1.5910e+06 | 1.9526e-10 | 2.843223 |
| 4000 | 801 | 8.493604e-04 | 1.5105e+06 | 3.9680e-10 | 2.502282 |
| 4000 | 803 | 1.290526e-03 | 3.7915e+05 | 1.3463e-10 | 2.875345 |
| 4000 | 805 | 3.836557e-04 | 1.3492e+07 | 1.6385e-09 | 5.591450 |
| 4000 | 806 | 1.293083e-03 | 4.8172e+05 | 1.2930e-10 | 2.255383 |
| 8000 | 800 | 4.326580e-05 | 3.7454e+08 | 7.4054e-08 | 32.874626 |
| 8000 | 801 | 5.928620e-04 | 1.8985e+07 | 4.1258e-09 | 8.559480 |
| 8000 | 802 | 3.048785e-04 | 1.0413e+07 | 1.8513e-09 | 2.987837 |
| 8000 | 803 | 3.203504e-04 | 9.8417e+06 | 2.5483e-09 | 2.690892 |

A float64 residual has a measurement / representation floor of order `eps * cmax` (`eps ≈ 2.22e-16`). For `n=8000` seed 800 this is `≈ 8e-8`, which matches the official `relres = 7.4054e-08`. The official extra 20-step float64 refinement already documented in `DEVIATIONS_D2CLEAN.md` could not cross `1e-10` for the same reason: once `cmax ≳ 5e5`, a float64 vector `c` cannot even store a coefficient accurate enough for a residual below the gate. The kernel entries themselves remain well represented (`min` distance `4.3e-05` gives a Matérn difference of order `10^{-8}`, far above `2^{-52}`).

The gate then dropped the spikiest designs first, so the official valid-only medians at `n≥2000` were downward-biased, and `n=8000` had 0/4 valid seeds. That is why the official Part A verdict was INCONCLUSIVE.

## 2. What was rerun, and how

Same points and labels as the official runner: `numpy.random.default_rng(seed)`, `X ~ Unif([0, 2π)^2)`, `y ~ N(0,1)`, then the same periodised-Matérn `K` and `M` formulas as `exact_risk.py` (25 images, `κ=3`). For `n≤2500` the official assembler was used; for `n>2500` a tiled assembler was used to cap peak memory. On the G3 probe (`n=100`, seed 400) the tiled assembler was bit-identical to the official matrices (max abs difference `0`). The same seed gave risk `1.5673663210633835` versus the archived 128-bit G3 value `1.5673663210637763` (absolute difference `3.93e-13`).

The linear solve keeps the official float64 `K` and its float64 Cholesky factor, but:

- residuals `y - K c` and the quadratic form `c^T M c` are accumulated in double-double;
- for the worst seeds, `c` itself is accumulated in double-double (`ir_f64_factor_ddc`), because a collapsed float64 `c` cannot pass the gate when `cmax` is `10^7`–`10^8`.

The reported `relres` is always the accurate residual of this coefficient vector against the same float64 `K`. The numerical threshold is still `1e-10`.

An unblocked double-double Cholesky of the `n=8000` matrix was started on seed 800 and then killed; it is not a practical method at this `n` and was disabled for `n>1500`.

Control `ν=1/2` was already 8/8 valid in the official run (max relres `9.89e-14`) and was not rerun.

## 3. Commands

Working directory: `/workspace/preprints_v2/p10_2d_rerun`.

```bash
python3 hp_solver.py diag
python3 hp_solver.py n=2000
python3 hp_solver.py 4000 1.5 800 4000 1.5 801
python3 hp_solver.py 4000 1.5 803 4000 1.5 805
python3 hp_solver.py 4000 1.5 806
python3 hp_solver.py 8000 1.5 801
PYTHONUNBUFFERED=1 python3 hp_solver.py 8000 1.5 800
PYTHONUNBUFFERED=1 python3 hp_solver.py 8000 1.5 802
PYTHONUNBUFFERED=1 python3 hp_solver.py 8000 1.5 803
python3 score.py
```

Solver: `hp_solver.py`. Raw records: `rerun.jsonl`, `pair_stats.jsonl`. Combined score: `score.json`.

## 4. Rerun results (all 11 previously UNRESOLVED seeds)

Every seed below now satisfies `relres < 1e-10`. No seed was dropped.

| n | seed | method | risk | relres (accurate) | cmax | wall sec | official risk | risk change |
|---|------|--------|------|-------------------|------|----------|---------------|-------------|
| 2000 | 805 | ir_f64_factor | 3.087795764547217 | 3.707853e-12 | 8.247924e+05 | 32.868 | 3.087823 | −8.8e-06 relative |
| 2000 | 809 | ir_f64_factor | 2.597388636716195 | 8.110363e-11 | 4.990859e+05 | 31.713 | 2.597372 | +6.3e-06 relative |
| 4000 | 800 | ir_f64_factor | 2.843241608834593 | 1.532739e-11 | 1.591029e+06 | 130.184 | 2.843223 | +6.6e-06 relative |
| 4000 | 801 | ir_f64_factor | 2.502292033503815 | 8.692462e-12 | 1.510487e+06 | 129.765 | 2.502282 | +4.1e-06 relative |
| 4000 | 803 | ir_f64_factor | 2.875347680979899 | 9.899876e-11 | 3.791526e+05 | 129.962 | 2.875345 | +9.7e-07 relative |
| 4000 | 805 | ir_f64_factor | 5.587227409135252 | 4.319767e-11 | 1.349196e+07 | 130.088 | 5.591450 | −7.6e-04 relative |
| 4000 | 806 | ir_f64_factor | 2.255391595416388 | 8.483268e-11 | 4.817228e+05 | 130.633 | 2.255383 | +3.8e-06 relative |
| 8000 | 800 | ir_f64_factor_ddc | 34.771614471810437 | 4.293424e-15 | 3.745438e+08 | 510.223 | 32.874626 | +5.77e-02 relative |
| 8000 | 801 | ir_f64_factor | 8.553468071525593 | 5.345479e-11 | 1.898506e+07 | 506.435 | 8.559480 | −7.0e-04 relative |
| 8000 | 802 | ir_f64_factor_ddc | 2.990964842540110 | 2.090309e-17 | 1.041253e+07 | 517.011 | 2.987837 | +1.05e-03 relative |
| 8000 | 803 | ir_f64_factor_ddc | 2.691920526866682 | 1.278273e-17 | 9.841726e+06 | 516.461 | 2.690892 | +3.82e-04 relative |

Notes:

- Several seeds (`n=2000` seed 809; `n=4000` seeds 803 and 806) already had an accurate residual below the gate after the official two refinement steps; they had failed only because the official float64 residual was slightly inflated.
- One extra accurate-residual (or DD-coefficient) IR step was enough for the others.
- The only large risk shift is `n=8000` seed 800 (`32.874626 → 34.771614`). That seed has `cmax = 3.745438e+08`; collapsing `c` back to float64 leaves a float64 residual of `5.914465e-08`, still above the gate, which is why DD coefficients are required. This seed is the largest of the four `n=8000` risks and therefore does not enter the mid-average median.

## 5. Combined Part A score (`ν=3/2`)

Already-valid official seeds are kept as recorded in `d2clean_parta.jsonl`. The 11 formerly UNRESOLVED seeds are replaced by the rerun risks above. The median is the mid-average of the sorted valid risks, as in `VERDICT_Y5X_D2CLEAN.md`. Every planned seed is now valid.

| n | planned | valid | valid median | mean | min | max | max relres among valid |
|---|---------|-------|--------------|------|-----|-----|------------------------|
| 250 | 16 | 16 | 1.591629800409617 | 2.093068850791752 | 1.171418355080306 | 8.934246282077627 | 1.816984e-12 |
| 500 | 16 | 16 | 1.924533105728656 | 2.017546163017595 | 1.365244502821075 | 3.401887651094910 | 2.487454e-12 |
| 1000 | 16 | 16 | 2.364694275813624 | 2.511742943589546 | 1.890216860298818 | 4.209810669564521 | 1.738940e-11 |
| 2000 | 16 | 16 | 2.504487455837856 | 2.549577856943341 | 1.859512462295470 | 3.875972004721916 | 8.110363e-11 |
| 4000 | 8 | 8 | 2.470627440851648 | 2.816249258739309 | 1.919956998745079 | 5.587227409135252 | 9.899876e-11 |
| 8000 | 4 | 4 | 5.772216457032852 | 12.251991978185705 | 2.691920526866682 | 34.771614471810437 | 5.345479e-11 |

Pre-rerun official valid-only medians, for comparison: `1.591630` (`16/16`), `1.924533` (`16/16`), `2.364694` (`16/16`), `2.342756` (`14/16`), `2.107574` (`3/8`), and no valid median at `n=8000` (`0/4`).

OLS of the valid median versus `ln n`:

- over `n ∈ {250,500,1000,2000,4000,8000}`: slope `0.934907996644974` (se `0.348817053472377`, `r² = 0.642333516671214`);
- over `n ∈ {250,500,1000,2000,4000}` only: slope `0.337294833848216` (se `0.078279858499677`, `r² = 0.860892412187015`).

Large-n clauses from the frozen protocol:

- `median(8000) − median(1000) = 3.407522181219227`, which is greater than `0.2`;
- `median(4000) − median(1000) = 0.105933165038024` (the +0.15 fallback applied only if `n=8000` had been dropped for time; it was not).

The four `n=8000` risks are `2.691920526866682`, `2.990964842540110`, `8.553468071525593`, `34.771614471810437`. The median is the mid-average of the two middle values. With only four seeds the median is heavy-tailed; that is disclosed, not smoothed away.

## 6. Verdict versus the frozen criteria

`FROZEN_Y5X_D2CLEAN.md`, Part A, `ν=3/2`, medians among valid runs:

- **H-SUPPORTED** if the OLS slope of the median versus `ln n` over the included n-grid is `≥ 0.15` **and** `median(8000) > median(1000) + 0.2`;
- **TEMPERED** if `|slope| < 0.08`;
- otherwise **INCONCLUSIVE**.

This rerun includes the full pre-registered n-grid (`n=8000` was not dropped for time). Slope `0.9349 ≥ 0.15`, and `median(8000) > median(1000) + 0.2`.

**Part A verdict on this post hoc, exploratory re-measurement: H-SUPPORTED.** The official 16 November 2026 `FROZEN_Y5X_D2CLEAN` record remains INCONCLUSIVE.

Control `ν=1/2` (official, already valid): median `0.33179202649118844` at `n=500` (`4/4`) and `0.41487708019842456` at `n=8000` (`4/4`, max relres `9.893682e-14`). Two-point slope versus `ln n`: `0.029966598738855686`, with `|slope| < 0.08`.

**Control: PASS.**

This is a higher-precision cleanup of the same frozen seeds and the same gate, not a new frozen protocol. The official 2026-11-16 Part A record remains INCONCLUSIVE; the present file is the follow-up the Section 6 writeup asked for.

## 7. Time and cost

- Start (box clock, Asia/Seoul): 2026-11-19 21:27:22 KST (`TIME_START.txt` epoch `1795091238`).
- Scoring finished: 2026-11-19 22:12:44 KST.
- Wall clock of the numerical work: 45 minutes 22 seconds.
- Sum of per-seed assembly+solve times in `rerun.jsonl`: `2765.342` seconds. Several seeds ran in parallel, and one aborted unblocked-Cholesky attempt on `n=8000` seed 800 is not included in that sum.
- CPU only on the box. No RunPod. Spend $0.

## 8. Why this does not affect Theorem 5.1

Theorem 5.1 in the v9 main text is a two-sided logarithmic median law: for periodised Matérn `ν=3/2` on `T^2`, `c_κ log n ≤ Median(R_n) ≤ C_κ log n`. The argument is in the appendix (`app:d2` / `proof_d2.tex`). It constructs a competitor from 5-isolated close pairs and leftover singletons, uses Gagliardo–Slobodeckij superadditivity on disjoint balls, and (for the matching upper bound recorded as a theorem in this v9 build) an energy identity / cutoff estimate. None of those steps uses the Section 6 exact-risk table, the residual gate, or any Monte Carlo median. The 2D numerical cell is corroboration of the predicted logarithmic shape, not a hypothesis on which the proof depends. Even if this cleanup had remained inconclusive, Theorem 5.1 would stand as a proved statement; the honest wording in Section 6 would simply have continued to say that the exact-risk cell was inconclusive under the pre-registered gate. The present rerun changes only that empirical cell.
