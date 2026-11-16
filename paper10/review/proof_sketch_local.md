# Local proof route and exact-arithmetic checks (d=1, C¹ / ν=3/2, median R ≍ n)

Written 2026-11-16 KST. This is a gap-labelled route plus numerical checks against the frozen 256-bit `spacing.jsonl` risks. It is not a completed theorem. Parallel writeups were requested from Opus, Codex, and Hydrogen; those are refereed separately once they finish.

## Target

On T = R/2πZ, X_i iid uniform, y_i iid N(0,1) independent, f the ridgeless interpolant for either
(A) periodised Matérn ν=3/2 (κ fixed, e.g. 3), or
(B) the periodic H² / |k|^{-4} kernel (periodic cubic spline, up to the constant mode).
R_n = (1/2π) ∫_T f². Goal: c n ≤ Median(R_n) ≤ C n for large n.

A weaker high-probability lower bound P(R_n ≥ c n) ≥ 1/2 is already enough for the median lower bound.

## Why C¹ alone is not a proof

A closest-pair slope s = (y_b-y_a)/h of size typically n² does not, by itself, force a large L² mass: a merely C¹ function can drop the slope on an arbitrarily short scale. A quantitative lower bound needs the 4th-order structure of the kernel (piecewise cubic for (B); piecewise exponential spline (κ²-D²)² f=0 for (A)) together with C² matching at the nodes. (Direct calculation: Matérn ν=3/2 periodised kernel is C² and not C³.)

## Route, kernel (B) first

**Lemma S (spacings; standard).** The n circular gaps are distributed as 2π (E_i / Σ_j E_j) with E_i iid Exp(1). Equivalently, P(h_min ≥ t) = (1 - n t/(2π))_+^{n-1} for t ≤ 2π/n. Hence n² h_min / (2π) converges to Exp(1), and Median(h_min) ∼ 2π log 2 / n².

**Lemma I (isolation).** Let (i*,i*+1) be a closest pair (unique a.s.). Write h=h_{i*}, L_± the two adjacent gaps, Δy = y_{i*+1}-y_{i*}. Then with probability → 1: the second-smallest gap is ≥ c (log n)/n² or at least ≫ h; L_± ≥ c/n (in fact typically Θ_p(1/n), and P(L_± ≥ c/n) is bounded away from 0 uniformly); |Δy| ≥ c' > 0 with probability bounded away from 0 (Gaussian, independent of X). For a median lower bound it is enough to work on an event of probability ≥ 2/3 with h ≤ C/n², L_± ≥ c/n, |Δy| ≥ c'.

**Lemma L (local cubic lower bound; GAP: close this).** On the event of Lemma I, the periodic cubic spline f satisfies
∫_{I_left ∪ I_right} f² dx ≥ κ (Δy)² (L_-³ + L_+³) / h²
for some absolute κ>0 and all small enough h/L_±. Consequently R_n ≥ c n on that event.

Plan to close Lemma L: use the standard periodic moment system
h_{i-1} M_{i-1} + 2(h_{i-1}+h_i) M_i + h_i M_{i+1} = 6(δ_i - δ_{i-1}),
M_i=f''(x_i), δ_i=(y_{i+1}-y_i)/h_i, or the equivalent slope system for s_i=f'(x_i). In the limit h/L→0 the 2×2 block at the close pair forces s_{i*} and s_{i*+1} = Δy/h · (1+O(h/L)). On an adjacent interval of length L, f is a cubic with endpoint values O(1) and one endpoint slope s ∼ Δy/h. Even after subtracting the unique cubic that also matches a bounded slope at the far end, the L² mass is at least c s² L³ (explicit Hermite basis: the clamped monomial φ(x)=x(1-x/L)² has ∫φ²=L³/105; this is a lower bound only after showing that the far-end slope cannot cancel the leading term, which the isolation event prevents).

