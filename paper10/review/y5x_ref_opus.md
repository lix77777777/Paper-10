## A. Kernel interpolation of pure noise

### 1. Real or artifact?

- **d=1: probably real.** You used exact arithmetic, the slope is about 1, and there is an exact sanity check: for ν=½ the interpolant is close to piecewise-linear, and E∫(linear interpolant of iid N(0,1))² = 2/3 exactly. The mechanism is old: spline and RBF Lebesgue constants are only bounded via the mesh ratio, and random designs have an unbounded mesh ratio.
- **d=2, ν=3/2: probably real.** But with n spanning only a factor of 4, you can't tell log n growth from slow drift.
- **d=2, ν=5/2: not trustworthy yet.** At n=4k the closest pair is about 1.3e-3 apart, so λ_min(K) ~ (3q)^{2ν} ~ 1e-12 or smaller and κ is roughly 1e14–1e16. The worst-conditioned seeds are the ones that dominate. The non-monotone medians (14.6→12.8→19.1) fit this. Report κ and the residual for each seed, and rerun the worst seeds at ≥128-bit.
- **The 8000-point MC is weakest where it matters.** A spike covers an area of about 1/n, so at n=4k only about 2 test points land on it. Compute the risk exactly instead: ‖f‖² = Σ_k λ_k²|Σ_i c_i e^{-ik·x_i}|², via NUFFT. The truncation tail is easy to bound.

**Diagnostics I would require:**
- **Fixed-design risk.** Use R(X) = σ²tr(K⁻¹MK⁻¹), which removes the label noise. The mechanism predicts P(R>t) ≈ n^{1−d/2}t^{−d/2}. Hill estimates of ½, 1 and 3/2 for d=1, 2, 3 would test "infinite mean" without needing large n.
- **A better predictor and a causal test.** Replace Spearman(1/h_min²) with the statistic your mechanism actually implies, Σ_i(L_i/h_i)²L_i^d. Then delete one point from each of the k closest pairs; the risk should fall to the tempered value.
- **Confidence intervals in d=3.** The tail index there is 3/2, so the variance is infinite. Give bootstrap CIs; the 1.3 ratio at ν=5/2 may just be tail noise.

**Where the boundary sits.** The condition s>1+d/2 is the same as ν>1 in every d, so state it in terms of ν. A two-point dipole heuristic suggests C¹ is not the boundary in d=1:
- For ½<ν<1, K(0)−K(h) ~ h^{2ν} and ∇K(r) ~ r^{2ν−1}. So the interpolant grows like (r/h)^{2ν−1} until neighbours pin it at r ~ L.
- Take the overshoot exponent a = min(2ν−1, 1). The mean is infinite iff a ≥ d/2, and the median scales as n^{2a/d−1}.
- In d=2 this matches your claim (ν≥1, log n). In d=1 it predicts catastrophic overfitting already for ν>¾, with median ~ n^{4ν−3}.
- Run ν = 0.6, 0.75, 0.9 in arb. Either outcome sharpens the paper.

### 2. Is it already known?

Parts of it are:
- The same spacing-ratio mechanism for 1D min-norm ReLU nets (Joshi–Vardi–Srebro).
- Lebesgue constants that depend on the mesh ratio (classical spline/RBF work).
- Gaussian design being too optimistic, with a catastrophic 2D example (Cheng–Barzilai–Shamir).

Rakhlin–Zhai, Buchholz, Haas et al. and Li–Zhang–Lin ("Kernel interpolation generalizes poorly") prove constant lower bounds, not divergence. Beaglehole et al. use grids, which have no close pairs by construction.

I don't know of any paper stating the (ν,d) phase diagram with these rates (n, log n, tempered for d≥3). Web search was blocked here, so check arXiv 2025–26 yourself.

Two things to reconcile explicitly:
- **Barzilai–Shamir 2024** claim "nearly tempered" overfitting in fixed dimension under their assumptions. Show which assumption fails here.
- **CBS Fig. 2.** The ReLU NTK behaves like the Laplace kernel and is not C¹. If that is the kernel behind their catastrophic 2-disk result, your mechanism doesn't explain it.

### 3. Potential

- **As it stands** (experiments plus heuristic): about 80%.
- **With more:** a d=1 theorem (median ≳ n for ν>1, likely tractable through the banded L-spline slope system) plus a confirmed Hill tail in d=2 would make it about 110–120%.
- **P(finish in 1 month):** 0.5 for the empirical version, 0.25 with the theorem.

## B5. Averaged LMS with Student-t inputs

**Real, and what you'd expect.** Bach–Moulines need E‖x‖²xxᵀ ≼ R²H. That is finite only if Ex⁴<∞, i.e. ν>4, and your breakdown sits exactly there: ν=5 is fine, ν=4 is slightly off (a log effect), ν≤3 breaks.

**Heuristic that roughly matches your numbers:**
- A coordinate with x²=R kicks η by about γR·p, where p ~ √γ·σ.
- After averaging, each such kick adds about γR²/(nd) to v.
- R² has tail index ν/4. For ν<4 the largest kick dominates, so v_med ≈ 1 + γ(nd)^{4/ν−1}.
- That gives about 2.7 (you measured 3.55) at ν=3 and about 75 (you measured 52) at ν=2.5. The orders of magnitude match.

**GSZ explains the consequence, not the cause.** In other words, the stationary tail index is α = ν/2 < 2, and GSZ's averaging rate n^{1/α−1} applies. But the heavy tails here come from the data (Grey 1994; Buraczewski–Damek–Mikosch 2016). They are not produced by GSZ's Kesten mechanism, which needs Gaussian data with a large γ/b. At γ=1/(4d), the Gaussian Kesten index is well above 2.

**Checks:**
- v_med should scale as n^{1/3} at ν=3 and n^{0.6} at ν=2.5, and linearly in γ.
- The effect should disappear with a decaying step size, gradient clipping, or normalised LMS.

This is worth a remark or a workshop note, not a paper.

---

REAL (d=1 solid; d=2 ν=3/2 probable; d=2 ν=5/2 unverified); NOVELTY 3/5; PAPER% ~80% (110–120% with a d=1 theorem); P(finish) 0.5 (0.25 with theorem); >=100%? N

B5: REAL; KNOWN in mechanism (Bach–Moulines fourth-moment condition fails for ν≤4, tails inherited from the data; GSZ gives the rate, not the cause); NOVELTY 1.5/5; ~15–20%; >=100%? N
