You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 2 writeup below, which claims an H^3(T^3) squared-cutoff identity and a cutoff-energy bound E(ηu) ≤ C_κ (r/ρ)^q E(u) for the periodised Matérn ν=3/2 interpolant on T^3, with q=2.

This is a confirmation pass, not a construction. Judge the text as it stands. The author of this writeup is a different model; do not accept a proof merely because a construction existed, and do not patch gaps silently. Stage 1 (a 10-point P_2-unisolvent array with ρ_⋆=1/128 and Λ=254) is already confirmation-passed and may be used as a geometric input exactly as cited. Textbook facts may be accepted only if they are correctly stated and applied. Do not treat a median law, or a high-probability fill estimate, as claimed; those are Stage 3.

Check every step. Priorities:
(1) The energy representation Lemma 1(a): the Fourier convention, Parseval, (κ²+|k|²)^3=∑ c_m |k|^{2m}, and ∑_I (k^I)^2=|k|^{2m}.
(2) The squared-cutoff identity Lemma 2 / (2.1)–(2.2): the Leibniz expansions for D^m(ηu) and D^m(η²u), the cancellation of the single-commutator cross terms, and the support of Q_η.
(3) Cutoff coefficient bounds Lemma 3, including the counts for R_m and T_m and the constants β_2, β_3.
(4) The zeros estimate Lemma 4: scaling, the mean-zero polynomial, Poincaré–Wirtinger (including the constant 1/π and the claimed H^2 bound), Sobolev embedding H^2(Q_1)↪C in dimension 3, and the use of Stage 1 (iii).
(5) The cutoff-energy theorem: the fill geometry (cubes in Σ, ten zeros in each cube, (V)), the estimates of R_m and T_m in L^2(N), the constants B_m and C_κ, the power q=2, and the orthogonality step (O). Quote any failing arithmetic or missing hypothesis.

Write ≤ 1200 words. Start with a 5-line executive summary. End with exactly:

IDENTITY: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
KERNEL_BOUNDS: same scale
CUTOFF_ENERGY: same scale, and the power q if proved
OVERALL: would you accept this as a complete Stage 2 lemma (not a median theorem) in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- WRITEUP START -----
# d=3, Stage 2: H³(T³) squared-cutoff identity and cutoff-energy bound

**Status.** This is a construction, not a referee verdict, and it gives no median bound. Per the 13:07 KST update, Stage 1 (`y5x/FROZEN_D3_STAGE1.md`) is a confirmed input: nodes $\xi_1,\dots,\xi_{10}\in[\frac14,\frac34]^3$, $\rho_\star=\frac1{128}$, $\Lambda=254$. Only the array and its part (iii) are used.

**Conventions.**
- $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$ and $\hat u_k=(2\pi)^{-3}\int u\,e^{-ik\cdot x}dx$. All functions are real.
- For $I=(i_1,\dots,i_m)\in\{1,2,3\}^m$: $\partial_I=\partial_{i_1}\cdots\partial_{i_m}$ and $D^mu=(\partial_Iu)_I$.
- Pointwise, $|D^mu|^2=\sum_I(\partial_Iu)^2$ and $D^mu\cdot D^mv=\sum_I\partial_Iu\,\partial_Iv$. $\|D^mu\|_{L^2(\Omega)}$ means $\|\,|D^mu|\,\|_{L^2(\Omega)}$.
- $c_m=\binom3m\kappa^{6-2m}$ and $Q_1=[0,1]^3$.

## 1. Energy (analogue of v6 (1))

$$E(u,v):=(2\pi)^3\sum_{k\in\mathbb Z^3}(\kappa^2+|k|^2)^3\,\hat u_k\overline{\hat v_k},\qquad E(u):=E(u,u).$$

