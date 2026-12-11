# Addendum (frozen before running), 2026-11-16 KST: where is the smoothness boundary in d=1?
Two competing predictions for d=1 random points with periodised Matern nu, nu in (1/2, 1):
- (C1) mine: the blow-up needs a C^1 interpolant (nu>1). For nu<1 the risk is tempered: median slope over n ~ 0.
- (OP) checker's dipole heuristic: overshoot ~ (L/h)^(2nu-1), so the risk is catastrophic for nu>3/4 with median ~ n^(4nu-3). That is n^0.6 at nu=0.9, and log-type at nu=0.75.
Runs (hp1d_gen.py, exact arb, 128-bit, 4 images, kappa=3; checked against the half-integer code: 22.98 vs 22.63 MC at n=60):
- nu=0.9: n in {25,50,100,200}, 8 seeds.
- nu=0.75: n in {25,50,100}, 8 seeds.
Criterion: OLS slope of log median vs log n at nu=0.9 over n=50..200.
- >= 0.35: OP favoured.
- <= 0.15: C1 favoured.
- In between: inconclusive.
Caveat stated in advance: n<=200 with kappa=3 is partly pre-asymptotic (spacing 0.03-0.25 vs 1/kappa=0.33).
