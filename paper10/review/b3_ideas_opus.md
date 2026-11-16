I couldn't run anything here. All predictions below come from memory of the papers. Re-derive every constant from the source before you pre-register.

Ranked by (chance of a gap) × (cheapness). I give a venue or arXiv ID only where I'm confident. #3, #4 and #6 also swap the optimizer, but none of them measures what your Adam ε / ℓ∞-bias study measured.

**1. Muon's Newton–Schulz approximation vs. the spectral max-margin bias**
(a) Steepest descent in a norm converges to the max-margin solution in that norm: Tsilivis, Vardi, Kempe 2024 (venue unsure). A multiclass spectral-descent/Muon version appeared in 2025 (authors and venue unsure).
(b) Separable multiclass linear model W, cross-entropy loss, update W ← W − η_t·UVᵀ (exact SVD of the gradient). Prediction: the spectral-normalized margin ratio γ₂(W_t)/γ₂* → 1, where γ₂* comes from a small SDP in cvxpy. Gate: the exact-SVD run reaches ≥0.99, on data where plain GD's (Frobenius) max-margin solution has γ₂/γ₂* ≤ 0.9.
(c) Replace the exact UVᵀ with the 5-step Newton–Schulz iteration Muon actually ships (coefficients 3.4445, −4.7750, 2.0315; Frobenius pre-normalization).
(d) Measure ρ = γ₂/γ₂* at T = 10⁵ steps (5 datasets × 3 seeds), and find the nearest Schatten-p max-margin solution (p ∈ {2, 4, 8, ∞}). No gap: ρ ≥ 0.99. Gap: ρ ≤ 0.97 every time, with a finite nearest p. Compare margins, not directions, because the spectral max-margin solution can be non-unique.
(e) Newton–Schulz leaves singular values in an uneven band around 1; measure that band in the gate. Values below about 2·10⁻³ are only scaled by ≈3.4445⁵ ≈ 485. Late in training the gradient is a support-vector block plus directions decaying exponentially. Exact UVᵀ raises those directions to 1 and Newton–Schulz doesn't. Its uneven output also means the step is no longer steepest descent for any norm. The effect could average out, or pull the limit toward a Schatten-p solution.
(f) Under 15 min.

**2. Scaling-law exponents of power-law random features with Zipfian sparse inputs**
(a) Paquette, Paquette, Xiao, Pennington, "4+3 Phases of Compute-Optimal Neural Scaling Laws", NeurIPS 2024.
(b) One-pass SGD on power-law random features (E x_j² = j^(−2α), target b_j = j^(−β)). The paper gives explicit piecewise exponents for the compute-optimal model size, d* ∝ f^ξ, and loss, P* ∝ f^(−η), where f is compute. Gate: Gaussian inputs reproduce ξ and η within ±0.03 at two points. Pick one phase where the SGD-noise term sets the frontier, and one control phase where it doesn't.
(c) Replace Gaussian x_j with x_j = j^(−α)·s_j·B_j/√p_j, where B_j ~ Bern(p_j), p_j = min(1, c/j) and s_j is a random sign. This is bag-of-words-like data with the same covariance, so the population loss is identical and only the SGD noise (fourth moments) changes. Rademacher inputs (p_j = 1) serve as a control.
(d) Fit (ξ, η) over ≥2 decades of compute, with learning rate tuned by the same protocol everywhere. Universality holds: |Δ| ≤ 0.03 in both phases. Gap: ≥0.08 in the noise phase while the control stays ≤0.03.
(e) The theory uses Gaussian fourth moments. Sparse inputs add λ_j²(1/p_j − 3) per coordinate, concentrated in the spectral tail that sets the phase boundaries. Re-tuning the learning rate might absorb this as a constant, or the stable learning rate might start depending on d and shift ξ.
(f) 30–60 min.

**3. Grokking delay under PyTorch Adam's coupled L2**
(a) Lyu, Jin, Li, Du, Lee, Hu, "Dichotomy of Early and Late Phase Implicit Biases Can Provably Induce Grokking", ICLR 2024.
(b) Prediction: a sharp test-accuracy transition at t* ≈ c·log α/(ηλ), with α the init scale and λ the weight decay. Use their sparse-classification diagonal-network testbed. Gate: t*·ηλ/log α is constant within ±15% for α ∈ [10, 10³] and λ ∈ [10⁻⁴, 10⁻²].
(c) Replace GD with `torch.optim.Adam(weight_decay=λ)` (L2 coupled into the gradient). AdamW is the control.
(d) Fit t* ∝ α^p λ^(−q). My pre-registered alternative: after memorization, the weight-decay term dominates and Adam takes roughly sign steps. The weight norm then shrinks linearly, giving p ≈ 1, q ≈ 0 (the delay no longer depends on λ). Gap if q < 0.3 and p > 0.5. Also record whether a sharp jump (>30 accuracy points within 10% of t*) happens at all.
(e) Near the transition, the loss gradients are also divided by √v, so they're no longer negligible. Adam's ℓ∞-like late bias might then prevent grokking entirely or make it gradual.
(f) About 1 h.

