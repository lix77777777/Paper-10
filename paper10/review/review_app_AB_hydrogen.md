Line 1: Appendix A correctly computes $E(2)=2/3$ from cotangent/Hurwitz-zeta identities, assuming $S_\alpha$ and $E(\alpha)$ are defined in the main text.
Line 2: However, Appendix A's proofs of boundedness ($\alpha>1$) and $E(\alpha)\to 1$ fail as written due to an infinite supremum ($\sup_t S_\alpha(t)=\infty$) and a false pointwise limit at $t=1/2$.
Line 3: Appendix B delivers a largely rigorous, self-contained proof of $cn \le \mathrm{Median}(R_n) \le Cn$ for both periodic cubics/(B1)–(B3) and periodised Matérn $\nu=3/2$.
Line 4: All core constants, the isolation probability ($\ge 0.68>1/2$), the jet/inverse inequalities, and the cubic and Matérn slope-system upper bounds check out.
Line 5: Appendix B needs only minor repairs: one missing prefactor in Lemma 11's parenthetical $M_2$ bound, mild compression in Lemma 12 and the §6 quantile re-budgeting, and small typos.

---

### Review of Appendix A (Aliasing Integral)

**1. Definitions, cotangent identities, and $E(2)=2/3$.**
Neither $S_\alpha(t)$ nor $E(\alpha)$ is defined in Appendix A; from context, $S_\alpha(t)=\sum_{m\in\mathbb{Z}}|t+m|^{-\alpha}$ for $t\in(0,1)$ and $E(\alpha)=\int_0^1 S_{2\alpha}(t)/S_\alpha(t)^2\,dt$. Differentiating $\pi\cot(\pi t)=\lim_{M\to\infty}\sum_{|m|\le M}(t+m)^{-1}$ once gives $S_2(t)=\pi^2/\sin^2(\pi t)$, and differentiating twice more gives
$$-3\sum_{m\in\mathbb{Z}}(t+m)^{-4}=-\pi^4\frac{\sin^2(\pi t)+3\cos^2(\pi t)}{\sin^4(\pi t)}=-\pi^4\frac{2+\cos(2\pi t)}{\sin^4(\pi t)},$$
confirming $S_4(t)$. Hence $S_4(t)/S_2(t)^2=(2+\cos(2\pi t))/3=1-\frac{2}{3}\sin^2(\pi t)$ on $(0,1)$ (extending continuously to $1$ at $0,1$), and $\int_0^1 \sin^2(\pi t)\,dt=1/2$ yields $E(2)=2/3$. (Minor note: the periodic kernel for $|k|^{-2}$, proportional to $B_2$, is $C^0$ piecewise quadratic rather than a $C^1$ "quadratic spline.")

**2. Boundedness of $E(\alpha)$ for $\alpha>1$ — FAILING STEP.**
Appendix A writes:
> *"Boundedness of $E(\alpha)$ for $\alpha>1$ is immediate from positivity and the comparison $S_{2\alpha}(t)\le S_\alpha(t)\cdot \sup_t S_\alpha(t)$, together with $S_\alpha(t)\ge 1$ and $S_\alpha(t)\sim |t|^{-\alpha}$ near $0$, which makes the integrand integrable."*

This step fails: since $S_\alpha(t)\sim t^{-\alpha}$ as $t\to 0^+$, $\sup_{t\in(0,1)} S_\alpha(t)=+\infty$. The inequality $S_{2\alpha}(t)\le S_\alpha(t)\cdot\infty$ proves nothing about boundedness or integrability of $S_{2\alpha}/S_\alpha^2$. (What actually holds is the $\ell^2\le\ell^1$ inequality for nonnegative terms: $S_{2\alpha}(t)=\sum_m |t+m|^{-2\alpha}\le (\sum_m |t+m|^{-\alpha})^2=S_\alpha(t)^2$, so $0<S_{2\alpha}(t)/S_\alpha(t)^2\le 1$ and $E(\alpha)\le 1$.)

