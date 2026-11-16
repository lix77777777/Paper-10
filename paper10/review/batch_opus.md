**Bottom line:** the run was more informative than "8 nulls" suggests. Most nulls came from protocol choices that fixed the answer in advance. X6 may be hiding a real effect.

## (a) Hidden anomalies and protocol flaws

- **X6 (best lead).** Student-t3 covariates have an infinite 4th moment.
  - Linear attention's estimate (1/n)Σ yᵢxᵢx_qᵀ therefore has infinite-variance error, and outliers dominate the squared-error (MSE) loss.
  - "Both near zero-predictor" is probably a training or metric failure, not a fact about in-context learning.
  - Rerun with Huber loss, report median error, and normalize tokens. The real question is whether softmax's bounded weights beat linear attention under heavy tails. That would reverse your Gaussian 1.86× ranking.
- **X3.** Probably a ceiling effect plus the wrong statistic.
  - If base confidence is around 0.99, a 0.0007 drop is noise.
  - Random GMMs sample the typical case. Build adversarial ones instead: put one class-c sub-component inside class c′'s hull and aim for base confidence of 0.6–0.8.
  - Then measure, as w varies, the within-class sub-mode weights and the distance to p(x|c)p(c|x)^w.
  - Guidance follows the *noised* classifier, so non-monotonicity there is plausible.
- **X2.** The null was nearly certain in advance.
  - The exact PF-ODE has no contraction for the rotation to speed up, and |cJ∇log pₜ| ~ |x|/σₜ² makes the ODE stiff. You measured solver error.
  - The theorems saying non-reversible drift speeds mixing (Hwang–Hwang–Sheu; Rey-Bellet–Spiliopoulos) are about *stochastic* dynamics.
  - The meaningful test: add c·g²J∇log p to the reverse SDE or a Langevin corrector, use an approximate score, and compare at matched NFE.
- **X4.** A theorem, not a test. Random-feature asymptotics depend on φ only through μ₀, μ₁, μ*.
  - The ± sign enters only 3rd-order and higher feature moments (e.g. E[He₁He₂He₃]=6), i.e. finite-width variance. That is exactly your 6.5% single-member gap, and ensembling removes it.
  - It becomes informative only with hypercube or anisotropic inputs, or after a feature-learning step.
- **X7.** Confounded.
  - At equal epochs, batch 1 takes n× more steps.
  - The realizable teacher is the unique minimizer, so "alignment" just measures convergence. Full-batch cos 0.985 means it hadn't converged.
  - Fix: matched steps, label noise, and overparameterization.
- **X8.** A one-layer softmax acts like a kernel smoother and has no interpolation threshold, so non-monotone context scaling was impossible.
- **X5, X9.** These reproduce Arora et al. 2019 and Barak et al. 2022 inside the regimes those papers proved. Whether X9 looks "flat-then-jump" depends on plotting in log vs linear scale.

## (b) Lesson

- At toy scale, folklore is usually a theorem in exactly that regime, so testing it returns the theorem.
- Random seeds sample typical cases. Anomalies sit at the edges of a theorem's assumptions: finite step size, ε or width, heavy tails, adversarial instances.
- Several metrics were saturated or confounded.
- X1 worked because it compared a discretization against an exact closed form, so a gap had nowhere to hide.
- One hit in nine is roughly the base rate for "does folklore hold?"
- Better recipe: compute a theorem's exact number, push one assumption just past its boundary, and measure the gap.

## (c) Batch 2

**1. Adam's ε flips the implicit bias.**
- *Belief:* Adam ≈ sign descent, so it converges to the max-ℓ∞-margin direction (steepest-descent theory, Gunasekar et al. 2018; check how recent Adam-specific results treat ε). But logistic gradients decay exponentially. Once ‖g‖≪ε, Adam becomes GD with step lr/ε, which should drift toward the ℓ2-SVM.
- *Protocol:* separable data, n=50, d=20, built so the ℓ2- and ℓ∞-SVM directions are ≥30° apart. Full-batch Adam, float64 with log-domain gradients, 10⁶ steps, ε∈{0, 1e-8, 1e-6}. Track the angle to both SVMs and ‖g‖∞/ε.
- *Falsifier:* with ε=1e-8, a drift of ≥5° toward the ℓ2-SVM after ‖g‖ crosses ε, absent when ε=0.
- *P(surprise)* ≈ 0.3. The effect itself is likely; the risk is that it's already known.
- *Why care:* implicit-bias claims about Adam would hinge on a constant nobody tunes.

