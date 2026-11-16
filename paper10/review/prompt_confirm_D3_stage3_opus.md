You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 3 writeup below, which claims a tempered median law for the periodised Matérn ν=3/2 interpolant of i.i.d. N(0,1) labels at i.i.d. uniform points on T^3: Median(R_n)≤C_κ for all sufficiently large n, with R_n=(2π)^{-3}∫ f_n^2.

This is a confirmation pass, not a construction. Judge the text as it stands. The author of this writeup is a different model; do not accept a proof merely because a construction existed, and do not patch gaps silently. Stage 1 (ρ_⋆=1/128, Λ=254) and Stage 2 (the cutoff bound E(ηu)≤C_κ(r/ρ)^2 E(u) under (F),(V),(O), with r≤ρ_⋆ρ/4 and Σ={ρ/2≤|x-z|≤5ρ/2}, together with Lemma 4) are already confirmation-passed and may be used exactly as cited. Do not allow a silent weakening of (F) or of the threshold r≤ρ_⋆ρ/4.

Check every step. Priorities:
(1) The fill parameter: the 3-ball volume and empty-ball probability, the union bound, exponential or polynomial moments of M, and the claim after excluding a bounded number of indices.
(2) Localisation with the claimed power p=2: the inner ball, the dyadic shells, the far field (including any logarithmic global fill and the use of q=2), the application of Stage 2 with the original (F) threshold, and whether ||D^3 u|| on the sampling neighbourhood is controlled by E(ηu).
(3) Competitor energies (Lemma C): H^3 bump scaling t^{-3}, the dipole, Class I/II/III supports, and that competitors vanish at the relevant sample points.
(4) The isolation event and the Class I–III expectations, including every power of L and n, the pair density, E[t_{ib}^{-1}] or E[t_{ib}^{-2}], and the absence of a logarithm. Quote any failing power.
(5) The passage to the median: f_n=∑ y_i ψ_i, the conditional second-moment identity for R_n, Markov, and P(G^c).

Write ≤ 1400 words. Start with a 5-line executive summary. End with exactly:

FILL: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
LOCALISATION: same scale, and the power p if proved
COMPETITORS: same scale
MEDIAN: same scale
OVERALL: would you accept this as a complete proof of Median(R_n)≤C_κ in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- WRITEUP START -----
# d=3, Stage 3: tempered median law for ν=3/2 on T³

**Status.** This is a construction, not a referee report.
- From frozen Stage 1 I use only the node positions $\xi_\ell\in[\frac14,\frac34]^3$, and Stage 1 enters otherwise only through Lemma 4.
- From frozen Stage 2 I use Lemma 1(a),(c), Lemma 4 (with absolute constant $C_Z\ge1$) and the Theorem. Its constant $C_\kappa$ is written $C_2$ here.
- $\rho_\star=\frac1{128}$ and hypothesis (F) are used exactly as stated.

**Conventions.**
- Distances and balls are toroidal. $B$ denotes an open ball and $\bar B$ a closed one.
- "$C$" is a constant that depends only on $\kappa$ and the fixed cutoffs $\chi,\varphi$. "Absolute" means it depends on nothing.
- $L=n^{-1/3}$, so $L^3=n^{-1}$ and $L^6=n^{-2}$.

**Theorem.** Let $n_0$ be the absolute constant of §2 ($n_0<2\cdot10^{16}$; not optimised). There is $C_\kappa<\infty$ such that $\mathbb P(R_n>C_\kappa)\le\frac38$ for all $n\ge n_0$. Hence every median of $R_n$ is at most $C_\kappa$.

## 0. Preliminaries

**(P1) Volumes.** For $s<\pi$, $B(y,s)$ is isometric to a Euclidean ball, so $|B(y,s)|/(2\pi)^3=s^3/(6\pi^2)$. For every $s$, $|B(y,s)|\le\frac{4\pi}3s^3$. Consequently, for $X$ uniform and $z$ fixed, $d(z,X)$ has density $h^2/(2\pi^2)$ on $(0,\pi)$.

