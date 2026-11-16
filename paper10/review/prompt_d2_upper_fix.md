You are a research mathematician writing a correct d=2 upper bound. Do not browse the web. Do not invent citations or numbers. You previously (in a separate session) refereed a claimed proof that Median(R_n) ≤ C log n for the periodised Matérn ν=3/2 interpolant of i.i.d. N(0,1) labels at i.i.d. uniform points on T^2=[0,2π)^2, with R_n=(2π)^{-2}∫ f^2. You found the lower bound essentially repairable, but the upper bound INCORRECT because of a divergent cutoff estimate in Lemma 2.5.

The failing claim was: integrating W_κ(x-y) |η(x)^2−η(y)^2| over y gives ≤ C/R_k. At a point where ∇(η^2)≠0, the integrand has a first-order cutoff difference and W_κ(z)≍|z|^{-3}; in two dimensions the absolute integral contains (1/R_k)∫_0^ε dr/r = ∞. The assertion that the difference vanishes unless one point lies in the transition annulus is also false.

A possible repair, which you suggested, is to keep cancellation through an identity such as
  (a-b)(α^2 a − β^2 b) = (α a − β b)^2 − ab(α−β)^2
so that the squared cutoff difference is integrable, and then actually prove the resulting localization, including the core interaction and the passage from exterior Au control to exterior D^2 u control. “Via the same commutator bound” is not enough.

Setting. X_i i.i.d. uniform on T^2, y_i i.i.d. N(0,1) independent of X. f is the ridgeless interpolant for the 2π-periodised Matérn kernel of order ν=3/2 at fixed κ>0 (RKHS equivalent to H^{5/2}(T^2); Fourier weights ∝ (κ^2+|k|^2)^{-5/2}). The existing lower-bound strategy (not your present job to redo, but you may use it as context) produces c log n ≤ Median(R_n) up to minor bookkeeping, by summing isolated close pairs over scales n^{-1} ≲ h ≲ n^{-1/2}. For the upper bound, the intended route was a Lagrange-function / kernel-energy comparison, then Hölder and ∫ dh/h, then Markov: P(R_n > 4 C_up log n) ≤ 0.01 + 1/4 < 1/2.

Your task: write a complete, correct proof of Median(R_n) ≤ C log n (constants may depend on κ only), OR, if a complete upper bound is not in reach, write the repaired Lemma 2.5 (or a replacement lemma) as far as you can and state precisely the remaining gap in one sentence. Do not claim a numerical slope. Do not rely on the inconclusive D2CLEAN experiment.

Give the theorem statement first. Keep the argument self-contained enough that a referee can check it without the earlier Hydrogen writeup, but you may quote standard Sobolev/RKHS facts with a sketch. End with:

D2 UPPER: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCOMPLETE
REMAINING GAP: none / one sentence
MOST PROMISING REPAIR: one paragraph.

The failed Lemma 2.5 and the failed upper-bound writeup follow, for reference (do not repeat the false estimate).

----- FAILED TEXT STARTS -----
**Lemma 2.5 (Dyadic Caccioppoli localization of $\psi_i$).** *Set $u := \psi_i$. There exists a constant $C < \infty$ (depending only on $\kappa$) such that*
$$\|u\|_{L^2(T^2)}^2 \le C L^5 \left(M_i^{(S)}\right)^3 \|u\|_{\mathcal{H}_\kappa}^2.$$

*Proof.* Write $M_i := M_i^{(S)}$. Let $K_i := \lceil 2\log_2(2+M_i) + C_3 \rceil$ with $C_3$ chosen so that $r_k \le R_k / 8$ for all $k \ge K_i$.
1. *Inner scales ($0 \le k \le K_i + 2$)*: By Lemma 2.4 on covering squares inside $\tilde{A}_k$ (bounded overlap) and Lemma 2.1(1),
   $$\sum_{k=0}^{K_i+2} \|u\|_{L^2(A_k)}^2 \le C \sum_{k=0}^{K_i+2} r_k^5 [D^2 u]_{H^{1/2}(\tilde{A}_k)}^2 \le C' L^5 (K_i + 3)(K_i + 2 + M_i)^{5/2} \|u\|_{\mathcal{H}_\kappa}^2 \le C'' L^5 M_i^3 \|u\|_{\mathcal{H}_\kappa}^2.$$
