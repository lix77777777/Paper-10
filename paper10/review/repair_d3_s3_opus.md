# Stage 3 for d = 3 (repaired): bounded median of the risk for ν = 3/2 on T³

**Inputs (unchanged).**
- **Stage 1 (frozen).** I use only the nodes $\xi_1,\dots,\xi_{10}\in[\frac14,\frac34]^3$. Otherwise Stage 1 enters only through Stage 2 Lemma 4.
- **Stage 2 (frozen).** I use Lemma 1(a),(c), Lemma 4 (absolute constant $C_Z\ge1$), hypotheses (F), (V), (O), and Theorem (b). Theorem (b) has power $q=2$, and its constant is written $C_2$ here. Also $\rho_\star=\frac1{128}$.

**What the repair changes.**
- §4 now sums only over deterministic, distinct indices.
- $\|\psi_i\|_2$ is bounded using the fill parameter of the full background $X\setminus\{X_i\}$.
- Pointwise, that parameter is bounded by fill parameters of sets thinned at *fixed* indices. Their moments are computed with the locations at those fixed indices held fixed (P5).
- Nothing is conditioned on a neighbour chosen from the data.
- The separation event is dropped.

**Conventions.**
- $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$ has toroidal distance $d$ and diameter $D_T=\pi\sqrt3$.
- $B$ is an open ball and $\bar B$ a closed one.
- "$C$" depends only on $\kappa$ and the fixed cutoffs $\chi,\varphi$. "Absolute" means it depends on nothing.
- $L:=n^{-1/3}$.

**Theorem.** Let $n_0<2\cdot10^{16}$ be the absolute constant of §2. There is $C_\kappa<\infty$ with $\mathbb ER_n\le C_\kappa/4$ for all $n\ge n_0$. Hence $\mathbb P(R_n>C_\kappa)\le\frac14$, and every median of $R_n$ is at most $C_\kappa$.

## 0. Preliminaries

**(P1) Volumes.**
- For $s<\pi$, $B(y,s)$ is isometric to a Euclidean ball, so $|B(y,s)|/(2\pi)^3=s^3/(6\pi^2)$.
- For every $s$, this ratio is at most $s^3/(6\pi^2)$.
- For fixed $z$ and uniform $X$, $d(z,X)$ has density $h^2/(2\pi^2)$ on $(0,\pi)$.

**(P2) Lagrange functions and risk.** Almost surely the $X_i$ are distinct, and we work on that event.
- The Gram matrix is positive definite: $c^\top(K(X_i,X_j))c=c_0\sum_k(\kappa^2+|k|^2)^{-3}|\sum_jc_je^{ik\cdot X_j}|^2$. A finite combination of Dirac masses whose Fourier coefficients all vanish is zero.
- Hence there are $\psi_i\in\operatorname{span}\{K(\cdot,X_j)\}$ with $\psi_i(X_j)=\delta_{ij}$, and $f_n=\sum_iy_i\psi_i$.
- Since $y\sim N(0,I_n)$ is independent of $X$,
$$\mathbb E[R_n\mid X]=(2\pi)^{-3}\sum_{i,j}\mathbb E[y_iy_j]\int\psi_i\psi_j=(2\pi)^{-3}S,\qquad S:=\sum_i\|\psi_i\|_2^2.\tag{0.1}$$

**(P3) Minimality.** Let $g\in H^3(\mathbb T^3)$ with $g(X_j)=\delta_{ij}$ for all $j$. Then $g-\psi_i$ vanishes on $X$, and Lemma 1(c) gives $E(g)=E(\psi_i)+E(g-\psi_i)\ge E(\psi_i)$.

**(P4) Trivial bounds.** By Lemma 1(a), $\|u\|_2^2\le\kappa^{-6}E(u)$, and $\|D^3u\|^2_{L^2(\Omega)}\le E(u)$ for every $\Omega$.

