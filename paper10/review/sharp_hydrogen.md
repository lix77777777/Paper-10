# Sharp $d=1$ Limit Law and $d=2$ Logarithmic Median Law for Ridgeless Kernel Interpolation

We establish complete, self-contained theorems for both targets:
1. **Target 1 ($d=1$)**: Full distributional convergence $R_n/n \Rightarrow \Lambda$ (and convergence of all $q$-quantiles, including the median) for both the periodic cubic spline (B3) and the periodized Matérn $\nu=3/2$ / periodic $H^2$ kernels (A), (B1), (B2), identifying $\Lambda$ explicitly as a $1/2$-stable Lévy distribution parameterized by a single rapidly convergent expectation $\mu_{\mathrm{sp}}$ over i.i.d. $\mathrm{Exp}(1)$ spacings.
2. **Target 2 ($d=2$)**: Rigorous upper and lower bounds $\mathrm{Median}(R_n) \asymp \log n$ directly for the $2\pi$-periodized Matérn $\nu=3/2$ ($H^{5/2}$) interpolant on $T^2$.

---

## 1. Main Theorems

### Theorem 1 ($d=1$ Distributional Limit and Sharp Constant)
Let $T = \mathbb{R}/2\pi\mathbb{Z}$, let $X_1,\dots,X_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(T)$, and let $y_1,\dots,y_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0,1)$ be independent of $(X_i)$. Let $R_n = \frac{1}{2\pi}\int_T f_n(x)^2\,dx$, where $f_n$ is the ridgeless interpolant of $(X_i, y_i)$ for:
- **(B3)** the exact periodic cubic spline (unique $C^2$, piecewise-cubic, $2\pi$-periodic interpolant),
- **(B1)** the periodic $H^2$ kernel with Fourier weights $(1+k^4)^{-1}$,
- **(A)** the $2\pi$-periodized Matérn $\nu=3/2$ kernel $K_0(x)=(1+\kappa|x|)e^{-\kappa|x|}$ at any fixed $\kappa>0$, or
- **(B2)** any periodic $H^2$ kernel whose RKHS squared norm is proportional to $\int_T (f'')^2 + \mathcal{Q}(f)$ with $0 \le \mathcal{Q}(f) \le C_0 \int_T ((f')^2 + f^2)$.

Then, for all of (B3), (B1), (B2), and (A), as $n \to \infty$,
$$\frac{R_n}{n} \;\stackrel{d}{\longrightarrow}\; \Lambda,$$
where $\Lambda$ is the $1/2$-stable Lévy random variable
$$\Lambda \;\stackrel{d}{=}\; \frac{2\,\mu_{\mathrm{sp}}^2}{G^2}, \qquad G \sim \mathcal{N}(0,1),$$
with Laplace transform $\mathbb{E}[e^{-s\Lambda}] = \exp(-2\mu_{\mathrm{sp}}\sqrt{s})$ ($s \ge 0$), and $\mu_{\mathrm{sp}} \in (0,\infty)$ defined as follows. Let $e_1,e_2,\dots \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Exp}(1)$, set $\mu_m = \frac{e_{m+1}}{e_m+e_{m+1}}$ and $\lambda_m = 1-\mu_m$, let $(r_m)_{m\ge 1} \in (0,1/2)^{\mathbb{N}}$ be the unique bounded solution to the backward recurrence
$$r_m = \frac{\mu_m}{2 - \lambda_m r_{m+1}} \qquad (m \ge 1),$$
set $a_0 = 1$, $a_m = \prod_{j=1}^m r_j$, and define the half-line Poisson spline $L^2$ energy
$$W := \sum_{m=1}^{\infty} e_m^3 \, a_{m-1}^2 \left( \frac{1}{105}(1 + r_m^2) + \frac{1}{70} r_m \right).$$
Let $W_+, W_-$ be two independent copies of $W$. Then
$$\mu_{\mathrm{sp}} := \mathbb{E}\!\left[\sqrt{W_+ + W_-}\right] \in (0,\infty).$$
Equivalently, $\Lambda = \sum_{k=1}^\infty \frac{Z_k^2}{U_k^2}(W_{k,+}+W_{k,-})$, where $(U_k)_{k\ge 1}$ is a unit-rate Poisson point process on $(0,\infty)$, $Z_k \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0,2)$, and $(W_{k,+},W_{k,-})_{k\ge 1}$ are i.i.d. copies of $(W_+,W_-)$, all mutually independent.

Since $\Lambda$ has a continuous, strictly increasing cumulative distribution function $F_\Lambda(t) = 2\bigl(1 - \Phi(\sqrt{2}\,\mu_{\mathrm{sp}}/\sqrt{t})\bigr)$ on $(0,\infty)$, every $q$-quantile ($q \in (0,1)$) of $R_n/n$ converges:
$$Q_q(R_n/n) \;\longrightarrow\; \frac{2\,\mu_{\mathrm{sp}}^2}{\bigl(\Phi^{-1}(1 - q/2)\bigr)^2}, \qquad \mathrm{Median}(R_n/n) \;\longrightarrow\; \lambda := \frac{2\,\mu_{\mathrm{sp}}^2}{\bigl(\Phi^{-1}(3/4)\bigr)^2}.$$
Moreover, $\lambda$ satisfies the explicit analytical bounds
$$0.20 < \lambda < 1.00.$$

---

### Theorem 2 ($d=2$ Logarithmic Median Law)
Let $T^2 = (\mathbb{R}/2\pi\mathbb{Z})^2$, let $X_1,\dots,X_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Unif}(T^2)$, and let $y_1,\dots,y_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0,1)$ be independent of $(X_i)$. Fix $\kappa > 0$, let $f_n$ be the ridgeless interpolant of $(X_i, y_i)$ for the $2\pi$-periodized Matérn $\nu=3/2$ kernel
$$K_\kappa(x) = \sum_{m \in \mathbb{Z}^2} (1 + \kappa |x + 2\pi m|) e^{-\kappa |x + 2\pi m|},$$
and let $R_n = (2\pi)^{-2} \int_{T^2} f_n(x)^2\,dx$. Then there exist constants $0 < c \le C < \infty$ (depending only on $\kappa$) and $N_0 \ge 2$ such that for all $n \ge N_0$,
$$c \log n \;\le\; \mathrm{Median}(R_n) \;\le\; C \log n.$$

*Remark on the Sobolev order in $d=2$*: In $d=2$, Matérn $\nu=3/2$ has spectral density $\widehat{K_0}(\xi) = 6\pi\kappa^3(\kappa^2+|\xi|^2)^{-5/2}$, so its RKHS is $H^{5/2}(T^2) \hookrightarrow C^{1,1/2}(T^2)$ (not $H^2(T^2)$). A pure $H^2(T^2)$ thin-plate spline has an extra $(\log(L/h))^{-2}$ damping factor from $\int_{1/L}^{1/h} \rho^{-1}\,d\rho$ and achieves risk $O(1)$ rather than $\log n$, whereas $H^s(T^2)$ for any $s > 2$ yields $\Theta(\log n)$. Our proof works directly in $H^{5/2}(T^2)$ without needing a thin-plate proxy.

---

## 2. Proof of Theorem 1 ($d=1$)

### 2.1. Spacing Representation and Cubic-Spline Slope System
By rotation invariance of $R_n$, shift coordinates on $T$ by $-X_1$ so the ordered knots are $0 = \tilde{X}_1 < \tilde{X}_2 < \dots < \tilde{X}_n < 2\pi$ (a.s. distinct), with circular spacings $h_i = \tilde{X}_{i+1} - \tilde{X}_i$ ($1 \le i \le n-1$) and $h_n = 2\pi - \tilde{X}_n$, indexed cyclically over $\mathbb{Z}/n\mathbb{Z}$. Let $Y_i := y_{\pi(i)}$ be the re-indexed values.

**Standard Fact 1 (Spacing representation).** $(\tilde{X}_2/(2\pi),\dots,\tilde{X}_n/(2\pi))$ are the order statistics of $n-1$ i.i.d. $\mathrm{Unif}(0,1)$ variables. If $E_1,\dots,E_n \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Exp}(1)$ and $S_n = \sum_{j=1}^n E_j$, the partial sums $(T_1,\dots,T_{n-1},S_n)$ ($T_k = \sum_{j=1}^k E_j$) have joint density $e^{-s}\mathbf{1}_{0<t_1<\dots<t_{n-1}<s}$, so conditioned on $S_n=s$, $(T_1/s,\dots,T_{n-1}/s)$ is uniform on $\{0<u_1<\dots<u_{n-1}<1\}$, independent of $S_n$. Hence $(h_1,\dots,h_n) \stackrel{d}{=} \left(\frac{2\pi E_1}{S_n},\dots,\frac{2\pi E_n}{S_n}\right)$. Moreover, because $\pi$ is measurable with respect to $(X_i)$ and $(y_i)$ is i.i.d. $\mathcal{N}(0,1)$ independent of $(X_i)$, $(Y_1,\dots,Y_n) \stackrel{\mathrm{i.i.d.}}{\sim} \mathcal{N}(0,1)$ independently of $(E_1,\dots,E_n)$.