**Lemma 1.**
(a) For $u,v\in H^3(\mathbb T^3)$, $E(u,v)=\sum_{m=0}^3c_m\int_{\mathbb T^3}D^mu\cdot D^mv\,dx$. In particular $\|D^3u\|^2_{L^2(\mathbb T^3)}\le E(u)$.
(b) $H^3(\mathbb T^3)\subset C(\mathbb T^3)$. For the periodised Matérn-3/2 kernel $K(x,y)=c_0\sum_k(\kappa^2+|k|^2)^{-3}e^{ik\cdot(x-y)}$ with $c_0>0$, we have $E(K(\cdot,y),v)=(2\pi)^3c_0\,v(y)$. Hence $E=(2\pi)^3c_0\langle\cdot,\cdot\rangle_{\mathcal H_K}$.
(c) Let $X\subset\mathbb T^3$ be finite and $u\in\operatorname{span}\{K(\cdot,x):x\in X\}$; this includes every cardinal function $\psi_i$. Then $E(u,v)=0$ for every $v\in H^3$ with $v|_X=0$.

*Proof.*
(a) We have $\widehat{\partial_Iu}_k=i^mk^I\hat u_k$, where $k^I=k_{i_1}\cdots k_{i_m}$. Parseval gives $\int\partial_Iu\,\partial_Iv=(2\pi)^3\sum_k(k^I)^2\hat u_k\overline{\hat v_k}$. Also $\sum_I(k^I)^2=|k|^{2m}$ and $(\kappa^2+|k|^2)^3=\sum_mc_m|k|^{2m}$.
(b) By Cauchy–Schwarz, $\sum_k|\hat v_k|\le\big((2\pi)^{-3}E(v)\big)^{1/2}\big(\sum_k(\kappa^2+|k|^2)^{-3}\big)^{1/2}<\infty$. The coefficients of $K(\cdot,y)$ are $c_0(\kappa^2+|k|^2)^{-3}e^{-ik\cdot y}$. So $E(K(\cdot,y),v)=(2\pi)^3c_0\sum_ke^{-ik\cdot y}\overline{\hat v_k}=(2\pi)^3c_0v(y)$.
(c) This follows from (b) by linearity. $\square$

## 2. Squared-cutoff identity (analogue of v6 (14)–(15))

Let $\eta\in C^\infty(\mathbb T^3)$, $[m]=\{1,\dots,m\}$, and let $I_P$ be the subsequence of $I$ in positions $P\subseteq[m]$. Define
$$(R_mu)_I=\sum_{\emptyset\ne P\subseteq[m]}\partial_{I_P}\eta\;\partial_{I_{[m]\setminus P}}u,\qquad
(T_mu)_I=\sum_{P\subseteq[m]}\ \sum_{\emptyset\ne K\subsetneq P}\partial_{I_K}\eta\;\partial_{I_{P\setminus K}}\eta\;\partial_{I_{[m]\setminus P}}u .$$
Only sets with $|P|\ge2$ contribute to $T_m$. Also $R_0=T_0=T_1=0$ and $R_1u=u\nabla\eta$.

**Lemma 2 (identity).** For $u\in H^3(\mathbb T^3)$ and each $m\le3$, almost everywhere:
$$|D^m(\eta u)|^2-D^mu\cdot D^m(\eta^2u)=|R_mu|^2-D^mu\cdot T_mu. \tag{2.1}$$
Hence
$$E(\eta u)=E(u,\eta^2u)+Q_\eta(u),\qquad Q_\eta(u):=\sum_{m=1}^3c_m\int_{\mathbb T^3}\big(|R_mu|^2-D^mu\cdot T_mu\big)\,dx. \tag{2.2}$$
Every term of $R_mu$ and $T_mu$ contains a derivative of $\eta$ of order at least 1. So the integrand vanishes off $\operatorname{supp}\nabla\eta$.

*Proof.*
1. By Leibniz, $\partial_I(\eta u)=\eta\,\partial_Iu+(R_mu)_I$.
2. For $P\ne\emptyset$, $\partial_{I_P}(\eta^2)=\sum_{K\subseteq P}\partial_{I_K}\eta\,\partial_{I_{P\setminus K}}\eta=2\eta\,\partial_{I_P}\eta+\sum_{\emptyset\ne K\subsetneq P}(\cdots)$. Therefore $\partial_I(\eta^2u)=\eta^2\partial_Iu+2\eta(R_mu)_I+(T_mu)_I$.
3. Expanding, the terms $\eta^2(\partial_Iu)^2$ and $2\eta\,\partial_Iu\,(R_mu)_I$ cancel. This leaves $(R_mu)_I^2-\partial_Iu\,(T_mu)_I$.
4. Sum over $I$, weight by $c_m$, integrate, and apply Lemma 1(a). $\square$