2. *Outer scales ($k \ge K_i$ with $R_k \le \pi/8$)*: Let $\eta(x) = \chi(|x-X_i|_T / R_k)$ where $\chi \equiv 0$ on $[0,1]$, $\chi \equiv 1$ on $[2,\infty)$, and $0 \le \chi \le 1$. Because $\eta(X_i)=0$ and $u(X_j)=0$ for all $j \neq i$, the function $v := \eta^2 u \in H^{5/2}(T^2)$ vanishes at all $X_1,\dots,X_n$. By minimality of $u = \psi_i$, $\langle u, v \rangle_{\mathcal{H}_\kappa} = 0$. Write $A(\eta^2 u) = \eta^2 Au - K_\eta[u]$, where $K_\eta[u] := 2\nabla(\eta^2)\cdot\nabla u + (\Delta\eta^2)u$ is supported in $\Omega_{R_k} := B(X_i, 2R_k)\setminus B(X_i,R_k)$.

   Applying the algebraic identity $(a-b)(\alpha^2 a - \beta^2 b) = \frac{\alpha^2+\beta^2}{2}(a-b)^2 + \frac{\alpha^2-\beta^2}{2}(a^2-b^2)$ to $a = A u(x)$, $b = A u(y)$, $\alpha = \eta(x)$, $\beta = \eta(y)$, the nonnegative diagonal terms on $E_{2R_k} := T^2 \setminus B(X_i, 2R_k)$ yield
   $$\kappa \|A u\|_{L^2(E_{2R_k})}^2 + \frac{1}{2} \iint_{E_{2R_k}\times E_{2R_k}} W_\kappa(x-y)(Au(x)-Au(y))^2\,dx\,dy \le |\mathrm{I}| + |\mathrm{II}_a| + |\mathrm{II}_b|,$$
   where:
   - **Term $\mathrm{I}$** (commutator $K_\eta[u]$): By Cauchy-Schwarz in the $\mathcal{H}_\kappa$ inner product, $|\mathrm{I}| \le C \|u\|_{\mathcal{H}_\kappa} (\|K_\eta[u]\|_{L^2} + \|K_\eta[u]\|_{H^{1/2}(T^2)})$. Using $|\nabla \eta^2| \le C/R_k$, $|\Delta \eta^2| \le C/R_k^2$, Lemma 2.4 on $\Omega_{R_k}$ (with fill distance $\le r_k$), and $L^2$–$H^1$ interpolation $\|w\|_{H^{1/2}} \le \|w\|_{L^2}^{1/2}\|w\|_{H^1}^{1/2}$,
     $$\|K_\eta[u]\|_{L^2} \le C \frac{r_k^{3/2}}{R_k} \|u\|_{\mathcal{H}_\kappa}, \qquad \|K_\eta[u]\|_{H^1} \le C \frac{r_k^{1/2}}{R_k} \|u\|_{\mathcal{H}_\kappa} \implies |\mathrm{I}| \le C \frac{r_k}{R_k} \|u\|_{\mathcal{H}_\kappa}^2.$$
   - **Term $\mathrm{II}_a$** (cross terms outside $B(X_i, R_k/2)$): Set $\zeta \in C_c^\infty(B(X_i, 3R_k/4))$ with $\zeta \equiv 1$ on $B(X_i, R_k/2)$. Splitting $1 = \zeta + (1-\zeta)$, on the region where neither $x$ nor $y$ is in $\mathrm{supp}(\zeta)$ (wait: both lie in $T^2\setminus B(X_i, R_k/2)$), $|\eta(x)^2-\eta(y)^2| \le C \min(1,|x-y|_T/R_k)$ and vanishes unless one point is in $\Omega_{R_k}$. Integrating $W_\kappa(x-y)|\eta(x)^2-\eta(y)^2|$ over $y$ gives $\le C/R_k$ for $x \in A_{k-1}\cup A_k \cup A_{k+1}$ and $\le C R_k^2 / R_j^3$ for $x \in A_j$ ($j \ge k+2$). Applying Lemma 2.4 to $\|A u\|_{L^2(A_j)}^2 \le C r_j [D^2 u]_{H^{1/2}(\tilde{A}_j)}^2 \le C L\sqrt{j+M_i}\,\|u\|_{\mathcal{H}_\kappa}^2$ and summing geometrically over $j \ge k-1$ gives
     $$|\mathrm{II}_a| \le C \sum_{j=k-1}^{k+1} \frac{r_j}{R_k} \|u\|_{\mathcal{H}_\kappa}^2 + C \sum_{j\ge k+2} \frac{R_k^2}{R_j^3} r_j \|u\|_{\mathcal{H}_\kappa}^2 \le C' \frac{r_k}{R_k} \|u\|_{\mathcal{H}_\kappa}^2.$$
   - **Term $\mathrm{II}_b$** (core interaction $y \in B(X_i, 3R_k/4)$, $x \in E_{R_k}$): Here $\eta(y)=0$, so the $\eta(x)^2 (Au(x))^2$ piece is nonnegative on the LHS, leaving only $-\int_{E_{R_k}} \int_{B(X_i, 3R_k/4)} W_\kappa(x-y)\eta(x)^2\zeta(y) Au(x) Au(y)\,dy\,dx$. Integrating $A_y = -\Delta_y + \kappa^2$ by parts onto $W_\kappa(x-y)\zeta(y)$ (zero boundary terms since $\zeta \in C_c^\infty(B(X_i,3R_k/4))$) yields $|(-\Delta_y+\kappa^2)[W_\kappa(x-y)\zeta(y)]| \le C R_j^{-5}$ on $B(X_i,R_k/2)$ (and $\le C R_k^{-2} R_j^{-3}$ on the collar $R_k/2 \le |y-X_i|_T \le 3R_k/4$) for $x \in A_j$ ($j \ge k$). Using Cauchy-Schwarz on $A_j$ and Lemma 2.4 on $B(X_i, R_k)$ ($\|u\|_{L^2(B(X_i,R_k))} \le C r_k^{5/2}\|u\|_{\mathcal{H}_\kappa}$), we obtain $|\mathrm{II}_b| \le C (r_k/R_k)^3 \|u\|_{\mathcal{H}_\kappa}^2 \le C (r_k/R_k)\|u\|_{\mathcal{H}_\kappa}^2$.

   Combining these bounds, $\|A u\|_{L^2(E_{2R_k})}^2 + [A u]_{H^{1/2}(E_{2R_k})}^2 \le C \frac{r_k}{R_k} \|u\|_{\mathcal{H}_\kappa}^2$. Taking a smooth cutoff $\tilde{\eta} \equiv 1$ on $E_{3R_k}$ and $\tilde{\eta} \equiv 0$ on $B(X_i,2R_k)$, we have $A(\tilde{\eta} u) = \tilde{\eta} A u - K_{\tilde{\eta}^{1/2}}[u]$, and computing $[D^2 u]_{H^{1/2}(E_{3R_k})}^2 \le C \|\tilde{\eta} u\|_{\mathcal{H}_\kappa}^2 \le C' \|A(\tilde{\eta}u)\|_{H^{1/2}(T^2)}^2$ via the same commutator bound gives
   $$[D^2 u]_{H^{1/2}(E_{3R_k})}^2 \le C \frac{r_k}{R_k} \|u\|_{\mathcal{H}_\kappa}^2 = C' \frac{\sqrt{k+M_i}}{2^k} \|u\|_{\mathcal{H}_\kappa}^2.$$
   Applying Lemma 2.4 to $A_{k+3} \subset E_{3R_k}$ (since $\tilde{A}_{k+3}$ lies in $E_{3R_k}$) and summing over all $k \ge K_i$ gives
   $$\sum_{k \ge K_i} \|u\|_{L^2(A_{k+3})}^2 \le C L^5 \sum_{k=0}^\infty \frac{(k+M_i)^3}{2^k} \|u\|_{\mathcal{H}_\kappa}^2 \le C' L^5 M_i^3 \|u\|_{\mathcal{H}_\kappa}^2.$$
   Adding the inner and outer sums proves $\|u\|_{L^2(T^2)}^2 \le C L^5 M_i^3 \|u\|_{\mathcal{H}_\kappa}^2$. $\square$

