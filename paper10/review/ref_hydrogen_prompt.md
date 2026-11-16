You are a hostile but fair COLT/ICML referee, expert in approximation theory, cubic / exponential splines, and high-dimensional probability. Do NOT browse the web. Do NOT use tools. Do not invent citations. Your only job is to find errors, unjustified steps, or gaps in the proof below of the two-sided median law

  c n  ≤  Median(R_n)  ≤  C n

for ridgeless interpolants of iid N(0,1) labels at iid uniform points on the circle T=R/2πZ, for (A) periodised Matérn ν=3/2 and (B) periodic H² / cubic-spline kernels.

Be specific: quote the step, say why it fails or is incomplete, and whether the gap is fatal or fixable. Also list steps you checked and believe are correct. At the end give a verdict:

LOWER BOUND: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
UPPER BOUND: same scale
CASE A (Matérn) transfer: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
OVERALL: would you accept this as a complete proof in an appendix?

Pay particular attention to:
1. Lemma 3: for cubics, F has row sum exactly 1/2, not strictly less. Does the Neumann / exponential-decay bound still hold as written (K_{i,j}≤2^{1-d(i,j)}, ||s||_∞≤2||w||_∞)?
2. The 2×2 close-pair reduction in §6, especially the claim that leftover terms are O(n √log n) while |Δ_1|≳ n², and that s_2=Δ_1(1+o(1)). Check the O(1/n) coefficients multiplying s_2 itself (a relative error in the 2×2 matrix).
3. Lemma 4 completing-the-square lower bound (1/480) h_i³ s_i² − h_i(y_i²+y_{i+1}²). Is this valid for all real s_{i+1}?
4. Lemma 5 (Matérn L² bounds): inequalities for ψ_2, ψ_4, especially the z≥1 case and the Taylor lower bound m³/48000. Flag any unjustified estimate.
5. Lemma 3(2) formulas for p,q,α,β and w^{(A)}, and the §6 Case A expansions α_1=12/h_1²(1+O(h_1²)), w^{(A)}=3/2 Δ_1(1+O_κ(1/n)), F_{1,2}^{(A)}=1/2−O_κ(1/n).
6. Upper bound §5: the bound E[1_{E'} h_a³/h_b²]≤192π, the use of independence of E_a,E_b in the presence of the event E' (which depends on all E_i and on S_n), and the count Σ_{a≠b} 2^{-d(a,b)}≤2n.
7. Lemma 6 spacing facts, especially (2) (memoryless / argmin independence) and the numerical failure-probability budget for E_low (≥0.58).
8. Lemma 1–2: Fourier coefficients / Parseval for Matérn; constant-mode reduction and the h_max^4 bounds; positive-definiteness when c_0=0.
9. Any place where O(·) or O_κ(·) is claimed uniformly on E_low or E_up, including constants depending on κ only.

Write ≤ 1500 words. Start with a 5-line executive summary.

----- PROOF STARTS -----
### Main Result

We prove the full two-sided median law for all large $n$, for both Kernel (A) (at any fixed $\kappa > 0$) and Kernel (B) (under all standard conventions for the $k=0$ Fourier mode).

**Theorem (Two-sided median law).** Let $\mathbb{T} = \mathbb{R}/2\pi\mathbb{Z}$, let $X_1,\dots,X_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Unif}(\mathbb{T})$ ($n \ge 3$), and let $y_1,\dots,y_n \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0,1)$ independently of $(X_1,\dots,X_n)$. Let $K$ be either:
- **(A)** $K_A(x) = \sum_{m\in\mathbb{Z}} K_0(x+2\pi m)$ with $K_0(x) = (1+\kappa|x|)e^{-\kappa|x|}$ for fixed $\kappa > 0$ (in particular $\kappa=3$); or
- **(B)** $K_B(x) = c_0 + c_1 \sum_{k\in\mathbb{Z}\setminus\{0\}} |k|^{-4} e^{ikx}$ with $c_1 > 0$ and either **(B1)** $c_0 > 0$, **(B2)** $c_0 = 0$ (mean-zero RKHS), or **(B3)** the periodic cubic-spline semi-RKHS where constants are unpenalized.

Let $f$ be the unique min-norm $K$-interpolant of $(X_i, y_i)$ and $R_n = \frac{1}{2\pi}\int_{\mathbb{T}} f(\theta)^2\,d\theta$. Then there exist constants $0 < c \le C < \infty$, independent of $n$ (depending on $\kappa$ in Case A, and on $c_0/c_1$ in Case B1), and an integer $N_0$, such that for all $n \ge N_0$,
$$c n \;\le\; \mathrm{Median}(R_n) \;\le\; C n.$$

---

### Proof Route

Because we work in 1D on $\mathbb{T}$, the ridgeless interpolant admits an exact piecewise ODE characterization with $C^2$ matching at nodes (Section 1). Parameterizing $f$ on each spacing interval by its nodal values $y_i$ and nodal slopes $s_i = f'(x_i)$ yields an exact cyclic tridiagonal linear system $(I+F)s = w$ whose off-diagonal row sums are strictly bounded by $1/2$ unconditionally on the spacings (Section 2). This gives deterministic exponential decay of $(I+F)^{-1}$ in cyclic index distance. Combined with sharp two-sided interval $L^2$ estimates in terms of $(y_i, y_{i+1}, s_i, s_{i+1})$ (Section 3) and the exact $\mathrm{Exp}(1)$ representation of circular uniform spacings (Section 4):
- For the **upper bound** (Section 5), we truncate only the smallest spacing at $\delta/n^2$ on an event $\mathcal{E}_{\mathrm{up}}$ of probability $\ge 3/4$, compute the exact conditional expectation over $Y$ and outer expectation over the truncated spacings using independence of distinct exponential spacings, and apply Markov's inequality.
- For the **lower bound** (Section 6), we solve the $2\times 2$ block of $(I+F)s = w$ at the closest pair $(i^*, i^*+1)$. Because the coupling to adjacent nodes scales as $h_{\min}/h_{\mathrm{adj}}$ while $\|s\|_\infty \lesssim \sqrt{\log n}/h_{\min}$, the $h_{\min}$ factors cancel, forcing $s_{i^*+1} = \Delta_{i^*}(1+o(1))$. Orthogonality of even and odd modes (or Gram-matrix positivity) on the adjacent interval of length $\gtrsim 1/n$ then converts this slope into $R_n \ge c n$ with probability $> 1/2$.

---

### 1. Variational Formulation and Constant-Mode Reduction

Almost surely, $X_1,\dots,X_n$ are distinct. Cyclically order the nodes starting from $X_1$: let $z_1 = X_1$, let $z_2,\dots,z_n$ be the remaining points in clockwise order on $\mathbb{T}$ with gaps $h_i = (z_{i+1} - z_i) \bmod 2\pi > 0$ (indices mod $n$, $\sum_{i=1}^n h_i = 2\pi$), and let $y_{(i)}$ be the label at $z_i$. Since the sorting permutation depends only on $X$, $(y_{(1)},\dots,y_{(n)}) \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(0,1)$ conditionally on $X$. To lighten notation, write $(x_i, y_i)$ for $(z_i, y_{(i)})$ and $I_i = (x_i, x_{i+1})$.

