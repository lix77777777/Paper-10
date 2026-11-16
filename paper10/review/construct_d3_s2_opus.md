infty(\mathbb T^3)$. Also $\eta=0$ on $\bar B(z,\rho)$, and $D^j\eta$ ($j\ge1$) vanishes off $N:=\{\rho\le|x-z|\le2\rho\}$.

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
