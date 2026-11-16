**Referee report: five "push one assumption" experiments**

**B1: Muon NS5 implicit bias**

- **Real or artifact.** Probably real, but two artifact routes aren't ruled out yet.
- **Underflow.** By T=1e6, ‖W‖ is roughly 2√T ≈ 2000. The CE gradient scales like exp(−margin·‖W‖), so in float64 it can underflow, or fall below even a tiny eps. Either way the iterate stops moving, and "unchanged at T=1e6" would then mean frozen, not converged. Please log ‖G_t‖ and ‖W_t − W_{t−1}‖. Also compute the gradient with the exp(+min-margin·‖W‖) factor pulled out; the update direction doesn't depend on that scale.
- **What NS5 actually computes.** The Jordan coefficients don't converge to polar(G). Output singular values wobble in about [0.7, 1.2]. Singular values below about 3.44⁻⁵ ≈ 2e-3 of the Frobenius-normalized G are never lifted to 1. Late in training, support-vector terms carry weights exponentially far apart, so NS5 quietly drops the weak directions. Note rank(G) ≤ K−1 = 3, since the softmax residuals sum to zero.
- **Ablations to separate the two mechanisms:**
  - NS5 run for 10 or 20 steps;
  - a convergent cubic NS run to tolerance;
  - exact polar with singular values below 1e-3 truncated;
  - exact polar with random [0.7, 1.2] jitter on the singular values.
- **Known?** One dataset gives 0.787, below the Frobenius max-margin's 0.83. That is "neither spectral nor Frobenius", which is what you say arXiv 2610.20112 proves. That paper is after my knowledge cutoff, so I can't check it. If your summary is accurate, the headline result is already published. What's left is predicting which datasets give 0.79 and which give 0.996.
- **Potential:** about 30%.

**B2: UCB under Student-t rewards**

- **Real or artifact.** A real null result, and an expected one. The limit λ* comes from balancing the exploration bonuses √(ρ log n/N_i) against the gap. That only needs the law of large numbers plus fluctuations small next to √(log n/N), and finite variance gives you both.
- **Where heavy tails show up.** Only through rare moderate-deviation events. That fits two of your numbers:
  - P(N*/n < 0.25) reaches 0.015;
  - the IQR narrows at ν=2.2, because rescaling to variance 1 shrinks the bulk scale to about 0.30.
- **Missing baseline.** Report the Gaussian value of P(N*/n < 0.25). Without it, "up to 0.015" can't be interpreted.
- **Resolution.** Convergence to λ* happens at rate about 1/√(log n). At n=1e5 you can't resolve small shifts in the median.
- **A real stress test** would be infinite variance (ν ≤ 2, fixed scale) or arms with different tail indices.
- **Potential:** about 5%.

**B3: Random reshuffling bias on least squares**

- **Real or artifact.** Real; I see no artifact. It is expected, though:
  - Dieuleveut–Durmus–Bach's zero bias for least squares depends on iid sampling.
  - Without replacement, the iterate is correlated with which samples remain in the epoch, so an O(γ) bias is the generic outcome.
  - Mishchenko–Khaled–Richtárik (NeurIPS 2020) give an O(γ²) neighbourhood in squared distance for RR, which already implies a bias of order γ.
- **Slope discrepancy.** The scalar formula h/[2(3−2h)] has a local log-log slope of at least 1. You measure 0.89–0.94 (successive ratios 1.81 and 1.91, both below 2). Either the per-sample matrices A_i don't commute and add higher-order terms of opposite sign, or your estimator has a floor.
- **Measurement point.** Say where in the epoch you measure: epoch-end iterates and averages over all inner iterates have different biases.
- **Known?** With the Zenodo note and the ICLR 2026 RR + Richardson extrapolation paper (I can't verify either), there is little left that's new.
- **Potential:** about 15%.

**B4: Sur–Candès inflation under sparse designs**

- **Real or artifact.** A null result, but the test is weaker than "even at 5 nonzeros/row" suggests:
  - **The choice of β\* may hide the effect.** If β\* has iid Gaussian entries, then x·β\* for a sparse row is exactly Gaussian given the nonzero count, so universality in the signal direction is built in. Use a spiky β\* (a few large coordinates) so that x·β\* is discrete.
  - **Columns are still dense.** Each column has nc/p = 50 nonzeros at c=5, so XᵀX stays close to Marchenko–Pastur.
  - **Resolution.** c=50 gives 1.156, further from the Gaussian 1.18 than c=5 (1.170). So seed noise is about ±0.02, and deviations under about 2% are undetectable.
- **Known?** Universality of empirical risk minimization under iid designs is known (Montanari–Saeed, COLT 2022; Han–Shen, AoS 2023).
- **Potential:** about 5%.

**B5: Averaged LMS with heavy-tailed covariates**

- **Real or artifact.** Likely real, and the most interesting of the five, but the mechanism is known.
- **The assumption fails outright.** With t₃ coordinates, E[‖x‖²xxᵀ] is infinite, so Bach–Moulines' R² doesn't exist. Your step size γ = 1/(4d) is calibrated to Gaussian inputs and isn't admissible here.
- **Unstable steps are common.** A step expands the error when γ‖x‖² > 2. I estimate this happens on about 0.5% of steps, with the largest expansion around 100× at n=1e5.
- **This is the heavy-tail mechanism.** The iteration becomes a random affine recursion with power-law stationary tails (Kesten). That is the Gürbüzbalaban–Şimşekli–Zhu (2021) mechanism, also studied by Hodgkinson–Mahoney (2021). If the tail index is α < 2, Wang et al.'s generalized CLT gives excess risk ~ n^(2/α−2), i.e. v ~ n^(2/α−1).
- **Consistency with your numbers.** Your exponent of about 0.25 implies α ≈ 1.6. Halving γ should raise α, which matches the drop from 3.55 to 2.01.
- **What would make it a contribution:**
  - estimate α from stationary iterates (Hill estimator);
  - solve the Kesten moment equation numerically;
  - check predicted against measured exponents over n = 1e4 to 1e7;
  - show that a stable step (normalized LMS or clipping) brings back O(1/n).
- **Caveats.** Three n-values can't tell an asymptotic n^0.25 from pre-asymptotic drift. Drop the means (15–29): with infinite variance they say nothing; use medians and quantiles.
- **Potential:** about 35%.

B1: REAL; NOVELTY 2; 30%
B2: REAL; NOVELTY 1; 5%
B3: REAL; NOVELTY 1; 15%
B4: REAL; NOVELTY 1; 5%
B5: REAL; NOVELTY 2; 35%