**Lemma 1 (Variational and $C^2$ ODE characterization).**
1. *In Case (A), $K_A(x) = \sum_{k\in\mathbb{Z}} a_k e^{ikx}$ with $a_k = \frac{2\kappa^3}{\pi(\kappa^2+k^2)^2}$. The RKHS $\mathcal{H}_{K_A}$ equals $H^2(\mathbb{T})$ with*
   $$\|g\|_{\mathcal{H}_{K_A}}^2 = \frac{1}{4\kappa^3}\int_0^{2\pi} \left( |g''(x)|^2 + 2\kappa^2 |g'(x)|^2 + \kappa^4 |g(x)|^2 \right) dx.$$
   *The unique min-norm interpolant $f_A$ lies in $C^2(\mathbb{T})$ and satisfies $(\kappa^2 - D^2)^2 f_A = 0$ on each $I_i$.*
2. *In Case (B), $K_B$ is strictly positive definite on distinct nodes for every $c_0 \ge 0, c_1 > 0$. Setting $\alpha = \frac{c_1}{2\pi c_0} \in [0,\infty)$ (with $\alpha=0$ for (B3), and constraint $\int_0^{2\pi} g = 0$ for (B2)), the interpolant $f$ uniquely minimizes*
   $$J_\alpha(g) := \int_0^{2\pi} |g''(x)|^2\,dx + \alpha\left(\int_0^{2\pi} g(x)\,dx\right)^2$$
   *over $g \in H^2(\mathbb{T})$ with $g(x_i)=y_i$. In particular, for $\alpha = 0$ (Case B3), the interpolant $f_0 \in C^2(\mathbb{T})$ is the unique $C^2$ periodic cubic spline ($f_0^{(4)} = 0$ on each $I_i$).*

*Proof.* For $K_0(x) = (1+\kappa|x|)e^{-\kappa|x|}$, integrating $(1+\kappa x)e^{-\kappa x}\cos(\xi x)$ twice by parts gives $\hat{K}_0(\xi) = \int_{-\infty}^\infty K_0(x)e^{-i\xi x}\,dx = \frac{4\kappa^3}{(\kappa^2+\xi^2)^2}$. Since $K_0$ and $\hat{K}_0$ are continuous and integrable, Poisson summation yields $K_A(x) = \frac{1}{2\pi}\sum_{k\in\mathbb{Z}} \hat{K}_0(k)e^{ikx} = \sum_{k\in\mathbb{Z}} a_k e^{ikx}$. By Parseval's identity for $\hat{g}_k = \frac{1}{2\pi}\int_0^{2\pi} g(x)e^{-ikx}\,dx$,
$$\|g\|_{\mathcal{H}_{K_A}}^2 = \sum_{k\in\mathbb{Z}} \frac{|\hat{g}_k|^2}{a_k} = \frac{\pi}{2\kappa^3}\sum_{k\in\mathbb{Z}}(\kappa^2+k^2)^2|\hat{g}_k|^2 = \frac{1}{4\kappa^3}\int_0^{2\pi}(|g''|^2+2\kappa^2|g'|^2+\kappa^4|g|^2)\,dx.$$
For Case (B), if $\sum_{i,j} d_i d_j K_B(x_i-x_j) = 0$, then $\sum_{i=1}^n d_i e^{ik x_i} = 0$ for $k=1,\dots,n$; since $(e^{ik x_i})_{1\le k,i\le n}$ is a scaled Vandermonde matrix on distinct points of $S^1$, $d = 0$.

By the representer theorem, the min-norm interpolant $f$ minimizes $\|g\|_{\mathcal{H}}^2$ among interpolants $g$, hence satisfies $\langle f, \phi \rangle_{\mathcal{H}} = 0$ for every $\phi \in H_0 := \{\phi \in H^2(\mathbb{T}) : \phi(x_i) = 0\ \forall i\}$ (with $\int\phi=0$ in (B2)). Testing with $\phi \in C_c^\infty(I_i)$ gives $(\kappa^2-D^2)^2 f_A = 0$ (resp. $f_0^{(4)} = 0$) weakly and thus classically on $I_i$. Integrating by parts on each $I_i$ against general $\phi \in H_0$ leaves $\sum_{i=1}^n (f''(x_i^-) - f''(x_i^+))\phi'(x_i) = 0$; varying $\phi'(x_i)$ forces $f''(x_i^-) = f''(x_i^+)$, so $f \in C^2(\mathbb{T})$. $\square$

Next, we relate Cases (B1) and (B2) directly to the cubic spline $f_0$ ($\alpha=0$).

**Lemma 2 (Constant-mode reduction for Case B).** *Let $f_0$ be the $\alpha=0$ periodic cubic spline, $m_0 = \int_0^{2\pi} f_0(x)\,dx$, and $\psi = \arg\min_{h \in H_0,\, \int h = 1} \int_0^{2\pi} |h''|^2\,dx$, with $C_\psi := \int_0^{2\pi} |\psi''|^2\,dx$. Let $h_{\max} = \max_i h_i$. Then:*
1. *For $\alpha \in (0,\infty)$, $f_\alpha = f_0 - \frac{\alpha m_0}{C_\psi + \alpha}\psi$, and deterministically $\|f_\alpha - f_0\|_{L^2(\mathbb{T})} \le \frac{\alpha}{\sqrt{30}\pi} h_{\max}^4 \|f_0\|_{L^2(\mathbb{T})}$.*
2. *For (B2) ($\alpha = \infty$), $f_\infty = f_0 - m_0 \psi$, and deterministically $\|\psi\|_{L^2(\mathbb{T})}^2 \le \frac{720}{\pi^4}\frac{h_{\max}^4}{\sum_{i=1}^n h_i^5}$.*

*Proof.* Since $f_0$ minimizes $\int |g''|^2$ over $g \in f_0 + H_0$, $\int f_0'' h'' = 0$ for all $h \in H_0$. Hence $J_\alpha(f_0 + h) = \int |f_0''|^2 + \int |h''|^2 + \alpha(m_0 + \int h)^2$, so the minimizer has $h = t \psi$ minimizing $t^2 C_\psi + \alpha(m_0 + t)^2$, giving $t = -\frac{\alpha m_0}{C_\psi + \alpha}$ (and $t = -m_0$ for (B2)).

For any $h \in H_0$, $h(x_i) = h(x_{i+1}) = 0$, so expanding $h$ on $I_i$ in the $L^2(I_i)$-complete sine basis $\phi_k(x) = \sqrt{2/h_i}\sin(\pi k(x-x_i)/h_i)$ ($k\ge 1$) and integrating by parts twice (all boundary terms vanish since $h$ and $\phi_k$ vanish at endpoints) yields $\langle h'', \phi_k \rangle = -(\frac{\pi k}{h_i})^2 \langle h, \phi_k\rangle$. By Parseval,
$$\|h\|_{L^2(I_i)}^2 \le \frac{h_i^4}{\pi^4} \|h''\|_{L^2(I_i)}^2 \quad\implies\quad \|h\|_{L^2(\mathbb{T})}^2 \le \frac{h_{\max}^4}{\pi^4} \|h''\|_{L^2(\mathbb{T})}^2.$$
Integrating by parts twice against $p_i(x) = \frac{1}{2}(x-x_i)(x_{i+1}-x)$ gives $\int_{I_i} h = -\frac{1}{2}\int_{I_i} (x-x_i)(x_{i+1}-x)h''(x)\,dx$. By Cauchy–Schwarz,
$$\left|\int_0^{2\pi} h\right| \le \sum_{i=1}^n \frac{h_i^{5/2}}{2\sqrt{30}}\|h''\|_{L^2(I_i)} \le \frac{1}{2\sqrt{30}}\left(\sum_{i=1}^n h_i^5\right)^{1/2} \|h''\|_{L^2(\mathbb{T})},$$
so $C_\psi \ge \frac{120}{\sum_{i=1}^n h_i^5} \ge \frac{120}{2\pi h_{\max}^4}$. Using $\|\psi\|_{L^2(\mathbb{T})}^2 \le \frac{h_{\max}^4}{\pi^4} C_\psi$, $m_0^2 \le 2\pi\|f_0\|_{L^2}^2$, and $\frac{\alpha^2 C_\psi}{(C_\psi+\alpha)^2} \le \frac{\alpha^2}{C_\psi}$ gives
$$\|f_\alpha - f_0\|_{L^2(\mathbb{T})}^2 \le \frac{h_{\max}^4}{\pi^4}\cdot\frac{\alpha^2}{C_\psi} \cdot 2\pi\|f_0\|_{L^2(\mathbb{T})}^2 \le \frac{\alpha^2}{30\pi^2} h_{\max}^8 \|f_0\|_{L^2(\mathbb{T})}^2.$$
For (B2), plugging the $H_0$-admissible test function $h(x) = \frac{30}{\sum_j h_j^5}(x-x_i)^2(x_{i+1}-x)^2$ on $I_i$ (which has $\int_{I_i}(x-x_i)^2(x_{i+1}-x)^2\,dx = h_i^5/30$ and $\int_{I_i}|(h_i^2\cdot)^\prime{}^\prime|^2 = \frac{4}{5} h_i^5\cdot \frac{900}{(\sum h_j^5)^2}$) gives $C_\psi \le \frac{720}{\sum_{i=1}^n h_i^5}$, proving (2). $\square$

---

### 2. Exact Slope System and Exponential Decay

Let $s_i = f'(x_i)$ be the nodal slopes and $\Delta_i = \frac{y_{i+1}-y_i}{h_i}$.

**Lemma 3 (Diagonally dominant slope system).** *In both Case (B3) and Case (A), the slope vector $s = (s_1,\dots,s_n)^T$ satisfies a cyclic tridiagonal system $(I + F)s = w$, where $F_{i,j} = 0$ unless $j \equiv i \pm 1 \pmod n$, $F_{i,i-1}, F_{i,i+1} > 0$, and $F_{i,i-1} + F_{i,i+1} \le 1/2$ for all $i$. Specifically:*
1. *For Case (B3): $F_{i,i-1} = \frac{1}{2}\lambda_i$, $F_{i,i+1} = \frac{1}{2}(1-\lambda_i)$, and $w_i = \frac{3}{2}(\lambda_i\Delta_{i-1} + (1-\lambda_i)\Delta_i)$, where $\lambda_i = \frac{h_i}{h_{i-1}+h_i}$.*
2. *For Case (A): with $z_k = \frac{\kappa h_k}{2}$, $u_k = \kappa h_k$,*
   $$p(z) := \frac{\kappa\cosh^2 z}{\sinh z\cosh z + z},\qquad q(z) := \frac{\kappa\sinh^2 z}{\sinh z\cosh z - z},$$
   $$\alpha(z) := \kappa^2\frac{\sinh(2z)+2z}{\sinh(2z)-2z},\qquad \beta(z) := \kappa^2\frac{\sinh(2z)-2z}{\sinh(2z)+2z},$$
   *we have $F_{i,i-1} = \frac{q_{i-1}-p_{i-1}}{D_i}$, $F_{i,i+1} = \frac{q_i-p_i}{D_i}$ with $D_i = q_{i-1}+p_{i-1}+q_i+p_i$, and*
   $$w_i^{(A)} = \frac{\alpha_{i-1}u_{-,i-1} + \alpha_i u_{-,i} + \beta_{i-1} u_{+,i-1} - \beta_i u_{+,i}}{D_i}, \qquad u_{\pm,k} := \frac{y_{k+1}\pm y_k}{2}.$$
   *Moreover, for all $h > 0, \kappa > 0$, letting $z = \kappa h/2$:*
   $$0 < \frac{q(z)-p(z)}{q(z)+p(z)} < \frac{1}{2}, \qquad \max\!\left(\frac{4}{h}, 2\kappa\right) < q(z)+p(z) \le \frac{5}{h} + 10\kappa, \qquad \alpha(z) \le \frac{14}{h^2} + 13\kappa^2, \quad \beta(z) \le \kappa^2.$$
3. *Consequently, letting $d(i,j) = \min(|i-j|, n-|i-j|)$ be the cyclic distance on $\mathbb{Z}/n\mathbb{Z}$,*
   $$\|s\|_\infty \le 2\|w\|_\infty, \qquad |s_i| \le \sum_{j=1}^n K_{i,j}|w_j|, \qquad s_i^2 \le 4\sum_{j=1}^n 2^{-d(i,j)} w_j^2,$$
   *where $K_{i,j} := \sum_{r=0}^\infty (F^r)_{i,j}$ satisfies $K_{i,j} \le 2^{1-d(i,j)}$ and $\sum_{j=1}^n K_{i,j} \le 2$.*

*Proof.*
*Case (B3):* On $I_i = [x_i, x_{i+1}]$ with $t = (x-x_i)/h_i \in [0,1]$, the unique cubic with endpoint values $(y_i,y_{i+1})$ and slopes $(s_i,s_{i+1})$ is
$$f_0(x_i + t h_i) = y_i(1-3t^2+2t^3) + y_{i+1}(3t^2-2t^3) + h_i s_i t(1-t)^2 - h_i s_{i+1} t^2(1-t). \tag{1}$$
Differentiating twice yields $f_0''(x_i^+) = \frac{1}{h_i}[-4(s_i-\Delta_i)-2(s_{i+1}-\Delta_i)]$ and $f_0''(x_{i+1}^-) = \frac{1}{h_i}[2(s_i-\Delta_i)+4(s_{i+1}-\Delta_i)]$. Equating $f_0''(x_i^-) = f_0''(x_i^+)$ and dividing by $2(\frac{1}{h_{i-1}} + \frac{1}{h_i})$ gives (1).

*Case (A):* On $[-a, a]$ with $a = h/2$, $z = \kappa a$, decompose $f_A = f_{\text{even}} + f_{\text{odd}}$ with $f_{\text{even}}(a) = u_+$, $f'_{\text{even}}(a) = v_- := \frac{s_{i+1}-s_i}{2}$, $f_{\text{odd}}(a) = u_-$, $f'_{\text{odd}}(a) = v_+ := \frac{s_{i+1}+s_i}{2}$. Solving $(\kappa^2-D^2)^2 f = 0$ explicitly gives
$$f_{\text{even}}(x) = u_+\frac{\cosh(\kappa x)}{\cosh z} + B(x\sinh(\kappa x) - a\tanh z\cosh(\kappa x)), \qquad B = \frac{\cosh z}{\sinh z\cosh z + z}(v_- - \kappa u_+\tanh z),$$
$$f_{\text{odd}}(x) = u_-\frac{\sinh(\kappa x)}{\sinh z} + D(x\cosh(\kappa x) - a\coth z\sinh(\kappa x)), \qquad D = \frac{\sinh z}{\sinh z\cosh z - z}(v_+ - \kappa u_-\coth z).$$
Evaluating $f''_{\text{even}}(a) = \kappa^2 u_+ + 2\kappa B \cosh z = 2p(z)v_- - \beta(z)u_+$ and $f''_{\text{odd}}(a) = \kappa^2 u_- + 2\kappa D \sinh z = 2q(z)v_+ - \alpha(z)u_-$, and using $f''(x_i^+) = f''_{\text{even},i}(a_i) - f''_{\text{odd},i}(a_i)$ and $f''(x_i^-) = f''_{\text{even},i-1}(a_{i-1}) + f''_{\text{odd},i-1}(a_{i-1})$, continuity of $f''$ at $x_i$ yields $(I+F)s = w^{(A)}$.

Setting $u = 2z = \kappa h > 0$, algebraic simplification gives
$$\frac{q(z)-p(z)}{q(z)+p(z)} = \frac{u\cosh u - \sinh u}{\sinh u\cosh u - u}, \qquad q(z)+p(z) = \kappa\frac{2(\sinh u\cosh u - u)}{\sinh^2 u - u^2}.$$
Here $u\cosh u - \sinh u > 0$ (derivative $u\sinh u > 0$), $\sinh u\cosh u - u = \frac{1}{2}(\sinh(2u)-2u) > 0$, and $g(u) := (\sinh u\cosh u - u) - 2(u\cosh u - \sinh u)$ satisfies $g(0)=0$ and $g'(u) = 2\sinh u(\sinh u - u) > 0$ for $u > 0$; thus $0 < \frac{q-p}{q+p} < \frac{1}{2}$ and $F_{i,i-1} + F_{i,i+1} < \frac{1}{2}$.
Next, $(\sinh u\cosh u - u) - (\sinh^2 u - u^2) = \frac{1}{2}(1-e^{-2u}) + u^2 - u > 0$ for $u>0$ (second derivative $2(1-e^{-2u}) > 0$, vanishing with first derivative at $0$), giving $q+p > 2\kappa$. Expanding $\frac{u}{2}\sinh(2u) - (\cosh(2u)-1) + u^2 = \sum_{m=3}^\infty \frac{2^{2m-2}(2m-4)}{(2m)!} u^{2m} > 0$ gives $q+p > \frac{4}{h}$. For $u \le 1$, $\sinh(2u)-2u \le \frac{5}{3}u^3$ and $\sinh^2 u - u^2 \ge \frac{1}{3}u^4$ give $q+p \le \frac{5}{h}$; for $u \ge 1$, $1 - (u/\sinh u)^2 \ge 1 - \sinh^{-2}(1) > 0.27$ and $2\coth u \le 2\coth 1 < 2.63$ give $q+p \le 10\kappa$. Finally, $\beta(z) < \kappa^2$ is immediate, while $\alpha(z) \le \kappa^2\frac{11 u/5}{u^3/6} < \frac{14}{h^2}$ for $u \le 1$, and $\alpha(z) \le \kappa^2\frac{\sinh 1 + 1}{\sinh 1 - 1} < 13\kappa^2$ for $u \ge 1$ (since $u/\sinh u$ decreases on $(0,\infty)$).

For (3), since $F \ge 0$ and $\|F\|_\infty \le 1/2$, $(I+F)^{-1} = \sum_{r=0}^\infty (-F)^r$ gives $\|s\|_\infty \le 2\|w\|_\infty$ and $|s_i| \le \sum_j K_{i,j}|w_j|$. Because $F$ connects only distance-$1$ neighbors, $(F^r)_{i,j} = 0$ for $r < d(i,j)$, while $(F^r)_{i,j} \le \|F^r\|_\infty \le 2^{-r}$ for $r \ge d(i,j)$; summing $r \ge d(i,j)$ yields $K_{i,j} \le 2^{1-d(i,j)}$, and $\sum_j K_{i,j} \le \sum_{r\ge 0} 2^{-r} = 2$. Cauchy–Schwarz gives $s_i^2 \le (\sum_j K_{i,j})(\sum_j K_{i,j} w_j^2) \le 4\sum_j 2^{-d(i,j)} w_j^2$. $\square$

---

### 3. Two-Sided Interval $L^2$ Estimates

**Lemma 4 (Cubic spline $L^2$ bounds).** *On each $I_i$, $f_0$ satisfies*
$$\frac{1}{480} h_i^3 s_i^2 - h_i(y_i^2 + y_{i+1}^2) \;\le\; \int_{I_i} f_0(x)^2\,dx \;\le\; 2 h_i(y_i^2 + y_{i+1}^2) + \frac{4}{105} h_i^3 (s_i^2 + s_{i+1}^2).$$
*Proof.* Write (1) as $f_0(x_i + t h_i) = A_i(t) + B_i(t)$ with $A_i(t) = y_i(1-3t^2+2t^3) + y_{i+1}(3t^2-2t^3)$ and $B_i(t) = h_i s_i t(1-t)^2 - h_i s_{i+1} t^2(1-t)$. Since $3t^2-2t^3 \in [0,1]$, $\int_0^1 A_i(t)^2\,dt \le \max(y_i^2, y_{i+1}^2) \le y_i^2 + y_{i+1}^2$. Using $\int_0^1 t^2(1-t)^4\,dt = \int_0^1 t^4(1-t)^2\,dt = \frac{1}{105}$ and $\int_0^1 t^3(1-t)^3\,dt = \frac{1}{140}$,
$$\int_0^1 B_i(t)^2\,dt = h_i^2\left(\frac{s_i^2}{105} - \frac{s_i s_{i+1}}{70} + \frac{s_{i+1}^2}{105}\right) = h_i^2\left(\frac{1}{105}\Big(s_{i+1}-\frac{3}{4}s_i\Big)^2 + \frac{1}{240}s_i^2\right) \ge \frac{h_i^2}{240}s_i^2,$$
and $\int_0^1 B_i(t)^2\,dt \le \frac{2}{105} h_i^2 (s_i^2 + s_{i+1}^2)$. Applying $\frac{1}{2}B_i^2 - A_i^2 \le (A_i+B_i)^2 \le 2A_i^2 + 2B_i^2$ and multiplying by $h_i$ completes the proof. $\square$

**Lemma 5 (Matérn $L^2$ bounds).** *Let $m_i := \min(h_i/2, 1/\kappa)$. There exist universal constants $0 < c_0 \le C_0 < \infty$ (independent of $h_i, \kappa$) such that on every $I_i$,*
$$c_0 m_i^3 s_i^2 - C_0 m_i (y_i^2 + y_{i+1}^2) \;\le\; \int_{I_i} f_A(x)^2\,dx \;\le\; C_0\left[m_i(y_i^2+y_{i+1}^2) + m_i^3(s_i^2+s_{i+1}^2)\right].$$
*Proof.* On $[-a, a]$ ($a = h_i/2$, $z = \kappa a$), $f_{\text{even}} = u_+ \psi_1 + v_- \psi_2$ and $f_{\text{odd}} = u_- \psi_3 + v_+ \psi_4$ are orthogonal in $L^2(-a,a)$, where
$$\psi_2(x) = \frac{\cosh z(x\sinh(\kappa x) - a\tanh z\cosh(\kappa x))}{\sinh z\cosh z + z}, \qquad \psi_4(x) = \frac{\sinh z(x\cosh(\kappa x) - a\coth z\sinh(\kappa x))}{\sinh z\cosh z - z},$$
$\psi_1(x) = \frac{\cosh(\kappa x)}{\cosh z} - \kappa\tanh z\cdot \psi_2(x)$, and $\psi_3(x) = \frac{\sinh(\kappa x)}{\sinh z} - \kappa\coth z\cdot \psi_4(x)$. Note $\psi_2(a) = \psi_4(a) = 0$ and $\psi_2'(a) = \psi_4'(a) = 1$.

*Upper bounds on $\psi_2, \psi_4$:* For $z \le 1$ and $x \in [0,a]$, differentiating gives $|\psi_2''(x)| = \frac{\kappa\cosh z}{\sinh z\cosh z + z}|(2-z\tanh z)\cosh(\kappa x) + \kappa x\sinh(\kappa x)| \le \frac{6}{a}$, and similarly $0 \le \psi_4''(x) = \frac{\kappa\sinh z}{\sinh z\cosh z - z}[(2-z\coth z)\sinh(\kappa x) + \kappa x\cosh(\kappa x)] \le \frac{3\cosh^2 1}{a} \le \frac{8}{a}$ (using $\sinh z\cosh z - z \ge \frac{2}{3}z^3$ and $z\coth z \in [1, \cosh 1]$). Integrating twice from $a$ yields $|\psi_2(x)|, |\psi_4(x)| \le 9a$, so $\int_{-a}^a \psi_2^2, \int_{-a}^a \psi_4^2 \le 162 a^3 \le C m_i^3$. For $z \ge 1$, $\sinh z\cosh z \pm z \ge \frac{1}{10} e^{2z}$ (since $1 - e^{-4z} - 4z e^{-2z} > 0.4$ for $z \ge 1$), and writing the numerators as $\frac{1}{2}[(x-a)\sinh(\kappa x + z) \pm (x+a)\sinh(\kappa x - z)]$ gives $|\psi_2(x)|, |\psi_4(x)| \le \frac{5}{2}(a-x)e^{-\kappa(a-x)} + \frac{5ze^{-z}}{\kappa}e^{-\kappa x}$ on $[0,a]$, whose $L^2(-a,a)^2$ norm is at most $\frac{14}{\kappa^3} = 14 m_i^3$.

*Upper bounds on $\psi_1, \psi_3$:* For $z \le 1$, $\int_{-a}^a (\frac{\cosh(\kappa x)}{\cosh z})^2 dx \le 2a$, $\kappa\tanh z \le \kappa^2 a$, and $\kappa\coth z \le \frac{2}{a}$, so $\|\psi_1\|_{L^2}^2, \|\psi_3\|_{L^2}^2 \le C m_i$. For $z \ge 1$, $\frac{\cosh(\kappa x)}{\cosh z} \le 2e^{-\kappa(a-|x|)}$ and $\frac{\sinh(\kappa x)}{\sinh z} \le 3e^{-\kappa(a-|x|)}$ have $L^2$ norm squared $\le \frac{9}{\kappa}$, while $\kappa\tanh z, \kappa\coth z \le 2\kappa$, giving $\|\psi_1\|_{L^2}^2, \|\psi_3\|_{L^2}^2 \le C/\kappa = C m_i$.

*Lower bounds on $\psi_2, \psi_4$:* Let $m = m_i = \min(a, 1/\kappa)$. We claim $|\psi_2''(x)|, |\psi_4''(x)| \le \frac{10}{m}(1+\kappa(a-x))$ for all $x \in [0,a]$ and all $z > 0$. Indeed, for $z \le 1$ we already showed $|\psi_2''|, |\psi_4''| \le \frac{8}{a} = \frac{8}{m}$. For $z \ge 1$, $\frac{\kappa\cosh z}{\sinh z\cosh z + z} \cosh(\kappa x) \le \kappa\coth 1 < \frac{3}{2}\kappa$, and $0 \le z\tanh z - \kappa x\tanh(\kappa x) \le 2\kappa(a-x)$ (since $(t\tanh t)' = \tanh t + t\,\mathrm{sech}^2 t \in [0,2]$), giving $|\psi_2''(x)| \le 3\kappa(1+\kappa(a-x))$. Likewise for $\psi_4''$ when $z \ge 1$, $\frac{\sinh z}{\sinh z\cosh z - z} \le \frac{9}{4\cosh z}$ and $|(2-z\coth z)\sinh(\kappa x) + \kappa x\cosh(\kappa x)| \le \cosh z\,[3 + \kappa(a-x) + \kappa x e^{-\kappa x}] \le \cosh z\,[4+\kappa(a-x)]$, giving $|\psi_4''(x)| \le \frac{9}{4}\kappa(4+\kappa(a-x))$. By Taylor's theorem at $x=a$, for $t \in [0, m/20]$, $|\psi_k(a-t)| \ge t - \frac{11}{2m} t^2 \ge \frac{t}{2}$ ($k=2,4$), so $\int_{-a}^a \psi_k(x)^2\,dx \ge 2\int_0^{m/20} \frac{t^2}{4}\,dt = \frac{m^3}{48000}$. Using $v_-^2 + v_+^2 = \frac{1}{2}(s_i^2 + s_{i+1}^2) \ge \frac{1}{2} s_i^2$ and $u_+^2 + u_-^2 = \frac{1}{2}(y_i^2 + y_{i+1}^2)$ concludes the proof. $\square$

---

### 4. Circle Spacing Law and High-Probability Events

**Lemma 6 (Uniform circle spacings).** *Let $E_1,\dots,E_n \stackrel{\text{i.i.d.}}{\sim} \mathrm{Exp}(1)$ and $S_n = \sum_{i=1}^n E_i$. Then:*
1. $(h_1,\dots,h_n) \stackrel{d}{=} \frac{2\pi}{S_n}(E_1,\dots,E_n)$.
2. *Let $i^* = \arg\min_{1\le i\le n} E_i$ (a.s. unique). Then $i^* \sim \mathrm{Unif}(\{1,\dots,n\})$, $E_{i^*} \sim \mathrm{Exp}(n)$, and $\tilde{E}_j := E_j - E_{i^*}$ ($j \neq i^*$) are i.i.d. $\mathrm{Exp}(1)$, all mutually independent.*
3. *For $\delta = \pi/25$ and all $n \ge 32$, the event $\mathcal{E}_{\mathrm{up}} := \{S_n \in [n/2, 2n],\, E_{\min} \ge \frac{\delta}{4\pi n},\, E_{\max} \le 2\log n,\, \sum_{j=1}^n E_j^5 \ge 60 n\}$ has $\mathbb{P}(\mathcal{E}_{\mathrm{up}}^c) \le 0.01 + \frac{1009}{n}$ (and $\{S_n \ge n/2,\, E_{\min} \ge \frac{\pi/2}{4\pi n}\}$ alone has complement probability $\le \frac{4}{n} + \frac{1}{8} \le \frac{1}{4}$).*
4. *For all large $n$, the event*
   $$\mathcal{E}_{\mathrm{low}} := \mathcal{E}_{\mathrm{up}} \cap \left\{E_{i^*} \le \frac{4}{n},\, E_{i^*-1} \ge 0.01,\, E_{i^*+1} \ge 0.01,\, \max_j |y_j| \le 2\sqrt{\log n},\, |y_{i^*+1}-y_{i^*}| \ge \frac{1}{2}\right\}$$
   *has $\mathbb{P}(\mathcal{E}_{\mathrm{low}}) \ge 0.58$.*

*Proof.* (1) Set $T_k = \sum_{i=1}^k E_i$ and $U_k = 2\pi T_k / S_n$ ($1\le k \le n-1$). On $\mathbb{R}_+^n$, $(U_1,\dots,U_{n-1}, S_n) \mapsto (E_1,\dots,E_n)$ has Jacobian $(S_n/2\pi)^{n-1}$, transforming $\prod_{i=1}^n e^{-E_i}$ into $\frac{S_n^{n-1}e^{-S_n}}{(n-1)!} \cdot \frac{(n-1)!}{(2\pi)^{n-1}}\mathbf{1}_{0<U_1<\dots<U_{n-1}<2\pi}$. Conditioning on $X_1$, the remaining $n-1$ points shifted by $-X_1 \bmod 2\pi$ are i.i.d. $\mathrm{Unif}(0,2\pi)$, whose order statistics have this exact joint density.
(2) On $\{E_k < E_j\ \forall j\neq k\}$, writing $t_j = t_k + s_j$ factors the joint density as $\frac{1}{n}\cdot (n e^{-n t_k}) \prod_{j\neq k} e^{-s_j}$.
(3) By Chebyshev, $\mathbb{P}(|S_n - n| > n/2) \le \frac{4}{n}$, $\mathbb{P}(\sum E_j^5 < 60 n) \le \frac{10!-120^2}{3600 n} = \frac{1004}{n}$, $\mathbb{P}(E_{\max} > 2\log n) \le n e^{-2\log n} = \frac{1}{n}$, and $\mathbb{P}(E_{\min} < \frac{\delta}{4\pi n}) = 1 - e^{-\delta/(4\pi)} \le \frac{\delta}{4\pi} = 0.01$.
(4) By (2), $\mathbb{P}(E_{i^*} > 4/n) = e^{-4} < 0.02$, and since $n \ge 3$ implies $i^*-1 \not\equiv i^*+1 \pmod n$, $\mathbb{P}(E_{i^*-1} < 0.01 \text{ or } E_{i^*+1} < 0.01) \le 2(1-e^{-0.01}) \le 0.02$. By Gaussian Chernoff, $\mathbb{P}(\max_j |y_j| > 2\sqrt{\log n}) \le 2n e^{-2\log n} = \frac{2}{n}$. Conditionally on $X$, $i^*$ is fixed and $y_{i^*+1}-y_{i^*} \sim \mathcal{N}(0,2)$, so $\mathbb{P}(|y_{i^*+1}-y_{i^*}| < \frac{1}{2} \mid X) \le \frac{1}{2\sqrt{\pi}} < 0.30$. Summing failure probabilities for large $n$ gives $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^c) \le 0.02 + 0.02 + 0.02 + 0.30 + o(1) < 0.42$. $\square$

---

### 5. Proof of the Upper (Median) Bound

**Case (B3).** Let $\mathcal{E}' := \{S_n \ge n/2,\, E_{\min} \ge \frac{1}{8n}\}$ (from Lemma 6(3), $\mathbb{P}((\mathcal{E}')^c) \le \frac{1}{4}$ for $n \ge 32$). By Lemma 4,
$$R_n(f_0) \le \frac{1}{2\pi}\left(2\sum_{i=1}^n h_i(y_i^2+y_{i+1}^2) + \frac{4}{105}\sum_{i=1}^n (h_{i-1}^3+h_i^3)s_i^2\right).$$
By Lemma 3(3), $\mathbb{E}[s_i^2 \mid X] \le 4\sum_{j=1}^n 2^{-d(i,j)}\mathbb{E}[w_j^2 \mid X]$. Since $\lambda_j \in (0,1)$ and $\mathbb{E}[\Delta_k^2 \mid X] = 2/h_k^2$, we have $\mathbb{E}[w_j^2 \mid X] \le \frac{9}{4}(\frac{2}{h_{j-1}^2} + \frac{2}{h_j^2}) = \frac{9}{2}(\frac{1}{h_{j-1}^2}+\frac{1}{h_j^2})$. Moreover, $2^{-d(i,j)}$ paired with $a \in \{i-1,i\}$ and $b \in \{j-1,j\}$ satisfies $2^{-d(i,j)} \le 2\cdot 2^{-d(a,b)}$ when $(a,b)=(i-1,j)$ or $(i,j-1)$ and $= 2^{-d(a,b)}$ otherwise (total factor $1+1+2+2 = 6$). Hence
$$\mathbb{E}[R_n(f_0)\mid X] \le 4 + \frac{1}{2\pi}\cdot\frac{4}{105}\cdot 18\cdot 6\sum_{a,b=1}^n 2^{-d(a,b)}\frac{h_a^3}{h_b^2} = 4 + \frac{72}{35\pi}\sum_{a,b=1}^n 2^{-d(a,b)}\frac{h_a^3}{h_b^2}.$$
On $\mathcal{E}'$, the $a=b$ terms sum to $\sum_a h_a = 2\pi$. For $a\neq b$, $E_a$ and $E_b$ are independent and $S_n \ge n/2$, $E_b \ge \frac{1}{8n}$, so
$$\mathbb{E}\!\left[\mathbf{1}_{\mathcal{E}'}\frac{h_a^3}{h_b^2}\right] = 2\pi\,\mathbb{E}\!\left[\mathbf{1}_{\mathcal{E}'}\frac{E_a^3}{S_n E_b^2}\right] \le \frac{4\pi}{n}\,\mathbb{E}[E_a^3]\int_{\frac{1}{8n}}^\infty \frac{e^{-t}}{t^2}\,dt \le \frac{24\pi}{n}\cdot 8n = 192\pi.$$
Since $\sum_{a\neq b} 2^{-d(a,b)} \le 2n$, we get $\mathbb{E}[\mathbf{1}_{\mathcal{E}'} R_n(f_0)] \le 4 + \frac{72}{35\pi}(2\pi + 384\pi n) \le 799 n$. By Markov's inequality,
$$\mathbb{P}(R_n(f_0) > 3196 n) \le \mathbb{P}((\mathcal{E}')^c) + \frac{\mathbb{E}[\mathbf{1}_{\mathcal{E}'} R_n(f_0)]}{3196 n} \le \frac{1}{4} + \frac{1}{4} = \frac{1}{2},$$
so $\mathrm{Median}(R_n(f_0)) \le 3196 n$ for all $n \ge 32$.

**Cases (B1) and (B2).** For (B1), on $\mathcal{E}_{\mathrm{up}}$, $h_{\max} \le \frac{8\pi\log n}{n}$, so Lemma 2(1) gives $R_n(f_\alpha) \le (1+o(1))R_n(f_0)$, whence $\mathrm{Median}(R_n(f_\alpha)) \le C n$. For (B2), integrating (1) gives
$$m_0 = \sum_{i=1}^n \frac{h_{i-1}+h_i}{2} y_i + \frac{1}{12}\sum_{i=1}^n (h_i^2 - h_{i-1}^2) s_i =: A_1 + A_2.$$
Writing $A_2 = \frac{1}{12}\sum_j c_j w_j$ with $|c_j| \le \sum_i (h_i^2+h_{i-1}^2)K_{i,j} \le 4\sum_i 2^{-d(i,j)} h_i^2 =: 4 T_j$, and substituting $w_j$ gives $A_2 = \sum_{k=1}^n \beta_k(y_{k+1}-y_k)$ with $|\beta_k| \le \frac{T_k + T_{k+1}}{2 h_k} \le \frac{3 T_k}{2 h_k}$ (as $T_{k+1} \le 2T_k$). Since $(y_k)$ are i.i.d. $\mathcal{N}(0,1)$, $\mathbb{E}[A_2^2\mid X] \le 4\sum_k \beta_k^2 \le 9\sum_k \frac{T_k^2}{h_k^2}$. By Cauchy–Schwarz ($\sum_i 2^{-d(i,k)} \le 3$), $T_k^2 \le 3\sum_i 2^{-d(i,k)} h_i^4$. On $\mathcal{E}_{\mathrm{up}}$, $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}} \frac{h_i^4}{h_k^2}] \le \frac{16\pi^2}{n^2}\cdot 24\cdot\frac{4\pi n}{\delta}$ for $i\neq k$, so summing over $i,k$ gives $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}} A_2^2] \le O(1/\delta) = O(1)$, and $\mathbb{E}[A_1^2 \mid X] \le \sum_i h_i^2 \le 4\pi^2$. Thus $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}} m_0^2] \le M_0^2 = O(1)$. On $\mathcal{E}_{\mathrm{up}}$, Lemma 2(2) gives $\|\psi\|_{L^2(\mathbb{T})}^2 \le C(\log n)^4$, so $R_n(f_\infty) \le 2R_n(f_0) + \frac{1}{\pi}m_0^2\|\psi\|_{L^2}^2 = O(n) + O(\log^4 n)$ on an event of probability $> 0.7$, yielding $\mathrm{Median}(R_n(f_\infty)) \le C n$.