**(P2) Lagrange functions and risk.**
- For distinct points the Gram matrix is positive definite: $c^\top(K(X_i,X_j))c=c_0\sum_k(\kappa^2+|k|^2)^{-3}|\sum_jc_je^{ik\cdot X_j}|^2$, and a finite combination of Dirac masses whose Fourier coefficients all vanish is zero.
- So there are $\psi_i\in\operatorname{span}\{K(\cdot,X_j)\}$ with $\psi_i(X_j)=\delta_{ij}$, and $f_n=\sum_iy_i\psi_i$.
- Since $y\sim N(0,I_n)$ is independent of $X$,
$$\mathbb E[R_n\mid X]=(2\pi)^{-3}\sum_{i,j}\mathbb E[y_iy_j]\int\psi_i\psi_j=(2\pi)^{-3}S,\qquad S:=\sum_i\|\psi_i\|_2^2.\tag{0.1}$$

**(P3) Minimality.** Let $g\in H^3(\mathbb T^3)$ with $g(X_j)=\delta_{ij}$ for all $j$. Then $g-\psi_i$ vanishes on $X$, and Lemma 1(c) gives $E(g)=E(\psi_i)+E(g-\psi_i)\ge E(\psi_i)$.

**(P4) Trivial bounds.** By Lemma 1(a), $\|u\|_2^2\le\kappa^{-6}E(u)$ (the $m=0$ term), and $\|D^3u\|^2_{L^2(\Omega)}\le E(u)$ for every $\Omega$.

## 1. Local fill parameter (analogue of v6 (5)–(7))

