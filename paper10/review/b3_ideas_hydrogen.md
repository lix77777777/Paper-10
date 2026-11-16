Ranked by **(chance of a real, surprising, publishable gap) × (CPU cheapness)** across eight distinct subfields of math-leaning ML theory:

---

### 1. UCB Deterministic Concentration vs. TS “Incomplete Learning”
* **(a)** Theorem 1 & critical-gap regret characterization; Anand Kalvit & Assaf Zeevi; 2021; NeurIPS (*arXiv:2106.02126*).
* **(b)** In a 2-armed unit-variance Gaussian bandit over horizon $n$ with critical gap $\Delta_n = \sqrt{\frac{\theta \log n}{n}}$ ($\theta > 0$) and UCB exploration $\rho > 1$, the optimal-arm pull fraction concentrates deterministically: $\frac{N_{i^*}(n)}{n} \xrightarrow{P} \lambda^*_\rho(\theta) \in (\frac{1}{2}, 1)$ solving $\frac{1}{\sqrt{1-\lambda}} - \frac{1}{\sqrt{\lambda}} = \sqrt{\frac{\theta}{\rho}}$, whereas Thompson Sampling (Gaussian prior) converges to a non-degenerate random law on $(0,1)$ (“incomplete learning”).
* **(c)** Push sub-Gaussian noise to **finite-variance heavy-tailed Student-$t_\nu$ rewards normalized to variance $1$** ($\nu \in \{4.0, 3.0, 2.5, 2.2\}$) with unmodified Gaussian UCB/TS.
* **(d)** Empirical distribution of $N_{i^*}(n)/n$ across $1{,}000$ seeds at $n=10^5$ ($\rho=2, \theta=4$). Pre-register: at $\nu=2.5$, $\text{IQR}(N_{i^*}/n) > 0.15$ or failure mass $\mathbb{P}(N_{i^*}/n < 0.25) > 0.05$ (vs. $<0.01$ Gaussian gate).
* **(e)** Because variance $=1 < \infty$, the CLT still drives sample means toward Gaussianity once $N_i$ grows, and UCB’s $\sqrt{\rho \log t / N_i}$ bonus forces eventual re-exploration; yet early $O(t^{1/\nu})$ outliers violate Chernoff concentration and could lock UCB into a TS-like bimodal split before horizon $n$.
* **(f)** ~1–3 min (`numpy`).

---

### 2. Constant-Step-Size SGD Stationary Bias & Richardson–Romberg
* **(a)** Stationary-distribution bias expansion & Richardson–Romberg theorem; Aymeric Dieuleveut, Alain Durmus & Francis Bach; 2020; *Annals of Statistics* (*arXiv:1707.06386*).
* **(b)** Under i.i.d. with-replacement constant-step SGD ($\gamma < 2/L_{\max}$) on smooth $\mu$-strongly convex $f$, the stationary mean satisfies $\mathbb{E}_{\pi_\gamma}[\theta] - \theta^* = \gamma \Delta_1 + O(\gamma^2)$ with $\nabla^2 f(\theta^*)\Delta_1 = -\frac{1}{2}\nabla^3 f(\theta^*)[C]$ (zero on quadratics; log-log slope $1$ on non-quadratics), and $2\bar{\theta}_{\gamma/2} - \bar{\theta}_\gamma$ cancels bias to $O(\gamma^2)$ (slope $2$).
* **(c)** Push i.i.d. sampling to **without-replacement Random Reshuffling (RR)** per epoch (universal PyTorch DataLoader practice).
* **(d)** Stationary bias norm $\|\bar{\theta}_\gamma - \theta^*\|_2$ and $2\bar{\theta}_{\gamma/2}-\bar{\theta}_\gamma$ residual over $10^4$ stationary epochs across $\gamma = 2^{-k}$ on a convex quadratic control and ridge logistic regression ($d=20, n=500$). Pre-register: quadratic RR slope $\in [0.85, 1.15]$ (creating $O(\gamma)$ bias absent in DDB), and on logistic regression either RR-extrapolated slope $< 1.6$ or cosine alignment $\cos(\Delta_1^{\text{RR}}, \Delta_1^{\text{DDB}}) < 0.5$.
* **(e)** Non-commuting epoch products inject an order-$O(\gamma)$ cyclic drift even when $\nabla^3 f = 0$, while epoch variance reduction shrinks the covariance $C$ driving DDB’s $\Delta_1$; RR bias could reinforce, partially cancel, or invert $\Delta_1$.
* **(f)** ~2–5 min (`numpy`).

