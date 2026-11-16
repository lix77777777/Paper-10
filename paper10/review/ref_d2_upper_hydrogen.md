**Executive Summary**
The revised proof successfully repairs the previous divergence: keeping $(\eta(x)-\eta(y))^2$ in the exact identity (15) renders the remainder $O(d(x,y)^{-1})$, which is integrable in $\mathbb T^2$.
Both the noncore estimate (17)–(19) (including in the transition annulus) and the separated core integration-by-parts estimate (20)–(22) are analytically sound.
Controlling $\|\eta Au\|_{\mathcal B}$ globally in $H^{1/2}(\mathbb T^2)$ makes the single-cutoff passage $A(\eta u)=\eta Au-K_1$ to $\mathcal E(\eta u)$ in (24) completely rigorous.
The fill-parameter tail bound (5)–(6), competitor energies (27), and Class I/II/III expectation bounds (28)–(35) hold as stated, with Hölder in (33) and the $\int dh/h$ integral in (34) verified.
The only remaining issues are minor self-containment and parameter-bookkeeping gaps: $R_n$ is never explicitly defined, (3) is given only as a sketch, and smallness constraints linking (3), (5), and (9) are left implicit.

---

### Detailed Assessment of Points 1–7

**1. Identity (15) and absolute integrability.**
Since $u\in H^{5/2}(\mathbb T^2)$ and $\eta\in C^\infty(\mathbb T^2)$, we have $a=Au\in H^{1/2}(\mathbb T^2)$, $\eta a\in H^{1/2}$, and $\eta^2 a\in H^{1/2}$. Because $\eta^2 u$ vanishes at all $X_1,\dots,X_n$, minimality gives $\mathcal B(a,\eta^2 a)=\mathcal B(a,K_2)$. The $\kappa\int \eta^2 a^2$ terms in $\mathcal B(a,\eta^2 a)$ and $\|\eta a\|_{\mathcal B}^2$ cancel identically. In (1), $(v(x)-v(y))(w(x)-w(y))W_\kappa(x-y)\in L^1(\mathbb T^2\times\mathbb T^2)$ for all $v,w\in H^{1/2}$ by Cauchy–Schwarz. Thus both $(a(x)-a(y))(\eta(x)^2 a(x)-\eta(y)^2 a(y))W_\kappa(x-y)$ and $(\eta(x)a(x)-\eta(y)a(y))^2 W_\kappa(x-y)$ are absolutely integrable, so their difference $W_\kappa(x-y)a(x)a(y)(\eta(x)-\eta(y))^2$ is in $L^1(\mathbb T^2\times\mathbb T^2)$ directly (indeed $W_\kappa(x-y)(\eta(x)-\eta(y))^2 \le C_{\kappa,R} d(x,y)^{-1}$ and $a\in L^2$). Identity (15) and bound (16) are exact.

**2. Noncore bound (17)–(19).**
On $\operatorname{supp}\zeta\subset B(z,3R/4)$, $\eta=0$, so $\zeta(x)\zeta(y)(\eta(x)-\eta(y))^2\equiv 0$ and the splitting cleanly yields one noncore term on $\{d(x,z)\ge R/2\}\times\{d(y,z)\ge R/2\}$ and two equal core terms. Globally on $\mathbb T^2$, including the transition annulus $R\le d(x,z)\le 2R$, $|\eta(x)-\eta(y)|\le C R^{-1}d(x,y)$ and (2) yield a near-diagonal integral bounded by $C R^{-2}\int_0^R t^{-3}t^2\cdot t\,dt = C/R$, while $\{d(x,y)\ge R\}$ gives $\le C\int_R^D t^{-3}t\,dt \le C/R$, proving (17). For $d(x,z)\ge 4R$, $\eta(x)=1$ restricts $y$ to $B(z,2R)$ where $d(x,y)\ge \frac12 d(x,z)$, proving (18). Decomposing $\{d(x,z)\ge R/2\}$ into $A_j$ ($j\ge k-1$) and applying (12) (valid since every positive-measure $A_j$ has $R_j<D$, and $k-1\ge K-1$) gives (19). (Minor notation note: $|\eta|,|\zeta|\le C_0$ or $0\le \eta,\zeta\le 1$ is implicitly used.)

**3. Core interaction (20)–(22).**
For $d(x,z)\ge R$ and $y\in\operatorname{supp}\zeta\subset B(z,3R/4)$, $d(x,y)\ge R/4>0$, so $y\mapsto W_\kappa(x-y)\zeta(y)$ is $C^\infty(\mathbb T^2)$. Since $u\in H^{5/2}\subset H^2$ and $\mathbb T^2$ has no boundary, self-adjointness of $A=\kappa^2-\Delta$ validates (20) with no boundary term. On $A_j$ ($j\ge k$), $d(x,y)\ge R_j - 3R/4\ge R_j/4$. Expanding $A_y(W_\kappa(x-y)\zeta(y))$ and using (2) for $|\alpha|\le 2$ plus $R\le R_j\le D$ bounds all four terms ($\kappa^2 W_\kappa\zeta$, $\Delta_y W_\kappa\zeta$, $2\nabla_y W_\kappa\cdot\nabla\zeta$, $W_\kappa\Delta\zeta$) by $C R^{-2} R_j^{-3}$, proving (21). Cauchy–Schwarz with $|B(z,3R/4)|\le CR^2$, $|A_j|\le CR_j^2$, (11), and (12) yields the $L^1$ estimates and the convergent sum (22).

