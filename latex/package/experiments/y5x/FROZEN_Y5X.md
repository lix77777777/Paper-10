# Y5 extension: does the eigenframework miss persist at d=2,3? Frozen 2026-11-16 KST, BEFORE the main runs.
Setup: torus T^d=[0,2pi)^d, periodised Matern kernel (nu in {1/2,3/2,5/2}, kappa=3), whose Fourier coefficients are exactly ∝ (kappa^2+|k|^2)^-(nu+d/2). Uniform random points, y = pure N(0,1) noise, ridgeless interpolation. Excess risk = E_x f(x)^2, estimated from 8000 uniform test points. Kernel uses all images within kappa*r<46 (truncation error < 1e-18). One iterative-refinement step. Single thread.
Prediction = eigenframework / Gaussian-equivalent E0-1 with the exact lattice spectrum (pred.py). Predicted values (kappa=3; n=500/1000/2000/4000):
- d=2: nu=1/2: 0.423/0.459/0.479/0.490; nu=3/2: 1.366/1.431/1.465/1.483; nu=5/2: 2.313/2.404/2.451/2.475 (asymptote 2nu/d).
- d=3: nu=1/2: 0.124/0.173/0.217/0.254; nu=3/2: 0.542/0.671/0.774/0.849; nu=5/2: 1.003/1.196/1.346/1.454.
Gates (passed):
- (G1) Gaussian design with the same spectrum vs pred.py, n=1000: d=2 ratio 1.030 (nu=1/2), 0.999 (nu=5/2); d=3: 1.048, 0.997.
- (G2) d=1, nu=1/2, n=1000, seed 0: measured 0.713 vs predicted 1.000 (reproduces the batch-2 ~2/3 miss; the finite kappa makes the interpolant piecewise sinh rather than exactly linear).
DISCLOSED PEEK: timing runs, n=1000, seed 0, nu=1/2 only: d=2 measured 0.367 (pred 0.459), d=3 0.169 (pred 0.173). These were seen before freezing. So the nu=1/2 criteria below are not blind; the nu=3/2 and 5/2 criteria are.
Runs: d=2 and d=3; n in {1000,2000,4000}; nu in {1/2,3/2,5/2}; seeds 0-3 at n<=2000, seeds 0-1 at n=4000. Also lattice (grid) designs at n≈4096 (64^2, 16^3) as a descriptive comparison.
Validity: relative residual < 1e-8 AND cmax*sqrt(n)*1e-16*cond-proxy irrelevant -> we require relres<1e-8 and agreement within 2% between seeds' mean at the two largest n for the verdict; otherwise the cell is UNRESOLVED.
Criteria (R_nu = mean measured / predicted):
- QUALITATIVE FAILURE in dimension d: R_{5/2} <= 0.6 at both n=2000 and n=4000, AND [meas(5/2)-meas(1/2)] < 0.5*[pred(5/2)-pred(1/2)] at n=4000.
- CONSTANT-FACTOR MISS in dimension d: not qualitative, but R outside [0.9,1.1] for some nu at both n=2000 and 4000.
- NULL in dimension d: all R in [0.85,1.15] at n=2000 and 4000.
My beliefs: P(qualitative failure, d=2) = 0.5; P(d=3) = 0.3; R_{1/2}(d=2) ≈ 0.8 (peeked); R_{1/2}(d=3) ≈ 1.
Recorded decision rule: treat the direction as settled only if QUALITATIVE FAILURE holds in BOTH d=2 and d=3, AND (for random points) the measured nu>=3/2 values are within 10% of a simple closed form (candidates: the grid/alias value at the same n; a nu-independent constant). Otherwise park the direction.
