# Post-hoc hypothesis test (frozen before running), 2026-11-16 KST
Context: the frozen Y5X runs found the opposite of my prior. With random points, smooth kernels gave risk FAR ABOVE the eigenframework prediction: d=2, nu=5/2, ratio 6-9; d=1 exploratory, median 12-20000.
Hypothesis H (spacing-ratio law): if the min-norm interpolant is C^1 (Matern nu>=3/2 in d=1, i.e. s=nu+1/2>3/2), a close pair at gap h with independent noise forces slope ~1/h, and the overshoot is ~(local spacing L)/h over a region of size L. In d dims P(L/h>r) ~ r^-d, so the per-point contribution (L/h)^2 * L^d has infinite mean iff d<=2. Then:
- d=1: median risk grows like n (heavy-tailed, stable index 1/2 for the sum).
- d=2: like log n.
- d>=3: tempered.
The eigenframework instead predicts the constant 2nu/d.
Test (d=1 only, exact arb arithmetic at 256 bits, EXACT risk c^T M c with M in closed form, hp1d_exact.py, kappa=3):
- nu=3/2: n in {50,100,200,400,800}, 24 seeds each (16 at n=800).
- nu=5/2: n in {50,100,200,400}, 12 seeds each.
- nu=1/2 control: n in {50,200,800}, 8 seeds each.
Predictions:
- H-CONFIRMED if, for nu=3/2, the OLS slope of log(median risk) vs log n over n=100..800 lies in [0.6,1.4], AND Spearman(risk, 1/mingap^2) > 0.4 pooled within n (rank-normalised per n), AND max/median > 10 at n>=400.
- NULL (tempered, eigenframework-like) if slope < 0.3.
- Control nu=1/2: median within [0.6,0.75] at every n (piecewise-sinh interpolant, ~2/3).
