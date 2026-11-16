You are a research mathematician writing toward an ICML/COLT appendix. Do not browse the web. Do not invent citations or numerical values. If you use a standard fact (e.g. spacing representation, Poisson process limits, cubic-spline Euler–Lagrange), name it and sketch the justification. Prefer complete proofs with explicit constants or an explicitly simulatable limiting functional over vague heuristics.

# Already proved (do not redo)

Let T = R/2πZ. Let X_1..X_n be i.i.d. uniform on T, y_i i.i.d. N(0,1) independent of X. R_n = (1/2π) ∫_T f^2, where f is the ridgeless interpolant of (X_i,y_i) for either

(A) the 2π-periodised Matérn kernel of order ν=3/2 at fixed κ>0, K_0(x)=(1+κ|x|)e^{-κ|x|}, or

(B) a periodic H^2 / cubic-spline kernel (three standard normalisations: (B1) Fourier weights (1+k^4)^{-1}; (B2) thin-plate style with a single periodic multiplier; (B3) the exact periodic cubic spline, the unique C^2, piecewise-cubic, periodic interpolant).

Theorem 1 (written in /workspace/paper10/PROOF_D1.md, re-refereed in three hostile passes): there exist 0<c≤C<∞ and N_0 such that for all n≥N_0, c n ≤ Median(R_n) ≤ C n. The written cubic constants are very loose: c = 1/(2.048×10^9 · 240(4+√15)) ≈ 2.58×10^{-13} (n≥1600), C=3196 (already for all n≥32). Empirical median(R_n/n) on frozen designs, exact Matérn c^T Mc, is about 0.69, 0.42, 0.47, 0.35, 0.41 at n=50,100,200,400,800. Periodic cubic-spline risk / Matérn risk has per-n medians 1.091, 1.028, 1.006, 1.002, 1.0005 at those n, Spearman(R, cubic)=0.9987. So the two interpolants share the same leading constant, if a limit exists. E[R_n] may be infinite; work with medians, quantiles, and truncated means, or distributional convergence.

Spacings: if E_i are i.i.d. Exp(1) and S_n=Σ E_j, then the n circular spacings are distributed as (2π E_i / S_n). h_min has median Θ(1/n^2). The close-pair heuristic used in the existing proof: a gap h next to an adjacent gap of typical length L~1/n produces slope ~Δy/h and an overshoot of height ~L/h on the adjacent interval, contributing Θ(L^3 Δy^2 / h^2) to ∫f^2.

# Task (two targets; do both if possible, otherwise the one more likely to yield a complete theorem)

## Target 1 (preferred if a complete argument is in reach). Sharp d=1 constant / limit law.

Prove, or give a complete proof with all lemmas written, a statement of the form:

  R_n / n  ⇒  Λ    in distribution

or at least

  Median(R_n / n) → λ ∈ (0,∞),   and more generally the q-quantiles converge,

with λ identified as an explicit constant, or as the median (or law) of an explicit, finite-variance functional of a Poisson point process / i.i.d. exponential spacings and Gaussian marks, which can be simulated to any accuracy.

Suggested route (you may replace it with a better one, but then justify):

1. Representation of the periodic cubic spline by its slopes: a linear system (I+F)s = w, with w_i = 3(Δy_i/h_i + Δy_{i-1}/h_{i-1}) or the standard not-a-knot/periodic form; F is determined by the length ratios. On the event that no two consecutive gaps are both atypically small, F is a small or diagonal-dominant perturbation except at close pairs.
2. Exact interval energy: on an interval of length h with endpoint values and slopes, ∫ p^2 is a universal quadratic form (Hermite cubic). Write it.
3. Pass to the spacing coordinates (E_i) and Gaussian marks. After multiplying by n, the geometry converges to a Poisson point process of intensity 1 on R, or equivalently to i.i.d. Exp(1) spacings, after a zoom t = n θ / (2π). Identify the correct zoom for the function values: typical intervals have f=O(1), but an isolated close pair with u=n^2 h = O(1) produces an overshoot of height Θ(n). Arrange the scaling so that R_n/n converges to a sum of local contributions.
4. Show there is no extra extensive bulk term of order n from typical intervals (those should contribute o(n), or at most a universal additive constant inside R_n, hence o(1) after dividing by n). If the bulk is actually Θ(n) as well, include it in Λ — do not assume the closest pair is the whole story. In d=1, both the closest pair and the sum over moderately small spacings may enter at the same order; compute which.
5. Tightness of R_n/n (e.g. uniform integrability of a truncated version, or tightness of the point process of close spacings) and identification of every subsequential limit. Beware: a single extremely small gap can make R_n arbitrarily large, so the limit law, if it exists, may have a heavy tail (possibly infinite mean). That is compatible with a finite median.