**Case (A).** By Lemma 5, $R_n(f_A) \le C\sum_i [m_i(y_i^2+y_{i+1}^2) + m_i^3(s_i^2+s_{i+1}^2)]$ with $m_i \le h_i/2$. From Lemma 3(2), for $k\in\{j-1,j\}$:
$$\frac{\alpha_k |u_{-,k}|}{D_j} \le \frac{(\frac{14}{h_k^2} + 13\kappa^2)\frac{1}{2}|y_{k+1}-y_k|}{\max(4/h_k, 2\kappa)} \le \left(\frac{7}{4h_k} + \frac{13}{4}\kappa\right)|y_{k+1}-y_k|, \qquad \frac{\beta_k |u_{+,k}|}{D_j} \le \frac{\kappa}{8}|y_k+y_{k+1}|.$$
Hence $\mathbb{E}[(w_j^{(A)})^2 \mid X] \le C'\left(\frac{1}{h_{j-1}^2} + \frac{1}{h_j^2} + \kappa^2\right)$ for a universal constant $C'$. The $h_j^{-2}$ terms repeat the Case (B3) estimate identically (since $m_i \le h_i/2$), while the $\kappa^2$ term contributes at most $C'\sum_{i=1}^n m_i^3 \sum_{j=1}^n 2^{-d(i,j)}\kappa^2 \le 3C'\sum_{i=1}^n m_i(\kappa m_i)^2 \le 3C'\sum_{i=1}^n h_i = 6\pi C' = O(1)$, since $\kappa m_i \le 1$. Markov on $\mathcal{E}'$ gives $\mathrm{Median}(R_n(f_A)) \le C n$. $\square$

