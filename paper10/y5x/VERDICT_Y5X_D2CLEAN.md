# Verdict: FROZEN_Y5X_D2CLEAN (recorded 2026-11-16, 05:55 KST)

Protocol hash: see `FROZEN_Y5X_D2CLEAN.sha256`. Gates G1–G3 all passed before Part A started (details in `DEVIATIONS_D2CLEAN.md`). Source: `d2clean_parta.jsonl` (84 lines, xargs exit 0, refine=2, float64 exact cᵀMc). Median is the mid-average of the sorted valid risks. A run is valid only if relres < 1e-10.

## Gates
- G1 PASS: 256-bit d=1, ν=3/2, n=50, seed 100, risk 95.44760046664061, relerr 0 vs `spacing.jsonl`.
- G2 PASS: 8×8 grid vs Fourier Kmax=64; ν=3/2 relerr 5.4e-11, ν=5/2 relerr 7e-15.
- G3 PASS: d=2, ν=3/2, n=100; seed 400 relerr 2.98e-13, seed 401 relerr 6.03e-14 (128-bit vs float64, two refinement steps).

## Part A, ν=3/2

| n | planned | valid | valid median | all-seed median (descriptive) | max relres | max sec |
|---|---------|-------|--------------|-------------------------------|------------|---------|
| 250 | 16 | 16 | 1.591630 | 1.591630 | 1.82e-12 | 0.49 |
| 500 | 16 | 16 | 1.924533 | 1.924533 | 2.49e-12 | 2.07 |
| 1000 | 16 | 16 | 2.364694 | 2.364694 | 1.74e-11 | 8.82 |
| 2000 | 16 | 14 | 2.342756 | 2.504479 | 1.50e-10 | 35.3 |
| 4000 | 8 | 3 | 2.107574 | 2.470622 | 1.64e-09 | 138 |
| 8000 | 4 | 0 | — | 5.773658 | 7.41e-08 | 563 |

OLS slope of **valid** median vs ln n over n=250,500,1000,2000,4000: **0.209207** (se 0.1185, r²=0.5097). Over n=250,500,1000 only: 0.5576 (se 0.0447, r²=0.9936).

Large-n clauses:
- n=8000 was not dropped for time (max 563 s < 20 min) but has **0 valid runs**, so median(8000)>median(1000)+0.2 cannot be evaluated.
- median(4000)−median(1000)= −0.257, which fails the +0.15 fallback used only in the timing-drop branch and would fail it anyway.

**Official Part A verdict: INCONCLUSIVE.**

The relres < 1e-10 gate drops high-cmax seeds first, so the valid-only median at n≥2000 is downward-biased. This is a limitation of the frozen validity rule, not a silent change of the rule. All-seed descriptive OLS over 250..4000 is 0.337 (se 0.078, r²=0.86); median(4000)−median(1000)=0.106, still short of +0.15. The all-seed n=8000 median 5.774 would pass a +0.2 clause but is not a valid cell (relres 1.85e-9 to 7.4e-8, cmax up to 3.7e8).

UNRESOLVED ν=3/2 seeds (official refine=2 risks):
- n=2000 seed 805: 3.087823, relres 1.50e-10, cmax 8.25e5
- n=2000 seed 809: 2.597372, relres 1.04e-10, cmax 4.99e5
- n=4000 seed 800: 2.843223, relres 1.95e-10, cmax 1.59e6
- n=4000 seed 801: 2.502282, relres 3.97e-10, cmax 1.51e6
- n=4000 seed 803: 2.875345, relres 1.35e-10, cmax 3.79e5
- n=4000 seed 805: 5.591450, relres 1.64e-09, cmax 1.35e7
- n=4000 seed 806: 2.255383, relres 1.29e-10, cmax 4.82e5
- n=8000 seed 800: 32.874626, relres 7.41e-08, cmax 3.75e8, 563 s
- n=8000 seed 801: 8.559480, relres 4.13e-09, cmax 1.90e7, 558 s
- n=8000 seed 802: 2.987837, relres 1.85e-09, cmax 1.04e7, 558 s
- n=8000 seed 803: 2.690892, relres 2.55e-09, cmax 9.84e6, 558 s

## Control, ν=1/2

n=500 median 0.331792 (4/4 valid, relres ~1e-15). n=8000 median 0.414877 (4/4 valid, max relres 9.89e-14, 437–441 s). Two-point slope vs ln n: **0.029967**, |slope|<0.08.

**Control: PASS.**

## Part B

Not opened. A disclosed timing probe and O(n²) scaling from G3 (128-bit n=100 = 488.6 s) imply 128-bit n=200 ≈ 33 min, above the frozen ≤10 min gate.

This addendum does not by itself raise the paper to ≥100%, and in the event it did not harden the existing log-n claim: the official exact-risk cell is inconclusive.

## Disclosed extra refinement (not official)

After the official score, the seven UNRESOLVED n=2000 and n=4000 seeds were re-solved with 20 further iterative-refinement steps. None crossed relres < 1e-10. Risks moved by ~10^{-6} to 10^{-5} relatively (6.9×10^{-4} for the worst n=4000 seed 805). A residual-based first-order bound on cᵀMc was at most 10^{-8} relatively. The official verdict is unchanged. See `DEVIATIONS_D2CLEAN.md`.