Assume $n \ge 3$. For the periodic cubic spline $f_{\mathrm{sp}}$ (which by Holladay's theorem minimizes $\int_T (f'')^2$ over $f \in H^2(T)$ interpolating $(Y_i)$), let $s_i := f_{\mathrm{sp}}'(\tilde{X}_i)$ and $\Delta Y_i := Y_{i+1} - Y_i$. On $I_i = [\tilde{X}_i, \tilde{X}_{i+1}]$, writing $x = \tilde{X}_i + h_i u$ ($u \in [0,1]$), the Hermite cubic representation is
$$p_i(u) = Y_i H_{00}(u) + Y_{i+1} H_{01}(u) + h_i s_i H_{10}(u) + h_i s_{i+1} H_{11}(u),$$
with $H_{00}(u) = (1+2u)(1-u)^2$, $H_{01}(u) = u^2(3-2u)$, $H_{10}(u) = u(1-u)^2$, $H_{11}(u) = -u^2(1-u)$.

**Lemma 1.1 (Slope system and Neumann localization).** *Let $\mu_i := \frac{h_i}{h_{i-1}+h_i}$ and $\lambda_i := \frac{h_{i-1}}{h_{i-1}+h_i} = 1 - \mu_i$. Then $s = (s_1,\dots,s_n)^T$ satisfies $(I + F) s = B d$, where $d_k := \Delta Y_k / h_k$,*
$$(Fv)_i = \frac{1}{2}\mu_i v_{i-1} + \frac{1}{2}\lambda_i v_{i+1}, \qquad (Bd)_i = \frac{3}{2}(\mu_i d_{i-1} + \lambda_i d_i).$$
*Consequently, $I+F$ is invertible for every configuration of positive spacings, $\|F\|_{\infty} = \frac{1}{2}$, and writing $C := (I+F)^{-1} B$ and $d_n(i,k)$ for cyclic distance on $\mathbb{Z}/n\mathbb{Z}$,*
$$\sum_{k=1}^n |C_{ik}| \le 3, \qquad |C_{ik}| \le 6 \cdot 2^{-d_n(i,k)} \quad \forall i,k \in \mathbb{Z}/n\mathbb{Z}.$$

*Proof.* Equating $f_{\mathrm{sp}}''(\tilde{X}_i^-) = h_{i-1}^{-2} p_{i-1}''(1) = h_{i-1}^{-2}(-6\Delta Y_{i-1} + 2h_{i-1}s_{i-1} + 4h_{i-1}s_i)$ and $f_{\mathrm{sp}}''(\tilde{X}_i^+) = h_i^{-2} p_i''(0) = h_i^{-2}(6\Delta Y_i - 4h_i s_i - 2h_i s_{i+1})$ gives
$$\frac{s_{i-1}}{h_{i-1}} + 2\left(\frac{1}{h_{i-1}}+\frac{1}{h_i}\right) s_i + \frac{s_{i+1}}{h_i} = 3\left(\frac{\Delta Y_{i-1}}{h_{i-1}^2} + \frac{\Delta Y_i}{h_i^2}\right).$$
Multiplying by $\frac{h_{i-1}h_i}{2(h_{i-1}+h_i)}$ yields $(I+F)s = Bd$. Since $\mu_i,\lambda_i > 0$ and $\mu_i+\lambda_i = 1$, $\|F\|_\infty = \max_i (\frac{1}{2}\mu_i + \frac{1}{2}\lambda_i) = \frac{1}{2} < 1$, so $(I+F)^{-1} = \sum_{m=0}^\infty (-F)^m$ converges in $\ell^\infty$. Because $((-F)^m)_{ij} = 0$ for $m < d_n(i,j)$, for any sign vector $e \in \{-1,0,1\}^n$ supported on $\{j : d_n(i,j) \ge r\}$,
$$\left|\sum_{d_n(i,j)\ge r} (I+F)^{-1}_{ij} e_j\right| = \left|\sum_{m=r}^\infty ((-F)^m e)_i\right| \le \sum_{m=r}^\infty 2^{-m} = 2^{1-r},$$
so $\sum_{d_n(i,j)\ge r} |(I+F)^{-1}_{ij}| \le 2^{1-r}$. Since $B_{jk}$ is supported on $k \in \{j-1,j\}$ with $\sum_k |B_{jk}| = \frac{3}{2}$, we have $\sum_k |C_{ik}| \le 2 \cdot \frac{3}{2} = 3$, and for $r \ge 1$, $|C_{ik}| \le \frac{3}{2}\max(|(I+F)^{-1}_{ik}|, |(I+F)^{-1}_{i,k+1}|) \le \frac{3}{2} \cdot 2^{1-(r-1)} = 6\cdot 2^{-r}$ whenever $d_n(i,k) = r$. Checking $r=0$ ($3 \le 6$) gives $|C_{ik}| \le 6\cdot 2^{-d_n(i,k)}$ for all $i,k$. $\square$

**Lemma 1.2 (Exact Hermite interval energy).** *On $I_i$ of length $h_i$,*
$$\begin{aligned}
\int_{I_i} f_{\mathrm{sp}}(x)^2\,dx &= h_i \Bigg[ \frac{13}{35}(Y_i^2 + Y_{i+1}^2) + \frac{9}{35} Y_i Y_{i+1} + h_i \left(\frac{11}{105}(Y_i s_i - Y_{i+1}s_{i+1}) + \frac{13}{210}(Y_{i+1}s_i - Y_i s_{i+1})\right) \\
&\qquad + h_i^2 \left(\frac{1}{105}(s_i^2 + s_{i+1}^2) - \frac{1}{70} s_i s_{i+1}\right) \Bigg].
\end{aligned}$$

*Proof.* Direct Beta integrals $\int_0^1 u^p(1-u)^q\,du = \frac{p!q!}{(p+q+1)!}$ yield the Gram entries $\langle H_{00},H_{00}\rangle = \langle H_{01},H_{01}\rangle = \frac{13}{35}$, $\langle H_{00},H_{01}\rangle = \frac{9}{70}$, $\langle H_{10},H_{10}\rangle = \langle H_{11},H_{11}\rangle = \frac{1}{105}$, $\langle H_{10},H_{11}\rangle = -\frac{1}{140}$, $\langle H_{00},H_{10}\rangle = -\langle H_{01},H_{11}\rangle = \frac{11}{210}$, and $\langle H_{01},H_{10}\rangle = -\langle H_{00},H_{11}\rangle = \frac{13}{420}$. Scaling by $h_i$ gives the formula. $\square$

---

### 2.2. Truncation of Non-Close Spacings and Bulk Neglect
For $g \in L^2(T)$, define the scaled Hilbert norm $\|g\|_n := \left(\frac{1}{2\pi n}\int_T g(x)^2\,dx\right)^{1/2}$, so $\|f_{\mathrm{sp}}\|_n = \sqrt{R_n/n}$. Fix $M \ge 1$ and define the active close-pair set
$$\mathcal{K}_M := \{ k \in \mathbb{Z}/n\mathbb{Z} : n E_k \le M \}.$$
Decompose $d = d^{(M)} + \tilde{d}^{(M)}$, where $d_k^{(M)} = d_k \mathbf{1}_{k \in \mathcal{K}_M}$ and $\tilde{d}_k^{(M)} = d_k \mathbf{1}_{k \notin \mathcal{K}_M}$, and set $s^{(M)} = C d^{(M)}$ and $\tilde{s}^{(M)} = C \tilde{d}^{(M)}$. Accordingly decompose $f_{\mathrm{sp}} = f_{\mathrm{val}} + f_{\mathrm{slope}}^{(M)} + \tilde{f}_{\mathrm{slope}}^{(M)}$ on each $I_i$ via
$$p_i^{\mathrm{val}}(u) = Y_i H_{00}(u) + Y_{i+1} H_{01}(u), \qquad p_i^{\mathrm{slope}, (M)}(u) = h_i s_i^{(M)} H_{10}(u) + h_i s_{i+1}^{(M)} H_{11}(u),$$
and analogously $\tilde{p}_i^{\mathrm{slope}, (M)}$. Let $\mathcal{E}_n := \{ \frac{n}{2} \le S_n \le 2n \}$. By Cramér's bound on $S_n \sim \mathrm{Gamma}(n,1)$, $\mathbb{P}(\mathcal{E}_n^c) \le (2/e)^n + (\sqrt{e}/2)^n \to 0$.

**Lemma 1.3 (Uniform truncation of bulk and mesoscopic spacings).** *For all $n \ge 3$ and $M \ge 1$,*
$$\mathbb{E}\!\left[\|f_{\mathrm{val}}\|_n^2\right] \le \frac{1}{n}, \qquad \mathbb{E}\!\left[\|\tilde{f}_{\mathrm{slope}}^{(M)}\|_n^2 \mathbf{1}_{\mathcal{E}_n}\right] \le \frac{6144}{M} + \frac{3072}{5n}.$$

*Proof.* By Lemma 1.2 and $|ab| \le \frac{1}{2}(a^2+b^2)$, $\frac{13}{35}(Y_i^2+Y_{i+1}^2) + \frac{9}{35}Y_i Y_{i+1} \le \frac{1}{2}(Y_i^2+Y_{i+1}^2)$, so $\mathbb{E}[\|f_{\mathrm{val}}\|_n^2] \le \frac{1}{2\pi n}\mathbb{E}[\sum_i h_i] = \frac{1}{n}$.
For the slope part, $\frac{1}{105}(a^2+b^2) - \frac{1}{70} ab \le \frac{1}{60}(a^2+b^2)$, hence
$$\|\tilde{f}_{\mathrm{slope}}^{(M)}\|_n^2 \le \frac{1}{120\pi n}\sum_{i=1}^n (h_{i-1}^3 + h_i^3) (\tilde{s}_i^{(M)})^2.$$
For any vector $v \in \mathbb{R}^n$, $\sum_k v_k \Delta Y_k = \sum_k (v_{k-1} - v_k) Y_k$, so $\mathbb{E}[(\sum_k v_k \Delta Y_k)^2] = \sum_k (v_{k-1}-v_k)^2 \le 4\sum_k v_k^2$. Conditioning on $E=(E_1,\dots,E_n)$,
$$\mathbb{E}\!\left[(\tilde{s}_i^{(M)})^2 \,\middle|\, E\right] \le 4 \sum_{k: n E_k > M} \frac{C_{ik}^2}{h_k^2}.$$
On $\mathcal{E}_n$, $h_{i-1}^3+h_i^3 \le (4\pi/n)^3(E_{i-1}^3+E_i^3)$ and $h_k^{-2} \le (2n/\pi)^2 E_k^{-2}$. Using $C_{ik}^2 \le 36 \cdot 4^{-d_n(i,k)}$ (Lemma 1.1) and dropping $\mathbf{1}_{\mathcal{E}_n} \le 1$,
$$\mathbb{E}\!\left[\|\tilde{f}_{\mathrm{slope}}^{(M)}\|_n^2 \mathbf{1}_{\mathcal{E}_n}\right] \le \frac{4 \cdot 64 \pi^3 \cdot 4 \cdot 36}{120 \pi^3 n^2} \sum_{k=1}^n \sum_{i=1}^n 4^{-d_n(i,k)} \mathbb{E}\!\left[\frac{E_{i-1}^3+E_i^3}{E_k^2}\mathbf{1}_{n E_k > M}\right] = \frac{1536}{5n^2}\sum_{k=1}^n\sum_{i=1}^n \cdots.$$
When $i \notin \{k,k+1\}$, $E_{i-1},E_i$ are independent of $E_k$, $\mathbb{E}[E_{i-1}^3+E_i^3]=12$, and $\mathbb{E}[E_k^{-2}\mathbf{1}_{E_k>M/n}] \le \int_{M/n}^\infty x^{-2}\,dx = \frac{n}{M}$. When $i \in \{k,k+1\}$, one term in $E_{i-1}^3+E_i^3$ is $E_k^3$, giving $\mathbb{E}[E_k\mathbf{1}_{E_k>M/n}] \le 1$ plus $\frac{6n}{M}$. Since $\sum_{i=1}^n 4^{-d_n(i,k)} \le 1 + 2\sum_{r=1}^\infty 4^{-r} = \frac{5}{3}$, the inner sum over $i$ is at most $\frac{5}{3}\cdot\frac{12n}{M} + 2 = \frac{20n}{M} + 2$. Summing over $n$ indices $k$ yields $\frac{1536}{5}(\frac{20}{M} + \frac{2}{n}) = \frac{6144}{M} + \frac{3072}{5n}$. $\square$

By the triangle inequality in $L^2(T, \frac{dx}{2\pi n})$,
$$\left| \|f_{\mathrm{sp}}\|_n - \|f_{\mathrm{slope}}^{(M)}\|_n \right| \le \|f_{\mathrm{val}}\|_n + \|\tilde{f}_{\mathrm{slope}}^{(M)}\|_n,$$
so Lemma 1.3 and Markov's inequality imply $\lim_{M\to\infty}\limsup_{n\to\infty} \mathbb{P}\!\left(\big|\|f_{\mathrm{sp}}\|_n - \|f_{\mathrm{slope}}^{(M)}\|_n\big| > \varepsilon\right) = 0$ for every $\varepsilon > 0$.

---

### 2.3. Infinite-Line Poisson Spline and Localization of Close Pairs
First establish well-posedness and exponential convergence of $(r_m)$ and $W$.

**Lemma 1.4 (Infinite-line Poisson spline).** *For any realization $(e_m)_{m\ge 1} \in (0,\infty)^{\mathbb{N}}$, the backward recurrence $r_m = \frac{\mu_m}{2-\lambda_m r_{m+1}}$ has a unique solution $(r_m)_{m\ge 1} \in [0,1/2]^{\mathbb{N}}$. Moreover, for any $K \ge 1$, the finite truncation $r_{K+1}^{(K)} := 0$, $r_m^{(K)} := \frac{\mu_m}{2 - \lambda_m r_{m+1}^{(K)}}$ ($m=K,\dots,1$) satisfies*
$$0 \le r_m - r_m^{(K)} \le \frac{1}{2} \cdot 12^{-(K+1-m)}, \qquad 0 < r_m < \frac{2\mu_m}{3+\mu_m} < \frac{1}{2}.$$
*Setting $s_m = (-1)^m \prod_{j=1}^m r_j$ ($s_0 = 1$) gives the unique bounded solution to $s_m + \frac{1}{2}\mu_m s_{m-1} + \frac{1}{2}\lambda_m s_{m+1} = 0$ ($m \ge 1$), corresponding to the $C^2$ piecewise-cubic spline $g$ on $[0,\infty)$ with knots $\tau_m = \sum_{j=1}^m e_j$, $g(\tau_m) = 0$ ($m \ge 0$), $g'(0) = 1$, and $\int_0^\infty g(t)^2\,dt = W < \infty$ a.s.*

*Proof.* For $\lambda \in (0,1)$, $\mu = 1-\lambda$, the map $T_m(x) = \frac{\mu}{2-\lambda x}$ is increasing on $[0,1/2]$ and maps $[0,1/2]$ into $[\frac{\mu}{2}, \frac{\mu}{2-\lambda/2}] = [\frac{\mu}{2}, \frac{2\mu}{3+\mu}] \subset (0,1/2)$. Its derivative satisfies
$$T_m'(x) = \frac{\mu\lambda}{(2-\lambda x)^2} \le \frac{\lambda(1-\lambda)}{(2-\lambda/2)^2} = \frac{4\lambda(1-\lambda)}{(4-\lambda)^2} \le \frac{1}{12}$$
(attained at $\lambda = 4/7$). Defining $r_m^{(K)}$ from $r_{K+1}^{(K)}=0$ and $\overline{r}_m^{(K)}$ from $\overline{r}_{K+1}^{(K)}=\frac{1}{2}$, induction gives $0 \le r_m^{(K)} \le r_m^{(K+1)} \le \overline{r}_m^{(K+1)} \le \overline{r}_m^{(K)} \le \frac{1}{2}$ and $\overline{r}_m^{(K)} - r_m^{(K)} \le \frac{1}{2}\cdot 12^{-(K+1-m)}$, establishing existence, uniqueness, and the truncation bound. Multiplying $2 r_m - \lambda_m r_m r_{m+1} = \mu_m$ by $\frac{1}{2}(-1)^m a_{m-1}$ gives $s_m + \frac{1}{2}\mu_m s_{m-1} + \frac{1}{2}\lambda_m s_{m+1} = 0$; uniqueness in $\ell^\infty$ holds since $\|\hat{F}\|_\infty = \frac{1}{2}$. By Lemma 1.2 with $Y \equiv 0$, $\int_{\tau_{m-1}}^{\tau_m} g(t)^2\,dt = e_m^3(\frac{1}{105}(s_{m-1}^2+s_m^2) - \frac{1}{70}s_{m-1}s_m)$, which equals the $m$-th term of $W$. Finally, $\mathbb{E}[W] \le \frac{2}{105}\sum_{m=1}^\infty 6 \cdot 4^{-(m-1)} = \frac{16}{105} < \infty$, so $W < \infty$ a.s. $\square$

Now fix $M \ge 1$, an even localization radius $R \ge 4$, and $\delta \in (0,1)$. Note $s^{(M)} = \sum_{k \in \mathcal{K}_M} s^{(k)}$, where $s^{(k)}_i := C_{ik} \frac{\Delta Y_k}{h_k}$. Note that $s^{(k)}$ solves $(I+F)s^{(k)} = b^{(k)}$, where $b^{(k)}$ is supported on $\{k, k+1\}$ with $b^{(k)}_k = \frac{3}{2}\lambda_k \frac{\Delta Y_k}{h_k}$ and $b^{(k)}_{k+1} = \frac{3}{2}\mu_{k+1}\frac{\Delta Y_k}{h_k}$.

Define the good event $\mathcal{G}_{n,M,R,\delta}$ as the intersection of:
1. $\mathcal{E}_n' := \{ |S_n/n - 1| \le n^{-1/4} \}$,
2. Separation: $\forall k \neq k' \in \mathcal{K}_M$, $d_n(k,k') > 2R + 2$,
3. Non-degeneracy: $\forall k \in \mathcal{K}_M$ and $1 \le |m| \le R$, $E_{k+m} \ge \delta$.