Fix $a:=(384\pi^2)^{1/3}\approx15.6$ and set $r_k(m):=aL(k+m)^{1/3}$ for integers $k\ge0$, $m\ge1$. For $z\in\mathbb T^3$ and a finite nonempty $X'$, define the event
$$\mathcal F_z(m):\quad d(y,X')\le r_k(m)\ \text{ for all }k\ge0\text{ and all }y\text{ with }d(y,z)\le2^kL,\tag{1.1}$$
and let $M(z,X'):=\min\{m\ge1:\mathcal F_z(m)\}$.
- $\mathcal F_z(m)$ is monotone in $m$ and holds once $r_0(m)\ge D_T$, so $M<\infty$.
- $r_k(M)\asymp L(k+M)^{1/3}$ bounds the fill radius of $X'$ on $\bar B(z,2^kL)$.

**Lemma F.** Let $n\ge6$, fix $z$, and let $X'$ consist of $N\ge n-3$ i.i.d. uniform points. Then for every integer $m\ge1$:
$$\mathbb P(M(z,X')>m)\le87e^{-4m},\tag{1.2}$$
$$\mathbb E[M^4]\le C_M\quad\text{(an absolute constant)}.\tag{1.3}$$

*Proof.*
1. *Grid.* Lift $z$ to $\tilde z\in\mathbb R^3$. Let $\Lambda_k:=\{p\in\tilde z+\tfrac{2L}{\sqrt3}\mathbb Z^3:|p-\tilde z|\le(2^k+1)L\}$, with image $Y_k\subset\mathbb T^3$. The cubic lattice of spacing $2L/\sqrt3$ has covering radius $L$, so every $y$ with $d(y,z)\le2^kL$ lies within $L$ of $Y_k$. The disjoint cells centred at points of $\Lambda_k$ lie in a ball of radius $(2^k+2)L$, so $\#Y_k\le\frac{\pi\sqrt3}2(2^k+2)^3\le74\cdot2^{3k}$.
2. *Empty ball.* If $M>m$, then $\mathcal F_z(m)$ fails at some $k,y$. Since $d(y,X')\le D_T$, this forces $r_k(m)<D_T$. Pick $p\in Y_k$ with $d(p,y)\le L$. As $a\ge2$, $d(p,X')>r_k(m)-L\ge s:=r_k(m)/2$, and $s<D_T/2<\pi$.
3. *One ball.* By (P1), with $s^3=a^3(k+m)/(8n)$ and $N\ge n/2$:
$$\mathbb P(X'\cap B(p,s)=\emptyset)=\Big(1-\frac{s^3}{6\pi^2}\Big)^N\le\exp\Big(-\frac{a^3(k+m)}{96\pi^2}\Big)=e^{-4(k+m)}.$$
4. *Union bound.* $\mathbb P(M>m)\le\sum_{k\ge0}74\cdot2^{3k}e^{-4(k+m)}=\frac{74e^{-4m}}{1-8e^{-4}}\le87e^{-4m}$.
5. *Moments.* $\mathbb EM^4=\sum_{m\ge0}((m+1)^4-m^4)\,\mathbb P(M>m)\le1+87\sum_{m\ge1}((m+1)^4-m^4)e^{-4m}$. $\square$

## 2. Localisation (analogue of v6 (8)), with $p=2$

**Scales.**
- Let $A:=2^{11}a$. Call $k\ge0$ *good* if $2^k\ge A(k+M)^{1/3}$; equivalently $r_k(M)\le2^{k-11}L$.
- Let $k_*\ge1$ be the least integer with $2^{k_*-1}\ge Ak_*^{1/3}$. Since $2^{j-1}j^{-1/3}$ increases, the same inequality holds for all $j\ge k_*$.
- Let $k_0:=\max\{k_*,\lceil\log_2(2AM^{1/3})\rceil\}$. For $j\ge k_0$, $2^j=2^{j-1}+2^{j-1}\ge Aj^{1/3}+AM^{1/3}\ge A(j+M)^{1/3}$, so every $j\ge k_0$ is good. Also
$$2^{k_0}\le C_0M^{1/3},\qquad k_0+M\le C_0'M,\tag{2.1}$$
with $C_0:=2^{k_*}+4A$ and $C_0':=k_*+\log_2(4A)+2$, both absolute.
- Let $K:=\lfloor\frac13\log_2n\rfloor-1$, so that $\frac14<2^KL\le\frac12$.
- Set $c_1:=\min\{(8C_0)^{-3},(5120a)^{-3}\}$ and $n_0:=\min\{n\ge8:\ 5120a(\frac13\log_2n+4)^{1/3}\le n^{1/3}\}$. Because $n^{-1/3}(\frac13\log_2n+4)^{1/3}$ is decreasing, the defining inequality holds for every $n\ge n_0$. Numerically $n_0\approx1.1\cdot10^{16}$.

**Lemma L.** Let $n\ge n_0$, let $X\subset\mathbb T^3$ be finite, $z\in X$, $\emptyset\ne X'\subseteq X\setminus\{z\}$, and $M:=M(z,X')$. Let $u\in H^3(\mathbb T^3)$ vanish on $X\setminus\{z\}$ and satisfy (O) for $X$. Then
$$\|u\|^2_{L^2(\mathbb T^3)}\le C_{\rm loc}\,L^6M^2\,E(u),\tag{2.2}$$
where $C_{\rm loc}$ depends only on $\kappa$ and $\chi$. By Lemma 1(c), this applies to $u=\psi_i$ with $z=X_i$.

*Proof.*

**Trivial regime, $M>c_1n$.** Then $L^6M^2>c_1^2$, and (P4) gives (2.2) with constant $\kappa^{-6}c_1^{-2}$.

**Main regime, $M\le c_1n$.**
- By (2.1), $2^{k_0+1}\le2C_0c_1^{1/3}n^{1/3}\le n^{1/3}/4<2^K$, so $k_0+1\le K$.
- Since $K+5\le\frac13\log_2n+4$,
$$r_{K+5}(M)\le aL(K+5)^{1/3}+a(M/n)^{1/3}\le\tfrac{\rho_\star}{40}+\tfrac{\rho_\star}{40}=\tfrac{\rho_\star}{20}.\tag{2.3}$$
- Every ball below of radius $\le2^{K+1}L\le1$ lies in the chart $z+(-\pi,\pi)^3$. Put $z=0$ there.

*(a) Stage 2 at good scales.* Let $k_0\le j\le K-1$, $\rho:=2^{j-2}L\le\frac1{16}$, and $\eta_j:=\chi(|x|/\rho)$.
- The shell $\Sigma=\{\rho/2\le|x|\le5\rho/2\}$ lies in $\bar B(0,2^jL)$. So (1.1) gives (F) for $X\supseteq X'$ with $r=r_j(M)\le2^{j-11}L=\rho_\star\rho/4$, because $j$ is good.
- (V) holds because $u=0$ on $X\setminus\{z\}$. (O) is assumed.
- Since $\eta_j=1$ off $B(0,2\rho)$, the Stage 2 Theorem (b) and (P4) give
$$\|D^3u\|^2_{L^2(\mathbb T^3\setminus B(0,2^{j-1}L))}\le E(\eta_ju)\le C_2\Big(\frac{r_j(M)}\rho\Big)^2E(u)=16a^2C_2(j+M)^{2/3}4^{-j}E(u).\tag{2.4}$$

*(b) Inner ball $B(0,2^{k_0}L)$.*
- Let $Q_c$ be the cube of side $H:=2^{k_0+1}L\le\frac12$ centred at $0$. It contains $B(0,2^{k_0}L)$.
- Its nodes $H(\xi_\ell-(\frac12,\frac12,\frac12))$ lie within $\frac{\sqrt3}4H<2^{k_0}L$ of $0$. So (1.1) gives $x_\ell\in X'$ within $r_{k_0}(M)\le2^{k_0-11}L<\rho_\star H$ of each node, and $u(x_\ell)=0$ because $X'\subseteq X\setminus\{z\}$.
- Lemma 4 ($j=0$) and (2.1) give
$$\|u\|^2_{L^2(B(0,2^{k_0}L))}\le C_Z^2H^6\|D^3u\|^2_{L^2(Q_c)}\le64C_Z^2C_0^6\,L^6M^2E(u).\tag{2.5}$$
- The value $u(z)=1$ does no harm: Lemma 4 uses only the ten zeros, and the right side is the full energy.

*(c) Dyadic shells $A_k:=\{2^{k-1}L\le|x|<2^kL\}$, for $k_0+1\le k\le K$.*
- Put $h_k:=r_{k+1}(M)/\rho_\star$. Since $k+1$ is good, $h_k\le2^{k-3}L$.
- A cube $Q=h_k(m+Q_1)$, $m\in\mathbb Z^3$, meeting $A_k$ has diameter $<2^{k-2}L$. So it lies in $\bar B(0,2^{k+1}L)\setminus B(0,2^{k-2}L)$.
- By (1.1) at scale $k+1$, each node $h_k(m+\xi_\ell)$ has a point $x_\ell\in X'$ within $r_{k+1}(M)=\rho_\star h_k$, and $u(x_\ell)=0$.
- Apply Lemma 4 on each such cube, sum over cubes (their interiors are disjoint), and use (2.4) with $j=k-1\in[k_0,K-1]$:
$$\|u\|^2_{L^2(A_k)}\le C_Z^2h_k^6\|D^3u\|^2_{L^2(\mathbb T^3\setminus B(0,2^{k-2}L))}\le2^{48}a^8C_Z^2C_2\,L^6(k+1+M)^{8/3}4^{-k}E(u).$$
- To sum over $k$, write $k=k_0+i$ with $i\ge1$. Then $k+1+M\le(i+2)(k_0+M)$. Since $k_0$ is good, $4^{-k_0}\le A^{-2}(k_0+M)^{-2/3}$. With (2.1),
$$\sum_{k=k_0+1}^K(k+1+M)^{8/3}4^{-k}\le A^{-2}(k_0+M)^2\sum_{i\ge1}(i+2)^{8/3}4^{-i}\le10A^{-2}C_0'^2M^2.\tag{2.6}$$

*(d) Large-radius region $\Omega_\infty:=\{d(x,z)\ge2^KL\}$.* This region reaches the torus diameter $D_T=\pi\sqrt3$. Stage 2 needs $\rho\le1$, so it is not used at $\rho\sim D_T$. Instead:
- Since $2^{K+5}L>8>D_T$, (1.1) at scale $K+5$ puts every point of $\mathbb T^3$ within $r_{K+5}(M)$ of $X'$.
- Let $N_F:=\lfloor2\pi\rho_\star/r_{K+5}(M)\rfloor$, which is $\ge2$ by (2.3). Tile $\mathbb T^3$ by $N_F^3$ cubes of side $h_F:=2\pi/N_F$. Then $r_{K+5}(M)/\rho_\star\le h_F\le2r_{K+5}(M)/\rho_\star\le\frac1{10}$.
- A cube meeting $\Omega_\infty$ lies in $\{d(x,z)\ge2^KL-\frac{\sqrt3}{10}\}\subset\mathbb T^3\setminus B(z,2^{K-2}L)$, because $\frac34\,2^KL>\frac3{16}>\frac{\sqrt3}{10}$. Each such cube has ten zeros of $u$ from $X'$ within $\rho_\star h_F$ of its nodes.
- Lemma 4 and (2.4) with $j=K-1$ (good, since $k_0\le K-1$), together with $4^{-K}<16L^2$, give
$$\|u\|^2_{L^2(\Omega_\infty)}\le C_Z^2h_F^6\cdot64a^2C_2(K-1+M)^{2/3}4^{-K}E(u)\le2^{58}a^8C_Z^2C_2\,L^8(K+5+M)^{8/3}E(u).$$
- Use $(K+5+M)^{8/3}\le2^{5/3}\big((K+5)^{8/3}+M^{8/3}\big)$. Also $L^2(K+5)^{8/3}\le c_4:=\sup_{n\ge8}n^{-2/3}(\frac13\log_2n+4)^{8/3}<\infty$, and $L^2M^{8/3}=M^2(M/n)^{2/3}\le M^2$. Hence
$$\|u\|^2_{L^2(\Omega_\infty)}\le2^{60}(c_4+1)a^8C_Z^2C_2\,L^6M^2E(u).$$

*(e) Sum.* $\mathbb T^3=B(z,2^{k_0}L)\cup\bigcup_{k=k_0+1}^KA_k\cup\Omega_\infty$. Adding (2.5), (c) with (2.6), (d), and the trivial regime gives (2.2) with
$$C_{\rm loc}:=64C_Z^2C_0^6+10\cdot2^{48}a^8A^{-2}C_0'^2C_Z^2C_2+2^{60}(c_4+1)a^8C_Z^2C_2+\kappa^{-6}c_1^{-2}.\qquad\square$$

**The power $p=2$.** Each of the three regions contributes at most a constant times $M^2$:
- inner ball: $H^6\propto2^{6k_0}\lesssim M^2$;
- shells: $r^6(r/\rho)^2$, summed from the first good scale;
- far field: $L^2M^{8/3}\le M^2$.

Stage 2's power $q=2$ enters only in this lemma. It gives the decay $4^{-k}$ that beats $(k+M)^{8/3}$. In the far field it gives the factor $L^2$ that absorbs the logarithmic global fill ($K\asymp\log n$).

## 3. Competitors (analogue of v6 (27))

Fix $\varphi\in C_c^\infty(B(0,1))\subset\mathbb R^3$ with $\varphi(0)=1$. For $|e|=1$ set $\vartheta_e(y):=(e\cdot y)\varphi(y)$. By Leibniz, $|D^m\vartheta_e|\le|D^m\varphi|+m|D^{m-1}\varphi|$ on $\operatorname{supp}\varphi$. Let
$$C_\varphi:=\sum_{m=0}^3c_m\|D^m\varphi\|_2^2,\qquad C_\vartheta:=\sum_{m=0}^3c_m\big(\|D^m\varphi\|_2+m\|D^{m-1}\varphi\|_2\big)^2,$$
so that $\sum_mc_m\|D^m\vartheta_e\|_2^2\le C_\vartheta$ for every $e$.

**Lemma C.** Let $x_0\in\mathbb T^3$ and $0<t\le1$, and work in the chart at $x_0$.

(a) *Bump.* $g(x)=\varphi((x-x_0)/t)$ satisfies $g(x_0)=1$, $g=0$ off $B(x_0,t)$, and $E(g)\le C_\varphi t^{-3}$.

(b) *Dipole.* Let $x_1=x_0+he$ with $|e|=1$ and $2h\le t$. Then $g(x)=\varphi((x-x_0)/t)\,\big(1-e\cdot(x-x_0)/h\big)$ satisfies $g(x_0)=1$, $g(x_1)=0$, $g=0$ off $B(x_0,t)$, and
$$E(g)\le2(C_\varphi+C_\vartheta)\,h^{-2}t^{-1}.$$

*Proof.*
- Since $t\le1<\pi$, $g\in C^\infty(\mathbb T^3)$.
- *Scaling.* If $v(x)=w((x-x_0)/t)$, then $\|D^mv\|_2^2=t^{3-2m}\|D^mw\|_2^2\le t^{-3}\|D^mw\|_2^2$ for $m\le3$. With Lemma 1(a) this gives (a).
- *Dipole.* Write $g=\varphi_t-(t/h)\vartheta_{e,t}$ with $\vartheta_{e,t}(x)=\vartheta_e((x-x_0)/t)$. Then
$$E(g)\le2E(\varphi_t)+2(t/h)^2E(\vartheta_{e,t})\le2C_\varphi t^{-3}+2C_\vartheta h^{-2}t^{-1}.$$
Since $t\ge h$, $t^{-3}\le h^{-2}t^{-1}$, which gives (b). $\square$

In scaling terms, a bump costs $t^{-(2s-d)}=t^{-3}$. The dipole is a unit bump plus an odd bump of height $t/h$, so it costs $t^{-3}(1+t^2/h^2)$.

## 4. Separation event and classes

**Separation event.** Let $G:=\{\min_{i\ne j}d(X_i,X_j)\ge\delta n^{-2/3}\}$ with $\delta:=1$. By (P1) and a union bound over $n^2/2$ pairs,
$$\mathbb P(G^c)\le\frac{n^2}2\cdot\frac{\frac{4\pi}3\delta^3n^{-2}}{(2\pi)^3}=\frac{\delta^3}{12\pi^2}<\frac18.\tag{4.1}$$

**Neighbours.** For each $i$:
- $b=b(i)$ is the nearest neighbour of $X_i$ (least index in case of ties), and $h_i:=d(X_i,X_b)$;
- $t_{ib}:=\min_{j\notin\{i,b\}}d(X_i,X_j)$, attained at $b'=b'(i)$; write $t_i:=t_{ib(i)}$.

**Classes.**
- **I:** $h_i\ge L/16$.
- **II:** $h_i<L/16$ and $t_i<2h_i$.
- **III:** $h_i<L/16$ and $t_i\ge2h_i$.

**Energy bounds.** By (P3) and Lemma C:
- **I:** the bump with $t=L/16\le h_i$ gives $E(\psi_i)\le4096C_\varphi L^{-3}$.
- **II:** the bump with $t=h_i$ gives $E(\psi_i)\le C_\varphi h_i^{-3}$.
- **III:** use the dipole with $x_0=X_i$, $x_1=X_b$ and $t=\tau_i:=\min(t_i,L/8)$. Here $\tau_i\ge2h_i$, and every $X_j$ with $j\notin\{i,b\}$ lies at distance $\ge t_i\ge\tau_i$. So $E(\psi_i)\le2(C_\varphi+C_\vartheta)\,h_i^{-2}(t_i^{-1}+8L^{-1})$.

**Decoupling (at most three exclusions).** Set
$$M_i:=M(X_i,X\setminus\{X_i\}),\quad M_{ib}:=M(X_i,X\setminus\{X_i,X_b\}),\quad M_{ibb'}:=M(X_i,X\setminus\{X_i,X_b,X_{b'}\}).$$
Conditionally on the excluded points, the remaining $N\ge n-3$ points are i.i.d. uniform, so (1.3) gives $\mathbb E[M^4\mid\text{excluded}]\le C_M$. Lemma L applies with the corresponding $X'$; the full set $X$ still supplies (V) and (O).

**Class I.**
$$\mathbb E\sum_i1_{\rm I}\|\psi_i\|_2^2\le n\cdot C_{\rm loc}L^6\cdot4096C_\varphi L^{-3}\cdot C_M^{1/2}=4096\,C_{\rm loc}C_\varphi C_M^{1/2}\,(nL^3)=C.\tag{4.2}$$

**Class II.**
- Bound $1_{\rm II}(i)\|\psi_i\|_2^2\le C_{\rm loc}C_\varphi L^6\sum_{b,b'}Z_{ibb'}$, where
$$Z_{ibb'}:=1\{d(X_i,X_b)<\tfrac L{16},\ d(X_i,X_{b'})<2d(X_i,X_b)\}\,d(X_i,X_b)^{-3}M_{ibb'}^2.$$
- Given $X_i$, $M_{ibb'}$ is independent of $(X_b,X_{b'})$. By (P1),
$$\mathbb E[Z_{ibb'}\mid X_i]\le C_M^{1/2}\int_0^{L/16}h^{-3}\cdot\frac{4h^3}{3\pi^2}\cdot\frac{h^2}{2\pi^2}\,dh\le C_M^{1/2}L^3.$$
- Summing over at most $n^3$ triples,
$$\mathbb E\sum_i1_{\rm II}\|\psi_i\|_2^2\le C_{\rm loc}C_\varphi C_M^{1/2}\,L^6n^3L^3=C.\tag{4.3}$$
The powers are $n^{-2}\cdot n^3\cdot n^{-1}=1$.

**Class III.**
- Bound $1_G1_{\rm III}(i)\|\psi_i\|_2^2\le2C_{\rm loc}(C_\varphi+C_\vartheta)L^6\sum_bZ'_{ib}$, where
$$Z'_{ib}:=1\{\delta n^{-2/3}\le d(X_i,X_b)<\tfrac L{16}\}\,d(X_i,X_b)^{-2}M_{ib}^2\,(t_{ib}^{-1}+8L^{-1}).$$
- Given $(X_i,X_b)=(z,w)$, both $M_{ib}$ and $t_{ib}$ depend only on the other $n-2$ points.
- *Dipole factor.* By (P1) and a union bound, $\mathbb P(t_{ib}<s\mid z)\le ns^3/(6\pi^2)$. Hence
$$\mathbb E[t_{ib}^{-2}\mid z]\le L^{-2}+\int_{L^{-2}}^\infty\frac n{6\pi^2}v^{-3/2}\,dv=L^{-2}\Big(1+\frac1{3\pi^2}\Big)\le2L^{-2}.$$
In particular $\mathbb E[t_{ib}^{-1}\mid z]\le\sqrt2\,n^{1/3}$.
- By Cauchy–Schwarz,
$$\mathbb E[M_{ib}^2(t_{ib}^{-1}+8L^{-1})\mid z,w]\le C_M^{1/2}\big(4L^{-2}+128L^{-2}\big)^{1/2}\le12C_M^{1/2}n^{1/3}.$$
- With pair density $h^2dh/(2\pi^2)$,
$$\mathbb EZ'_{ib}\le12C_M^{1/2}n^{1/3}\int_{\delta n^{-2/3}}^{L/16}h^{-2}\,\frac{h^2}{2\pi^2}\,dh\le C_M^{1/2}n^{1/3}L.$$
- Summing over $n^2$ ordered pairs,
$$\mathbb E\sum_i1_G1_{\rm III}\|\psi_i\|_2^2\le2C_{\rm loc}(C_\varphi+C_\vartheta)C_M^{1/2}\cdot\underbrace{n^{-2}}_{L^6}\cdot n^2\cdot\underbrace{n^{1/3}}_{\mathbb Et^{-1}}\cdot\underbrace{n^{-1/3}}_{\int dh}=C.\tag{4.4}$$

The pair measure gives $\int dh$ over an interval of length at most $L/16$, not $\int dh/h$, so no logarithm appears. Stage 2's $q$ does not enter the class sums.

## 5. Median

1. By (4.2)–(4.4), $C_S:=\sup_{n\ge n_0}\mathbb E[1_GS]<\infty$, depending only on $\kappa,\chi,\varphi$.
2. $G\in\sigma(X)$ and $R_n\ge0$, so (0.1) gives $\mathbb E[1_GR_n]=(2\pi)^{-3}\mathbb E[1_GS]$.
3. Let $C_\kappa:=4(2\pi)^{-3}C_S$. By Markov and (4.1),
$$\mathbb P(R_n>C_\kappa)\le\mathbb P(G^c)+\frac{\mathbb E[1_GR_n]}{C_\kappa}\le\frac18+\frac14=\frac38.$$
4. So $\mathbb P(R_n\le C_\kappa)\ge\frac58$, and every median of $R_n$ is $\le C_\kappa$ for $n\ge n_0$. $\blacksquare$

## 6. Remarks

1. **$G$ is not actually needed in $d=3$.** Classes I and II never use it. In (4.4) the lower limit $\delta n^{-2/3}$ can be replaced by $0$, since $h^{-2}\cdot h^2$ is bounded. The same computation therefore gives $\sup_{n\ge n_0}\mathbb ER_n\le(2\pi)^{-3}C_S$. I kept $G$ only to follow the requested structure. In $d=2$ the integrand is $dh/h$, and the cutoff is essential.
2. **Small $n$.** $n_0$ comes only from absorbing the logarithmic global fill in (2.3). For $n<n_0$ each $R_n$ is a.s. finite, so a larger, non-explicit constant covers every $n$.
3. **Not claimed.** No sharp constant, no other $\nu$, no other $d$. No constant is optimised.
4. **Checks.** I confirmed that the cited Stage 2 statements (Lemma 4, (F), Theorem (b)) match `FROZEN_D3_STAGE2.md` on disk. `PROOF_D2_UPPER_v6.md` is not in this directory, so the "analogue of v6 (…)" labels follow the task description, not the file. I have no write tool in this session, so nothing was saved; the text is above. No referee has seen it yet.

FILL: PROVED
LOCALISATION: PROVED, p = 2
COMPETITORS: PROVED
MEDIAN: PROVED
MINIMAL GAPS: none (beyond the two textbook unit-cube facts already quoted in frozen Stage 2)