**3. Limit $E(\alpha)\to 1$ as $\alpha\to\infty$ — FAILING STEP.**
Appendix A writes:
> *"for each fixed $t\in(0,1)$, the $m=0$ and $m=-1$ terms dominate in a way that $S_{2\alpha}(t)/S_\alpha(t)^2\to 1$; an integrable majorant permits dominated convergence."*

This fails on two counts:
1. **False pointwise claim at $t=1/2$:** At $t=1/2$, the $m=0$ and $m=-1$ terms are equal to $2^\alpha$, so $S_\alpha(1/2)\sim 2\cdot 2^\alpha$ and $S_{2\alpha}(1/2)\sim 2\cdot 4^\alpha$, giving $S_{2\alpha}(1/2)/S_\alpha(1/2)^2\to 1/2\neq 1$. Convergence to $1$ holds only on $(0,1)\setminus\{1/2\}$ (a.e.), where a *single* term dominates ($m=0$ on $(0,1/2)$; $m=-1$ on $(1/2,1)$).
2. **Missing valid majorant:** No $\alpha$-independent integrable majorant is exhibited (the earlier $\sup_t S_\alpha(t)$ bound is $+\infty$). Using $S_{2\alpha}\le S_\alpha^2$ supplies the dominating function $1\in L^1(0,1)$.

---

### Review of Appendix B (1D Median Law)

**1. Variational setup and constant-mode reduction (Lemmas 1–2).**
Verified. For Case (A), $\widehat{K}_0(\xi)=4\kappa^3/(\kappa^2+\xi^2)^2$ and $a_k=2\kappa^3/(\pi(\kappa^2+k^2)^2)$ match the RKHS norm with exact $2\pi$ factors. Weak Euler–Lagrange equations and $C^2(\mathbb{T})$ regularity hold across all cases (using mean-zero interval-localized variations in (B2) and Vandermonde/singular-measure uniqueness for PD). Lemma 2's sine-Poincaré bound, integration against $\frac{1}{2}(x-x_i)(x_{i+1}-x)$ (factor $1/120$), and $H^2(\mathbb{T})$-admissible quartic bubble test function (giving $C_\psi\le 720/\sum h_i^5$) are all exact.