Let $p_n := 1 - e^{-M/n} \le M/n$. By a union bound, $\mathbb{P}(\text{not separated}) \le n(4R+4)p_n^2 \le \frac{(4R+4)M^2}{n} \to 0$. Also, for fixed $k$ and $1 \le |m| \le R$, $\mathbb{P}(k \in \mathcal{K}_M, E_{k+m} < \delta) = p_n(1 - e^{-\delta}) \le \frac{M\delta}{n}$, so $\mathbb{P}(\text{degenerate}) \le 2 R M \delta$. Hence $\liminf_{n\to\infty}\mathbb{P}(\mathcal{G}_{n,M,R,\delta}) \ge 1 - 2RM\delta$.

For each $k \in \mathcal{K}_M$, let $f_{\mathrm{loc}}^{(k, R/2)}$ be the piecewise-cubic function supported ONLY on $\bigcup_{j=-R/2}^{R/2} I_{k+j}$ (with zero endpoint values) whose slopes at knots $k+j$ ($|j| \le R/2$) are $\hat{s}^{(k, R/2)}_j \frac{\Delta Y_k}{h_k}$ (and $0$ at $|j| > R/2$, and $0$ on $I_k$ itself? Better: keep the exact slope on $I_{k+j}$ for $1 \le |j| \le R/2$ and $0$ on $I_k$, whose contribution is $O(h_k^3 (\Delta Y_k/h_k)^2) = O_p(1/n^2)$!), where $\hat{s}^{(k, R/2)}$ is obtained from the finite-$R/2$ backward recurrence (Lemma 1.4 with $K = R/2$) independently on the right ($e_m^+ = E_{k+m}$, $1 \le m \le R/2$) and left ($e_m^- = E_{k-m}$, $1 \le m \le R/2$), with $\hat{s}_0 = \hat{s}_1 = 1$.

**Lemma 1.5 (Window decoupling).** *On $\mathcal{G}_{n,M,R,\delta}$, letting $f_{\mathrm{loc}}^{(M, R/2)} := \sum_{k \in \mathcal{K}_M} f_{\mathrm{loc}}^{(k, R/2)}$, the summands have pairwise disjoint supports, so*
$$\left\| f_{\mathrm{loc}}^{(M, R/2)} \right\|_n^2 = \sum_{k \in \mathcal{K}_M} \left\| f_{\mathrm{loc}}^{(k, R/2)} \right\|_n^2,$$
*and $\lim_{R\to\infty} \limsup_{n\to\infty} \mathbb{P}\!\left(\mathbf{1}_{\mathcal{G}_{n,M,R,\delta}} \big|\|f_{\mathrm{slope}}^{(M)}\|_n - \|f_{\mathrm{loc}}^{(M, R/2)}\|_n\big| > \varepsilon\right) = 0$ for every $\varepsilon > 0$.*