---

### 6. Proof of the Lower Bound

Work on the event $\mathcal{E}_{\mathrm{low}}$ of Lemma 6(4), which has probability $\ge 0.58$ for all large $n$. Cyclically relabel so that $i^* = 1$; thus
$$h_1 = h_{\min} \le \frac{2\pi(4/n)}{n/2} = \frac{16\pi}{n^2}, \qquad h_n, h_2 \ge \frac{2\pi(0.01)}{2n} = \frac{\pi}{100 n}, \qquad |y_2 - y_1| \ge \frac{1}{2}, \qquad \max_j |y_j| \le 2\sqrt{\log n}.$$
In particular, $|\Delta_1| = \frac{|y_2-y_1|}{h_1} \ge \frac{n^2}{32\pi}$.

**Case (B3).** For every $k$, $|\Delta_k| \le \frac{4\sqrt{\log n}}{h_1}$, so Lemma 3(3) gives $\|s\|_\infty \le 2\|w\|_\infty \le 3\max_k |\Delta_k| \le \frac{12\sqrt{\log n}}{h_1}$. Now inspect rows $1$ and $2$ of $(I+F)s = w$:
- $\lambda_1 = \frac{h_1}{h_n + h_1} \le \frac{h_1}{h_n} \le \frac{100 n h_1}{\pi}$, and $1-\lambda_2 = \frac{h_1}{h_1+h_2} \le \frac{100 n h_1}{\pi}$.
- In row $1$, $F_{1,n}|s_n| = \frac{1}{2}\lambda_1 |s_n| \le \frac{50 n h_1}{\pi}\cdot\frac{12\sqrt{\log n}}{h_1} = \frac{600}{\pi}n\sqrt{\log n}$ (crucially, $h_1$ cancels!), and $\frac{3}{2}\lambda_1|\Delta_n| = O(n\sqrt{\log n})$. Likewise in row $2$, $F_{2,3}|s_3| = O(n\sqrt{\log n})$ and $\frac{3}{2}(1-\lambda_2)|\Delta_2| = O(n\sqrt{\log n})$.