*Remark.* Let $A=(\kappa^2-\Delta)^3$. From $\eta A\eta=\frac12(\eta^2A+A\eta^2)-\frac12[\eta,[\eta,A]]$ we get $Q_\eta(u)=-\frac12\langle[\eta,[\eta,A]]u,u\rangle$. For $m=1$, (2.1) is the IMS formula $|\nabla\eta|^2u^2$. The double commutator plays the role of v6's $\Xi_t$. Here it is a fourth-order differential operator with coefficients supported in $\operatorname{supp}\nabla\eta$, so its Schwartz kernel lives on the diagonal. Consequently there is no noncore (off-diagonal) term and no kernel-decay estimate is needed.

## 3. Cutoff coefficient bounds (analogue of v6 (2))

Fix $\chi\in C^\infty([0,\infty))$ with $\chi=0$ on $[0,1]$ and $\chi=1$ on $[2,\infty)$. For $z\in\mathbb T^3$ and $0<\rho\le1$, set $\eta(x)=\chi(|x-z|/\rho)$, using the torus distance.
- On $B(z,\pi)$ the torus distance to $z$ equals the Euclidean distance in the chart $z+(-\pi,\pi)^3$.
- $\eta\equiv1$ off $B(z,2\rho)$, and $2\rho<\pi$, so $\eta\in C^\infty(\mathbb T^3)$. Also $\eta=0$ on $\bar B(z,\rho)$, and $D^j\eta$ ($j\ge1$) vanishes off $N:=\{\rho\le|x-z|\le2\rho\}$.

**Lemma 3.**
(a) $|D^j\eta|\le a_j\rho^{-j}$ for $j=1,2,3$. Here $a_j:=\sup_{\mathbb R^3}|D^j\eta_1|<\infty$ with $\eta_1(x)=\chi(|x|)$; for example $a_1=\|\chi'\|_\infty$.
(b) Pointwise, with $\beta_2=2a_1^2$ and $\beta_3=6a_1a_2$:
$$|R_mu|\le\sum_{a=1}^m\tbinom ma\,a_a\rho^{-a}|D^{m-a}u|,\qquad |T_mu|\le\sum_{b=2}^m\tbinom mb\,\beta_b\rho^{-b}|D^{m-b}u|.$$

*Proof.*
(a) In the chart, $\eta(x)=\eta_1((x-z)/\rho)$. The function $\eta_1$ is smooth, being $\equiv0$ on $B(0,1)$, and $D^j\eta_1$ is supported in the compact shell $1\le|x|\le2$.
(b) Fix position sets. After reordering slots, the array $I\mapsto\partial_{I_P}\eta\,\partial_{I_{[m]\setminus P}}u$ is $D^{|P|}\eta\otimes D^{m-|P|}u$, whose Frobenius norm is the product of the two norms. There are $\binom ma$ sets with $|P|=a$. For $T_m$ there are $\binom mb\binom bk$ pairs $(P,K)$ with $|P|=b$ and $|K|=k$, and $\sum_{k=1}^{b-1}\binom bk a_ka_{b-k}=\beta_b$. The triangle inequality and (a) finish the proof. $\square$

## 4. Zeros estimate from Stage 1 (analogue of v6 (3))

**Lemma 4.** There is an absolute constant $C_Z\ge1$ with the following property. Let $Q=a+hQ_1$ with $h>0$, and let $u\in H^3(Q)$ vanish at points $x_1,\dots,x_{10}$ with $|x_\ell-(a+h\xi_\ell)|\le\rho_\star h$. Then
$$\|D^ju\|_{L^2(Q)}\le C_Z\,h^{3-j}\,\|D^3u\|_{L^2(Q)},\qquad j=0,1,2.$$