---

### 3. Markovian Linear Stochastic Approximation (TD(0)) Stationary Bias
* **(a)** Stationary Bias Expansion & Extrapolation (Theorems 4.1 & 4.3 in preprint); Dongyan Huo, Yudong Chen & Qiaomin Xie; 2023 *ACM SIGMETRICS* (journal *Math. Oper. Res.* 2026; *arXiv:2210.00953*).
* **(b)** For constant-step linear SA / TD(0) $\theta_{k+1} = \theta_k - \alpha(A(Z_{k+1})\theta_k - b(Z_{k+1}))$ under a geometrically ergodic Markov chain $\{Z_k\}$, $\mathbb{E}[\theta_\alpha^\infty] - \theta^* = \alpha B^{(1)} + O(\alpha^2)$ (slope $1$ in $\alpha$, unaffected by Polyak–Ruppert averaging), while $2\bar{\theta}_{\alpha/2} - \bar{\theta}_\alpha$ drops bias to $O(\alpha^2)$ (slope $2$).
* **(c)** Push geometric ergodicity to a **polynomial-mixing renewal Markov chain** (state dwell times $\tau \sim k^{-\beta}$, $\beta \in \{2.8, 2.3, 1.8\}$; finite stationary variance holds for $\beta > 2$, spectral gap $=0$).
* **(d)** Log-log slopes of $\|\bar{\theta}_\alpha - \theta^*\|_2$ and Richardson–Romberg bias vs. $\alpha \in [2^{-9}, 2^{-4}]$ on a $10$-state, $d=5$ linear TD(0) chain ($500$ runs). Pre-register: at $\beta = 2.3$, base slope $< 0.75$ or Richardson–Romberg slope $< 1.5$.
* **(e)** For $\beta > 2$, autocorrelation remains summable and stationary variance is finite, so a Poisson-equation expansion might still yield slope $1$ with inflated $B^{(1)}$; conversely, bottleneck dwell excursions could induce a fractional $\alpha^{\beta-1}$ bias that $2\bar{\theta}_{\alpha/2} - \bar{\theta}_\alpha$ fails to cancel.
* **(f)** ~2–5 min (`numpy`).

---

### 4. Sketch-and-Solve Least Squares Variance Efficiency
* **(a)** Asymptotic Variance Efficiency Theorem; Edgar Dobriban & Sifan Liu; 2019; NeurIPS (*arXiv:1810.06089*).
* **(b)** For OLS with $r \times n$ sketch ($p/n \to \gamma$, $r/n \to \alpha > \gamma$), estimation MSE inflation over full OLS equals $\mathrm{VE}_{\text{Haar}} = \frac{n-p}{r-p} = \frac{1-\gamma}{\alpha-\gamma}$ (Haar orthogonal) and $\mathrm{VE}_{\text{Gauss}} = 1 + \frac{n-p}{r-p}$ (i.i.d. Gaussian), with sparse CountSketch ($s=1$ nonzero/col) tracking dense limits under delocalized leverage scores.
* **(c)** Push delocalized/Gaussian $X$ to **heavy-tailed Student-$t_\nu$ covariate rows ($\nu \in \{4.0, 3.0, 2.3\}$, variance-matched)** creating extreme leverage skewness under CountSketch vs. Haar/Gaussian.
* **(d)** Empirical $\widehat{\mathrm{VE}}$ over $200$ draws at $n=4000, p=200$, $r/p \in [1.2, 5.0]$. Pre-register: ratio $R_{\text{CS}} = \widehat{\mathrm{VE}}_{\text{CountSketch}} / \mathrm{VE}_{\text{Gauss}}$; gap confirmed if $R_{\text{CS}} > 1.35$ or $R_{\text{CS}} < 0.80$ at $\nu = 2.5, r/p = 1.5$.
* **(e)** Dense sketches smear high-leverage rows across all $r$ buckets, whereas $s=1$ CountSketch leaves most extreme rows isolated unless two collide: collisions risk severe conditioning spikes, while isolation could beat Gaussian $\mathrm{VE}$.
* **(f)** ~2–4 min (`numpy`).