Thus rows $1$ and $2$ read:
$$s_1 + \left(\frac{1}{2} - O\left(\frac{1}{n}\right)\right) s_2 = \frac{3}{2}\Delta_1\left(1 - O\left(\frac{1}{n}\right)\right) + O(n\sqrt{\log n}),$$
$$\left(\frac{1}{2} - O\left(\frac{1}{n}\right)\right) s_1 + s_2 = \frac{3}{2}\Delta_1\left(1 - O\left(\frac{1}{n}\right)\right) + O(n\sqrt{\log n}).$$
Since $|\Delta_1| \ge \frac{n^2}{32\pi} \gg n\sqrt{\log n}$, solving this $2\times 2$ system gives $s_2 = \Delta_1(1 + o(1))$; for all large $n$, $|s_2| \ge \frac{n^2}{40\pi}$. Applying Lemma 4 on $I_2$ (with $h_2 \ge \frac{\pi}{100n}$ and $h_2(y_2^2+y_3^2) = O(\frac{\log^2 n}{n})$) yields
$$R_n(f_0) \ge \frac{1}{2\pi}\left(\frac{1}{480} h_2^3 s_2^2 - h_2(y_2^2+y_3^2)\right) \ge \frac{1}{2\pi}\cdot\frac{1}{480}\left(\frac{\pi}{100 n}\right)^3\left(\frac{n^2}{40\pi}\right)^2 - O\!\left(\frac{\log^2 n}{n}\right) = \frac{n}{1.536\times 10^{12}} - o(1) \ge 6\times 10^{-13} n$$
for all large $n$. Because $\mathbb{P}(\mathcal{E}_{\mathrm{low}}) > 1/2$, $\mathrm{Median}(R_n(f_0)) \ge 6\times 10^{-13} n$.