*Proof.*
1. *Scaling.* Under $y\mapsto a+hy$ both sides scale like $h^{3/2-j}$, so take $a=0$ and $h=1$. Put $\xi'_\ell:=x_\ell$; then $|\xi'_\ell-\xi_\ell|\le\rho_\star$.
2. *Polynomial part.* Choose $p\in P_2$ with $\int_{Q_1}\partial^\alpha(u-p)=0$ for all $|\alpha|\le2$: fix the quadratic coefficients, then the linear ones, then the constant. Put $w=u-p$, so $D^3w=D^3u$.
3. *Poincaré.* Apply Poincaré–Wirtinger on $Q_1$ to the mean-zero components of $D^2w$, $Dw$ and $w$. The constant is $1/\pi$, from the Neumann cosine expansion. This gives $\|D^jw\|\le\pi^{j-3}\|D^3u\|$, hence $\|w\|_{H^2(Q_1)}:=\big(\sum_{j\le2}\|D^jw\|^2\big)^{1/2}\le\|D^3u\|_{L^2(Q_1)}$.
4. *Sobolev.* The embedding $H^2(Q_1)\hookrightarrow C(\bar Q_1)$ in $\mathbb R^3$ gives $\sup|w|\le C_S\|w\|_{H^2}$.
5. *Interpolation.* Since $u(\xi'_\ell)=0$, we have $p(\xi'_\ell)=-w(\xi'_\ell)$ and $p=I_{\xi'}\big(p(\xi'_\ell)\big)_\ell$. Stage 1 (iii), applied to the norm $\|\cdot\|_{H^2(Q_1)}$ on $P_2$ with its constant $C_*$, gives $\|p\|_{H^2}\le C_*\Lambda\max_\ell|w(\xi'_\ell)|\le C_*\Lambda C_S\|w\|_{H^2}$.
6. *Conclusion.* $\|D^ju\|\le\|u\|_{H^2}\le(1+C_*\Lambda C_S)\|D^3u\|$. Take $C_Z=1+C_*\Lambda C_S$. $\square$

## 5. Fill hypothesis and cutoff energy (analogue of v6 (16)–(24))

Let $X\subset\mathbb T^3$ be finite, $z\in\mathbb T^3$, $0<\rho\le1$ and $r>0$. Set $h:=r/\rho_\star$ and $\Sigma:=\{\rho/2\le|x-z|\le5\rho/2\}$, and take $\eta$ as in §3.

- **(F) Fill.** $X\cap\bar B(y,r)\ne\emptyset$ for every $y\in\Sigma$, and $r\le\rho_\star\rho/4$ (equivalently $h\le\rho/4$).
- **(V) Zeros.** $u\in H^3(\mathbb T^3)$ and $u=0$ on $X\setminus B(z,\rho/2)$.
- **(O) Orthogonality.** $E(u,v)=0$ for every $v\in H^3(\mathbb T^3)$ with $v|_X=0$.

If $z=X_i$, the cardinal function $\psi_i$ satisfies (V), and it satisfies (O) by Lemma 1(c).

**Theorem.** Define
- $B_3=(3a_1+3a_2+a_3)^2+6a_1^2+6a_1a_2$,
- $B_2=(2a_1+a_2)^2+2a_1^2$,
- $B_1=a_1^2$,
- $B=B_3+3B_2+3B_1$, and
$$C_\kappa:=\rho_\star^{-2}\,C_Z^2\,B\,(1+\kappa^2/16)^2 .$$

Assume (F) and (V). Then:
(a) $|E(\eta u)-E(u,\eta^2u)|\le C_\kappa\,(r/\rho)^2\,\|D^3u\|^2_{L^2(\Sigma)}$.
(b) If (O) also holds, then $E(\eta u)\le C_\kappa(r/\rho)^2\|D^3u\|^2_{L^2(\Sigma)}\le C_\kappa(r/\rho)^2E(u)$.

*Proof.*

*Step 1 (cubes).* Work in the chart with $z=0$.
- Let $\mathcal Q$ be the set of cubes $Q_m=h(m+Q_1)$, $m\in\mathbb Z^3$, that meet $N$, and let $U=\bigcup\mathcal Q$.
- Each cube has $\operatorname{diam}Q_m=\sqrt3h\le\sqrt3\rho/4<\rho/2$.
- Hence $N\subset U\subset\Sigma\subset\bar B(0,5\rho/2)\subset(-\pi,\pi)^3$, using $5/2<\pi$.
- So the cubes embed in $\mathbb T^3$ with disjoint interiors.

*Step 2 (ten zeros per cube).*
- Fix $Q_m\in\mathcal Q$ and $\ell$. Then $y=h(m+\xi_\ell)\in Q_m\subset\Sigma$.
- By (F) there is $x_\ell\in X$ with $|x_\ell-y|\le r=\rho_\star h$.
- Since $\xi_\ell\in[\frac14,\frac34]^3$ and $\rho_\star<\frac14$, the point $x_\ell$ lies in $Q_m$.
- Therefore $|x_\ell|\ge\rho-\sqrt3h>\rho/2$, and $u(x_\ell)=0$ by (V).
- Apply Lemma 4 on each $Q_m$ and sum over $\mathcal Q$. With $S:=\|D^3u\|_{L^2(U)}$, and using $C_Z\ge1$ for $j=3$:
$$\|D^ju\|_{L^2(N)}\le C_Z\,h^{3-j}S,\qquad j=0,1,2,3. \tag{5.1}$$

*Step 3 (core estimate).* Put $t=h/\rho\le\frac14$. All norms below are in $L^2(N)$, which carries the integrand of $Q_\eta$. Lemma 3(b), Minkowski's inequality and (5.1) give:
$$\|R_3u\|\le C_Z(3a_1+3a_2+a_3)\,tS,\qquad \|T_3u\|\le C_Z(6a_1^2+6a_1a_2)\,t^2S,$$
$$\|R_2u\|\le C_Z(2a_1+a_2)\,htS,\qquad \|T_2u\|\le 2a_1^2C_Z\,ht^2S,\qquad \|D^2u\|\le C_ZhS,\qquad \|R_1u\|\le a_1C_Z\,h^2tS.$$
Apply Cauchy–Schwarz to each term of (2.2):
$$|Q_\eta(u)|\le C_Z^2t^2S^2\big(B_3+3\kappa^2h^2B_2+3\kappa^4h^4B_1\big)\le C_Z^2B\,(1+\kappa^2h^2)^2\,t^2S^2 .$$
Here $t=\rho_\star^{-1}r/\rho$, $h\le\frac14$ and $U\subset\Sigma$. Together with (2.2), this proves (a).

*Step 4.* We have $\eta=0$ on $\bar B(z,\rho)$ and $u=0$ on $X\setminus\bar B(z,\rho)$. So $\eta^2u\in H^3(\mathbb T^3)$ vanishes on $X$, and $E(u,\eta^2u)=0$ by (O). Then (a) and Lemma 1(a) give (b). $\square$

## 6. Remarks

1. **Power $q=2$.** The task records $q=1$ for v6; here $q=2$. In (2.1) the cross term $2\eta\,D^mu\cdot R_mu$ cancels exactly. Every surviving term then carries at least two derivatives of $\eta$, each costing $\rho^{-1}$ and each matched by a factor $h$ from Lemma 4. Since $r/\rho\le1$, the $q=1$ form also holds.
2. **Shape of the fill hypothesis.** The fill radius enters only through $h=r/\rho_\star$. With the alternative Stage 1 constants ($\rho_\star=1/1920$, $\Lambda=1280$), the same proof needs $r\le\rho/7680$, and $C_\kappa$ is recomputed with those values.
3. **Constants.** They depend on $\kappa$, on $\chi$ (through $a_j$), and on absolute constants ($\Lambda$, $C_*$, $C_S$). They do not depend on $n$, $X$, $z$, $\rho$ or $r$. The bound uses only the top-order seminorm on the shell $\Sigma$, which may help a multiscale summation.
4. **External inputs.** Two textbook facts on the unit cube are quoted rather than reproved: Poincaré–Wirtinger, and $H^2\hookrightarrow C$. Stage 1 is used only through the array and part (iii).
5. **Not done here (Stage 3).** A high-probability verification of (F) at the dyadic scales, the treatment of the inner region $B(z,2\rho)$, and any median assembly.

IDENTITY: PROVED
KERNEL_BOUNDS: PROVED (local form: coefficient bounds of Lemma 3; commutator kernel is diagonal, so no decay estimate needed)
CUTOFF_ENERGY: PROVED, q = 2
MINIMAL GAPS: none within Stage 2 (two textbook unit-cube facts quoted; (F) is a hypothesis to be supplied in Stage 3)