**(P5) Freezing.** Let $I\subseteq\{1,\dots,n\}$ be a fixed, non-random index set. Write $X_I:=(X_j)_{j\in I}$ and $X_{I^c}:=(X_j)_{j\notin I}$.
- $X_{I^c}$ is i.i.d. uniform and independent of $X_I$. By Fubini, for Borel $\Phi,F\ge0$,
$$\mathbb E[\Phi(X_I)F(X_I,X_{I^c})]=\mathbb E[\Phi(X_I)\bar F(X_I)],\qquad\bar F(x_I):=\mathbb E[F(x_I,X_{I^c})].\tag{0.2}$$
- This is the only conditioning used below.
- If $I$ contained an index chosen from the data, such as a nearest neighbour, $X_{I^c}$ would be constrained and (0.2) would fail.

## 1. Local fill parameter

Fix $a:=(384\pi^2)^{1/3}\approx15.6$ and $r_k(m):=aL(k+m)^{1/3}$ for integers $k\ge0$, $m\ge1$. For $z\in\mathbb T^3$ and a finite nonempty $X'$, define the event
$$\mathcal F_z(m):\quad d(y,X')\le r_k(m)\ \text{ for all }k\ge0\text{ and all }y\text{ with }d(y,z)\le2^kL,\tag{1.1}$$
and let $M(z,X'):=\min\{m\ge1:\mathcal F_z(m)\}$.
- $\mathcal F_z(m)$ is monotone in $m$ and holds once $r_0(m)\ge D_T$, so $M<\infty$. Thus $r_k(M)$ bounds the fill radius of $X'$ on $\bar B(z,2^kL)$.
- $\{M\le m\}$ is closed in $(z,X')$, because $\max_{d(y,z)\le R}d(y,X')$ is continuous. So $M$ is Borel.
- If $X'\subseteq X''$, then $d(\cdot,X'')\le d(\cdot,X')$. Hence
$$M(z,X'')\le M(z,X').\tag{1.2}$$

**Lemma F.** Let $n\ge6$, fix $z$, and let $X'$ consist of $N\ge n-3$ i.i.d. uniform points. Then for every integer $m\ge1$,
$$\mathbb P(M(z,X')>m)\le87e^{-4m},\qquad\mathbb E[M(z,X')^4]\le C_M\ \ (\text{absolute}).\tag{1.3}$$

*Proof.*
1. *Grid.* Lift $z$ to $\tilde z\in\mathbb R^3$. Let $\Lambda_k:=\{p\in\tilde z+\frac{2L}{\sqrt3}\mathbb Z^3:|p-\tilde z|\le(2^k+1)L\}$, with image $Y_k\subset\mathbb T^3$. This lattice has covering radius $L$, so every $y$ with $d(y,z)\le2^kL$ lies within $L$ of $Y_k$. The disjoint cells centred at points of $\Lambda_k$ lie in a ball of radius $(2^k+2)L$. So $\#Y_k\le\frac{\pi\sqrt3}2(2^k+2)^3\le74\cdot2^{3k}$.
2. *Empty ball.* If $M>m$, then (1.1) fails at some $k,y$. Since $d(y,X')\le D_T$, this forces $r_k(m)<D_T$. Pick $p\in Y_k$ with $d(p,y)\le L$. As $r_k(m)\ge aL\ge2L$, we get $d(p,X')>r_k(m)-L\ge s:=r_k(m)/2$, and $s<D_T/2<\pi$.
3. *One ball.* Here $s^3=a^3(k+m)/(8n)$ and $N\ge n-3\ge n/2$. By (P1),
$$\mathbb P(X'\cap B(p,s)=\emptyset)=\Big(1-\frac{s^3}{6\pi^2}\Big)^N\le\exp\Big(-\frac{a^3(k+m)}{96\pi^2}\Big)=e^{-4(k+m)}.$$
4. *Union bound.* The points $p$ are deterministic given $z$, so
$$\mathbb P(M>m)\le\sum_{k\ge0}74\cdot2^{3k}e^{-4(k+m)}=\frac{74e^{-4m}}{1-8e^{-4}}\le87e^{-4m}.$$
5. *Moments.* $\mathbb EM^4=\sum_{m\ge0}((m+1)^4-m^4)\,\mathbb P(M>m)\le1+87\sum_{m\ge1}((m+1)^4-m^4)e^{-4m}=:C_M$. $\square$

## 2. Localisation, with $p=2$

**Scales.**
- Let $A:=2^{11}a$. Call $k\ge0$ *good* if $2^k\ge A(k+M)^{1/3}$; equivalently $r_k(M)\le2^{k-11}L$.
- Let $k_*\ge1$ be the least integer with $2^{k_*-1}\ge Ak_*^{1/3}$. Since $2^{j-1}j^{-1/3}$ increases, the same inequality holds for all $j\ge k_*$.
- Let $k_0:=\max\{k_*,\lceil\log_2(2AM^{1/3})\rceil\}$. For $j\ge k_0$, $2^j\ge Aj^{1/3}+AM^{1/3}\ge A(j+M)^{1/3}$, so every $j\ge k_0$ is good. Also
$$2^{k_0}\le C_0M^{1/3},\qquad k_0+M\le C_0'M,\tag{2.1}$$
with absolute constants $C_0:=2^{k_*}+4A$ and $C_0':=k_*+\log_2(4A)+2$.
- Let $K:=\lfloor\frac13\log_2n\rfloor-1$, so that $\frac14<2^KL\le\frac12$.
- Let $c_1:=\min\{(8C_0)^{-3},(5120a)^{-3}\}$ and $n_0:=\min\{n\ge8:\,5120a(\frac13\log_2n+4)^{1/3}\le n^{1/3}\}\approx1.1\cdot10^{16}$. Because $n^{-1/3}(\frac13\log_2n+4)^{1/3}$ decreases, the inequality holds for all $n\ge n_0$.

**Lemma L.** Let $n\ge n_0$ and let $X\subset\mathbb T^3$ be finite. Let $z\in X$, with background $Y:=X\setminus\{z\}\ne\emptyset$, and set $M:=M(z,Y)$. Let $u\in H^3(\mathbb T^3)$ vanish on $Y$ and satisfy (O) with centre $z$ and background $Y$. Then
$$\|u\|^2_{L^2(\mathbb T^3)}\le C_{\rm loc}\,L^6M^2\,E(u),\tag{2.2}$$
where $C_{\rm loc}$ depends only on $\kappa$ and $\chi$.

**Application to $\psi_i$.** Take $u=\psi_i$, $z=X_i$, $Y=X\setminus\{X_i\}$.
- (V): $\psi_i=0$ on $Y$ by (P2).
- (O): this holds by Lemma 1(c). Indeed $\psi_i\in\operatorname{span}\{K(\cdot,X_j)\}$ is $E$-orthogonal to every $v\in H^3$ that vanishes on $Y\cup\{X_i\}=X$.
- Stage 2 is only ever applied with this full background, never with a thinned set.

*Proof.*

**Trivial regime, $M>c_1n$.** Then $L^6M^2>c_1^2$, and (P4) gives (2.2) with constant $\kappa^{-6}c_1^{-2}$.

**Main regime, $M\le c_1n$.**
- By (2.1), $2^{k_0+1}\le2C_0c_1^{1/3}n^{1/3}\le n^{1/3}/4<2^K$, so $k_0\le K-2$.
- Since $K+5\le\frac13\log_2n+4$ and $n\ge n_0$,
$$r_{K+5}(M)\le aL(K+5)^{1/3}+a(M/n)^{1/3}\le\tfrac{\rho_\star}{40}+\tfrac{\rho_\star}{40}=\tfrac{\rho_\star}{20}.\tag{2.3}$$
- Every ball below of radius $\le2^{K+1}L\le1$ lies in the chart $z+(-\pi,\pi)^3$. Put $z=0$ there.

*(a) Stage 2 at good scales.* Let $k_0\le j\le K-1$, $\rho:=2^{j-2}L\le\frac1{16}$, and $\eta_j:=\chi(|x|/\rho)$. Apply the Stage 2 Theorem with centre $z$, radius $\rho$, background $Y$ and $r:=r_j(M)$.
- (F): the shell $\Sigma=\{\rho/2\le|x|\le5\rho/2\}$ lies in $\bar B(0,2^jL)$. So (1.1) puts every point of $\Sigma$ within $r_j(M)\le2^{j-11}L=\rho_\star\rho/4$ of $Y$, because $j$ is good.
- (V): $u=0$ on $Y$. (O) is a hypothesis of the lemma.
- Since $\eta_j=1$ off $B(0,2\rho)$, Theorem (b) and (P4) give
$$\|D^3u\|^2_{L^2(\mathbb T^3\setminus B(0,2^{j-1}L))}\le E(\eta_ju)\le C_2\Big(\frac{r_j(M)}\rho\Big)^2E(u)=16a^2C_2(j+M)^{2/3}4^{-j}E(u).\tag{2.4}$$

*(b) Inner ball $B(0,2^{k_0}L)$.*
- Let $Q_c$ be the cube of side $H:=2^{k_0+1}L\le\frac14$ centred at $0$. It contains $B(0,2^{k_0}L)$.
- Its nodes $H(\xi_\ell-(\frac12,\frac12,\frac12))$ lie within $\frac{\sqrt3}4H<2^{k_0}L$ of $0$. So (1.1) gives $x_\ell\in Y$ within $r_{k_0}(M)\le2^{k_0-11}L<\rho_\star H$ of each node, and $u(x_\ell)=0$.
- Lemma 4 ($j=0$) and (2.1) give
$$\|u\|^2_{L^2(B(0,2^{k_0}L))}\le C_Z^2H^6\|D^3u\|^2_{L^2(Q_c)}\le64C_Z^2C_0^6\,L^6M^2E(u).\tag{2.5}$$
- Lemma 4 uses only the ten zeros, so the value $u(z)=1$ does no harm.

*(c) Dyadic shells $A_k:=\{2^{k-1}L\le|x|<2^kL\}$, for $k_0+1\le k\le K$.*
- Put $h_k:=r_{k+1}(M)/\rho_\star$. Since $k+1$ is good, $h_k\le2^{k-3}L$.
- A cube $Q=h_k(m+[0,1]^3)$, $m\in\mathbb Z^3$, that meets $A_k$ has diameter $<2^{k-2}L$. So it lies in $\bar B(0,2^{k+1}L)\setminus B(0,2^{k-2}L)$.
- By (1.1) at scale $k+1$, each node $h_k(m+\xi_\ell)$ has some $x_\ell\in Y$ within $r_{k+1}(M)=\rho_\star h_k$.
- Apply Lemma 4 on each such cube and sum (the interiors are disjoint). Then use (2.4) with $j=k-1\in[k_0,K-1]$:
$$\|u\|^2_{L^2(A_k)}\le C_Z^2h_k^6\|D^3u\|^2_{L^2(\mathbb T^3\setminus B(0,2^{k-2}L))}\le2^{48}a^8C_Z^2C_2\,L^6(k+1+M)^{8/3}4^{-k}E(u).$$
- To sum over $k$, write $k=k_0+i$ with $i\ge1$. Then $k+1+M\le(i+2)(k_0+M)$. Since $k_0$ is good, $4^{-k_0}\le A^{-2}(k_0+M)^{-2/3}$. With (2.1),
$$\sum_{k=k_0+1}^K(k+1+M)^{8/3}4^{-k}\le A^{-2}(k_0+M)^2\sum_{i\ge1}(i+2)^{8/3}4^{-i}\le10A^{-2}C_0'^2M^2.\tag{2.6}$$

*(d) Far region $\Omega_\infty:=\{d(x,z)\ge2^KL\}$.* Stage 2 needs $\rho\le1$, so it is not used at $\rho\sim D_T$. Instead:
- Since $2^{K+5}L>8>D_T$, (1.1) at scale $K+5$ puts every point of $\mathbb T^3$ within $r_{K+5}(M)$ of $Y$.
- Let $N_F:=\lfloor2\pi\rho_\star/r_{K+5}(M)\rfloor$, which is $\ge2$ by (2.3). Tile $\mathbb T^3$ by $N_F^3$ cubes of side $h_F:=2\pi/N_F$. Then $r_{K+5}(M)/\rho_\star\le h_F\le2r_{K+5}(M)/\rho_\star\le\frac1{10}$.
- A cube meeting $\Omega_\infty$ lies in $\mathbb T^3\setminus B(z,2^{K-2}L)$, because $\frac34\,2^KL>\frac3{16}>\frac{\sqrt3}{10}$. It has ten zeros of $u$ in $Y$ within $\rho_\star h_F$ of its nodes.
- Lemma 4, (2.4) with $j=K-1$, and $4^{-K}<16L^2$ give
$$\|u\|^2_{L^2(\Omega_\infty)}\le C_Z^2h_F^6\cdot64a^2C_2(K-1+M)^{2/3}4^{-K}E(u)\le2^{58}a^8C_Z^2C_2\,L^8(K+5+M)^{8/3}E(u).$$
- Use three facts:
  - $(K+5+M)^{8/3}\le2^{5/3}\big((K+5)^{8/3}+M^{8/3}\big)$;
  - $L^2(K+5)^{8/3}\le c_4:=\sup_{n\ge8}n^{-2/3}(\frac13\log_2n+4)^{8/3}<\infty$;
  - $L^2M^{8/3}=M^2(M/n)^{2/3}\le M^2$.

  Hence
$$\|u\|^2_{L^2(\Omega_\infty)}\le2^{60}(c_4+1)a^8C_Z^2C_2\,L^6M^2E(u).$$

*(e) Sum.* $\mathbb T^3=B(z,2^{k_0}L)\cup\bigcup_{k=k_0+1}^KA_k\cup\Omega_\infty$. Adding (2.5), (c) with (2.6), (d), and the trivial regime gives (2.2) with
$$C_{\rm loc}:=64C_Z^2C_0^6+10\cdot2^{48}a^8A^{-2}C_0'^2C_Z^2C_2+2^{60}(c_4+1)a^8C_Z^2C_2+\kappa^{-6}c_1^{-2}.\qquad\square$$

**The power $p=2$.** Each region contributes at most a constant times $M^2$:
- inner ball: $H^6\propto2^{6k_0}\lesssim M^2$;
- shells: $r^6(r/\rho)^2$, summed from the first good scale;
- far field: $L^2M^{8/3}\le M^2$.

Stage 2's $q=2$ enters only in this lemma. It gives the decay $4^{-k}$, which beats $(k+M)^{8/3}$. It also gives the factor $L^2$, which absorbs the logarithmic global fill $K\asymp\log n$.

## 3. Competitors

Fix $\varphi\in C_c^\infty(B(0,1))\subset C_c^\infty(\mathbb R^3)$ with $\varphi(0)=1$. For $|e|=1$ set $\vartheta_e(y):=(e\cdot y)\varphi(y)$. By Leibniz, $|D^m\vartheta_e|\le|D^m\varphi|+m|D^{m-1}\varphi|$ on $\operatorname{supp}\varphi$. With $c_m$ the coefficients of Lemma 1(a), let
$$C_\varphi:=\sum_{m=0}^3c_m\|D^m\varphi\|_2^2,\qquad C_\vartheta:=\sum_{m=0}^3c_m\big(\|D^m\varphi\|_2+m\|D^{m-1}\varphi\|_2\big)^2,$$
so that $\sum_mc_m\|D^m\vartheta_e\|_2^2\le C_\vartheta$ for every $e$.

**Lemma C.** Let $x_0\in\mathbb T^3$ and $0<t\le1$, and work in the chart at $x_0$.

(a) *Bump.* $g(x)=\varphi((x-x_0)/t)$ satisfies $g(x_0)=1$, $g=0$ off $B(x_0,t)$, and $E(g)\le C_\varphi t^{-3}$.

(b) *Dipole.* Let $x_1=x_0+he$ with $|e|=1$ and $2h\le t$. Then $g(x)=\varphi((x-x_0)/t)\,\big(1-e\cdot(x-x_0)/h\big)$ satisfies $g(x_0)=1$, $g(x_1)=0$, $g=0$ off $B(x_0,t)$, and
$$E(g)\le2(C_\varphi+C_\vartheta)\,h^{-2}t^{-1}.$$

*Proof.*
- Since $t\le1<\pi$, $g\in C^\infty(\mathbb T^3)$.
- *Scaling.* If $v(x)=w((x-x_0)/t)$, then $\|D^mv\|_2^2=t^{3-2m}\|D^mw\|_2^2\le t^{-3}\|D^mw\|_2^2$ for $m\le3$. With Lemma 1(a), this gives (a).
- *Dipole.* Write $g=\varphi_t-(t/h)\vartheta_{e,t}$, where $\vartheta_{e,t}(x):=\vartheta_e((x-x_0)/t)$. Then
$$E(g)\le2E(\varphi_t)+2(t/h)^2E(\vartheta_{e,t})\le2C_\varphi t^{-3}+2C_\vartheta h^{-2}t^{-1}.$$
Since $t\ge h$, $t^{-3}\le h^{-2}t^{-1}$, which gives (b). $\square$

## 4. Classes and expectations

Fix $n\ge n_0$, so $n\ge6$.

**4.1 Pointwise bound.** Let $M_i:=M(X_i,X\setminus\{X_i\})$. Lemma L gives
$$\|\psi_i\|_2^2\le C_{\rm loc}L^6M_i^2E(\psi_i).\tag{4.1}$$

**4.2 Classes.** The random neighbour data below are used only to choose a competitor in (P3).
- $h_i:=\min_{j\ne i}d(X_i,X_j)$, attained at $b(i)$ (least index in case of ties).
- $t_i:=\min_{j\notin\{i,b(i)\}}d(X_i,X_j)$, attained at $b'(i)$.

The classes are:
- **I:** $h_i\ge L/16$;
- **II:** $h_i<L/16$ and $t_i<2h_i$;
- **III:** $h_i<L/16$ and $t_i\ge2h_i$.

By (P3) and Lemma C:
- **I:** the bump with $t=L/16\le h_i$ vanishes at every $X_j$, $j\ne i$. So $E(\psi_i)\le4096C_\varphi L^{-3}$.
- **II:** the bump with $t=h_i$ gives $E(\psi_i)\le C_\varphi h_i^{-3}$.
- **III:** use the dipole with $x_0=X_i$, $x_1=X_i+h_ie$ the lift of $X_{b(i)}$, and $t=\tau_i:=\min(t_i,L/8)\in[2h_i,1]$.
  - It vanishes at $X_{b(i)}$.
  - It vanishes at every other $X_j$, because $d(X_i,X_j)\ge t_i\ge\tau_i$.
  - Since $\tau_i^{-1}\le t_i^{-1}+8L^{-1}$, we get $E(\psi_i)\le2(C_\varphi+C_\vartheta)h_i^{-2}(t_i^{-1}+8L^{-1})$.

**4.3 Quantities at fixed indices.** For fixed distinct indices $i,b$ (or $i,b,b'$), let
$$Y^{ib}:=\{X_j:j\notin\{i,b\}\},\quad Y^{ibb'}:=\{X_j:j\notin\{i,b,b'\}\},\quad h_{ib}:=d(X_i,X_b),\quad t_{ib}:=d(X_i,Y^{ib}),$$
and set $M_{ib}:=M(X_i,Y^{ib})$ and $M_{ibb'}:=M(X_i,Y^{ibb'})$. By (1.2), pointwise,
$$M_i\le M_{ib}\le M_{ibb'}.\tag{4.2}$$

Take $I=\{i\}$, $\{i,b\}$ or $\{i,b,b'\}$. Then $X_{I^c}$ in (P5) consists of $n-|I|\ge n-3$ unconstrained i.i.d. uniform points. So for each fixed $z$, with $T:=d(z,X_{I^c})$, Lemma F and a union bound with (P1) give
$$\mathbb E[M(z,X_{I^c})^4]\le C_M,\qquad\mathbb P(T<s)\le\frac{ns^3}{6\pi^2},\tag{4.3}$$
$$\mathbb E[T^{-2}]\le L^{-2}+\int_{L^{-2}}^\infty\frac n{6\pi^2}v^{-3/2}\,dv=L^{-2}\Big(1+\frac1{3\pi^2}\Big)\le2L^{-2}.\tag{4.4}$$

**Class I.**
- By (4.1) and the class-I bound, $1_{\rm I}(i)\|\psi_i\|_2^2\le4096C_{\rm loc}C_\varphi L^3M_i^2$. The class restriction is now dropped.
- By (0.2) with $I=\{i\}$, (4.3) and Cauchy–Schwarz, $\mathbb EM_i^2\le C_M^{1/2}$.
- Hence
$$\mathbb E\sum_i1_{\rm I}(i)\|\psi_i\|_2^2\le4096C_{\rm loc}C_\varphi C_M^{1/2}\,nL^3=4096C_{\rm loc}C_\varphi C_M^{1/2}.\tag{4.5}$$

**Class II.** For fixed distinct $i,b,b'$, set $W_{ibb'}:=\Phi_2(X_i,X_b,X_{b'})\,M_{ibb'}^2$, where
$$\Phi_2(z,w,w'):=1\{d(z,w)<\tfrac L{16},\ d(z,w')<2d(z,w)\}\,d(z,w)^{-3}.$$
- *Pointwise.* On class II, the triple $(i,b(i),b'(i))$ satisfies the indicator, and $d(X_i,X_{b(i)})=h_i$. Also $M_i\le M_{i\,b(i)\,b'(i)}$ by (4.2). With (4.1), the class-II bound, and $W\ge0$,
$$1_{\rm II}(i)\|\psi_i\|_2^2\le C_{\rm loc}C_\varphi L^6\,W_{i\,b(i)\,b'(i)}\le C_{\rm loc}C_\varphi L^6\sum_{(b,b')}W_{ibb'}.$$
  The sum runs over all ordered pairs of distinct indices in $\{1,\dots,n\}\setminus\{i\}$.
- *Expectation.* For a fixed triple, (0.2) with $I=\{i,b,b'\}$ and (4.3) give $\mathbb EW_{ibb'}\le C_M^{1/2}\,\mathbb E\Phi_2(X_i,X_b,X_{b'})$.
- Fix $X_i=z$ and $X_b=w$, and let $h:=d(z,w)$. By (P1), $\mathbb P(d(z,X_{b'})<2h)\le\frac{4h^3}{3\pi^2}$, which cancels $h^{-3}$. So
$$\mathbb E\Phi_2\le\frac4{3\pi^2}\,\mathbb P\big(d(X_i,X_b)<\tfrac L{16}\big)\le\frac4{3\pi^2}\cdot\frac{L^3}{4096\cdot6\pi^2}\le L^3.$$
- Summing over at most $n^3$ ordered triples,
$$\mathbb E\sum_i1_{\rm II}(i)\|\psi_i\|_2^2\le C_{\rm loc}C_\varphi C_M^{1/2}\,L^6n^3L^3=C_{\rm loc}C_\varphi C_M^{1/2}.\tag{4.6}$$
  The powers are $n^{-2}\cdot n^3\cdot n^{-1}=1$.

**Class III.** For fixed distinct $i,b$, set $V_{ib}:=\Phi_3(X_i,X_b)\,F(X_i,Y^{ib})$, where
$$\Phi_3(z,w):=1\{d(z,w)<\tfrac L{16}\}\,d(z,w)^{-2},\qquad F(z,Y):=M(z,Y)^2\big(d(z,Y)^{-1}+8L^{-1}\big).$$
- *Pointwise.* On class III, taking $b=b(i)$ gives $h_{ib}=h_i$, $t_{ib}=t_i$ and $M_i\le M_{ib}$. With (4.1) and the class-III bound,
$$1_{\rm III}(i)\|\psi_i\|_2^2\le2C_{\rm loc}(C_\varphi+C_\vartheta)L^6\,V_{i\,b(i)}\le2C_{\rm loc}(C_\varphi+C_\vartheta)L^6\sum_{b\ne i}V_{ib}.$$
  The restrictions "$b$ is the nearest neighbour" and "$t_{ib}\ge2h_{ib}$" are dropped.
- *Expectation.* For a fixed pair, apply (0.2) with $I=\{i,b\}$, so that $Y^{ib}=X_{I^c}$. For fixed $z$, Cauchy–Schwarz with (4.3) and (4.4) gives
$$\bar F(z)\le C_M^{1/2}\big(\mathbb E[2T^{-2}+128L^{-2}]\big)^{1/2}\le\sqrt{132}\,C_M^{1/2}L^{-1}\le12\,C_M^{1/2}L^{-1}.$$
- With $X_i$ fixed and $X_b$ uniform, (P1) gives
$$\mathbb EV_{ib}\le12C_M^{1/2}L^{-1}\int_0^{L/16}h^{-2}\,\frac{h^2}{2\pi^2}\,dh=\frac3{8\pi^2}\,C_M^{1/2}\le C_M^{1/2}.$$
  The integrand $h^{-2}\cdot h^2$ stays bounded down to $h=0$, so no separation event is needed.
- Summing over at most $n^2$ ordered pairs,
$$\mathbb E\sum_i1_{\rm III}(i)\|\psi_i\|_2^2\le2C_{\rm loc}(C_\varphi+C_\vartheta)C_M^{1/2}\,L^6n^2=2C_{\rm loc}(C_\varphi+C_\vartheta)C_M^{1/2}.\tag{4.7}$$
  The powers are $n^{-2}\cdot n^2\cdot n^{1/3}\cdot n^{-1/3}=1$. The $n^{1/3}$ comes from $\bar F$ and the $n^{-1/3}$ from $\int_0^{L/16}dh$.

**What is held fixed.**
- In (4.5)–(4.7), only the points at fixed indices $i,b,b'$ are held fixed.
- Given them, the other points are exactly i.i.d. uniform, with no exclusion constraint.
- The data-dependent indices $b(i),b'(i)$ appear only in pointwise inequalities, where one nonnegative term is bounded by the full sum.
- Stage 2 enters only through (4.1), with background $X\setminus\{X_i\}$.

## 5. Median

1. The classes partition the indices, so $S=\sum_i(1_{\rm I}+1_{\rm II}+1_{\rm III})(i)\,\|\psi_i\|_2^2$. By (4.5)–(4.7), for every $n\ge n_0$,
$$\mathbb ES\le C_S:=C_{\rm loc}C_M^{1/2}(4099C_\varphi+2C_\vartheta).$$
2. By (0.1), $\mathbb ER_n=(2\pi)^{-3}\mathbb ES\le C_\kappa/4$, where $C_\kappa:=4(2\pi)^{-3}C_S$.
3. Markov's inequality gives $\mathbb P(R_n>C_\kappa)\le\frac14$.
4. Suppose a median $m$ exceeded $C_\kappa$. Then $\frac12\le\mathbb P(R_n\ge m)\le\mathbb P(R_n>C_\kappa)\le\frac14$, a contradiction. So every median of $R_n$ is at most $C_\kappa$ for $n\ge n_0$. $\blacksquare$

## 6. Remarks

1. Without the separation event the conclusion is stronger than before: $\sup_{n\ge n_0}\mathbb ER_n<\infty$, and the tail bound is $\frac14$ instead of $\frac38$. Only $d=3$ and $\nu=\frac32$ are treated, and no constant is optimised.
2. $n_0$ comes only from absorbing the logarithmic global fill in (2.3). For each of the finitely many $n<n_0$, $R_n$ is a.s. finite and so has finite medians. A maximum over these $n$ therefore covers all $n$, with a non-explicit constant.
3. No tools or files were used for this repair. The Stage 1–2 citations are unchanged from the version the referee checked.

FILL: PROVED
LOCALISATION: PROVED, p = 2
COMPETITORS: PROVED
MEDIAN: PROVED
MINIMAL GAPS: none