**2. GFS-sharpness beyond scalar networks.**
- *Belief:* Kreisler et al. 2023 prove, for scalar linear nets (plus some extensions), that GD monotonically decreases the sharpness of the gradient-flow solution started from the current iterate ("GFS-sharpness"). It is cited as a mechanism for edge of stability.
- *Protocol:* two-layer d×d linear nets (d=3–5) and a ~20-parameter tanh net, with η set so initial GFS-sharpness is above 2/η. At 500 checkpoints, integrate gradient flow (tol 1e-10) and record λ_max at its limit.
- *Falsifier:* an increase above 1% in at least 10% of seeds.
- *P(surprise)* ≈ 0.3.
- *Why care:* it shows whether the cleanest edge-of-stability theorem only holds for scalar models.

**3. SAM at practical ρ.**
- *Belief:* Wen–Ma–Li 2023: as η,ρ→0, full-batch SAM minimizes λ_max on the minimizer manifold and 1-SAM minimizes tr H.
- *Protocol:* diagonal net u⊙v with n<d, so the manifold is explicit. Compute argmin λ_max and argmin tr H by constrained optimization. Run both SAM variants with ρ∈[1e-3, 0.1] until stationary.
- *Falsifier:* any of these:
  - at ρ=0.05, the endpoint's λ_max is >10% above the manifold minimum;
  - 1-SAM lands nearer argmin λ_max than argmin tr H;
  - a sharp transition in ρ.
- *P(surprise)* ≈ 0.3.
- *Why care:* the theory is entirely ρ→0, while practice uses ρ≈0.05.

**4. Chizat–Bach margin at finite width.**
- *Belief:* wide ReLU nets trained with logistic loss converge to the F1-norm max-margin solution. This is proved at infinite width under convergence assumptions; Lyu–Li only guarantee KKT points.
- *Protocol:* 2D inputs plus bias, n=30. Compute the exact F1 margin with an LP over ~4000 neuron directions on S². Train widths m∈{100, 1000, 5000} from small init with normalized GD for 10⁵ steps. Normalized margin = min yf / Σ|aⱼ|‖wⱼ‖.
- *Falsifier:* median ratio to the LP optimum ≤0.9 at m=5000, with no trend toward 1.
- *P(surprise)* ≈ 0.3.
- *Why care:* the result is either a quantified failure of a flagship rich-regime theorem or its first clean confirmation.

**5. Universality of the Candès–Sur transition.**
- *Belief:* the Gaussian-design threshold curve κ*(γ) for existence of the logistic MLE carries over to i.i.d. non-Gaussian designs when β is dense (ERM-universality results, e.g. Montanari–Saeed 2022).
- *Protocol:* test separability by LP, n∈{500, 1000, 2000}, 200 reps per κ.
  - Designs: Rademacher, i.i.d. t5, and elliptical t5 as a control that should deviate.
  - β dense vs 5-sparse.
  - Extrapolate the threshold in n and compare with their 1D variational formula.
- *Falsifier:* a dense-β threshold gap above 0.01.
- *P(surprise)* ≈ 0.1.
- *Why care:* it's an exact phase transition, so any counterexample would be sharp.

**6. Tempered overfitting in fixed dimension.**
- *Belief:* Mallinar et al. 2022, together with eigenlearning / deterministic-equivalent theory, implies the kernel spectrum alone sets noise amplification for ridgeless kernel ridge regression.
- *Protocol:* x uniform on S¹ or S², pure-noise target with σ=1, n up to 4000. Kernels: Laplace, bias-free ReLU-NTK (vanishing odd harmonics), and a log-periodically modulated power-law spectrum. Compare measured excess risk with the prediction computed from the exact spectrum.
- *Falsifier:* measured/predicted ratio outside [0.9, 1.1] at n≥2000, or oscillation in log n that the prediction lacks.
- *P(surprise)* ≈ 0.3.
- *Why care:* low-dimensional eigenfunctions are far from Gaussian, so this tests whether the benign/tempered/catastrophic taxonomy is really determined by the spectrum.
