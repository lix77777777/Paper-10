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