**Cases (B1) and (B2).** On $\mathcal{E}_{\mathrm{low}} \subset \mathcal{E}_{\mathrm{up}}$, $h_{\max} \le \frac{8\pi\log n}{n}$, so Lemma 2(1) gives $R_n(f_\alpha) \ge (1-o(1))R_n(f_0) \ge c n$ for (B1). For (B2), we proved $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}} m_0^2] \le M_0^2$, so intersecting $\mathcal{E}_{\mathrm{low}}$ with $\{|m_0| \le 10 M_0\}$ reduces the probability by at most $0.01$ (keeping it $\ge 0.57 > 1/2$). On this intersection, $\|f_\infty\|_{L^2(\mathbb{T})} \ge \|f_0\|_{L^2(\mathbb{T})} - |m_0|\|\psi\|_{L^2(\mathbb{T})} \ge \sqrt{2\pi c n} - O(\log^2 n)$, giving $R_n(f_\infty) \ge c' n$ for large $n$.

**Case (A).** By Lemma 3(2), for all $k$, $|w_k^{(A)}| \le (\frac{7}{h_1} + 7\kappa)\max_j |y_j| \le \frac{16\sqrt{\log n}}{h_1}$ for large $n$, so $\|s\|_\infty \le \frac{32\sqrt{\log n}}{h_1}$. Using Lemma 3(2) on $h_1 \le \frac{16\pi}{n^2}$ and $h_n, h_2 \ge \frac{\pi}{100n}$:
- $q_1+p_1 = \frac{4}{h_1}(1+O_\kappa(h_1^2))$, $q_1-p_1 = \frac{2}{h_1}(1+O_\kappa(h_1^2))$, $\alpha_1 = \frac{12}{h_1^2}(1+O_\kappa(h_1^2))$, $\beta_1 \le \kappa^2$;
- $0 < q_n-p_n < \frac{1}{2}(q_n+p_n) \le O_\kappa(n)$ and similarly $0 < q_2-p_2 \le O_\kappa(n)$.

