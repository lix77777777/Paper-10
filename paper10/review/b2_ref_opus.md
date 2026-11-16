# Referee report on Y2, Y4 and Y5

## Y5: kernel spectrum vs. tempered overfitting on S¹

**Real or artifact?** Real. I checked the 2/3 independently by a route that does not use splines. For equispaced points, aliasing gives the exact noise-only risk:

E(α) = σ² ∫₀¹ S₂α(t) / S_α(t)² dt, where S_β(t) = Σ_m |t+m|^(−β).

For α = 2, the csc² identities give S₄/S₂² = 1 − (2/3)·sin²(πt), which averages to 2/3. That matches your equispaced numbers. Together with the configuration-free linear-interpolation argument, the constant is solid. Your Gaussian-feature gate is the right control: it shows the gap comes from the non-Gaussian design, not from your pipeline.

Minor points:
- A finite k = 0 eigenvalue makes the interpolant slightly piecewise-quadratic.
- The chordal Laplace kernel is not exactly a Green's function.
- Both effects vanish as n grows.
- If the ±0.019 at n = 500 is an SD over seeds, 0.704 is consistent with 2/3. If it is an SE, find the source.
- For k^−1.5, confirm the kernel evaluation is accurate to about 1e−12. You have already seen ridgeless interpolation amplify kernel error on close point pairs.

**Already known?** Partly.
- Linear interpolation of white noise having variance 2/3 σ² is folklore. It is probably implicit in the work on univariate min-norm ReLU interpolation (Joshi–Vardi–Srebro; Kornowski–Yehudai–Shamir), but I'm not sure that exact constant appears there.
- Known: the spectral-bias / Gaussian-equivalent prediction can fail on low-dimensional data (Tomasini, Sclocchi & Wyart, ICML 2022, on Laplace kernel ridge regression).
- Known: ridgeless interpolation is inconsistent in fixed dimension (Rakhlin–Zhai 2019; Buchholz 2022; Beaglehole–Belkin–Pandit).
- I have not seen "c = 2/3 at d = 1" stated as an answer to Mallinar et al.'s footnote 19.

**Importance.** The d = 1, α = 2 case alone is a note. Two extensions would make it a paper:
1. **Every α in closed form.** The aliasing formula covers every α on grids. As α → ∞, E(α) → 1 (Parseval for trigonometric interpolation), while the Gaussian-equivalent prediction α − 1 → ∞. So the error is qualitative, not a constant factor.
2. **Laplace kernel on S² and S³.** Measure c_d against 1/d numerically.

A rough hand evaluation gives E(1.5) ≈ 0.45 on equispaced points. That is above your random-point 0.37–0.40. If it holds up, the point configuration matters for α ≠ 2, which is interesting in itself. It's a 10-line check, so run it.

**Paper:** about 45% of the median ICML paper. **P(finish in a month):** about 0.5 for the version with general α at d = 1 plus numerics at d = 2 and 3. Proofs for random points at α ≠ 2 are unlikely within a month.

## Y4: F1 max margin at finite width and small initialization

**Real or artifact?** Plausibly real, but the claim that it "converges to" a non-max-margin point is not yet established. The main artifact risk is training time, not width:
- The normalised margin improves only at about O(1/log t) and can sit at a saddle-type KKT point before jumping. Doubling the step count is weak evidence on a log-time scale.
- Your mean-field baseline only reaches 0.95–0.97, so it is not fully converged either.

The decisive test is a dual certificate:
1. Take the final support-vector dual weights p.
2. Compute the maximum over directions w of Σᵢ pᵢ yᵢ σ(w·x̃ᵢ).
3. Compare it with the value on the active neurons.

If a strictly better direction exists and live neurons are near it, you are looking at slow escape. If the neurons near it are dead on all data, or were merged during the alignment phase, it is a genuine trap. Run this first on the dataset stuck at 0.15, and check whether it has collapsed to a near-linear or few-neuron solution.

**Already known?** Probably, as the early-alignment failure mode:
- Boursier & Flammarion (2024, "Early alignment in two-layer networks training is a two-edged sword"): small-init failures that persist even at infinite width.
- Vardi, Shamir & Srebro (NeurIPS 2022): gradient flow on ReLU networks can converge to KKT points of the margin problem that are not optimal.
- Related: Lyu, Li, Wang & Arora (2021) on simplicity bias; Min, Mallada & Vidal (2024) on early alignment.

Your result is a 2D illustration of this.

**Importance:** low. A phase diagram over init scale × width × log-time, with certificates and the dead-or-merged-neuron mechanism, is workshop-level. **Paper:** about 20%. **P(finish):** about 0.4.

## Y2: Adam's ε and implicit bias

**Real or artifact?** Very likely real, and the mechanism is clear. Once √v_t ≪ ε, Adam behaves like gradient descent with step at most η_t. Gradient descent starting from an iterate that already has a large norm changes direction only logarithmically slowly, so "frozen" is expected.

Points to tighten:
- The ℓ∞ max-margin LP can have non-unique optima, so angles to "the" ℓ∞-SVM are fragile. The relative ℓ∞ margin (0.84–0.93) is the right headline metric. Report it for ε = 0 too.
- The transition time depends on the data margin γ and on η₀, not just on ε and the lr exponent a. Map those as well as a.

**Already known?** Largely.
- Wang, Meng, Chen & Liu (ICML 2021): adaptive methods with ε > 0 eventually behave like gradient descent and head to the ℓ2 max-margin direction.
- Zhang, Zou & Cao (NeurIPS 2024): the ε = 0 result toward ℓ∞.
- arXiv 2609.33904 appears to cover exactly the finite-time crossover between the two. I cannot verify it: it is after my knowledge cutoff. If it says what you summarise, Y2 is a numerical confirmation that Zhang et al.'s simulation remark fails when its conditions are violated. That is useful as a remark but not as a paper.

**Importance:** low, and it is unclear whether it transfers to deep networks. **Paper:** about 15%. **P(finish):** about 0.5.

## Summary
Y5: REAL; NOVELTY 3; PAPER% 45; P(finish) 0.5
Y4: REAL (finite-horizon, needs certificate); NOVELTY 2; PAPER% 20; P(finish) 0.4
Y2: REAL; NOVELTY 2 (1 if 2609.33904 is as described); PAPER% 15; P(finish) 0.5
