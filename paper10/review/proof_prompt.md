You are a research mathematician (analysis / approximation theory / statistical learning). Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. If you need a standard fact (e.g. a cotangent expansion, a spacing law for uniform order statistics on the circle), state it precisely and prove it or label it as a standard fact you are using. Write a proof route, then try to close as many lemmas as you can. Target length 1500–2500 words. Flag every gap.

# Goal
Prove (or give a complete, gap-labelled route to) the following statement.

**Theorem (target).** Let T = R / 2πZ (circle of length 2π). Let X_1,…,X_n be i.i.d. uniform on T, n≥3. Let y_1,…,y_n be i.i.d. N(0,1), independent of the X's. Let K be either
  (A) the 2π-periodised Matérn kernel of order ν=3/2 with fixed κ=3:
      K_0(x) = (1+κ|x|)e^{-κ|x|},   K(x) = Σ_{m∈Z} K_0(x+2π m),
      or
  (B) the translation-invariant kernel on T with Fourier coefficients ∝ |k|^{-4} for k≠0 (the Green's function of d^4/dx^4, i.e. the periodic cubic-spline / H² kernel).
Let f be the ridgeless K-interpolant of the values (X_i, y_i) (the unique min-norm interpolant in the RKHS of K). Let R_n = (1/2π) ∫_T f(θ)^2 dθ  (uniform-average excess risk; pure noise, so this is the excess). Then there exist constants 0<c≤C<∞, depending on the kernel (and on κ in case A) but not on n, such that for all large n
      c n  ≤  Median(R_n)  ≤  C n.
A lower bound Median(R_n) ≥ c n / log^C n, or a high-probability lower bound P(R_n ≥ c n) ≥ 1/2, would already be a useful theorem. Please try for the two-sided median law if possible.

# Why this should be true (heuristic, not a proof)
The interpolant is C¹ (in fact C² in 1D for these kernels). A closest pair at gap h with independent labels forces a slope of order 1/h. Neighbouring points typically sit at distance L≍2π/n, so the interpolant overshoots by height ≍ L/h over a region of length ≍ L, contributing L^3/h^2 to the L² mass. For n uniform points on the circle, the n spacings are distributed as (E_1,…,E_n)/Σ E_j · 2π with E_j i.i.d. Exp(1), and min_i gap_i is of order 1/n² in the median. Thus L^3/h_min^2 is of order n in the median. For the C⁰ (piecewise-linear / Matérn ν=1/2) interpolant the same close pair contributes only O(L), and the risk is exactly 2/3, configuration-free; the C¹ threshold is essential.

# Numerical evidence already in hand (do not treat as a proof)
Exact 256-bit arithmetic, exact risk c^T M c, periodised Matérn ν=3/2, κ=3, same measure as above. Frozen seeds. Medians of R: 34.31, 42.49, 93.18, 141.45, 327.32 at n=50,100,200,400,800 (k=24,24,24,24,16). OLS slope of log(median) vs log n over n=100..800 is 0.944. Control ν=1/2: medians 0.543, 0.641, 0.662 at n=50,200,800 (tending to 2/3).
Re-analysis of the same frozen seeds: if Ltyp:=2π/n and h:=min gap, the ratio median(R) / median(Ltyp^3/h^2) is 0.038, 0.053, 0.042, 0.039, 0.055 at those five n (stable). Using the two gaps adjacent to the closest pair, L:=(L_left+L_right)/2, the ratio median(R)/median(L^3/h^2) is 0.052, 0.048, 0.051, 0.044, 0.036. Pooled within-n Spearman(R, Ltyp^3/h^2)=0.583. For the ν=1/2 control the same ratio falls rapidly (as it must if R stays bounded).

# Suggested structure (you may change it)
1. Spacing lemma: quantitative tails for h_min and for isolation (the two adjacent gaps are ≳ 1/n except with small probability). Standard spacings / uniform order statistics.
2. A “local interpolant” lower bound: on a configuration with a unique closest pair of gap h, isolated by gaps L_left, L_right ≥ c/n, the min-norm interpolant of the two values (y_a,y_b) and zeros (or arbitrary O(1) values) at the two neighbours has L² mass ≥ κ_0 (y_a-y_b)^2 L^3/h^2, for an explicit κ_0>0, once h/L is small. Prove this either
   (i) from the explicit piecewise form (Matérn 3/2 interpolants satisfy (κ²-D²)^2 f=0 on each open interval, general solution (A+Bx)e^{κx}+(C+Dx)e^{-κx}, C² matching at nodes), or
   (ii) from a Sobolev / RKHS argument: C¹ plus a Poincaré / rolling estimate on f' forces the overshoot, together with a localisation that other nodes cannot cancel the bump without a larger RKHS cost than the interpolant pays; or
   (iii) from an explicit 4-point kernel matrix plus a remainder for the far points (Schur complement / nearly block-diagonal K).
3. Transfer from the 4-point interpolant to the full n-point interpolant (the far-point perturbation is lower order when h≪L).
4. Noise: for Gaussians, R | X is a quadratic form; the median of R | X is comparable to E[R|X]=Tr(K^{-1} M), and a single dipole mode already gives the lower bound with probability bounded away from 0 (e.g. |(y_a-y_b)|≥1).
5. Upper bound on the median (not the mean: the mean may be infinite, because P(h_min < t) ~ n² t and 1/h^2 is non-integrable at the origin in the relevant scaling). Control the contribution of all pairs, or use that the median of 1/h_min^2 is Θ(n^4) and a uniform bound R ≤ C_ker Σ_i (L_i / h_i)^2 L_i or similar.
6. If you can prove the lower bound only for kernel (B) (pure H² / cubic splines), say so clearly; transferring to Matérn 3/2 at fixed κ is a compact perturbation for small gaps (locally the kernel looks like the Green function of (κ²-D²)^2, which is a compact perturbation of D^4).

# Pitfalls already flagged
- A global H^s-norm bound does not by itself localise the overshoot to an L-neighbourhood; you must prevent the dipole from radiating over the whole circle.
- Values at the close pair are O(1); the large L² mass comes from the overshoot of height L/h, not from the values  y_a, y_b themselves.
- E[R] may be infinite; work with medians or with truncated gaps.
- Finite-κ periodisation and the constant mode are lower-order for the close-pair contribution but must be checked.
- Do not claim that Beaglehole–Belkin–Pandit 2023 already proves this: their exact formula is for *equispaced grids*, where there are no close pairs and the risk stays O(1).

# Output format
- Theorem statements you can actually prove, with proofs or proof sketches.
- A numbered list of remaining gaps, each with a proposed fix and a difficulty estimate (easy / medium / hard).
- One line: LOWER BOUND: PROVED / SKETCH-ONLY / OPEN. UPPER (median) BOUND: PROVED / SKETCH-ONLY / OPEN.
- Do not invent a constant you have not derived; if you get an explicit c, show the calculation.