Hence $F_{1,n}^{(A)} = O_\kappa(n h_1)$ and $F_{2,3}^{(A)} = O_\kappa(n h_1)$, so $F_{1,n}^{(A)}|s_n| = O_\kappa(n\sqrt{\log n})$ and $F_{2,3}^{(A)}|s_3| = O_\kappa(n\sqrt{\log n})$ (again $h_1$ cancels!). Moreover $F_{1,2}^{(A)} = \frac{1}{2} - O_\kappa(1/n)$, $F_{2,1}^{(A)} = \frac{1}{2} - O_\kappa(1/n)$, and $w_1^{(A)}, w_2^{(A)} = \frac{3}{2}\Delta_1(1+O_\kappa(1/n)) + O_\kappa(\sqrt{\log n})$. Solving the $2\times 2$ block gives $s_2 = \Delta_1(1 + o(1))$ for large $n$ ($n \ge N_0(\kappa)$). Since $h_2 \ge \frac{\pi}{100n}$, for $n$ large enough that $\frac{\pi}{200n} \le \frac{1}{\kappa}$ we have $m_2 = \min(h_2/2, 1/\kappa) \ge \frac{\pi}{200n}$. Lemma 5 on $I_2$ gives
$$R_n(f_A) \ge \frac{1}{2\pi}\left(c_0 m_2^3 s_2^2 - C_0 m_2 (y_2^2 + y_3^2)\right) \ge c_\kappa n - O(\log n) \ge \frac{c_\kappa}{2} n$$
on $\mathcal{E}_{\mathrm{low}}$ (probability $\ge 0.58 > 1/2$), so $\mathrm{Median}(R_n(f_A)) \ge c' n$. $\square$