*Proof of the upper bound in Theorem 2.* Fix $\delta = \frac{1}{2}$, so $\mathbb{P}(h_{\min} < \delta/n) < 0.01$. Decompose $\sum_{i=1}^n \|\psi_i\|_{L^2(T^2)}^2 \mathbf{1}_{\{h_{\min}\ge \delta/n\}}$ using Lemma 2.2 and Lemma 2.5:
1. Non-5-isolated points with $R_i = \ell$: contribute $\le C \sum_{i=1}^n L^5 (M_i^{(\emptyset)})^3 \ell^{-3} = C n^{-1} \sum_{i=1}^n (M_i^{(\emptyset)})^3$, whose expectation is $O(1)$.
2. Non-5-isolated points with $r_i^{(1)} \le \ell/5$ (hence $r_i^{(2)} < 6 r_i^{(1)}$): bound by summing over fixed ordered triples $(i,b,c)$ with $S = \{1,\dots,n\}\setminus\{i,b,c\}$:
   $$\mathbb{E}\!\left[\sum_{i,b,c \text{ distinct}} C L^5 (M_i^{(S)})^3 h_{ib}^{-3} \mathbf{1}_{\{h_{ib}\le \ell/5,\, h_{ic}<6h_{ib}\}}\right] \le C n^{-5/2} \cdot n^3 \int_0^{\ell/5} r^{-3} \frac{2\pi r\,dr}{4\pi^2} \frac{\pi(6r)^2}{4\pi^2} \mathbb{E}\!\left[(M_i^{(S)})^3 \mid X_i,X_b,X_c\right] = O(1).$$