**2. Spacings and isolation event (Lemma 3).**
Verified. Starting the cyclic ordering at a uniformly chosen sample point avoids size-biasing and yields $(h_1,\dots,h_n)\stackrel{d}{=}(2\pi/S_n)(E_1,\dots,E_n)$, with independent $i^*\sim\mathrm{Unif}\{1,\dots,n\}$, $E_{i^*}\sim\mathrm{Exp}(n)$, and $(\tilde{E}_j)_{j\neq i^*}$ i.i.d. $\mathrm{Exp}(1)$. For $n\ge 3$, $i^*\pm 1\pmod n$ are distinct from $i^*$ and each other. All probability bounds check out:
- $\mathbb{P}((\mathcal{E}')^c)\le 4/n+1/8\le 1/4$ ($n\ge 32$);
- $\mathbb{P}(\mathcal{E}_{\mathrm{up}}^c)\le 1/8 + 4/n + 1/n + (10!-120^2)/(3600n)=1/8+1009/n$;
- $\mathbb{P}((\mathcal{E}_{\mathrm{low}}^0)^c)\le e^{-4}+2(1-e^{-0.01})+\mathrm{erf}(1/4)+4/n\le 0.3146+4/n$, so $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^0)\ge 0.68$ for $n\ge 1600$;
- $\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge (0.835-1009/n)(0.70)-2/n\ge 0.58$ for $n\ge 158000$.
On $\mathcal{E}_{\mathrm{low}}^0$ with $n\ge 1600$, $h_1\le 16\pi/n^2\le L:=\pi/(100n)\le h_2\wedge h_n$ and $|\Delta_1|\ge n^2/(32\pi)$.

**3. Jet lower bound and inverse inequality (Lemmas 4–7).**
Verified. Lemma 4's polynomial identity ($1/2$, $-1/12$) and Matérn coefficients $A(t)\in(0,1/2]$, $B(t)\in[-1/12,0)$ are exact (checked via $f_{\mathrm{odd}}$ in Lemma 12 and positive series/derivatives). Lemma 5's exact inverse constants ($20\sqrt{3}, 72\sqrt{5}, 40\sqrt{3}, 252\sqrt{5}$) match orthonormal Legendre calculations, and the analytic basis $\Phi_0,\dots,\Phi_3$ on $[-1,1]$ cleanly prevents $\kappa\to 0$ collapse, giving continuous positive-definite $G(z)$ and bounded inverse constants for $z=\kappa L/2\in[0,1]$. Lemma 6 combines $C^2$ matching with disjoint adjacent subintervals of length $L$ ($n\ge 3$) to yield $(C')^2=240(4+\sqrt{15})$ in (B3), and Lemma 7's arithmetic $c=1/(2.048\cdot 10^9\cdot 240(4+\sqrt{15}))\approx 2.584\cdot 10^{-13}$ is exact. (In the unused Remark of §3, $1/1.536\cdot 10^{-12}$ is $6.51041\overline{6}\cdot 10^{-13}$, missing the digit `1`.)

**4. Upper-bound slope systems and risk estimates (Lemmas 8–12).**
- **Cubics (Lemmas 8–10):** Exact. $\|F\|_\infty=1/2$, $K_{ij}\le 2^{1-d(i,j)}$, $\sum_j K_{ij}\le 2$, index-shift factor $6$, constant $72/(35\pi)$, and $\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n(f_0)]\le \frac{284}{35}+\frac{27648}{35}n\le 799n$ ($n\ge 1$) yield $\mathbb{P}(R_n(f_0)>3196n)\le 1/2$ (strictly $<1/2$) for $n\ge 32$.
- **Cases (B1)–(B2) (Lemma 11):** Core argument is sound, but has one parenthetical arithmetic slip:
  > *"using $\sum_i h_i^2\le 4\pi^2$ for the diagonal terms, one may take the absolute bound $M_2\le(81/4)\cdot 3\cdot 6144\pi^2+4\pi^2$."*

  The prefactor $(81/4)\cdot 3=243/4$ multiplies the diagonal sum $\sum_k h_k^2\le 4\pi^2$ as well, so the final term should be $+243\pi^2$, not $+4\pi^2$. Because $M_2$ remains finite and $n$-independent, Lemma 11's conclusion is unaffected.
- **Case (A) (Lemma 12):** Slope system $(I+F^{(A)})s=w^{(A)}$, $0<(q-p)/(q+p)<1/2$, and all coefficient bounds ($\max(4/h,2\kappa)<q+p\le 5/h+10\kappa$, $\alpha\le 14/h^2+13\kappa^2$, $\beta<\kappa^2$) are exact. Minor compression: Step 2 ($z\in(0,1]$) cites compactness of $G(z)$ and pointwise invertibility of the two-endpoint map without explicitly stating that the endpoint matrix in the $\Phi_0,\dots,\Phi_3$ basis is continuous on $[0,1]$ (true by analyticity), and Step 3 displays $m_i^3$ instead of $(m_{i-1}^3+m_i^3)$ before clarifying in the next sentence. Step 3's $\mathcal{E}'$-truncated expectation properly gives $O(n)$.

**5. Sufficiency for median and quantiles in $[\delta,1-\delta]$ (§6).**
A *merely positive-probability* event ($p>0$) is **not** enough for a median or quantile. One requires probability $>1/2$ (lower bound) and failure probability $<1/2$ (upper bound) for the median, and $>1-q$ (resp. $<1-q$) for a $q$-quantile. Appendix B avoids this pitfall:
- **Median:** $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^0)\ge 0.68>1/2$ forces every median $\ge cn$, and strictness $\mathbb{P}(R_n>Cn)<1/2$ (plus conditional positive-definiteness of the Gaussian quadratic form giving a density on $(0,\infty)$ and a unique median) forces $\mathrm{Median}(R_n)\le Cn$.
- **Quantiles $q\in[\delta,1-\delta]$:** Using $\mathcal{E}_{\mathrm{low}}^0$ avoids the fixed $1-e^{-1/8}$ tail of $E_{\min}\ge 1/(8n)$. Adjusting thresholds in $\mathcal{E}_{\mathrm{low}}^0$ (e.g., $E_{i^*}\le \log(8/\delta)/n$, $E_{i^*\pm 1}\ge \delta/16$, $|\Delta y|\ge \sqrt{\pi}\delta/8$, $S_n\in[n/2,2n]$) yields $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^0)\ge 1-\delta/2>1-q$ once $n\ge N_0(\delta,\kappa)$ ensures $h_1\le L$ and $\kappa L/2\le 1$. For the upper bound, choosing $E_{\min}\ge\eta(\delta)/n$ with $\eta=\Theta(\delta)$ budgets failure probability $<3\delta/4+O(1/n)<\delta\le 1-q$ at threshold $C(\delta)n$ ($C(\delta)=\Theta(\delta^{-2})$), though §6 presents this as a brief prose recipe without writing out the explicit threshold choices or verifying that the (B2) remainder $O(\delta^{-2}(\log n)^4)$ is absorbed into $C(\delta)n$ for $n\ge N_0(\delta)$. (Minor text typos in §0 and §7 duplicate/omit words around "the frozen exact-arithmetic designs.")

