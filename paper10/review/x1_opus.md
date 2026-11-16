# Referee report

## 1. Real or a bug?

**Real.** The algebra checks out.

- **Same mean.** The ancestral mean is (b²/a²)x + (1−b²/a²)D. With D = x + a²·score this equals x + (a²−b²)·score, which is the EM mean.
- **Different noise.** EM injects variance a²−b². Ancestral injects b²(a²−b²)/a².
- **Hand check of N=5 EM.** The rho=7 grid is roughly 80 → 17.5 → 2.5 → 0.17 → 0.002 → 0. EM adds noise with sd ≈ 17 and then ≈ 2.5, both comparable to or larger than the ±2 separation. The sample is then sorted into a basin by the decision boundary at the next level. That pushes the split toward the basin-volume value (0.5 here), so 0.44 is plausible.
- **Ancestral and Euler-ODE.** Both shrink toward D. At high noise D is close to the weight-averaged mean (≈ −1.4), which favours the majority.

The convergence as N→∞ and the reversed sign on the 5% mode both look like a real effect, not a bug.

A cleaner mechanism than "temperature": EM's state lags its nominal noise level. Its marginal looks like p_a while it is labelled b. Leakage across basins is then symmetric in probability but not in mass, so the weights equalize. Ancestral drops the Var[x0|x_a] term from the true reverse kernel, so it is under-dispersed. The exact kernel sits between the two.

**Controls I'd want:**
- **Exact kernel.** For a Gaussian mixture the exact reverse kernel p(x_b|x_a) is available in closed form. Sampling it should give unbiased weights at every N. That would show the bias comes purely from the Gaussian-kernel approximation.
- **Variance sweep.** Interpolate the injected variance between the two choices and report the λ* where the bias is zero.
- **Optimal variance.** Compare against the Analytic-DPM optimal variance, which is computable exactly here.
- **Boundary steps.** Check the first step (x_T = x0 + 80z, not 80z) and the last step (b = 0).

## 2. Is it known?

**Largely yes.** The pieces are well documented:

- **Ho et al. 2020:** σ² = β_t versus β̃_t, explicitly described as the upper and lower entropy bounds. Your EM/ancestral pair is exactly that pair in VE form.
- **DDIM (Song, Meng, Ermon 2021):** the "σ̂" larger-variance variant is catastrophic at few steps.
- **Analytic-DPM (Bao et al. 2022), and its imperfect-mean extension:** derive the optimal variance between the two bounds.
- **Nichol & Dhariwal 2021:** learned interpolated variances.
- **EDM (Karras et al. 2022):** S_churn/S_noise, and EM needing many steps.
- **Song et al. 2021:** used the reverse-diffusion predictor at N ≈ 1000, not 5 to 20.
- **When weights get decided:** Biroli et al. 2024 (speciation time) and Li & Chen 2024 (critical windows) locate the moment the mixture weights are set. Discretization error inside that window is the obvious lens for your result.
- **arXiv 2605.08392:** I can't verify its contents. Any O(h) weak-error expansion of EM for the reverse SDE would contain your bias as a projection onto mixture weights. If it gives that leading term explicitly, your result is a corollary.

**What may be new:** stating explicitly that the sign of the mixture-weight bias is set by the injected variance relative to the optimal one, and the "fewer steps → minority inflated" behaviour of EM.

## 3. Importance

**Weak in its current form.**
- It is a 1D toy with an exact score.
- VE-EM at N ≤ 20 with an EDM grid is a strawman regime that nobody deploys.
- Practitioners use Heun, DPM-Solver or distilled samplers, and your own Heun numbers are already fine at N=10.

**What it would need to reach a median ICML paper:**
1. **A theorem.** The leading-order weight bias for separated mixtures in d dimensions, in the form Δw ∝ (injected variance − optimal variance) evaluated at the critical window, with constants and the dependence on the schedule.
2. **Real-data evidence.** Class or attribute frequency shifts on CIFAR-10, ImageNet or CelebA, measured with a classifier, across samplers, step counts and η/S_churn. Also the interaction with CFG and with minority-generation work (e.g. Um et al. 2023). Fairness and subgroup frequency is the most marketable framing.
3. **A fix that existing methods don't already give.** For example, a cheap per-step noise scale that preserves mode weights, beating Analytic-DPM-style variances on frequency fidelity at equal NFE.
4. **Scope.** VP and flow-matching versions, and learned rather than exact scores, since score error in weights is a separate known failure mode (Koehler et al.).

## Estimate

- **As it stands:** about 15% of a median ICML paper. It fits a workshop note or a blog post.
- **With items 1 to 3 done well:** about 60–80%. The ceiling is capped by how closely the Analytic-DPM and β/β̃ literature anticipates it.

VERDICT: REAL; NOVELTY 2/5; PAPER% ≈ 15% now (≈70% ceiling with theory + real-data + fix)
