**1. Real or bug-suspect?**
**Real** (mechanistically consistent and quantitatively clean), with one subtle prior-mismatch signature: your $N=500$ runs converge to **0.153–0.155**, roughly $3\text{–}4\text{ SE}$ above 0.150 (across $10^5$ samples, $\text{SE}\approx 0.0011$). That is not a bug—initializing at $\mathcal{N}(0,80^2)$ instead of $p_{80}$ (mean $-1.4$) shifts the start by $+1.4/80=+0.0175\sigma$, adding $\phi(\Phi^{-1}(0.85))\cdot 0.0175 \approx +0.0041 \to 0.1541$. Coarse-$N$ errors scale cleanly as $\mathcal{O}(1/N)$ toward $0.154$, while Heun converges by $N=10$.

However, your **mechanism note is partially inaccurate** in lumping PF-ODE Euler and Ancestral together as "under-noising":
- **EM (minority inflated):** Integrating the linear-drift reverse SDE $d(x-\mu)=2\frac{ds}{s}(x-\mu)+\sqrt{2s(-ds)}\,d\bar W$ over $[b,a]$ contracts injected noise continuously, yielding variance $\int_b^a (b^2/s^2)^2 2s\,ds = \frac{b^2(a^2-b^2)}{a^2}$. Freezing coefficients in EM skips that contraction, injecting $a^2-b^2$ (excess factor $a^2/b^2$, $>5\times$ near $s\sim 1\text{–}5$). Marginal variance lags near $a^2$ instead of $b^2$, spilling samples across the separatrix toward the basin-volume split.
- **Ancestral (minority dropped):** By the law of total variance, the true conditional variance is
  $$\text{Var}(x_b\mid x_a)=\frac{b^2(a^2-b^2)}{a^2}+\left(1-\frac{b^2}{a^2}\right)^2\text{Var}(x_0\mid x_a).$$
  Ancestral already injects the exact base Gaussian noise; it drops the minority mode because multimodal $\text{Var}(x_0\mid x_a)$ is large near bifurcation, so replacing bimodal $p(x_0\mid x_a)$ with a Gaussian around its majority-pulled mean $D_a(x_a)$ collapses branching prematurely.
- **PF-ODE Euler (minority dropped):** Zero noise is *not* why Euler drops the minority—Heun also uses zero noise and gets $0.163$ at $N=5$ and $\sim 0.154$ for $N\ge 10$. Euler holds the early, majority-dominated denoiser $D_a(x_a)\approx -1.4$ fixed across a large step, dragging borderline trajectories past the shrinking separatrix ($x^*\propto s^2$) before $D_s$ flips toward $+2$.

**2. Already known?**
**Mostly yes, component-by-component.** EM's failure to contract noise over linear-drift steps (versus exponential integrators / DDPM posteriors) is standard SDE numerics; Analytic-DPM (Bao et al., 2022) formalized Ancestral's missing $(1-b^2/a^2)^2\text{Var}(x_0\mid x_a)$ covariance term; Euler's first-order drift lag versus Heun is why EDM uses Heun; and excess noise vs. deterministic/mean-collapsing steps shifting mass toward wide basins vs. high-density modes is classic in diffusion/temperature-scaling and speciation analyses (including Song et al., 2021 PC intuition). *(Cannot verify `arXiv 2605.08392` without reading it.)* The neat piece here is cleanly isolating *opposite-signed* mode-weight bias under exact scores.

**3. Paper potential (% of median ICML) and what it needs**
On this 1D exact-score toy with legacy first-order samplers at coarse $N$ (where Heun already gets $\sim 0.154$ by $N=10$), this is **~25%** of a median ICML paper—workshop/blog territory, not a main-conference accept.

To reach **~100–115%** (median-to-solid ICML), it would need:
1. **High-$d$ theory (fixing the mechanism):** Asymptotics across the speciation window when modes differ in dimension/covariance (entropy vs. density), separating EM variance bloat, posterior-covariance omission, drift lag, and $s_{\max}$ truncation.
2. **Modern solvers & learned scores:** Test EDM Heun, DDIM, DPM-Solver++, Flow Matching (ODE vs. SDE), and trained networks—identifying regimes where practical low-NFE samplers *still* break mode weights (e.g., unequal-width high-$d$ modes, stochastic churn, CFG).
3. **Real-world stakes & a better fix:** Show tail/minority-group under- or over-representation in real diffusion models at low NFE, and propose a speciation-aware step/variance/schedule correction outperforming EDM-Heun and Analytic-DPM.

VERDICT: REAL; NOVELTY 2; PAPER% 25% (105% ceiling).