---

### 5. Sinkhorn Divergence $O(\lambda^2)$ Debiasing Scaling
* **(a)** Theorem 1 (Asymptotic expansion of Sinkhorn divergence); Lénaïc Chizat, Pierre Roussillon, Flavien Léger, François-Xavier Vialard & Gabriel Peyré; 2020; NeurIPS (*arXiv:2006.08172*).
* **(b)** For smooth compactly supported (and closed-form Gaussian) measures $\mu, \nu$, debiasing $\mathrm{OT}_\lambda(\mu,\nu) - \frac{1}{2}\mathrm{OT}_\lambda(\mu,\mu) - \frac{1}{2}\mathrm{OT}_\lambda(\nu,\nu)$ cancels $\Theta(\lambda\log(1/\lambda))$ and $\Theta(\lambda)$ terms, leaving leading bias $|S_\lambda(\mu,\nu) - W_2^2(\mu,\nu)| = \Theta(\lambda^2)$ (log-log slope $2$ as $\lambda \to 0$).
* **(c)** Push converged Sinkhorn potentials ($L=\infty$) to **practitioner finite iteration budgets $L \in \{5, 10, 20, 40\}$** (typical GeomLoss/PyTorch defaults).
* **(d)** Signed error $S_\lambda^{(L)}(\mu,\nu) - W_2^2(\mu,\nu)$ on smooth 1D/2D discretized densities and closed-form 2D Gaussians across $\lambda \in [0.005, 0.5]$. Pre-register: at $L=20$, mark critical $\lambda_c(L)$ where log-log slope exits $[1.75, 2.25]$, signed error flips sign, or $|S_\lambda^{(L)} - W_2^2| / |S_\lambda^{(\infty)} - W_2^2| > 2.0$.
* **(e)** Symmetric self-OT ($\mu\to\mu$) contracts faster per Sinkhorn step than cross-OT ($\mu\to\nu$) due to a larger kernel spectral gap; mismatched finite-$L$ convergence across the three terms can under- or over-subtract entropy bias, flipping bias signs or degrading slope $2 \to 1$ or $0$.
* **(f)** ~3–8 min (`numpy`/`scipy` log-domain Sinkhorn).

---

### 6. High-Dimensional Logistic MLE Bias Inflation & Phase Transition
* **(a)** High-Dimensional Logistic MLE Theory (Pragya Sur & Emmanuel J. Candès, 2019, *PNAS*, *arXiv:1803.06964*) and MLE Existence Phase Transition (Emmanuel J. Candès & Pragya Sur, 2020, *Annals of Statistics*, *arXiv:1804.09753*).
* **(b)** For Gaussian features ($p/n \to \kappa$) and logistic link with $\|\beta\|_2 = \gamma$, MLE exists iff $\kappa < h_{\text{MLE}}(\gamma)$; below $h_{\text{MLE}}$, $\hat{\beta}_j \approx \mathcal{N}(\alpha_* \beta_j, \sigma_*^2/n)$ and LRT $2\Lambda_j$ follows a rescaled $\chi^2_1$ (e.g., at $\kappa=0.1, \gamma=\sqrt{5}$: $\alpha_* \approx 1.1681, \sigma_* \approx 3.3513$).
* **(c)** Push unregularized MLE to **label smoothing $\epsilon \in \{0.01, 0.05, 0.1, 0.2\}$** ($y \mapsto (1-\epsilon)y + \epsilon/2$, standard classifier regularization), keeping $X, \beta$ exact.
* **(d)** Empirical $\hat{\alpha}(\epsilon)$ (regression of $\hat{\beta}$ on $\beta$), $\hat{\sigma}(\epsilon)$, and LRT KS $p$-value vs. rescaled $\chi^2_1$ across $\kappa \in [0.05, 0.4]$ ($n=1500$, $50$ seeds). Pre-register: at $\kappa=0.1, \gamma=\sqrt{5}, \epsilon=0.05$, test whether $\hat{\alpha} \in [0.95, 1.05]$ (free debiasing) vs. $\hat{\alpha} < 0.90$ and LRT rescaling rejection ($p_{\text{KS}} < 0.01$).
* **(e)** Label smoothing makes the objective coercive (eliminating $h_{\text{MLE}}$) while compressing large logits nonlinearly rather than linearly like $\ell_2$ ridge; whether small $\epsilon$ accurately cancels upward inflation $\alpha_* > 1$ or over-shrinks true signals and breaks LRT proportionality is unclear.
* **(f)** ~5–15 min (`scipy` L-BFGS / Newton).