**Lemma U (upper bound for the median; GAP: close this).** On an event of probability ≥ 3/4, h_min ≥ δ/n² and max gap ≤ C log n / n, and R_n ≤ C_δ Σ_i (Δy_i)² (h_{i-1}³+h_{i+1}³)/h_i² + C_δ Σ_i y_i² h_i. The sum is O_p(n) because the k-th smallest gap is Θ_p(k/n²) and Σ_k 1/k² < ∞. (The mean of R_n may be infinite; only the median is claimed.) A Markov bound on a truncated version then gives Median(R_n) ≤ C n.

**Transfer to (A).** The Matérn ν=3/2 interpolant is the exponential spline for (κ²-D²)². On intervals of length o(1) it is a compact perturbation of a cubic (Taylor of the local fundamental solutions). Numerically, at the frozen ν=3/2 designs, the periodic cubic-spline risk and the exact Matérn risk already agree to a few percent at n=50 and to 0.05% by n=800 (see below). A rigorous transfer still has to be written (GAP). The constant mode in kernel (B) is likewise a lower-order perturbation when max gaps are O((log n)/n).

## Numerical checks (exact Matérn risks from `spacing.jsonl`; cubic risk via exact cubic antiderivatives)

Replay of the frozen generator `default_rng(seed).uniform(0,2π,n)` then `normal(size=n)`; closest-pair geometry matches stored `mingap`.

For ν=3/2, pooled over 112 exact-arithmetic seeds (n=50..800):

- Spearman(R, L_typ³/h_min²) = 0.666
- Spearman(R, (Δy)² L_typ³/h_min²) = 0.730
- Spearman(R, periodic cubic-spline risk) = 0.9987
- median(R / (L_typ³/h²)) = 0.0637; median(R / ((Δy)² L_typ³/h²)) = 0.0551
- median(cubic / Matérn R) = 1.007, and the per-n medians of that ratio are 1.091, 1.028, 1.006, 1.002, 1.0005 at n=50,100,200,400,800.

Per-n, median(R)/median((2π/n)³/h_min²) is 0.038, 0.053, 0.042, 0.039, 0.055 at n=50..800 (stable, previously reported). Empirical medians of R divided by n are 0.69, 0.42, 0.47, 0.35, 0.41, consistent with Median(R) ≍ n and not with a slower rate.

Control ν=1/2: median(R/unit) collapses (0.0017, 1.3e-4, 8e-5 at n=50,200,800); cubic/Matérn is huge (the H¹ interpolant is piecewise linear, not cubic). ν=5/2: cubic underestimates the risk (median cubic/Matérn ≈ 0.03); the L³/h² ratio is not stable, as expected for a smoother interpolant.

Deterministic probe (periodic cubic spline on a regular n-grid with one gap split into (h, H-h), close-pair labels (0,1), all other labels 0): as h/H→0 the ratio R / ((Δy)² L_typ³/h²) tends to 0.004815, independent of n ∈ {10,20,50,100}. Combined with Median(h_min)∼2π log 2 / n² this already produces a clean Θ(n) prediction for that special design. The empirical constant 0.055 on random designs is larger (random neighbour labels, two free adjacent gaps, several moderately close pairs), but of the same order. A four-point model with one huge residual gap is *not* a good model: a large adjacent gap lets the slope Δy/h travel a long distance and inflates the ratio; under Lemma I the adjacent gaps stay Θ(1/n).

The clamped-cubic comparison function φ(x)=x(1-x/L)² has ∫φ²=L³/105≈0.0095 L³, which underestimates the random-design constant and overestimates the zero-neighbour grid probe; it is only a variational template, not the exact constant.

## Status

- LOWER bound: SKETCH-ONLY (Lemmas S and I are standard or close to standard; Lemma L is the remaining analytic step, and is supported by the exact-risk ratios and by the grid+pair probe).
- UPPER bound: SKETCH-ONLY (the Σ 1/k² picture is plausible; a truncated-moment + Markov argument is not written out).
- Transfer (A)↔(B): OPEN as a proof, but numerically settled at the n already computed.
- Two-sided median law: OPEN (not claimed proved here).