**4. Passage to $\mathcal E(\eta u)$ without a second cutoff.**
Because $\|\eta Au\|_{\mathcal B}$ controls the *global* $H^{1/2}(\mathbb T^2)$ norm of $\eta Au$ (rather than a local $L^2$ norm) and $\mathcal E(v)=\|Av\|_{\mathcal B}^2$, the exact identity $A(\eta u)=\eta Au-K_1$ together with triangle inequality in $\|\cdot\|_{\mathcal B}$, (14), (23), and $r/R\le\varepsilon\le 1$ directly gives (24). Outside $B(z,2R)$, $\eta=1$, so at $k=j-3$ ($j\ge K+3$), $2R_k=R_j/4<R_j/2$ gives $\eta_{j-3}\equiv 1$ on $U_j$ in (26).

**5. Local zeros, fill parameter (3)–(7), and (25).**
Bounds (5)–(6) hold via the grid union bound (for $h\le D$, $h/2\le D/2<\pi$ lies within the injectivity radius, so area is $\ge ch^2$). However, there are minor gaps here:
- *(3) is only sketched*: `"Here is a proof sketch sufficient to specify the version being used."` The mechanism (quadratic approximation via fractional/ordinary Poincaré, $H^2\hookrightarrow L^\infty$, and stability of a 6-point unisolvent array under $a^{-1}$-density) is sound, but $[D^2 v]_{H^{1/2}(U)}$ on $\mathbb T^2$ is never defined when $U$ (e.g., $B(z,R_{K+3})$ or $U_j$ for $3R_j\ge\pi$) exceeds a single chart; torus distance $d(x,y)$ works and agrees with Euclidean distance on small squares.
- *Implicit parameter constraints*: `"Fix a sufficiently large constant \(b\), incorporating the enlargement needed in (3)"` and `"All sampling neighbourhoods fit inside the regions where (5) supplies the required zeros."` To justify (11) and (13) from (3) and (9) when $R_j<D$, one must explicitly specify $b\ge a_{\text{fill}}$ (with $a$ overloaded between (3) and (5)) and $\varepsilon < \min(h_0/D, 1/(2c_0))$ so that $r_j < h_0$ and $(A_j)_{c_0 r_j}\subset U_j\subset B(z,8R_j)$.
- *Inner ball (25)*: Works both when $r_{K+3}<h_0$ (via (3), since $c_0 r_{K+3}\le c_0\varepsilon R_{K+3}\le 7R_{K+3}$) and when $r_{K+3}\ge h_0$ (via $\|u\|_2^2\le \kappa^{-5}\mathcal E(u)\le C_\kappa h_0^{-5} r_{K+3}^5\mathcal E(u)$).

**6. Competitor energies (27) and expectations (28)–(35).**
For $n\ge 6$, $R_i\le L=n^{-1/2}<\pi$, so all bumps sit inside Euclidean charts; $g(x)=\chi(x/R_i)(1-e\cdot x/h_i)$ vanishes at $X_b$ and outside $B(X_i,R_i)$, and $\mathcal E(g_t)\le C\|g_t\|_{H^2}\|g_t\|_{H^3}$ gives (27). Bounds (28)–(30) are exact (conditional on a.s. distinct points so $h_i>0$ and $(b,c)$ exist). For Class III, $|J|=n-2\ge n/2$ yields (31), $R_{ib}^{-p}=L^{-p}+p\int_0^L t^{-p-1}\mathbf 1_{\{R_{ib}<t\}}dt$ with $p=3/2$ gives $O(n^{3/4})$ in (32), and Hölder with exponents $(3,3/2)$ validly gives (33) without assuming independence. Summing over ordered $(i,b)$ on $G$ cancels $L^5 n^2 n^{1/2}=1$ and yields $\int_{\delta/n}^{L/8} dh/h\le C\log n$ in (34). One self-containment omission: **$R_n$ is never defined in the writeup** (only $\mathbb E_y[R_n\mid X]=(2\pi)^{-2}\sum_i\|\psi_i\|_2^2$ appears in (35); Markov's inequality also requires $R_n\ge 0$, which holds for $R_n=(2\pi)^{-2}\|f\|_2^2$).

**7. Hidden absolute-value divergences.**
None. Absolute values are only taken inside $q_\eta(x)$ (with $(\eta(x)-\eta(y))^2$) and after integration by parts on the separated core region $d(x,y)\ge R/4$.

---

D2 UPPER: PROVED-WITH-MINOR-GAPS
LOCALIZATION LEMMA (8): PROVED-WITH-MINOR-GAPS
COMPETITOR AND EXPECTATION: PROVED-WITH-MINOR-GAPS
OVERALL: Almost, but not quite as a strictly self-contained proof. The minimal changes needed are: (i) explicitly define $R_n := (2\pi)^{-2}\|f\|_2^2$ (hence $R_n\ge 0$ for Markov); (ii) state the torus-distance definition of $[D^2 v]_{H^{1/2}(U)}$ in (3)–(4) and replace the sketch of (3) by a short explicit proof (or precise citation); (iii) specify $b\ge a_{\text{fill}}$ (disambiguating $a$ in (3) vs. (5), and $R_i$ in (27) vs. $R_k$) and $\varepsilon<\min(h_0/D,1/(2c_0))$ in (9) so $r_j<h_0$ and $(A_j)_{c_0 r_j}\subset U_j$; and (iv) note almost-sure distinctness of $X_1,\dots,X_n$ and $0\le\eta,\zeta\le 1$.