---

### Remaining Gaps

There are **no remaining mathematical gaps** in the proof of the stated theorem ($c n \le \mathrm{Median}(R_n) \le C n$ for all large $n$, in both Case A and Case B). The only minor specification/extension points are:

1. **Unspecified $k=0$ Fourier mode in Case (B):** The theorem statement specifies Fourier coefficients $\propto |k|^{-4}$ for $k \neq 0$ without fixing $c_0$. All three standard conventions ($c_0 > 0$, $c_0 = 0$, and the unpenalized-constant cubic spline) are proved above; once a convention is fixed, the corresponding subcase applies directly (**Difficulty: trivial/easy** — purely a definition choice).
2. **Explicit finite-$n$ threshold $N_0$ vs. all $n \ge 3$:** The proof derives explicit constants for the upper bound in (B3) for all $n \ge 32$ and proves the lower bound for "all large $n$" ($n \ge N_0(\kappa)$). Replacing asymptotic $O(\cdot)$ error terms with explicit numerical thresholds to cover all $n \ge 3$ (noting that for $3 \le n < N_0$, $\mathrm{Median}(R_n) \in (0,\infty)$ is strictly positive and finite) is routine (**Difficulty: easy**).
3. **High-probability upper/lower bounds vs. median:** The upper bound already holds with probability $\ge 1 - \epsilon$ (by choosing $\delta \propto \epsilon$ and Markov threshold $O(n/\epsilon^2)$), while the lower bound uses the closest pair $i^*$ where $|y_{i^*+1}-y_{i^*}| \ge 1/2$ holds with probability $\approx 0.72$. Achieving probability $\ge 1-\epsilon$ for the lower bound requires checking the $k$-smallest gaps ($k \asymp \log(1/\epsilon)$) simultaneously (**Difficulty: easy**, using the same $2\times 2$ argument on the $k$ smallest gaps whose spacings are $O(k/n^2)$ and isolated from each other and neighbors with high probability).

LOWER BOUND: PROVED. UPPER (median) BOUND: PROVED.
----- PROOF ENDS -----
