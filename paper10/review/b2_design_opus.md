# Pre-freeze check of Y1–Y5

## Y1: heavy-tailed in-context regression
**(1) Is the answer fixed in advance?** No. One fact matters, though. For ν ≤ 4, E[x⁴] is infinite. The linear-attention predictor x_qᵀΓ(1/n)Σy_i x_i therefore has infinite variance, so its population MSE is infinite for any Γ ≠ 0.

**(2) Flaws.**
- At ν ∈ {3, 2.5}, MSE-trained linear attention will be driven by a few extreme batches, so it will not be converged and will vary by seed.
- Test MSE means nothing there. At ν = 2.5 even the zero predictor's empirical MSE has infinite variance.
- A softmax win could just mean linear-attention training failed under heavy-tailed gradients, not that the function class is worse.
- The protocol doesn't say whether the query token attends to itself. If it does, linear attention gains a cubic x_q x_qᵀ x_q term, which is disastrous under heavy tails but harmless for softmax.
- The gate never measures softmax on Gaussian data, so the "Gaussian ranking" the belief relies on isn't recorded.

**(3) Fix.**
- Add an oracle: grid-search γ for γ·x_qᵀ(1/n)Σy_i x_i to minimise median|err| on the test set. Judge STRONG against the better of trained linear attention and this oracle.
- Exclude the query from the key set in both models.
- Record the Gaussian softmax result in section B.
- Report MSE as "undefined" for ν ≤ 4.

## Y2: Adam ε and implicit bias
**(1) Is the answer fixed in advance?** Mostly, by a scaling estimate. Once ‖g‖∞ ≪ ε, Adam behaves like GD with learning rate η_t/ε. In that phase the loss falls only like 1/Σ(η_s/ε), so ‖w‖ grows from about log(1/ε)/γ ≈ 18/γ to about log(Ση_s/ε)/γ ≈ 23/γ by T = 10⁶. The part of w pointing toward the l₂ solution is then only about 20% of the norm. With a 30° gap between w_∞ and w₂, that gives a drift of a few degrees. STRONG (≥ 10°) is close to ruled out and WEAK is borderline. Both papers' claims hold, on different timescales.

**(2) Flaw: the ε = 0 baseline numerics.** ‖w‖∞ ≈ 0.2√T ≈ 200, so the gradient is about e^(−200γ∞). Once the gradient drops below about 1e-154, g² underflows in float64, v becomes 0, and the update is 0/0. Computing the loss in the log domain does not protect the m and v state.

**(3) Fix.**
- Store m and v with a shared running log-scale. ε = 0 Adam is invariant to a common rescaling; for ε > 0, compare against ε·e^(−scale).
- Pre-register a surrogate: from w(t*), where ‖g‖∞ first drops below ε, run plain GD with learning rate η_t/ε. Make Adam's deviation from this surrogate the test.

## Y3: SAM at finite ρ
**(1) Is the answer fixed in advance?** Not strictly. The loss is exactly quartic, so the finite-ρ corrections scale like ρ divided by the smallest active weight (min |u_i| on the support), plus a term in ηλ_max. If that ratio stays at or below about 0.05, NULL at ρ ≤ 0.05 is nearly forced.

**(2) Flaws.**
- The λ_max minimiser from the SDP usually has a repeated top eigenvalue. Full-batch SAM then oscillates within that eigenspace, which makes "nearer β_λ" distances noisy.
- In normalised 1-SAM, each per-sample g_i → 0 on the manifold, so g_i/‖g_i‖ becomes rounding noise. It needs a floor.
- WEAK is too permissive: any of 3 criteria, any pair of ρ values, ≥ 2/6 problems. A single basin switch would pass.
- About 3.7×10⁸ total steps is roughly 2 hours as a plain Python loop.

**(3) Fix.**
- Report ρ / min|u_i| for each problem and extend the ρ grid until it reaches about 0.3–1.
- Tie WEAK to one pre-chosen criterion.
- Vectorise all 6 problems × all ρ values in a single numba loop.

## Y4: Chizat–Bach at finite width
**(1) Is the answer fixed in advance?** Effectively yes, in the "no trend" direction. With init 1e-3, early alignment collapses the neurons onto a few data-determined directions. That count stops growing with m, so median(5000) ≈ median(1000) is expected. Small-init gradient flow can also reach a non-max-margin KKT point even at infinite width (from the early-alignment literature).

**(2) Flaws.**
- STRONG requires no trend between m = 1000 and 5000, i.e. a gap that is *not* caused by width. That contradicts the assumption being pushed.
- A fixed per-neuron init of 1e-3 makes the initial function scale about m·10⁻⁶, so changing m also changes the effective init scale.
- The gate uses n = 8 while the push uses n = 30, so two things change at once.

**(3) Fix.**
- Set the init to σ₀/√m.
- Add a mean-field-scale control at n = 30, m = 5000 and use it as the gate.
- Attribute a gap to finite width only if that control reaches ≥ 0.95. Otherwise, relabel the push as "small init".

## Y5: eigenframework on S¹
**(1) Is the answer fixed in advance?** No. Fourier features are bounded rather than Gaussian, so a discrepancy is plausible. This is a fair test.

**(2) Flaws.**
- **Truncation.** The power-law kernels are infinite Fourier sums. For α = 1.5 the tail Σ_{k>K} k^(−1.5) ≈ 2K^(−1/2) acts as the self-induced ridge that sets E₀. Truncating at K shifts exactly that quantity, and any mismatch between the kernel and the spectrum fed to the prediction produces a spurious ratio. If 2K+1 < n, the Gram matrix is singular.
- **Gate object.** The gate uses a 20000-feature truncated spectrum, which is not the same object as the kernel in the push.
- **n grid.** n = 250·2ʲ gives exactly one point per octave. An oscillation with period log 2 would be invisible, and other periods would be aliased.

**(3) Fix.**
- Use one spectrum list for the kernel, the gate and the prediction. Use the Bernoulli closed form for α = 2. For the other kernels, add an Euler–Maclaurin tail and require < 1% change in the ratio between K and 4K.
- Compute the excess risk exactly as cᵀMc, where M is the kernel with spectrum l², instead of from a Monte Carlo test set.
- Use about 12 log-spaced n values (at least 3 per octave) with fewer reps.
- At α = 3, n = 4000 the Gram condition number is about 10¹⁰, so use a solve rather than an explicit inverse.

All fixes fit within 1 CPU-hour.
