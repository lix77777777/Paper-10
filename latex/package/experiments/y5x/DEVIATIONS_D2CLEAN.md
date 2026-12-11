# Deviations from FROZEN_Y5X_D2CLEAN.md
Frozen sha256 is in FROZEN_Y5X_D2CLEAN.sha256. Protocol was frozen before any Part A / Part B scoring run.

## Gates (run after freeze, 2026-11-16 KST)
- G1 (256-bit, d=1, ν=3/2, n=50, seed 100): risk 95.44760046664061, official same value, relerr=0, rad~1.5e-55. PASS. (The general d-dimensional prefactor A=2^d π^{d/2} Γ(ν+d/2)/Γ(ν) κ^{2ν} coincides with hp1d_exact.py's 1D formula; absdiff 0.)
  Note: a float64 1D evaluation of the same seed differed by 2e-5, consistent with a close-pair (risk 95) and float64 cancellation, not a formula error. G1 is specified at 256-bit.
- G2 (float64, 8×8 grid): ν=3/2 relerr vs Fourier Kmax=64 is 5.4e-11 (vs Kmax=96: 2.2e-12); ν=5/2 relerr 7e-15. Both far below 1e-6. PASS.

- G3 seed 400 (d=2, ν=3/2, n=100, 128-bit arb, 488.6 s ≈ 8.14 min, 25 images, rad 9.38e-20): risk 1.5673663210637763. float64 + 2 refinement steps: 1.5673663210633095, relres 6.83e-15. relerr 2.98e-13, far below the 1e-4 gate. PASS for this seed. Seed 401 started immediately after, not yet finished at the time of this line.
- Timing note (disclosed, not a Part A run): 128-bit n=20 took 19.5 s; n=100 took 488.6 s, consistent with O(n²) assembly. Extrapolated 128-bit n=200 ≈ 4×488 s ≈ 33 min, which would fail the Part B probe (≤10 min). float64 n=100 takes 0.08 s.
- n=20, seed 400, d=2, ν=3/2 (disclosed formula/timing check, not a gate): float64 vs 128-bit relerr 3.9e-16.
Mon Nov 16 05:06:33 KST 2026

- G3 seed 401 (d=2, ν=3/2, n=100, 128-bit, 456.9 s, rad 4.60e-21): risk 0.9210310418280759. float64: 0.9210310418280204, relres 2.85e-15. relerr 6.03e-14, far below 1e-4. PASS.
- G1, G2, and G3 (both seeds) have all passed. Part A started after the gates, with `d2clean_jobs.txt` as frozen (seeds 800+ / 900+, n-grid as written). Runner: `d2clean_parta.py`, float64 exact c^T M c, 2 refinement steps, OMP_NUM_THREADS=1, xargs -P 2. Output: `d2clean_parta.jsonl`. No jobs were launched before the gates passed.
Mon Nov 16 05:55:37 KST 2026

## Official Part A scoring (refine=2, after all 84 jobs finished, 05:54:53 KST)

Part A xargs exited 0. No n=8000 run exceeded 20 minutes (max 563 s), so the timing-drop clause was not used.
Official verdict uses only runs with relres < 1e-10:
- ν=3/2 valid medians: n=250: 1.591630 (16/16); n=500: 1.924533 (16/16); n=1000: 2.364694 (16/16); n=2000: 2.342756 (14/16); n=4000: 2.107574 (3/8); n=8000: no valid (0/4).
- OLS slope of valid median vs ln n over 250..4000: 0.209207 (se 0.1185, r²=0.51).
- median(4000)−median(1000)= −0.257, so the large-n clause fails; the n=8000 clause cannot be evaluated.
- **Official Part A: INCONCLUSIVE.**
- Control ν=1/2: n=500 median 0.331792 (4/4 valid); n=8000 median 0.414877 (4/4 valid, max relres 9.89e-14, max 441 s). Two-point slope vs ln n: 0.029967, |slope|<0.08. **Control: PASS.**

Caveat (not a silent deviation): the relres gate systematically drops high-cmax (spiky) seeds, so valid-only medians at n≥2000 are downward-biased. All-seed descriptive medians (including UNRESOLVED risks) are 2.504 (n=2000), 2.471 (n=4000), 5.774 (n=8000). Those n=8000 figures are not used for the verdict.

## Disclosed follow-up, after official scoring
Extra iterative refinement (`refine_unresolved.py`, up to 20 steps, plus a residual-based first-order bound on cᵀMc) on UNRESOLVED ν=3/2 seeds at n=2000 and n=4000 only. n=8000 extra solves were not launched here (each already took ~9 min and failed the official gate by 1–3 orders of magnitude). This follow-up cannot change the official refine=2 verdict.
Mon Nov 16 06:03:42 KST 2026

Extra refinement finished (7/7, exit 0, not official). None of the UNRESOLVED n=2000/4000 seeds reached relres < 1e-10 after 20 further steps (float64 residual floor). The refine=2 risks are nonetheless stable:

| n | seed | official risk | extra-refine risk | rel change | extra relres | ferr_rel |
|---|------|---------------|-------------------|------------|--------------|----------|
| 2000 | 805 | 3.087823 | 3.087798 | 8.2e-6 | 1.56e-10 | 2.3e-12 |
| 2000 | 809 | 2.597372 | 2.597385 | 4.8e-6 | 1.12e-10 | 2.2e-10 |
| 4000 | 800 | 2.843223 | 2.843190 | 1.2e-5 | 1.99e-10 | 6.4e-11 |
| 4000 | 801 | 2.502282 | 2.502274 | 2.9e-6 | 4.26e-10 | 1.1e-10 |
| 4000 | 803 | 2.875345 | 2.875358 | 4.5e-6 | 1.36e-10 | 2.8e-10 |
| 4000 | 805 | 5.591450 | 5.587567 | 6.9e-4 | 1.64e-9 | 1.0e-8 |
| 4000 | 806 | 2.255383 | 2.255401 | 7.9e-6 | 1.30e-10 | 1.6e-11 |

So the all-seed descriptive medians at n=2000 and 4000 (2.504 and 2.471) are numerically stable even though those seeds remain officially UNRESOLVED. The frozen 1e-10 gate is slightly tighter than float64 can meet at these condition numbers. Official Part A remains INCONCLUSIVE.
