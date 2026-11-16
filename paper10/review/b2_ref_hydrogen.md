### Y5: 1D Kernel Spectrum vs. Tempered Overfitting
1. **Real or likely artifact?** **Real.** Passing the Gaussian-feature gate within 5% and eliminating the $n^2$ numerical instability via exact closed-form kernels rules out implementation artifacts. The $2/3$ ceiling for $k^{-2}$ and Laplace has a clean analytic explanation: the $H^1(S^1)$ minimum-norm interpolant approaches piecewise-linear interpolation of iid $\sigma=1$ noise, yielding $L^2$ risk $\int_0^1 ((1-u)^2+u^2)\,du = 2/3$ for any point configuration. The $k^{-1.5}$ gap ($0.37$–$0.40$ vs. $0.51$) reflects the same $d=1$ spatial phase coherence across Fourier modes, breaking the isotropic random-eigenfunction assumption of Gaussian equivalence. (Minor caveat: Bernoulli $B_2$ and $\text{Li}_{1.5}$ omit the $k=0$ mode whereas Laplace includes it, introducing an $O(1/n)$ finite-sample offset.)
2. **Already known?** **Mostly known / anticipated.** Fixed-dimension breakdown of Gaussian equivalence and non-benign behavior of fixed-$d$ Laplace/Sobolev kernels are already known (and probably known in classical periodic-spline and sampling-interpolation theory). Furthermore, Mallinar et al. (2022, footnote 19) explicitly remarked that 1D Laplace approaches piecewise-linear interpolation and conjectured $c/d$ with $c<1$; deriving $c=2/3$ at $d=1$ is a two-line calculation completing their remark.
3. **Importance & feasibility:** A $d=1$ result alone is ~25% of a median ICML paper. To reach **~80%** of median ICML, the paper needs exact general-$\alpha$ theory on $S^1$ / $\mathbb{T}^d$ (via periodic Poisson summation) plus a sharp characterization of $c(d,\alpha)$ for random points in $d \ge 2$. Solving random point clouds in $d \ge 2$ analytically is hard, so **P(finish in ~1 month) $\approx 0.35$** for an ICML-level paper (~0.70 for $d=1$ theory + $d \ge 2$ numerics, which risks rejection as incremental).

---

### Y4: Chizat–Bach F1 Max-Margin vs. Init Scale
1. **Real or likely artifact?** **Qualitative gap is likely real, but the asymptotic KKT claim is unverified against numerical artifacts.** Small-init collapse onto suboptimal directions is physically plausible, yet three red flags remain:
   - *Float64 underflow:* time-reparameterized GF drives $\|f\|$ up rapidly; once $\min_i y_i f(x_i) \gtrsim 709$, $\exp(-y_i f)$ underflows to zero, freezing trajectories identically across $5\times 10^4$ and $10^5$ steps unless implemented in log-space/rescaled margin flow (which could also explain why balanced init stalls at $0.95$–$0.97$).
   - *No KKT verification:* no KKT/dual-feasibility residuals were checked to prove the `0.15` or `0.85` runs reached stationary KKT points rather than stalling during slow logarithmic directional drift.
   - *Init scaling:* balanced $1/\sqrt{m}$ init gives $|f(0)| = O(1/\sqrt{m}) \approx 0.014$ at $m=5000$, already inviting partial early alignment.
2. **Already known?** **Largely known.** Maennel, Bousquet, and Gelly (2018) proved that small-init ReLU neurons align to finitely many data-dependent directions independent of width; Lyu and Li (2020) proved convergence only to KKT points (explicitly noting non-global KKT traps); and Phuong and Lampert (2021) and Lyu et al. (2021) (probably known more broadly as early-alignment simplicity bias) showed small-init GF locks into low-rank/linear separators rather than nonlinear max-margin solutions. Chizat and Bach (2020) likewise rely on support/regularity conditions that fail under vanishing-init collapse.
3. **Importance & feasibility:** Five $n=30$ 2D datasets without theory or verified KKT residuals reach **~55%** of median ICML (maybe ~75% with sharp phase-boundary theory). Proving exact non-mean-field trapping conditions is difficult: **P(finish in ~1 month) $\approx 0.25$**.

---

### Y2: Adam's $\varepsilon$ and Implicit Bias
1. **Real or likely artifact?** **Main $a=0.5$ effect is real; the $a=0.75$ control is likely a horizon artifact.** At $a=0.5$, $\|g\|_\infty$ drops below $\varepsilon=10^{-8}$ at $t \sim 4.5\times 10^4$ (when $\|w\|_\infty \lesssim \sum \eta_t \approx 42$), pushing Adam into momentum GD with $\tilde{\eta}_t = \eta_t/\varepsilon$, where $\|w\|$ growth slows from $t^{1-a}$ to $\Theta(\log t)$ and appears frozen. However, with `lr = 0.1 (t+2)^-0.75`, $\sum_{t=0}^{10^6} \eta_t \approx 12.2$ ($3.5\times$ smaller than at $t=4.5\times 10^4$), and $t_{\text{trans}} \sim (\log(1/\varepsilon))^{1/(1-a)}$ jumps quadratically from $\sim 4.5\times 10^4$ to $\sim 10^8 \gg T=10^6$. Unless $\eta_0$ was quietly rescaled, the $a=0.75$ run simply never reached $t_{\text{trans}}$ by $T=10^6$.
2. **Already known?** **Already known / scooped.** As you note, `arXiv 2609.33904` (Sep 2026) already derives the $\Theta(\log(1/\varepsilon)^{1/(1-a)})$ transition time and the conditions for near-max-norm optimality at the transition. That leaves only a small counterexample to Zhang–Zou–Cao's (2024) $\varepsilon=10^{-8}$ simulation remark.
3. **Importance & feasibility:** With the core theory already published in `arXiv 2609.33904`, a paper built directly on Y2 reaches **~30%** of median ICML—essentially a short empirical note (fast to write: **P(finish in ~1 month) $\approx 0.65$**, though unlikely to be accepted at ICML without substantial new deep-network analysis).

---

Y5: REAL; NOVELTY 2; 80%; 0.35
Y4: REAL; NOVELTY 2; 55%; 0.25
Y2: REAL; NOVELTY 1; 30%; 0.65