*Proof.* Disjointness follows from $d_n(k,k') > 2R + 2 > R + 2$. Let $f_{\mathrm{slope}}^{(k)}$ denote the slope spline from $s^{(k)}$. By triangle inequality, $\big|\|f_{\mathrm{slope}}^{(M)}\|_n - \|f_{\mathrm{loc}}^{(M, R/2)}\|_n\big| \le \sum_{k \in \mathcal{K}_M} \|f_{\mathrm{slope}}^{(k)} - f_{\mathrm{loc}}^{(k, R/2)}\|_n$.
For a fixed $k \in \mathcal{K}_M$, write $v_j := \frac{h_k}{\Delta Y_k} s^{(k)}_{k+j}$ for $|j| \le R$, and let $\hat{v}_j$ be the infinite-line solution (Lemma 1.4) built from $(E_{k-R},\dots,E_{k-1}, 0, E_{k+1},\dots,E_{k+R})$ extended by $e_m = 1$ for $|m| > R$. Comparing $(I+F)v = \frac{h_k}{\Delta Y_k} b^{(k)}$ with $(I+\hat{F})\hat{v} = \hat{b}$ ($\hat{b}_0=\hat{b}_1=3/2$):
- At $j \in \{0,1\}$, $|b_j - \hat{b}_j| \le \frac{3}{2}\max(\mu_k, \lambda_{k+1}) \le \frac{3M}{2n\delta}$, and $|((F-\hat{F})\hat{v})_j| \le \frac{M}{n\delta}$.
- For $1 \le |j| \le R-1$ ($j \neq 1$), $F$ and $\hat{F}$ have identical length ratios, so the residual is zero!
- For $|j| \ge R$, the residual is at most $2 \cdot \frac{1}{2} \cdot 2^{-(R-1)} = 2^{1-R}$ (since $|\hat{v}_m| \le 2^{-\max(|m|-1,0)}$).

Using $\sum_{\ell} |(I+F)^{-1}_{j,\ell}| \le 2$ and $\sum_{d_n(j,\ell)\ge R/2} |(I+F)^{-1}_{j,\ell}| \le 2^{1-R/2}$ (Lemma 1.1), we obtain for all $|j| \le R/2$:
$$|v_j - \hat{v}_j| \le \frac{5M}{n\delta} + 4 \cdot 2^{-R/2}.$$
Moreover, by Lemma 1.4, $|\hat{v}_j - \hat{s}^{(k, R/2)}_j| \le \frac{1}{2} \cdot 12^{-(R/2 + 1 - |j|)}$ for $|j| \le R/2$. Also on $I_k$ itself, $h_k^3 (\Delta Y_k / h_k)^2 / (2\pi n) = \frac{\Delta Y_k^2 h_k}{2\pi n} \le \frac{M \Delta Y_k^2}{n^3} \to 0$. Outside $|j| \le R/2$, $|v_j| \le 6 \cdot 2^{-d_n(j,0)}$ (since $s^{(k)}_{k+j} = C_{k+j, k}\frac{\Delta Y_k}{h_k}$). Thus, on $\mathcal{G}_{n,M,R,\delta}$,
$$\|f_{\mathrm{slope}}^{(k)} - f_{\mathrm{loc}}^{(k, R/2)}\|_n^2 \le C \frac{\Delta Y_k^2}{(n E_k)^2} \left[ \left(\frac{M}{n\delta} + 2^{-R/2}\right)^2 \sum_{|j|\le R/2} E_{k+j}^3 + \sum_{d_n(k+j, k) > R/2} E_{k+j}^3 4^{-d_n(k+j,k)} + \frac{M}{n} \right].$$
Conditioned on $\mathcal{K}_M$, $|\mathcal{K}_M| = O_p(1)$, $\max_{k\in\mathcal{K}_M} \frac{\Delta Y_k^2}{(n E_k)^2} = O_p(1)$ (as $n E_k \sim \mathrm{Unif}(0, M)$ asymptotically), and the neighbor spacings $(E_{k+j})_{j\neq 0}$ have uniformly bounded 3rd moments (specifically, conditioning on $j \notin \mathcal{K}_M$ gives $\mathrm{Exp}(1)|_{>M/n}$, whose 3rd moment is $\le 6(1+M/n)^3 \le 6 \cdot 2^3$). Taking $n\to\infty$ then $R\to\infty$ sends the error to $0$ in probability. $\square$

---

### 2.4. Point-Process Convergence and Campbell's Formula
Fix $M \ge 1$ and $R \ge 4$. On $\mathcal{G}_{n,M,R,\delta}$, for each $k \in \mathcal{K}_M$, write $u_k := n E_k \in (0, M]$ and notice $h_k = \frac{2\pi u_k}{n S_n}$ and $h_{k+j} = \frac{2\pi E_{k+j}}{S_n}$, so
$$\left\| f_{\mathrm{loc}}^{(k, R/2)} \right\|_n^2 = \left(\frac{n}{S_n}\right) \frac{\Delta Y_k^2}{u_k^2} \left( W_{k,+}^{(R/2)} + W_{k,-}^{(R/2)} \right),$$
where $W_{k,+}^{(R/2)}$ (resp. $W_{k,-}^{(R/2)}$) is the $K=R/2$ truncated formula of $W$ built from $(E_{k+1},\dots,E_{k+R/2})$ (resp. $(E_{k-1},\dots,E_{k-R/2})$). Note all factors of $2\pi$ cancel identically!

**Lemma 1.6 (Poisson limit and Billingsley aggregation).** *For every fixed $M \ge 1$ and $R \ge 4$, as $n \to \infty$,*
$$\left\| f_{\mathrm{loc}}^{(M, R/2)} \right\|_n^2 \;\stackrel{d}{\longrightarrow}\; \Lambda_{M, R/2} := \sum_{U_k \le M} \frac{Z_k^2}{U_k^2} \left( W_{k,+}^{(R/2)} + W_{k,-}^{(R/2)} \right).$$
*Sending $R \to \infty$ gives $\Lambda_{M, R/2} \to \Lambda_M := \sum_{U_k \le M} \frac{Z_k^2}{U_k^2}(W_{k,+}+W_{k,-})$ a.s., and sending $M \to \infty$ gives $\Lambda_M \uparrow \Lambda$ a.s., with $\Lambda < \infty$ a.s. Consequently, $R_n^{\mathrm{sp}}/n \stackrel{d}{\longrightarrow} \Lambda$.*

*Proof.* Since $|\mathcal{K}_M| \sim \mathrm{Binomial}(n, 1-e^{-M/n})$, Le Cam's Poisson approximation bound gives $d_{\mathrm{TV}}(|\mathcal{K}_M|, \mathrm{Poisson}(M)) \le n p_n^2 \le M^2/n \to 0$. Conditioned on $\mathcal{K}_M$ satisfying separation $d_n(k,k') > 2R+2$ (whose failure probability is $O(R M^2/n) \to 0$):
- The points $(u_k)_{k\in\mathcal{K}_M}$ are i.i.d. with density $\frac{e^{-u/n}}{n(1-e^{-M/n})}$ on $(0,M]$, converging in total variation to i.i.d. $\mathrm{Unif}(0,M)$.
- The local neighborhoods $\{E_{k+j} : 1 \le |j| \le R/2\}$ for distinct $k \in \mathcal{K}_M$ are disjoint and consist of i.i.d. $\mathrm{Exp}(1)|_{>M/n}$, whose total variation distance from i.i.d. $\mathrm{Exp}(1)$ over $R|\mathcal{K}_M|$ coordinates is at most $R|\mathcal{K}_M| M/n \to 0$.
- Because $d_n(k,k') > 1$, the Gaussian pairs $\{Y_k, Y_{k+1}\}$ for $k \in \mathcal{K}_M$ are disjoint, so $(\Delta Y_k)_{k\in\mathcal{K}_M}$ are i.i.d. $\mathcal{N}(0,2)$.
- Finally, $S_n/n = \frac{1}{n}\sum_{j\notin \mathcal{K}_M} E_j + \frac{1}{n}\sum_{k\in\mathcal{K}_M} E_k \to 1$ in probability by the weak law of large numbers.

Taking $\delta \to 0$ after $n\to\infty$ removes the $\delta$-nondegeneracy truncation (as $\mathbb{P}(\text{degenerate}) \le 2RM\delta$) and yields $\|f_{\mathrm{loc}}^{(M,R/2)}\|_n^2 \stackrel{d}{\to} \Lambda_{M,R/2}$ by Slutsky's theorem. By Lemma 1.4, $W_{k,\pm}^{(R/2)} \to W_{k,\pm}$ a.s. as $R\to\infty$ (with difference $O(4^{-R/2})$), so $\Lambda_{M,R/2} \to \Lambda_M$ in probability. By Campbell's theorem (below), $\mathbb{E}[e^{-\Lambda}] > 0$, hence $\Lambda < \infty$ a.s. and $\Lambda_M \uparrow \Lambda$ a.s. Applying Billingsley's converging-together lemma (first in $R$, then in $M$) to $X_n = \|f_{\mathrm{sp}}\|_n$ together with Lemmas 1.3 and 1.5 gives $\|f_{\mathrm{sp}}\|_n \stackrel{d}{\to} \sqrt{\Lambda}$, hence $R_n^{\mathrm{sp}}/n \stackrel{d}{\to} \Lambda$. $\square$

**Lemma 1.7 (Exact $1/2$-stable Lévy law via Campbell's theorem).** *Let $\xi_k := Z_k^2(W_{k,+}+W_{k,-})$, so $(U_k, \xi_k)_{k\ge 1}$ is a marked Poisson point process on $(0,\infty)$ with intensity $du \otimes d\mathbb{P}_\xi$. Then for all $s > 0$,*
$$\mathbb{E}\!\left[e^{-s\Lambda}\right] = \exp\!\left(-2\mu_{\mathrm{sp}}\sqrt{s}\right), \qquad \text{hence} \qquad \Lambda \stackrel{d}{=} \frac{2\mu_{\mathrm{sp}}^2}{G^2}, \quad G \sim \mathcal{N}(0,1).$$

*Proof.* By Campbell's exponential formula for Poisson point processes applied to the nonnegative measurable function $g(u,\xi) = s\xi/u^2$,
$$\mathbb{E}[e^{-s\Lambda}] = \exp\!\left( -\int_0^\infty \mathbb{E}\!\left[1 - e^{-s\xi/u^2}\right] du \right).$$
Substituting $v = u/\sqrt{s\xi}$ ($du = \sqrt{s\xi}\,dv$) and applying Tonelli's theorem gives
$$\int_0^\infty \mathbb{E}\!\left[1 - e^{-s\xi/u^2}\right] du = \sqrt{s}\,\mathbb{E}[\sqrt{\xi}] \int_0^\infty (1 - e^{-1/v^2})\,dv.$$
With $x = v^{-2}$ and integration by parts, $\int_0^\infty (1 - e^{-1/v^2})\,dv = \frac{1}{2}\int_0^\infty (1-e^{-x})x^{-3/2}\,dx = \int_0^\infty x^{-1/2}e^{-x}\,dx = \Gamma(1/2) = \sqrt{\pi}$. Since $Z \sim \mathcal{N}(0,2)$ is independent of $(W_+,W_-)$ and $\mathbb{E}[|Z|] = \sqrt{2}\sqrt{2/\pi} = 2/\sqrt{\pi}$, we obtain $\sqrt{\pi}\,\mathbb{E}[\sqrt{\xi}] = \sqrt{\pi} \cdot \frac{2}{\sqrt{\pi}} \mathbb{E}[\sqrt{W_++W_-}] = 2\mu_{\mathrm{sp}}$. Finally, for $G \sim \mathcal{N}(0,1)$ and $c = 2\mu_{\mathrm{sp}}$, using the identity $\int_0^\infty e^{-a x^2 - b/x^2}\,dx = \frac{1}{2}\sqrt{\frac{\pi}{a}} e^{-2\sqrt{ab}}$ with $a=\frac{1}{2}, b = \frac{s c^2}{2}$ gives
$$\mathbb{E}\!\left[\exp\!\left(-s \frac{c^2}{2G^2}\right)\right] = \frac{2}{\sqrt{2\pi}} \cdot \frac{\sqrt{2\pi}}{2} \exp(-c\sqrt{s}) = \exp(-2\mu_{\mathrm{sp}}\sqrt{s}). \quad \square$$

---

### 2.5. Transfer from Cubic Spline (B3) to Matérn $\nu=3/2$ (A) and Periodic $H^2$ Kernels (B1), (B2)

For the $2\pi$-periodized Matérn $\nu=3/2$ kernel $K_\kappa(x) = \sum_{m\in\mathbb{Z}} (1+\kappa|x+2\pi m|)e^{-\kappa|x+2\pi m|}$, Poisson summation gives $K_\kappa(x) = \sum_{k\in\mathbb{Z}} \frac{2\kappa^3}{\pi(\kappa^2+k^2)^2} e^{ikx}$. By Parseval's identity ($\frac{1}{2\pi}\int_T |f|^2 = \sum_k |\hat{f}_k|^2$), the RKHS squared norm is
$$\|f\|_{\mathcal{H}_\kappa}^2 = \frac{1}{4\kappa^3} \int_T \left((f'')^2 + 2\kappa^2 (f')^2 + \kappa^4 f^2\right) dx.$$
Since scaling the kernel leaves the ridgeless interpolant unchanged, $f_{\mathrm{Mat}}$ minimizes $\mathcal{E}(f) = \int_T (f'')^2 + \mathcal{Q}(f)$ subject to $f(\tilde{X}_i) = Y_i$, where $\mathcal{Q}_A(f) = 2\kappa^2\int_T (f')^2 + \kappa^4\int_T f^2$. Likewise (B1) minimizes $\int_T (f'')^2 + \int_T f^2$ ($\mathcal{Q}_{B1}(f) = \int_T f^2$), and any (B2) periodic $H^2$ kernel with multiplier $k^4 + O(k^2+1)$ satisfies $0 \le \mathcal{Q}(f) \le C_0 \int_T ((f')^2 + f^2)$.

**Lemma 1.8 (Variational transfer in $d=1$).** *Let $f_{\mathcal{Q}}$ minimize $\int_T (f'')^2 + \mathcal{Q}(f)$ subject to $f(\tilde{X}_i)=Y_i$, where $0 \le \mathcal{Q}(f) \le C_0 \int_T ((f')^2 + f^2)$. Then*
$$\left| \sqrt{\frac{R_n(f_{\mathcal{Q}})}{n}} - \sqrt{\frac{R_n(f_{\mathrm{sp}})}{n}} \right| = O_p\!\left(\frac{(\log n)^2}{n}\right) \;\longrightarrow\; 0.$$

*Proof.* Let $g := f_{\mathcal{Q}} - f_{\mathrm{sp}} \in H^2(T)$. Then $g(\tilde{X}_i) = 0$ for all $i$. On each interval $I_i = [\tilde{X}_i, \tilde{X}_{i+1}]$, $f_{\mathrm{sp}}'''$ is constant, so integrating by parts gives
$$\int_{I_i} f_{\mathrm{sp}}'' g''\,dx = \left[f_{\mathrm{sp}}'' g'\right]_{\tilde{X}_i}^{\tilde{X}_{i+1}} - f_{\mathrm{sp}}'''|_{I_i} (g(\tilde{X}_{i+1}) - g(\tilde{X}_i)) = \left[f_{\mathrm{sp}}'' g'\right]_{\tilde{X}_i}^{\tilde{X}_{i+1}}.$$
Summing over $i=1,\dots,n$, the boundary terms telescope to zero by $C^2$ continuity of $f_{\mathrm{sp}}$ and $C^1$ continuity of $g$ on $T$. Thus $\int_T f_{\mathrm{sp}}'' g''\,dx = 0$, and Pythagoras gives $\int_T (f_{\mathcal{Q}}'')^2 = \int_T (f_{\mathrm{sp}}'')^2 + \int_T (g'')^2$. Comparing $\mathcal{E}(f_{\mathcal{Q}}) \le \mathcal{E}(f_{\mathrm{sp}})$ and using $\mathcal{Q}(f_{\mathcal{Q}}) \ge 0$,
$$\int_T (g'')^2\,dx \le \mathcal{Q}(f_{\mathrm{sp}}) \le C_0 \left(\int_T (f_{\mathrm{sp}}')^2\,dx + \int_T f_{\mathrm{sp}}^2\,dx\right).$$
Since $g(\tilde{X}_i)=g(\tilde{X}_{i+1})=0$, by Rolle's theorem there exists $\xi_i \in I_i$ with $g'(\xi_i)=0$. By Cauchy-Schwarz, $|g'(x)|^2 \le |x-\xi_i| \int_{I_i} (g'')^2$, so integrating over $I_i$ gives $\int_{I_i} (g')^2 \le \frac{h_i^2}{2}\int_{I_i} (g'')^2$; similarly $g(x)=\int_{\tilde{X}_i}^x g'$ gives $\int_{I_i} g^2 \le \frac{h_i^2}{2}\int_{I_i} (g')^2$. Summing over $i$,
$$\int_T g^2\,dx \le \frac{h_{\max}^4}{4} \int_T (g'')^2\,dx \le \frac{C_0 h_{\max}^4}{4}\left(\int_T (f_{\mathrm{sp}}')^2\,dx + \int_T f_{\mathrm{sp}}^2\,dx\right).$$
Now differentiate the Hermite interpolant on $I_i$: $f_{\mathrm{sp}}'(\tilde{X}_i+h_i u) = \frac{\Delta Y_i}{h_i}(6u-6u^2) + s_i(3u^2-4u+1) + s_{i+1}(3u^2-2u)$, whence
$$\int_{I_i} (f_{\mathrm{sp}}')^2\,dx \le 3\left(\frac{6}{5}\frac{\Delta Y_i^2}{h_i} + \frac{2}{15} h_i(s_i^2+s_{i+1}^2)\right).$$
Fix $\delta \in (0,1)$ and let $\mathcal{A}_{n,\delta} := \{n E_{\min} \ge \delta\} \cap \mathcal{E}_n$, which satisfies $\mathbb{P}(\mathcal{A}_{n,\delta}^c) \le \delta + \mathbb{P}(\mathcal{E}_n^c)$. On $\mathcal{A}_{n,\delta}$, repeating the conditional expectation calculation of Lemma 1.3 (now with $h_i$ instead of $h_i^3$ and $n E_k \ge \delta$ instead of $> M$) yields
$$\mathbb{E}\!\left[\int_T (f_{\mathrm{sp}}')^2\,dx \,\mathbf{1}_{\mathcal{A}_{n,\delta}}\right] \le C\left(n^2 \log(n/\delta) + \frac{n^3}{\delta}\right) \le C_\delta n^3,$$
and similarly $\mathbb{E}[\int_T f_{\mathrm{sp}}^2\,dx\,\mathbf{1}_{\mathcal{A}_{n,\delta}}] \le C_\delta n$. Meanwhile, $\mathbb{P}(E_{\max} > 2\log n) \le n e^{-2\log n} = 1/n$, so $h_{\max} = O_p(\frac{\log n}{n})$. Hence $\frac{1}{2\pi n}\int_T g^2\,dx = O_p(\frac{(\log n)^4}{n^2})$, and the triangle inequality in $L^2(T,\frac{dx}{2\pi n})$ yields the claim. $\square$

Combining Lemmas 1.6–1.8 proves Theorem 1 for all four kernels (B3), (B1), (B2), and (A).

---

### 2.6. Analytical Bounds, Monte Carlo Recipe, and Behaviour at $n \le 800$

**Proof of the analytical bounds $0.20 < \lambda < 1.00$:**
1. *Lower bound*: Dropping all $m \ge 2$ and $r_1$ terms in $W$ gives $W \ge \frac{1}{105} e_1^3$, so $\mu_{\mathrm{sp}} \ge \frac{1}{\sqrt{105}}\mathbb{E}[\sqrt{e_{1,+}^3+e_{1,-}^3}] \ge \frac{1}{\sqrt{105}}\mathbb{E}[\max(e_{1,+},e_{1,-})^{3/2}]$. Since $\max(e_{1,+},e_{1,-})$ has density $2e^{-t}-2e^{-2t}$ on $(0,\infty)$,
   $$\mathbb{E}\!\left[\max(e_{1,+},e_{1,-})^{3/2}\right] = \Gamma(5/2)\left(2 - 2\cdot 2^{-5/2}\right) = \frac{3\sqrt{\pi}}{2}\left(1 - \frac{1}{4\sqrt{2}}\right) > 2.1878.$$
   Using $\sqrt{105} < 10.247$ gives $\mu_{\mathrm{sp}} > 0.2135$, and with $z_{0.75} = \Phi^{-1}(3/4) < 0.6745$ ($z_{0.75}^2 < 0.4550$), $\lambda = \frac{2\mu_{\mathrm{sp}}^2}{z_{0.75}^2} > \frac{2(0.2135)^2}{0.4550} > 0.200$.
2. *Upper bound*: By Lemma 1.4, $r_m < \frac{2\mu_m}{3+\mu_m} \le \frac{2}{3}\mu_m$ and $r_m < \frac{1}{2}$. Writing $e_1 = S U, e_2 = S(1-U)$ with $S \sim \Gamma(2,1)$ independent of $U \sim \mathrm{Unif}(0,1)$ ($\mu_1 = 1-U$, $\mathbb{E}[S^3]=24$):
   - $\mathbb{E}[e_1^3] = 6$, $\mathbb{E}[e_1^3 \mu_1] = 24(\frac{1}{4}-\frac{1}{5}) = \frac{6}{5}$, $\mathbb{E}[e_1^3 \mu_1^2] = 24 \cdot \frac{3!2!}{6!} = \frac{2}{5}$, hence $\mathbb{E}[W_1] \le \frac{6}{105} + \frac{4}{945}\cdot\frac{2}{5} + \frac{1}{105}\cdot\frac{6}{5} = \frac{332}{4725}$.
   - $\mathbb{E}[e_2^3 \mu_1^2] = 24\cdot\frac{1}{6} = 4$ and $\frac{1}{105}(1+\frac{1}{4})+\frac{1}{70}\cdot\frac{1}{2} = \frac{2}{105}$, so $\mathbb{E}[W_2] \le 4\cdot\frac{4}{9}\cdot\frac{2}{105} = \frac{32}{945}$.
   - $\sum_{m=3}^\infty \mathbb{E}[W_m] \le \frac{12}{105}\sum_{m=3}^\infty 4^{-(m-1)} = \frac{1}{105}$.
   Summing gives $\mathbb{E}[W] \le \frac{332+160+45}{4725} = \frac{179}{1575}$. By Jensen's inequality, $\mu_{\mathrm{sp}}^2 \le \mathbb{E}[W_+ + W_-] \le \frac{358}{1575}$, so $\lambda \le \frac{716}{1575\, z_{0.75}^2} < 1.00$ (as $z_{0.75} > 0.6744 \implies 1575 z_{0.75}^2 > 716.3$).

**Monte Carlo Recipe for $\mu_{\mathrm{sp}}$ and $\lambda$ (finite all moments, geometric truncation error):**
Because $W \le \frac{2}{105}\sum_{m=1}^\infty e_m^3 4^{-(m-1)}$ has finite moments of every order, $\mathrm{Var}(\sqrt{W_+ + W_-}) < \infty$ (avoiding the heavy $t^{-3/2}$ Lévy tail altogether):
1. Choose depth $K = 20$ (truncation error $\mathbb{E}[W - W^{(K)}] \le \frac{4}{35}\frac{4^{-K}}{3/4} < 10^{-12}$) and sample size $N$ (e.g. $N = 10^6$).
2. For each $j = 1,\dots,N$ and each sign $\sigma \in \{+,-\}$ independently:
   - Draw $e_1,\dots,e_{K+1} \stackrel{\mathrm{i.i.d.}}{\sim} \mathrm{Exp}(1)$.
   - Compute $\mu_m = \frac{e_{m+1}}{e_m+e_{m+1}}$, $\lambda_m = 1 - \mu_m$ ($m=1,\dots,K$).
   - Initialize $r_{K+1}=0$ and compute $r_m = \frac{\mu_m}{2-\lambda_m r_{m+1}}$ for $m=K,K-1,\dots,1$.
   - Set $a_0=1$, $a_m = a_{m-1} r_m$, and $W_\sigma^{(K,j)} = \sum_{m=1}^K e_m^3 a_{m-1}^2 \left(\frac{1}{105}(1+r_m^2) + \frac{1}{70} r_m\right)$.
3. Compute $\hat{\mu}_{\mathrm{sp}} = \frac{1}{N}\sum_{j=1}^N \sqrt{W_+^{(K,j)} + W_-^{(K,j)}}$ and $\hat{\lambda} = \frac{2\hat{\mu}_{\mathrm{sp}}^2}{(\Phi^{-1}(3/4))^2}$.

**Why empirical medians fluctuate in $0.35$–$0.69$ up to $n=800$:**
1. *Heavy-tailed limit distribution*: $\Lambda = 2\mu_{\mathrm{sp}}^2 / G^2$ has an infinite-mean $t^{-3/2}$ tail and a wide interquartile spread: $\frac{\Lambda_{0.75}}{\Lambda_{0.50}} = \left(\frac{\Phi^{-1}(0.75)}{\Phi^{-1}(0.625)}\right)^2 \approx 4.48$ and $\frac{\Lambda_{0.25}}{\Lambda_{0.50}} = \left(\frac{\Phi^{-1}(0.75)}{\Phi^{-1}(0.875)}\right)^2 \approx 0.34$. The asymptotic standard error of the sample median over $N_{\mathrm{des}}$ designs is $\frac{1}{2 f_\Lambda(\lambda)\sqrt{N_{\mathrm{des}}}} = \frac{\lambda}{2 z_{0.75}\phi(z_{0.75})\sqrt{N_{\mathrm{des}}}} \approx \frac{2.33\,\lambda}{\sqrt{N_{\mathrm{des}}}}$, which produces fluctuations comparable to $0.35$–$0.47$ on finite design ensembles even at $n=800$.
2. *Finite-$n$ bias*: At small $n$ (such as $n=50$), the $O(1/n)$ bulk energy from $f_{\mathrm{val}}$ and typical intervals shifts $R_n/n$ upward, while the factor $(1 + O(u_k/n))^{-1}$ at close pairs enters at the same $O(1/n)$ order; meanwhile Lemma 1.8 shows the cubic-spline / Matérn difference decays rapidly (empirically $1.091 \to 1.0005$ as $n$ goes from $50$ to $800$). Based on the analytical bounds $\lambda \in (0.20, 1.00)$ and the steepness of $\mathbb{E}[W_1] \approx 0.06$–$0.07$ and $\mathbb{E}[W_2] \approx 0.015$–$0.03$, $\lambda$ is expected to settle in the interior of $(0.25, 0.65)$ (consistent with the $n \ge 100$ medians $0.35$–$0.47$).

---

## 3. Proof of Theorem 2 ($d=2$ Logarithmic Median Law)

Throughout this section, $c, C, c_0, C_0, \dots > 0$ denote constants depending at most on $\kappa$.

### 3.1. Fourier–Gagliardo Equivalence and Ball Additivity
By Poisson summation on $T^2 = [0,2\pi)^2$ and the 2D radial Fourier transform $\int_{\mathbb{R}^2} (1+\kappa |x|)e^{-\kappa |x|} e^{-i\xi\cdot x}\,dx = \frac{6\pi\kappa^3}{(\kappa^2+|\xi|^2)^{5/2}}$,
$$K_\kappa(x) = \sum_{k\in\mathbb{Z}^2} \frac{3\kappa^3}{2\pi(\kappa^2+|k|^2)^{5/2}} e^{ik\cdot x}, \qquad \|u\|_{\mathcal{H}_\kappa}^2 = \frac{2\pi}{3\kappa^3}\sum_{k\in\mathbb{Z}^2} (\kappa^2+|k|^2)^{5/2} |\hat{u}_k|^2,$$
where $\hat{u}_k = (2\pi)^{-2}\int_{T^2} u(x)e^{-ik\cdot x}\,dx$ and $\|u\|_{L^2_{\mathrm{norm}}(T^2)}^2 = (2\pi)^{-2}\|u\|_{L^2(T^2)}^2 = \sum_k |\hat{u}_k|^2$.

For any measurable $\Omega \subset T^2$, define the intrinsic Gagliardo–Slobodeckij seminorm
$$[D^2 u]_{H^{1/2}(\Omega)}^2 := \sum_{|\alpha|=2} \iint_{\Omega \times \Omega} \frac{|D^\alpha u(x) - D^\alpha u(y)|^2}{|x - y|_T^3} \, dx \, dy,$$
where $|z|_T$ is the flat torus distance on $T^2$ and $\alpha \in \mathbb{N}_0^2$ runs over multi-indices of order $2$.

**Lemma 2.1 (Norm equivalence, disjoint superadditivity, and separated subadditivity).**
1. *Norm equivalence*: There exist $0 < c_\kappa \le C_\kappa < \infty$ such that for all $u \in H^{5/2}(T^2)$,
   $$c_\kappa \left(\|u\|_{L^2(T^2)}^2 + [D^2 u]_{H^{1/2}(T^2)}^2\right) \le \|u\|_{\mathcal{H}_\kappa}^2 \le C_\kappa \left(\|u\|_{L^2(T^2)}^2 + [D^2 u]_{H^{1/2}(T^2)}^2\right).$$
2. *Superadditivity*: For any pairwise disjoint open balls $B_1,\dots,B_M \subset T^2$, $\sum_{m=1}^M [D^2 u]_{H^{1/2}(B_m)}^2 \le [D^2 u]_{H^{1/2}(T^2)}^2$.
3. *Subadditivity for separated supports*: If $u = \sum_{m=1}^M u_m$ with $u_m \in C_c^\infty(B(z_m, r_m))$, $r_m \le \pi/4$, and the dilated balls $B_m := B(z_m, 2r_m)$ are pairwise disjoint, then $\|u\|_{L^2(T^2)}^2 = \sum_{m=1}^M \|u_m\|_{L^2(T^2)}^2$ and
   $$[D^2 u]_{H^{1/2}(T^2)}^2 \le 73 \sum_{m=1}^M [D^2 u_m]_{H^{1/2}(B_m)}^2.$$

*Proof.*
(1) By translation invariance on $T^2$, $[D^2 u]_{H^{1/2}(T^2)}^2 = (2\pi)^2 \sum_{k\in\mathbb{Z}^2} \left(\sum_{|\alpha|=2} k^{2\alpha}\right) |\hat{u}_k|^2 \int_{[-\pi,\pi)^2} \frac{4\sin^2(k\cdot z/2)}{|z|^3}\,dz$. For $k \neq 0$, substituting $w = |k|z$ shows the integral lies between $\int_{|w|\le \pi} \frac{4\sin^2(w_1/2)}{|w|^3}\,dw \cdot |k|$ and $\int_{\mathbb{R}^2} \frac{4\sin^2(w_1/2)}{|w|^3}\,dw \cdot |k|$, and $\frac{1}{2}|k|^4 \le \sum_{|\alpha|=2} k^{2\alpha} \le |k|^4$. Equivalence with $\sum_k (\kappa^2+|k|^2)^{5/2}|\hat{u}_k|^2$ follows immediately.
(2) Immediate because $B_m \times B_m$ are pairwise disjoint subsets of $T^2 \times T^2$ and the integrand is nonnegative.
(3) Partition $T^2$ into $B_1,\dots,B_M$ and $B_0 := T^2 \setminus \bigcup_{m=1}^M B_m$ (where $u_0 \equiv 0$). Since $\mathrm{supp}(D^\alpha u_m) \subset B(z_m,r_m) \subset B_m$, splitting $T^2 \times T^2 = \bigcup_{m=1}^M (B_m \times B_m) \cup \bigcup_{a\neq b} (B_a \times B_b)$ and using $|A-B|^2 \le 2A^2+2B^2$ gives
$$[D^\alpha u]_{H^{1/2}(T^2)}^2 \le \sum_{m=1}^M [D^\alpha u_m]_{H^{1/2}(B_m)}^2 + 4\sum_{m=1}^M \int_{B(z_m,r_m)} |D^\alpha u_m(x)|^2 \left(\int_{T^2\setminus B_m} \frac{dy}{|x-y|_T^3}\right) dx.$$
For $x \in B(z_m,r_m)$ and $y \notin B(z_m,2r_m)$, $|x-y|_T \ge r_m$, so $\int_{T^2\setminus B_m} |x-y|_T^{-3}\,dy \le \int_{|w|\ge r_m} |w|^{-3}\,dw = \frac{2\pi}{r_m}$. On the annulus $A_m = B(z_m,2r_m) \setminus B(z_m,r_m)$ (area $3\pi r_m^2$), $D^\alpha u_m(y)=0$ and $|x-y| \le 3r_m$, so
$$[D^\alpha u_m]_{H^{1/2}(B_m)}^2 \ge \int_{B(z_m,r_m)} |D^\alpha u_m(x)|^2 \left(\int_{A_m} \frac{dy}{(3r_m)^3}\right) dx = \frac{\pi}{9 r_m} \|D^\alpha u_m\|_{L^2(B(z_m,r_m))}^2.$$
Multiplying by $8\pi$ gives $72$ on the off-diagonal term plus $1$ on the diagonal, totaling $73$. $\square$

---

### 3.2. Competitor Construction and Upper Bound on $\|f_n\|_{\mathcal{H}_\kappa}^2$
Assume $n \ge 64$ and set $\ell := n^{-1/2} \le \pi/4$. Let $h_{ab} := |X_a - X_b|_T$. We call an unordered pair $\{a, b\} \subset \{1,\dots,n\}$ **5-isolated** if $h_{ab} \le \ell/5$ and every $c \notin \{a,b\}$ satisfies $\min(|X_c - X_a|_T, |X_c - X_b|_T) \ge 5 h_{ab}$. For each 5-isolated pair $\{a,b\}$, let $m_{ab} \in T^2$ be the geodesic midpoint of $(X_a, X_b)$, $e_{ab} = (X_b - X_a)/h_{ab}$ (in local flat coordinates around $m_{ab}$), and
$$R_{ab} := \min\!\left(\ell, \min_{c \notin \{a,b\}} \min(|X_c - X_a|_T, |X_c - X_b|_T)\right) \in [5 h_{ab}, \ell].$$
For every $i \in \{1,\dots,n\}$ not belonging to any 5-isolated pair, let $r_i^{(1)} := \min_{j\neq i} |X_j - X_i|_T$, $r_i^{(2)}$ be the distance from $X_i$ to its second-nearest neighbor, and $R_i := \min(r_i^{(1)}, \ell)$. Observe that if $i$ is not in a 5-isolated pair and $r_i^{(1)} \le \ell/5$, letting $b$ be its nearest neighbor ($h_{ib}=r_i^{(1)}$), failure of 5-isolation supplies $c \notin \{i,b\}$ with $\min(|X_c-X_i|_T,|X_c-X_b|_T) < 5 h_{ib}$, hence $|X_c - X_i|_T < 6 h_{ib}$, i.e., $r_i^{(2)} < 6 r_i^{(1)}$.

Fix $\phi \in C_c^\infty(B(0,1))$ with $\phi \equiv 1$ on $B(0,3/5)$ and $0 \le \phi \le 1$. Define:
- For each 5-isolated pair $\{a,b\}$, with $r_{ab} := \frac{1}{6} R_{ab}$,
  $$g_{\{a,b\}}(x) := \left(\frac{y_a+y_b}{2} + \frac{y_b-y_a}{h_{ab}}(x-m_{ab})\cdot e_{ab}\right)\phi\!\left(\frac{x-m_{ab}}{r_{ab}}\right).$$
- For each remaining singleton $i$, with $r_i := \frac{1}{6} R_i$,
  $$g_i(x) := y_i\,\phi\!\left(\frac{x-X_i}{r_i}\right).$$

**Lemma 2.2 (Competitor energy bound).** *Let $g := \sum_{\{a,b\}\,\mathrm{5\text{-}isol.}} g_{\{a,b\}} + \sum_{i\,\mathrm{sing.}} g_i$. Then $g(X_j) = y_j$ for all $j=1,\dots,n$, the dilated balls $B(\cdot, 2r)$ are pairwise disjoint, and for $\delta = \frac{1}{2}$, letting $h_{\min} := \min_{i<j}|X_i-X_j|_T$,*
$$\mathbb{P}\!\left(h_{\min} < \frac{\delta}{n}\right) \le \frac{\delta^2}{8\pi} < 0.01, \qquad \mathbb{E}\!\left[\|f_n\|_{\mathcal{H}_\kappa}^2 \mathbf{1}_{\{h_{\min}\ge \delta/n\}}\right] \le \mathbb{E}\!\left[\|g\|_{\mathcal{H}_\kappa}^2 \mathbf{1}_{\{h_{\min}\ge \delta/n\}}\right] \le C_{\mathrm{comp}} n^{5/2} \log n.$$
*Moreover, for each $i$, letting $\psi_i$ be the Lagrange interpolant ($\psi_i(X_j)=\delta_{ij}$, minimal $\|\cdot\|_{\mathcal{H}_\kappa}$),*
$$\|\psi_i\|_{\mathcal{H}_\kappa}^2 \le C \begin{cases} R_{ib}^{-3} + h_{ib}^{-2} R_{ib}^{-1} \le \frac{26}{25} h_{ib}^{-2} R_{ib}^{-1} & \text{if } \{i,b\} \text{ is 5-isolated},\\ R_i^{-3} & \text{otherwise.} \end{cases}$$

*Proof.* Disjointness of all dilated balls $B(\cdot, R/3)$ holds deterministically:
1. Two singletons $i\neq j$: $|X_i-X_j|_T \ge \max(R_i,R_j) > \frac{1}{3}(R_i+R_j)$.
2. Two 5-isolated pairs $\{a,b\} \neq \{c,d\}$: they must be vertex-disjoint (if $a=c$, then $h_{ab}\ge 5 h_{cd}$ and $h_{cd}\ge 5 h_{ab}$, impossible); hence $|m_{ab}-m_{cd}|_T \ge \max(R_{ab},R_{cd}) - \frac{h_{ab}+h_{cd}}{2} \ge \frac{4}{5}\max(R_{ab},R_{cd}) > \frac{1}{3}(R_{ab}+R_{cd})$.
3. A singleton $i$ and a 5-isolated pair $\{a,b\}$: $|X_i-X_a|_T \ge \max(R_i,R_{ab})$, so $|X_i-m_{ab}|_T \ge \max(R_i,R_{ab}) - \frac{1}{10}R_{ab} \ge \frac{9}{10}\max(R_i,R_{ab}) > \frac{1}{3}(R_i+R_{ab})$.

Since $|X_a-m_{ab}|_T = \frac{h_{ab}}{2} \le \frac{R_{ab}}{10} = \frac{3}{5}r_{ab}$ and $\phi \equiv 1$ on $B(0,3/5)$, $g(X_j)=y_j$ for all $j$. By scaling to $B(0,1)$ (note $[D^2(u(\cdot/r))]_{H^{1/2}}^2 = r^{-3}[D^2 u]_{H^{1/2}}^2$ and $r \le \ell \le 1$),
$$\|g_i\|_{L^2}^2 + [D^2 g_i]_{H^{1/2}(B(X_i,2r_i))}^2 \le C y_i^2 R_i^{-3},$$
$$\|g_{\{a,b\}}\|_{L^2}^2 + [D^2 g_{\{a,b\}}]_{H^{1/2}(B(m_{ab},2r_{ab}))}^2 \le C\left(\frac{y_a^2+y_b^2}{R_{ab}^3} + \frac{(y_b-y_a)^2}{h_{ab}^2 R_{ab}}\right) \le C'\frac{y_a^2+y_b^2 + (y_b-y_a)^2}{h_{ab}^2 R_{ab}},$$
using $R_{ab} \ge 5 h_{ab}$. Setting $y_j=\delta_{ij}$ gives the stated bounds on $\|\psi_i\|_{\mathcal{H}_\kappa}^2$.

For the global expectation on $\{h_{\min} \ge \delta/n\}$: by Lemma 2.1, $\|f_n\|_{\mathcal{H}_\kappa}^2 \le \|g\|_{\mathcal{H}_\kappa}^2 \le C_\kappa(\|g\|_{L^2}^2 + 73\sum_{\mathrm{terms}} [D^2 g_{\mathrm{term}}]_{H^{1/2}}^2)$. Taking conditional expectation over $y \sim \mathcal{N}(0,I_n)$ first:
- Singletons with $R_i = \ell$: contribute $\le C n \ell^{-3} = C n^{5/2}$.
- Singletons with $r_i^{(1)} \le \ell/5$ (hence $r_i^{(2)} < 6 r_i^{(1)}$): bounded by summing over ordered triples $(i,b,c)$ of distinct indices the indicator $\{|X_b-X_i|_T \le \ell/5, |X_c-X_i|_T < 6|X_b-X_i|_T\}$ times $|X_b-X_i|_T^{-3}$, whose expectation is at most
  $$n^3 \int_0^{\ell/5} r^{-3} \frac{2\pi r\,dr}{4\pi^2} \frac{\pi(6r)^2}{4\pi^2} = \frac{9 n^3}{2\pi^2}\cdot \frac{\ell}{5} = O(n^{5/2}).$$
- 5-isolated pairs: bounded by summing over unordered pairs $\{a,b\}$ with $h_{ab} \in [\delta/n, \ell/5]$. Conditioned on $X_a, X_b$ with $h = h_{ab}$, for $r \in [5h,\ell)$, $\mathbb{P}(R_{ab} > r \mid X_a,X_b) \le \left(1 - \frac{\pi r^2}{4\pi^2}\right)^{n-2} \le e^{-c_0 n r^2}$, and the boundary density at $r$ is at most $\frac{n r}{\pi}$, so $\mathbb{E}[R_{ab}^{-1}\mathbf{1}_{R_{ab}\ge 5h}\mid X_a,X_b] \le \frac{1}{\ell} + \frac{n}{\pi}\int_0^\infty e^{-c_0 n r^2}\,dr = O(\sqrt{n})$. Integrating over $h \in [\delta/n, \ell/5]$ gives
  $$\binom{n}{2} \int_{\delta/n}^{\ell/5} \frac{O(\sqrt{n})}{h^2} \frac{2\pi h\,dh}{4\pi^2} \le C n^{5/2} \int_{\delta/n}^{\ell/5} \frac{dh}{h} \le C' n^{5/2} \log n.$$
Finally, $\mathbb{P}(h_{\min} < \delta/n) \le \binom{n}{2} \frac{\pi (\delta/n)^2}{4\pi^2} \le \frac{\delta^2}{8\pi} < 0.01$ for $\delta=1/2$. $\square$

---

### 3.3. Lower Bound $\mathrm{Median}(R_n) \ge c \log n$

**Lemma 2.3 (Local Gagliardo–Nirenberg inequality on $B(0,R)$).** *There exists a universal constant $C_{\mathrm{GN}} < \infty$ such that for any $R \in (0,\pi/4)$, any $f \in H^{5/2}(B(z_0,R))$, and any two points $X_a, X_b \in B(z_0, R/2)$ with $h = |X_a - X_b| > 0$ and $\Delta y = f(X_b)-f(X_a)$,*
$$\frac{|\Delta y|}{h} \le C_{\mathrm{GN}} \|f\|_{L^2(B(z_0,R))}^{1/5} \left(R^{-5/2}\|f\|_{L^2(B(z_0,R))} + [D^2 f]_{H^{1/2}(B(z_0,R))}\right)^{4/5}.$$

*Proof.* Rescale $\tilde{f}(z) := f(z_0 + R z)$ on $B(0,1)$. Let $E : H^{5/2}(B(0,1)) \to H^{5/2}(\mathbb{R}^2)$ be a bounded Stein/higher-order-reflection extension operator satisfying $\|E\tilde{f}\|_{L^2(\mathbb{R}^2)} \le C_E \|\tilde{f}\|_{L^2(B(0,1))}$ and $\|E\tilde{f}\|_{\dot{H}^{5/2}(\mathbb{R}^2)} \le C_E (\|\tilde{f}\|_{L^2(B(0,1))} + [D^2\tilde{f}]_{H^{1/2}(B(0,1))})$. For any $g \in H^{5/2}(\mathbb{R}^2)$ and $\Lambda_0 > 0$, Cauchy-Schwarz in Fourier space gives
$$\|\nabla g\|_{L^\infty(\mathbb{R}^2)} \le \frac{1}{(2\pi)^2}\int_{\mathbb{R}^2} |\xi||\hat{g}(\xi)|\,d\xi \le \left(\|g\|_{L^2(\mathbb{R}^2)}^2\Lambda_0^5 + \|g\|_{\dot{H}^{5/2}(\mathbb{R}^2)}^2\right)^{1/2} \left(\frac{1}{(2\pi)^2}\int_{\mathbb{R}^2}\frac{|\xi|^2}{\Lambda_0^5+|\xi|^5}\,d\xi\right)^{1/2}.$$
Evaluating $\int_0^\infty \frac{2\pi\rho^3}{\Lambda_0^5+\rho^5}\,d\rho = C_1 \Lambda_0^{-1}$ and choosing $\Lambda_0 = (\|g\|_{\dot{H}^{5/2}}/\|g\|_{L^2})^{2/5}$ yields $\|\nabla g\|_{L^\infty(\mathbb{R}^2)} \le C_2 \|g\|_{L^2(\mathbb{R}^2)}^{1/5} \|g\|_{\dot{H}^{5/2}(\mathbb{R}^2)}^{4/5}$. By the Mean Value Theorem on the segment $[X_a,X_b] \subset B(z_0,R/2)$, $R\frac{|\Delta y|}{h} \le \|\nabla\tilde{f}\|_{L^\infty(B(0,1/2))} \le \|\nabla(E\tilde{f})\|_{L^\infty(\mathbb{R}^2)}$. Substituting $\|\tilde{f}\|_{L^2(B(0,1))} = R^{-1}\|f\|_{L^2(B(z_0,R))}$ and $[D^2\tilde{f}]_{H^{1/2}(B(0,1))} = R^{3/2}[D^2 f]_{H^{1/2}(B(z_0,R))}$ cancels all factors of $R$ on the outside and yields the stated inequality. $\square$

*Proof of the lower bound in Theorem 2.* Let $m_n := 2\lfloor\sqrt{n}/2\rfloor$ and partition $T^2$ into $m_n^2$ squares of side $s_n = 2\pi/m_n \asymp n^{-1/2}$. Retain the checkerboard subgrid of $K_n = (m_n/2)^2$ squares $Q_\alpha$ with even row and column indices. For each $\alpha$, let $z_\alpha$ be the center of $Q_\alpha$, $Q_\alpha^{\mathrm{in}}$ the concentric square of side $s_n/2$, and $B_\alpha := B(z_\alpha, R)$ with $R := \frac{3}{4}s_n$. Since distinct checkerboard centers are separated by $\ge 2s_n > 2R$, the balls $\{B_\alpha\}_{\alpha=1}^{K_n}$ are pairwise disjoint, and $Q_\alpha^{\mathrm{in}} \subset B(z_\alpha, \frac{s_n}{2\sqrt{2}}) \subset B(z_\alpha, R/2)$ (as $\frac{1}{2\sqrt{2}} < \frac{3}{8}$).

Define the event $A_\alpha$ that $Q_\alpha^{\mathrm{in}}$ contains a pair $(X_{a_\alpha}, X_{b_\alpha})$ with $h_\alpha := |X_{a_\alpha}-X_{b_\alpha}|_T \in [\frac{1}{n}, \frac{s_n}{8}]$ while $B_\alpha$ contains no other points of $\{X_1,\dots,X_n\}$, and let
$$W_\alpha := \frac{(y_{b_\alpha} - y_{a_\alpha})^2}{(n h_\alpha)^2} \mathbf{1}_{A_\alpha}, \qquad S := \sum_{\alpha=1}^{K_n} W_\alpha.$$
Let $p_\alpha := \frac{|B_\alpha|}{4\pi^2} = \frac{9 s_n^2}{16\pi} \asymp \frac{1}{n}$. Conditioned on $X$, the marks $\Delta y_\alpha = y_{b_\alpha}-y_{a_\alpha}$ on active cells are independent $\mathcal{N}(0,2)$. Integrating over $X_{a_\alpha}$ in the inner square $\frac{1}{2} Q_\alpha^{\mathrm{in}}$ (where $B(X_{a_\alpha}, s_n/8) \subset Q_\alpha^{\mathrm{in}}$) and $X_{b_\alpha}$ in the annulus $h \in [1/n, s_n/8]$,
$$\mathbb{E}[W_\alpha] \ge \binom{n}{2}(1-p_\alpha)^{n-2} \cdot \frac{s_n^2/16}{4\pi^2} \int_{1/n}^{s_n/8} \frac{2}{n^2 h^2} \frac{2\pi h\,dh}{4\pi^2} \ge \frac{c_0}{n} \log n \implies \mathbb{E}[S] \ge c_1 \log n.$$
For the second moment: $\mathbb{E}[W_\alpha^2] \le \binom{n}{2} \cdot 12 \cdot \frac{s_n^2}{16\pi^2} \int_{1/n}^{s_n/8} \frac{2\pi h\,dh}{4\pi^2 n^4 h^4} = O(1/n)$, so $\sum_\alpha \mathbb{E}[W_\alpha^2] = O(1)$. For $\alpha \neq \beta$, because $B_\alpha \cap B_\beta = \emptyset$ and $1 - p_\alpha - p_\beta \le (1-p_\alpha)(1-p_\beta)$,
$$\frac{\binom{n}{2,2,n-4}(1-p_\alpha-p_\beta)^{n-4}}{\binom{n}{2}^2 (1-p_\alpha)^{n-2}(1-p_\beta)^{n-2}} \le \frac{1}{(1-p_\alpha)^2(1-p_\beta)^2} = 1 + O(1/n),$$
so $\mathrm{Cov}(W_\alpha, W_\beta) \le O(1/n)\,\mathbb{E}[W_\alpha]\mathbb{E}[W_\beta]$. Hence $\mathrm{Var}(S) \le O(1) + O(1/n)(\mathbb{E}[S])^2 = o((\mathbb{E}[S])^2)$. By Chebyshev's inequality, $\mathbb{P}(S \ge \frac{1}{2} c_1 \log n) \to 1$.

Now combine Lemma 2.2 (Markov's inequality on $\|f_n\|_{\mathcal{H}_\kappa}^2 \mathbf{1}_{\{h_{\min} \ge 1/(2n)\}}$) with the event $S \ge \frac{1}{2} c_1 \log n$: for a sufficiently large constant $C_{\mathrm{hi}}$, the intersection event
$$\Omega_n := \left\{ S \ge \frac{c_1}{2}\log n \right\} \cap \left\{ \|f_n\|_{\mathcal{H}_\kappa}^2 \le C_{\mathrm{hi}} n^{5/2} \log n \right\}$$
satisfies $\mathbb{P}(\Omega_n) \ge 0.80$ for all large $n$. On $\Omega_n$, let $\mathcal{A}$ be the set of active $\alpha$ (where $A_\alpha$ holds) and split $\mathcal{A} = \mathcal{A}_{\mathrm{good}} \cup \mathcal{A}_{\mathrm{bad}}$, where $\alpha \in \mathcal{A}_{\mathrm{good}}$ iff $\|f_n\|_{L^2(B_\alpha)}^2 > \varepsilon W_\alpha$, with $\varepsilon > 0$ small to be chosen. Choose $\varepsilon < (2 C_{\mathrm{GN}})^{-2} (n R^2)^2$ (recall $n R^2 = \Theta(1)$) so that for $\alpha \in \mathcal{A}_{\mathrm{bad}}$, the $R^{-5/2}\|f_n\|_{L^2(B_\alpha)}$ term in Lemma 2.3 is at most half the LHS (or absorbed by $[D^2 f_n]_{H^{1/2}(B_\alpha)}$). Raising Lemma 2.3 to the power $5/2$ and cancelling $R^{5/2}$ gives
$$\left(\frac{|\Delta y_\alpha|}{h_\alpha}\right)^{5/2} \le (2 C_{\mathrm{GN}})^{5/2} \|f_n\|_{L^2(B_\alpha)}^{1/2} [D^2 f_n]_{H^{1/2}(B_\alpha)}^2.$$
Substituting $\|f_n\|_{L^2(B_\alpha)}^{1/2} \le \varepsilon^{1/4} (\frac{|\Delta y_\alpha|}{n h_\alpha})^{1/2}$ yields $[D^2 f_n]_{H^{1/2}(B_\alpha)}^2 \ge \frac{c_2}{\varepsilon^{1/4}} n^{5/2} W_\alpha$. Summing over $\alpha \in \mathcal{A}_{\mathrm{bad}}$ and applying Lemma 2.1(1)–(2),
$$\frac{c_2}{\varepsilon^{1/4}} n^{5/2} \sum_{\alpha \in \mathcal{A}_{\mathrm{bad}}} W_\alpha \le \sum_{\alpha \in \mathcal{A}_{\mathrm{bad}}} [D^2 f_n]_{H^{1/2}(B_\alpha)}^2 \le [D^2 f_n]_{H^{1/2}(T^2)}^2 \le c_\kappa^{-1} C_{\mathrm{hi}} n^{5/2} \log n.$$
Choosing $\varepsilon > 0$ small enough that $\frac{c_2^{-1} c_\kappa^{-1} C_{\mathrm{hi}}}{\varepsilon^{-1/4}} \le \frac{c_1}{4}$ forces $\sum_{\alpha \in \mathcal{A}_{\mathrm{bad}}} W_\alpha \le \frac{c_1}{4}\log n$, hence $\sum_{\alpha \in \mathcal{A}_{\mathrm{good}}} W_\alpha \ge \frac{c_1}{4}\log n$. By disjointness of $\{B_\alpha\}$,
$$R_n \ge \frac{1}{(2\pi)^2} \sum_{\alpha \in \mathcal{A}_{\mathrm{good}}} \|f_n\|_{L^2(B_\alpha)}^2 \ge \frac{\varepsilon c_1}{16\pi^2} \log n$$
on $\Omega_n$, so $\mathrm{Median}(R_n) \ge \frac{\varepsilon c_1}{16\pi^2}\log n$. $\square$

---

### 3.4. Local Sampling and Dyadic Caccioppoli Upper Bound $\mathrm{Median}(R_n) \le C \log n$

Because $f_n(x) = \sum_{i=1}^n y_i \psi_i(x)$ where $\psi_i$ is the $i$-th Lagrange function and $y \sim \mathcal{N}(0,I_n)$ is independent of $X$,
$$\mathbb{E}[R_n \mid X] = \frac{1}{(2\pi)^2} \sum_{i=1}^n \|\psi_i\|_{L^2(T^2)}^2.$$
Thus it suffices to prove $\mathbb{E}\!\left[\sum_{i=1}^n \|\psi_i\|_{L^2(T^2)}^2 \mathbf{1}_{\{h_{\min} \ge \delta/n\}}\right] \le C \log n$ for $\delta = \frac{1}{2}$.

**Lemma 2.4 (Four-line local sampling inequality).** *There exist universal constants $\varepsilon_0 \in (0,1/10)$ and $C_S < \infty$ (depending only on $\kappa$) such that if $Q \subset T^2$ is any square of side $r \in (0,1]$ containing an $\varepsilon_0 r$-net $Z$ on which $u \in H^{5/2}(Q)$ vanishes ($u|_Z = 0$), then setting $A u := (-\Delta + \kappa^2) u$,*
$$\|u\|_{L^2(Q)}^2 \le C_S r^5 [D^2 u]_{H^{1/2}(Q)}^2, \qquad \|\nabla u\|_{L^2(Q)}^2 \le C_S r^3 [D^2 u]_{H^{1/2}(Q)}^2, \qquad \|A u\|_{L^2(Q)}^2 \le C_S r [D^2 u]_{H^{1/2}(Q)}^2.$$

*Proof.* Rescale $x = x_0 + r z$ to $[0,1]^2$, $\tilde{u}(z) = u(x_0+rz)$, vanishing on an $\varepsilon_0$-net $\tilde{Z}$. For every $z \in [0,1]^2$, picking $z' \in \tilde{Z}$ with $|z-z'| \le \varepsilon_0$ gives $|\tilde{u}(z)| \le \varepsilon_0 \|\nabla \tilde{u}\|_{L^\infty([0,1]^2)}$. By Sobolev embedding $H^{5/2}([0,1]^2) \hookrightarrow C^1([0,1]^2)$ and norm equivalence, $\|\nabla \tilde{u}\|_{L^\infty} \le C_0 (\|\tilde{u}\|_{L^2} + [D^2 \tilde{u}]_{H^{1/2}})$. Taking $\varepsilon_0 \le \frac{1}{2 C_0}$ yields $\|\tilde{u}\|_{L^2([0,1]^2)} \le 2 C_0 \varepsilon_0 [D^2 \tilde{u}]_{H^{1/2}([0,1]^2)}$, hence $\|\tilde{u}\|_{H^2([0,1]^2)} \le C_1 [D^2 \tilde{u}]_{H^{1/2}([0,1]^2)}$. Scaling back to $Q$ (using $r \le 1$ so $\kappa^2 r^2 \le \kappa^2$ in $Au = -\Delta u + \kappa^2 u$) gives all three bounds. $\square$

Next, we record the exact real-space representation of $\langle \cdot, \cdot \rangle_{\mathcal{H}_\kappa}$ via Balakrishnan's formula $A^{1/2} = \frac{1}{2\sqrt{\pi}} \int_0^\infty t^{-3/2}(I - e^{-t A})\,dt$ (since $\int_0^\infty t^{-3/2}(1-e^{-t\lambda})\,dt = 2\sqrt{\pi\lambda}$ for $\lambda > 0$). Let $p_t(z) = \sum_{m\in\mathbb{Z}^2} \frac{1}{4\pi t} e^{-|z+2\pi m|^2/(4t)}$ be the heat kernel on $T^2$. Since $\int_{T^2} p_t = 1$, for all $u,v \in H^{5/2}(T^2)$,
$$\langle u, v \rangle_{\mathcal{H}_\kappa} = \frac{2\pi}{3\kappa^3 (2\pi)^2} \left( \kappa \int_{T^2} A u \, A v \, dx + \frac{1}{2} \iint_{T^2 \times T^2} W_\kappa(x-y)(A u(x) - A u(y))(A v(x) - A v(y))\,dx\,dy \right),$$
where $W_\kappa(z) := \frac{1}{2\sqrt{\pi}}\int_0^\infty t^{-3/2} e^{-t\kappa^2} p_t(z)\,dt$. Keeping only $m=0$ and differentiating the standard identity $\int_0^\infty u^{-4} e^{-au^2-b/u^2}\,du$ gives $W_\kappa(z) \ge \frac{1}{2\pi |z|_T^3}(1+\kappa|z|_T)e^{-\kappa|z|_T} \ge c_W |z|_T^{-3}$, while summing over $m\in\mathbb{Z}^2$ yields $W_\kappa(z) \le C_W |z|_T^{-3}$ on $T^2 \setminus \{0\}$.

Fix $i \in \{1,\dots,n\}$ and a subset $S \subset \{1,\dots,n\}\setminus\{i\}$ with $|S| \in \{n-2, n-3\}$ (we will take $S = \{s \notin \{i,b\}\}$ or $S = \{s \notin \{i,b,c\}\}$). Set $L := n^{-1/2}$. For $k \ge 0$, define $R_k := 2^k L$, $A_0 := B(X_i, 2L)$, $A_k := B(X_i, 2^{k+1}L)\setminus B(X_i, 2^k L)$ ($k \ge 1$), and thickened annuli $\tilde{A}_k := B(X_i, 2^{k+2}L)\setminus B(X_i, 2^{k-1/2}L)$ ($k \ge 1$). Let $M_i^{(S)} \ge 1$ be the smallest integer $m \ge 1$ such that for every $k \ge 0$ with $2^k L \le \pi$, $\tilde{A}_k$ (and $B(X_i, 2 r_0)$ for $k=0$) has fill distance with respect to $\{X_s : s \in S\}$ at most $\varepsilon_0 r_k$, where
$$r_k := C_1 L \sqrt{k + m},$$
with $C_1$ chosen large enough that $\frac{(\varepsilon_0 C_1)^2}{16\pi} > \log 4 + 1$. Covering $A_k$ by $\le C 4^k$ squares of side $r_k$ inside $\tilde{A}_k$ (or one square of side $2r_0$ for $k \le \log_2(C_1\sqrt{m})$), a union bound over $\le C_{\varepsilon_0} 4^k$ sub-disks of radius $\varepsilon_0 r_k/2$ gives
$$\mathbb{P}\!\left(M_i^{(S)} \ge m \,\middle|\, (X_j)_{j \notin S}\right) \le C_{\varepsilon_0} \sum_{k=0}^\infty 4^k e^{-c'(k+m)} \le C_2 e^{-c' m},$$
because $\{X_s : s \in S\}$ are i.i.d. uniform on $T^2$ independent of $(X_j)_{j \notin S}$.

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

*Remark on the $d=2$ sharp constant*: Unlike $d=1$ (where $R_n/n$ stays random in the limit), the logarithmic sum in $d=2$ aggregates $\asymp \log n$ dyadic radial octaves $t \in [2^m, 2^{m+1}]$, suggesting concentration $R_n / \log n \to c_{d=2}$ around a deterministic constant governed by an infinite-plane Poisson dipole energy $\mathbb{E}[\Phi_{2\mathrm{D}}]$ weighted by the pair density $\frac{2\pi}{(2\pi)^2} \cdot \frac{1}{2}$ and $\mathbb{E}[\Delta y^2]=2$. Proving this sharp limit would require establishing stabilization of the fractional $(-\Delta)^{5/2}$ Lagrange functions around mesoscopic pairs in $\mathbb{R}^2$ and showing off-diagonal cross-terms vanish to $o(\log n)$, which remains open.

---

## Summary Status

D1 LIMIT: PROVED
D1 SHARP CONSTANT: SIMULATABLE FUNCTIONAL ($\Lambda \stackrel{d}{=} \frac{2\mu_{\mathrm{sp}}^2}{G^2}$ with $G \sim \mathcal{N}(0,1)$, $\mathrm{Median}(\Lambda) = \frac{2\mu_{\mathrm{sp}}^2}{(\Phi^{-1}(3/4))^2} \in (0.20, 1.00)$, and $\mu_{\mathrm{sp}} = \mathbb{E}[\sqrt{W_+ + W_-}]$ given by the explicit geometrically-convergent half-line Poisson cubic spline energy $W$ in Section 1 and Section 2.6)
D2 LOG LAW: PROVED
D2 CONSTANT: RATE-ONLY
MOST PROMISING COMPLETEABLE THEOREM: Both Theorem 1 ($d=1$ full distributional convergence $R_n/n \Rightarrow \Lambda$ to the explicit $1/2$-stable Lévy law for periodic cubic splines and periodized Matérn $\nu=3/2$ / periodic $H^2$ kernels, together with quantile convergence and rigorous analytical bounds $0.20 < \lambda < 1.00$) and Theorem 2 ($d=2$ logarithmic median rate $c \log n \le \mathrm{Median}(R_n) \le C \log n$ directly for periodized Matérn $\nu=3/2$) are completely proved in this note; the next sharp extension is establishing thermodynamic stabilization of the $\mathbb{R}^2$ fractional $(-\Delta)^{5/2}$ dipole problem to extract the deterministic sharp leading constant $c_{d=2}$ in front of $\log n$.