---

APP A (ALIASING): INCORRECT
APP B (MEDIAN LAW): PROVED-WITH-MINOR-GAPS
MINIMAL FIXES:
- App A: Explicitly define $S_\alpha(t)=\sum_{m\in\mathbb{Z}}|t+m|^{-\alpha}$ and $E(\alpha)=\int_0^1 S_{2\alpha}(t)/S_\alpha(t)^2\,dt$ (and replace "quadratic spline" with "$C^0$ piecewise quadratic").
- App A: Replace the false bound $S_{2\alpha}(t)\le S_\alpha(t)\sup_t S_\alpha(t)$ with $S_{2\alpha}(t)\le S_\alpha(t)^2$ (positivity of terms), yielding $0<S_{2\alpha}(t)/S_\alpha(t)^2\le 1$ and $E(\alpha)\le 1$.
- App A: State that as $\alpha\to\infty$, $S_{2\alpha}(t)/S_\alpha(t)^2\to 1$ for every $t\in(0,1)\setminus\{1/2\}$ (a.e.), since $m=0$ dominates alone on $(0,1/2)$ and $m=-1$ dominates alone on $(1/2,1)$ (whereas at $t=1/2$ the limit is $1/2$), and apply DCT with the majorant $1\in L^1(0,1)$.
- App B: In Lemma 11's parenthetical formula for $M_2$, change $+4\pi^2$ to $+243\pi^2$.
- App B: In Lemma 12 Step 2 ($z\in(0,1]$), explicitly note continuity of the $4\times 4$ endpoint-evaluation matrix in the $\Phi_0,\dots,\Phi_3$ basis on $[0,1]$, and write $(m_{i-1}^3+m_i^3)$ in Step 3's first display.
- App B: In §6, write out the explicit $\delta$-dependent thresholds for $\mathcal{E}_{\mathrm{low}}^0$, verify $h_1\le L$ for $n\ge N_0(\delta)$, and note absorption of the (B2) $O(\delta^{-2}(\log n)^4)$ term into $C(\delta)n$ for $n\ge N_0(\delta)$.
- App B: Fix the duplicated/missing words in §0 and §7 and the missing digit in $6.51041\overline{6}\cdot 10^{-13}$ in the §3 Remark.