If you cannot reach a full distributional limit, prove the narrower statement Median(R_n/n)→λ with λ given by a well-defined formula, and state precisely what remains.

Give a numerical recipe for λ (a short, exact-arithmetic-friendly or high-precision Monte Carlo of the limiting functional, not of the original n-point kernel system). Predict, from your formula, a range in which the empirical median 0.35–0.69 should settle, or explain why it should not yet have settled at n=800.

## Target 2. The d=2 logarithmic median law.

Setting: X_i i.i.d. uniform on T^2 = [0,2π)^2, y_i i.i.d. N(0,1), f the ridgeless interpolant for the periodised Matérn kernel with ν=3/2 (C^1) at fixed κ>0, R_n = (2π)^{-2} ∫ f^2. Conjecture: Median(R_n) ≍ log n. Official exact-risk experiments are INCONCLUSIVE at large n because of a residual floor, so there is no numerical confirmation to lean on; a proof must be self-contained. You may use a periodic thin-plate / H^{2+ε} spline analogue if you need an explicit Euler–Lagrange equation, and then transfer to Matérn by a local C^1 jet comparison, but say so clearly.

Heuristic to confirm or correct: the globally closest pair alone gives only Θ_p(1), because h_min = Θ(1/n) and a typical cell size is L=Θ(n^{-1/2}), and one pair contributes Θ(1) after the overshoot is integrated. The logarithm should come from summing many mesoscopic close pairs. Rough count: writing t = n h, the number of pairs with t ∈[t,t+dt] has intensity proportional to t dt (on a range t from Θ(1) up to the typical nearest-neighbour scale t~n^{1/2}), and a pair of separation h=t/n contributes energy ~ 1/t^2 times a mark, so the expected total is ~ ∫_1^{√n} (t dt)/t^2 = (1/2) log n. Make this rigorous:

- Define a Poisson close-pair process (or use the Chen–Stein / factorial-moment method for the number of r-close pairs).
- For each isolated close pair, produce a lower bound of the correct order on ∫f^2, localised so that disjoint pairs add (a cutoff or partition of unity; beware of clusters of three).
- Show that clusters of three or more points in a ball of radius o(n^{-1/2}) contribute a lower-order or still O(log n) term, and occur with controllable probability.
- Upper bound: control the interpolant by a Sobolev seminorm / kernel-energy identity (c^T K c or an H^2 seminorm) in terms of local divided differences, or construct a comparison function. Get Median(R_n) ≤ C log n.
- Identify, if possible, the sharp constant in front of log n (including the volume of T^2 and the mark E[Δy^2] or a more precise pair kernel). If the constant is not sharp, prove the rate only.

Do not claim a numerical slope from the inconclusive D2CLEAN experiment as part of the proof.

# Output format

Write a self-contained note, in English, with theorem statements first. Use precise events, constants, and lemmas. Flag any step you could not close, with a single-sentence description of the gap. End with:

D1 LIMIT: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCONCLUSIVE
D1 SHARP CONSTANT: EXPLICIT (give the formula) / SIMULATABLE FUNCTIONAL (give it) / NOT-OBTAINED
D2 LOG LAW: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCONCLUSIVE
D2 CONSTANT: EXPLICIT / SIMULATABLE / RATE-ONLY / NOT-OBTAINED
MOST PROMISING COMPLETEABLE THEOREM: one paragraph.

Do not use tools. Do not write code that has to be executed in this session; a clear Monte Carlo recipe is enough.