---

### 7. High-Dimensional Approximate Leave-One-Out (ALO) Risk
* **(a)** High-Dimensional ALO Consistency Theorem ($|\text{LO} - \text{ALO}| \xrightarrow{P} 0$); Kamiar Rahnama Rad & Arian Maleki; 2020; *JRSS-B* (*arXiv:1801.10243*).
* **(b)** For smooth convex regularized GLMs/M-estimators ($p/n \to \delta$), the leverage-corrected predictor $\hat{u}_i^{\setminus i} = u_i + \frac{\dot{\ell}_i(u_i) h_i}{1 - \ddot{\ell}_i(u_i) h_i}$ achieves $|\widehat{\text{ALO}} - \text{LO}| \xrightarrow{P} 0$, removing the $O(1)$ downward bias of naive infinitesimal jackknife (IJ, omitting $(1 - \ddot{\ell}_i h_i)^{-1}$).
* **(c)** Push loss convexity ($\ddot{\ell}_i \ge 0$) to **smooth non-convex robust M-estimation (Cauchy loss $\ell(r) = \frac{c^2}{2}\log(1 + r^2/c^2)$ plus ridge $\lambda$)** where $\ddot{\ell}_i < 0$ on residuals $|r| > c$ while the global Hessian at $\hat{\beta}$ remains positive definite.
* **(d)** Relative error $|\widehat{\text{ALO}} - \text{LO}| / \text{LO}$ vs. exact $n$-refit LOO ($n=400, p=200$, $50$ seeds) compared against naive IJ as $c$ decreases. Pre-register: relative error $> 0.15$ (vs. $<0.03$ convex gate) or ALO losing to IJ on $> 30\%$ of trials once $> 10\%$ of points have $\ddot{\ell}_i < 0$.
* **(e)** Negative curvatures $\ddot{\ell}_i < 0$ turn $1 - \ddot{\ell}_i h_i > 1$ (damping influence), yet if leaving sample $i$ out shifts an outlier across a local basin or flips curvature sign, ALO could either remain exact via positive-definite global Hessians or mispredict abruptly.
* **(f)** ~5–15 min (`scipy` L-BFGS).

---

### 8. Universal FDP–TPP Boundary Along the Lasso Path
* **(a)** Theorem 2.1 (Lasso Trade-off Curve $q^*(\text{TPP}; \delta, \sigma)$); Weijie Su, Małgorzata Bogdan & Emmanuel J. Candès; 2017; *Annals of Statistics* (*arXiv:1511.01957*).
* **(b)** Under $y = X\beta + z$ with i.i.d. $\mathcal{N}(0, 1/n)$ features ($n/p \to \delta, k/p \to \epsilon$), $(\text{TPP}(\lambda), \text{FDP}(\lambda))$ along the Lasso path converges deterministically and lies strictly above $q^*(\text{TPP}; \delta, \sigma) > 0$ past the sharp recovery boundary even at infinite SNR.
* **(c)** Push independent columns ($\Sigma = I$) to **AR(1) Toeplitz correlated features $\Sigma_{ij} = \rho^{|i-j|}$ ($\rho \in [0.1, 0.9]$)**, contrasting randomly scattered vs. contiguous block-clustered active support.
* **(d)** Full Lasso path at $n=500, p=1000$ ($100$ trials) measuring signed gap $\Delta\text{FDP}(\text{TPP}) = \text{FDP}_{\text{emp}}(\text{TPP}) - q^*(\text{TPP})$. Pre-register: at $\rho = 0.7, \text{TPP} = 0.6$, $|\Delta\text{FDP}| > 0.08$ and $> 0.10$ separation (or opposite sign) between clustered and scattered supports.
* **(e)** Correlation pulls correlated nulls into the path earlier (pushing FDP up), yet on clustered supports active variables reinforce each other and reduce effective ambient dimension—potentially lowering empirical FDP below $q^*$ at moderate TPP or breaking sharply past irrepresentability failure.
* **(f)** ~5–15 min (`scikit-learn` LARS / coordinate-descent path).