**4. One gradient step vs. Adam's first (sign) step for feature learning**
(a) Ba, Erdogdu, Suzuki, Wang, Wu, Yang, NeurIPS 2022. Universality of entrywise transforms of spiked matrices: Lesieur–Krzakala–Zdeborová 2015, Perry–Wein–Bandeira–Moitra 2018 (venues unsure).
(b) n, d and width N grow proportionally; one step with η = Θ(√N). The weight update is ≈ rank-one, with right vector ∝ Xᵀy/n. So cos²(top singular vector, β*) ≈ ψμ₁²/(ψμ₁² + μ₁² + σ⊥²), with ψ = n/d, μ₁ the linear part of the target and σ⊥² the remaining variance plus noise. This is my derivation; re-check it against their proposition. Gate: measured cos² within 0.02.
(c) Replace the GD step with Adam's first bias-corrected step, which is exactly η·sign(G). Match the Frobenius norm of the update.
(d) Sweep ψ ∈ [0.5, 16], with β* dense Gaussian vs ±1. Two predictions:
- P1 (universality): signal strength scales by 2/π, giving a BBP-type curve.
- P2 (large ψ): the step becomes sign(u)·sign(β*)ᵀ, so cos² → 2/π for Gaussian β* and → 1 for ±1 β*.

Gap if |Δcos²| > 0.05.
(e) The gradient's noise isn't iid: rows share samples and each neuron has its own scale. The sign step also equalizes rows and depends on the coordinate basis, which the GD theory can't see.
(f) Under 10 min.

**5. Sur–Candès MLE inflation with sparse binary features**
(a) Sur & Candès, PNAS 2019; Candès & Sur, Annals of Statistics 2020.
(b) Prediction: β̂ ≈ α*β + σ*Z, with the constants from their 3-equation system, and the MLE exists iff κ = p/n < κ*(γ). Gate (n = 2000): α̂ within 2%, existence boundary within ±0.01.
(c) Gaussian design → iid standardized Bernoulli(q), from q = 0.5 down to c ∈ {5, 20, 50} nonzeros per row. This mimics one-hot, bag-of-words or SNP data.
(d) Measure α̂, σ̂, and whether the MLE exists (via an LP separability check). Gap if, at ≤20 nonzeros per row, α̂ is off by >10% or κ* moves by >0.03.
(e) Universality conditions weaken like 1/q. But leave-one-out averaging may still make things Gaussian, and it's unclear whether sparse rows make separation easier or harder.
(f) About 20 min.

**6. Adam's edge-of-stability threshold near β₂ = β₁²**
(a) Cohen et al., "Adaptive Gradient Methods at the Edge of Stability", 2022 (arXiv ID unsure).
(b) Full-batch Adam: preconditioned sharpness λ_max(P⁻¹H) settles at (2 + 2β₁)/((1 − β₁)η) = 38/η, which assumes the preconditioner P is frozen. Gate: at β₂ = 0.999 the time-averaged ratio is in [0.9, 1.1].
(c) β₂ ∈ {0.99, 0.95, 0.9, 0.85, 0.81}. 0.95 is LLM practice, and 0.81 = β₁² is the edge of the β₁ < √β₂ convergence condition. At these values P changes on the same timescale as the oscillation.
(d) Gap if the ratio falls outside [0.8, 1.2] at β₂ = 0.95.
(e) The oscillation inflates v along the top eigenvector, which adds a second stabilizing mechanism. The equilibrium could land below 38/η, or lag could overshoot it. Check their appendix for β₂ sweeps first.
(f) 30–45 min.

**7. SAE ReLU encoder vs. the Donoho–Tanner nonnegative threshold**
(a) Donoho & Tanner, PNAS 2005 (sparse nonnegative solutions by linear programming).
(b) Gaussian dictionary D: LP decoding of k-sparse nonnegative codes succeeds iff k/m < ρ⁺_W(m/M). Gate: the 50% transition falls within ±0.02 of the curve.
(c) Replace LP decoding with a ReLU encoder trained on the sparse-autoencoder loss, with D frozen.
(d) Measure the support-recovery threshold ratio ρ_SAE/ρ⁺_W. Two predictions: below 0.3, near the simple-thresholding limit of ~m/(2 log M); or above 0.7.
(e) The encoder is a learned thresholding decoder. Its average-case behavior with a learned W_e and bias is unknown. Check the 2024–25 papers on the SAE "amortization gap" for overlap.
(f) About 1 h.

**8. Central flows under learning-rate warmup**
(a) Cohen, Damian, Talwalkar, Kolter, Lee, "Understanding Optimization in Deep Learning with Central Flows", 2024 (venue unsure).
(b) At edge of stability, the time-averaged GD trajectory follows the central flow. Gate: with constant η, the loss error is ≤5%.
(c) Linear warmup from η/50 to η over T_w ∈ [10, 1000] steps, integrating the flow with η(t) plugged in.
(d) Gap if, at T_w = 100, the loss error exceeds 15% or sharpness stays above 1.2× the stability limit 2/η(t).
(e) If η rises faster than the oscillation can grow, sharpness overshoots into catapults the flow doesn't model. But that growth is exponential, so the flow may stay accurate.
(f) 45–60 min.

Cheapest to run first: #1 and #4 (minutes each), then #5.