3. 5-isolated pairs: bound by summing over fixed ordered pairs $(i,b)$ with $S = \{1,\dots,n\}\setminus\{i,b\}$:
   $$C L^5 \sum_{i \neq b} \mathbb{E}\!\left[ (M_i^{(S)})^3 h_{ib}^{-2} R_{ib}^{-1} \mathbf{1}_{\{h_{ib}\in[\delta/n, \ell/5],\, R_{ib} \ge 5 h_{ib}\}} \right].$$
   Conditioned on $(X_i, X_b)$, $\mathbb{E}[(M_i^{(S)})^9 \mid X_i, X_b] \le C$ and $\mathbb{E}[R_{ib}^{-3/2}\mathbf{1}_{R_{ib}\ge 5h_{ib}} \mid X_i, X_b] \le \ell^{-3/2} + \int_{5h_{ib}}^\ell r^{-3/2} \frac{n r}{\pi} e^{-c_0 n r^2}\,dr \le C n^{3/4}$. By Hölder's inequality with exponents $(3, 3/2)$,
   $$\mathbb{E}\!\left[(M_i^{(S)})^3 R_{ib}^{-1}\mathbf{1}_{R_{ib}\ge 5h_{ib}} \,\middle|\, X_i,X_b\right] \le \left(\mathbb{E}[(M_i^{(S)})^9 \mid X_i,X_b]\right)^{1/3} \left(\mathbb{E}[R_{ib}^{-3/2}\mathbf{1}_{R_{ib}\ge 5h_{ib}} \mid X_i,X_b]\right)^{2/3} \le C n^{1/2}.$$
   Multiplying by $L^5 = n^{-5/2}$ and integrating over $h_{ib} \in [\delta/n, \ell/5]$ across $n(n-1)$ pairs yields
   $$\mathbb{E}\!\left[R_n \mathbf{1}_{\{h_{\min}\ge \delta/n\}}\right] \le C + C' n^2 \cdot n^{-5/2} \cdot n^{1/2} \int_{\delta/n}^{\ell/5} \frac{dh}{h} \le C_{\mathrm{up}} \log n.$$
By Markov's inequality, $\mathbb{P}(R_n > 4 C_{\mathrm{up}} \log n) \le 0.01 + \frac{1}{4} = 0.26 < \frac{1}{2}$, so $\mathrm{Median}(R_n) \le 4 C_{\mathrm{up}} \log n$. $\square$


----- FAILED TEXT ENDS -----

