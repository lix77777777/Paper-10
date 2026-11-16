# Addendum (frozen before running), 2026-11-16 KST: clean up d=2 log-n (ν=3/2) and attempt ν=5/2
Context: FROZEN_Y5X_D2 already scored H-SUPPORTED for d=2, ν=3/2 (OLS slope of median vs ln n equal to 0.565 over n=250..8000; control ν=1/2 slope 0.018). Referees flagged (i) Monte-Carlo undersampling of 1/n-scale spikes (8000 or 32000 test points) and (ii) float64 conditioning, especially at ν=5/2 (main-run relres ≥ 1e-8, cell UNRESOLVED). This addendum replaces MC by the exact quadratic form c^T M c and adds a high-precision cross-check. It does not change FROZEN_Y5X, FROZEN_Y5X_D2, FROZEN_Y5X_SPACING, or FROZEN_Y5X_NU.

Setup (same as the main Y5X torus): T^2=[0,2π)^2, periodised Matérn, κ=3, uniform random points, y~N(0,1) independent, ridgeless interpolant. Risk is the uniform average E_x f(x)^2, now computed as c^T M c, where M is the periodised kernel whose Fourier coefficients are λ_k^2 (λ = those of K). Equivalently M is a constant multiple of the periodised Matérn with smoothness ν_M=2ν+d/2 (ν_M=4 at ν=3/2; ν_M=6 at ν=5/2). The prefactor is fixed by the Fourier-transform identity and is gated below. Images: same truncation philosophy as torus.py (κ r < 46, error < 1e-18 on K; for M the kernel is smoother, same box is more than enough).

Gates (must pass before any main-run verdict is taken; if a gate fails, stop and do not score H):
- (G1) 1D consistency: the same M-formula restricted to d=1, ν=3/2, κ=3, n=50, seed 100, 256-bit, must match hp1d_exact.py / spacing.jsonl for that seed to relative 1e-8 (or absolute 1e-8 in the risk).
- (G2) 2D Parseval check: on an 8×8 regular grid, for ν=3/2 and ν=5/2, c^T M c (float64) agrees with a direct truncated Fourier-sum implementation of Σ_k λ_k^2 |ĉ_k|^2 (k in [-64,64]^2) to relative 1e-6.
- (G3) precision check: for d=2, ν=3/2, n=100, seeds 400 and 401, float64 c^T M c (2 iterative-refinement steps) agrees with a ≥128-bit solve on the same points and labels to relative 1e-4. If G3 fails, float64 main runs are only descriptive, not used for the frozen verdict.

Validity for a float64 run used in a verdict: relres < 1e-10 after refinement, and (if the seed is also in G3's regime) the G3-style agreement. Otherwise the run is UNRESOLVED.

Part A (main, ν=3/2, float64 exact risk), only after G1–G3 pass:
- n in {250,500,1000,2000,4000,8000}; 16 seeds at n≤2000, 8 at n=4000, 4 at n=8000, seeds 800+.
- Control: ν=1/2, n in {500,8000}, 4 seeds 900+.
- If a single n=8000 run exceeds 20 minutes, drop n=8000 from the slope (use n≤4000) and record the deviation; the H-criterion below is then applied on 250..4000, and the “median(8000)>median(1000)+0.2” clause is replaced by “median(4000)>median(1000)+0.15”.

Frozen criteria for Part A (ν=3/2 medians among VALID runs):
- H-SUPPORTED if the OLS slope of the median vs ln n over the included n-grid is ≥ 0.15 AND the large-n median clause above holds.
- TEMPERED if |slope| < 0.08.
- Control ν=1/2: |slope| < 0.08 (two-point slope if only two n).
- Otherwise INCONCLUSIVE.

Part B (ν=5/2 resolution), only if G1–G3 pass and a timing probe (disclosed; see deviations) shows that a 128-bit (or float64-if-G3-style-agreement-holds) run at n=200 finishes in ≤ 10 minutes:
- High precision (≥128-bit) or validated float64, n in {100,200,500}, 6 seeds (850+), exact c^T M c.
- If n=500 is not feasible in ≤ 15 minutes, stop at the largest feasible n and report medians as descriptive; the cell stays UNRESOLVED as a rate.
- Descriptive float64 c^T M c at n=1000, 4 seeds, is allowed only when relres < 1e-10 AND a residual-based forward-error bound on c^T M c is < 10% of the measured risk; otherwise UNRESOLVED.
- No H-SUPPORTED / TEMPERED verdict is defined for ν=5/2 in this addendum; the only decision is RESOLVED-BOUNDED (all valid medians at n=200 and n=500 lie in [0.5, 50] and do not increase by more than 4× from n=200 to n=500) or UNRESOLVED or GROWS (median at the largest valid n is > 4× the median at the smallest valid n ≥ 200).

100%-potential: this addendum does not by itself raise the paper to ≥100%. It only hardens the existing empirical claim.
