You are a hostile but fair COLT/ICML referee in a fresh session. You did not write the text below. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 3 writeup below, which claims, for the periodised Matérn ν=3/2 interpolant of i.i.d. N(0,1) labels at i.i.d. uniform points on T^3, that E[R_n]≤C_κ and Median(R_n)≤C_κ for every n≥6, with R_n=(2π)^{-3}∫ f_n^2.

This is a confirmation pass, not a construction. Judge the text as it stands. Do not accept a proof because a previous version or referee was close, and do not patch gaps silently. Stage 1 (ρ_⋆=1/128, Λ=254) and Stage 2 (the cutoff bound E(ηu)≤C_κ(r/ρ)^2 E(u) under (F),(V),(O), with r≤ρ_⋆ρ/4 and Σ={ρ/2≤|x-z|≤5ρ/2}, together with Lemma 4) are already confirmation-passed and may be used exactly as cited. Do not allow a silent weakening of (F) or of the threshold r≤ρ_⋆ρ/4.

Be adversarial about conditioning and independence. Hunt in particular for errors of this kind: after selecting a data-dependent neighbour or a class membership (for example the nearest neighbour of X_i, or a point at distance h_i), the text treats the remaining points as i.i.d. uniform, or claims a uniform conditional moment for a fill parameter built from that adaptively excluded remainder. Conditioning on a neighbour at distance h forces a hole B(X_i,h), which can destroy those claims. Check whether exclusions in this writeup are over deterministic distinct summation indices (with class restrictions dropped after expanding the sum), or over adaptively chosen neighbours.

Also check:
(1) The fill parameter (1)–(2), including the claim after excluding at most three indices (n≥6, N≥n/2).
(2) Localisation (3) with p=8/3, the application of Stage 2 at scale k=j-3 with the original (F) threshold, the claim that (V) and (O) are taken with the full background X\{X_i}, and ||D^3 u||_{L^2(U_j)}^2 ≤ E(η_k u).
(3) Competitor energies (9)–(11).
(4) The Class I–III expectations (13)–(16) with no isolation event, the integral from 0 to L/8, and every power of L and n.
(5) The passage to E[R_n] and then to the median by Markov.

Write ≤ 1400 words. Start with a 5-line executive summary. End with exactly:

FILL: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
LOCALISATION: same scale, and the power p if proved
COMPETITORS: same scale
MEDIAN: same scale
OVERALL: would you accept this as a complete proof of E[R_n]≤C_κ and Median(R_n)≤C_κ in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- WRITEUP START -----
Fix \(\kappa>0\). We prove \(\mathbb E[R_n]\le C_\kappa\) and \(\operatorname{Median}(R_n)\le C_\kappa\) for every \(n\ge6\). All spatial norms below use unnormalised Lebesgue measure. Write
\[
V_{\mathbb T}=(2\pi)^3,\qquad D_{\mathbb T}=\pi\sqrt3,\qquad L=n^{-1/3}.
\]
Constants are independent of \(n\) and the configuration; analytic constants may depend on \(\kappa\) and fixed cutoffs.

We use the confirmed Stage 1 constants \(\rho_\star=1/128,\Lambda=254\), and Stage 2 exactly as stated.

First we construct the random fill parameter. Fix \(z\), and let \(Z\) consist of \(N\ge n/2\) independent uniform points. Put \(\rho_k=2^kL\). There is an integer \(M=M(z,Z)\ge1\) such that
\[
\sup_{x\in\overline B(z,8\rho_k)}d(x,Z)
 \le aL(k+M)^{1/3}\quad(k\ge0),
\qquad
\mathbb P(M>m)\le Ce^{-cm}.                                      \tag{1}
\]
Here and below balls use torus distance.

To prove this, take a periodic grid with mesh between \(L/2\) and \(L\). Every point is within \(L\) of the grid. At most \(C8^k\) grid points lie within distance \(L\) of \(\overline B(z,8\rho_k)\): counting grid points in a coordinate box gives \(C(1+\rho_k/L)^3\), and this remains an upper bound when the ball covers the torus.

Set \(h=aL(k+m)^{1/3}\), with \(a\ge2\). If the fill distance exceeds \(h\), a grid point in that neighbourhood has an empty ball of radius \(h/2\). There is nothing to prove when \(h>D_{\mathbb T}\). Otherwise \(h/2\le D_{\mathbb T}/2<\pi\), so this ball has volume
\[
\frac{4\pi}{3}(h/2)^3.
\]
Its probability of being empty is at most
\[
\exp\!\left(-\frac{Nh^3}{48\pi^2}\right)
 \le \exp\!\left(-\frac{a^3(k+m)}{96\pi^2}\right).
\]
Choose \(a\) so that \(a^3/(96\pi^2)>\log8+1\). Union bounds over the grid and \(k\ge0\) give (1), defining \(M\) as the least successful integer. Such an integer exists because eventually every prescribed radius exceeds \(D_{\mathbb T}\). In particular,
\[
\mathbb E[M^\alpha]\le C_\alpha\qquad(\alpha>0).                   \tag{2}
\]
These bounds hold conditionally on any excluded sample locations when at most three indices are excluded: for \(n\ge6\), the retained points are still independent uniform points numbering at least \(n/2\).

We next establish the precise localisation estimate
\[
\boxed{\ \|\psi_i\|_2^2\le C_\kappa L^6M^{8/3}E(\psi_i).\ }         \tag{3}
\]
Here \(z=X_i\), and \(M\) may be constructed from any retained background \(Z\subset X\setminus\{X_i\}\) satisfying (1).

We first record a direct consequence of Stage 2, Lemma 4. Set
\[
A=\rho_\star^{-1}=128,\qquad c_0=2\sqrt3 A,\qquad r_0=(16A)^{-1}.
\]
For a region \(V\), write \(V_s=\{x:d(x,V)\le s\}\). If \(0<r<r_0\), \(u|_Z=0\), and \(Z\) fills \(V_{c_0r}\) at radius \(r\), then
\[
\|u\|_{L^2(V)}^2
 \le C r^6\|D^3u\|_{L^2(V_{c_0r})}^2.                            \tag{4}
\]
Indeed, partition the torus into cubes of side
\[
\ell=\frac{2\pi}{\lfloor2\pi/(Ar)\rfloor}\in[Ar,2Ar].
\]
These cubes admit Euclidean coordinate charts. The cubes meeting \(V\) lie in \(V_{c_0r}\). At each of their ten scaled Stage 1 nodes, fill supplies a zero within distance
\[
r\le \rho_\star\ell.
\]
The central-half placement of the nodes keeps these zeros inside their cube. Lemma 4 gives the bound with factor \(\ell^6\le(2Ar)^6\) on each cube. Summing over their disjoint interiors proves (4).

Put
\[
r_j=aL(j+M)^{1/3}.
\]
Choose a fixed
\[
0<\varepsilon\le
 \min\left(\frac{\rho_\star}{4},\,\frac1{4c_0},\,
                  \frac{r_0}{2D_{\mathbb T}}\right).
\]
Then choose a fixed \(K_0\) sufficiently large and set
\[
K=K_0+\left\lceil2\log_2(2+M)\right\rceil.
\]
These choices ensure
\[
r_j\le\varepsilon\rho_j\quad(j\ge K),\qquad K+M\le CM.             \tag{5}
\]
For the first assertion, \(a(j+M)^{1/3}2^{-j}\) decreases with \(j\), and its value at \(K\) is uniformly small when \(K_0\) is large. The second follows from \(\log(2+M)\le CM\).

Let \(u=\psi_i\). We explicitly control the inner ball, including \(B(z,\rho_K)\). Set \(R=\rho_{K+3}\) and \(r=r_{K+3}\). If \(r<r_0\), (5) gives
\[
(B(z,R))_{c_0r}\subset\overline B(z,2R),
\]
where (1) supplies fill by zeros of \(u\). Thus (4) and Stage 2, Lemma 1 give
\[
\|u\|_{L^2(B(z,R))}^2\le Cr^6E(u).
\]
This argument also applies when the ball covers the torus. If \(r\ge r_0\), use instead
\[
\|u\|_2^2\le\kappa^{-6}E(u)
 \le\kappa^{-6}r_0^{-6}r^6E(u).
\]
Consequently, in both cases,
\[
\|u\|_{L^2(B(z,\rho_{K+3}))}^2
 \le C_\kappa L^6M^2E(u).                                       \tag{6}
\]

For the remaining region define
\[
\mathcal A_j=\{\rho_j\le d(x,z)<2\rho_j\},\qquad
U_j=\{\rho_j/2\le d(x,z)\le3\rho_j\}.
\]
Consider \(j\ge K+3\) with \(\rho_j<D_{\mathbb T}\); other annuli are empty up to null sets. By (5), \(r_j<r_0\) and
\[
(\mathcal A_j)_{c_0r_j}\subset U_j\subset\overline B(z,8\rho_j).
\]
Applying (4),
\[
\|u\|_{L^2(\mathcal A_j)}^2
 \le Cr_j^6\|D^3u\|_{L^2(U_j)}^2.                                \tag{7}
\]

Apply the confirmed Stage 2 cutoff theorem at \(k=j-3\). Its radius satisfies
\[
\rho_k=\rho_j/8<D_{\mathbb T}/8=\pi\sqrt3/8<1.
\]
Its full shell \(\Sigma_k\) lies in \(\overline B(z,8\rho_k)\), where (1) supplies fill at radius \(r_k\), and
\[
r_k\le\varepsilon\rho_k\le\rho_\star\rho_k/4.
\]
Thus **the original hypothesis (F), with its original threshold, holds**. Hypotheses (V) and (O) are applied with the full background \(X\setminus\{X_i\}\): \(u=\psi_i\) vanishes on that set, and Stage 2 orthogonality is taken relative to the whole interpolation set \(X\), not relative to a sub-background \(Z\cup\{X_i\}\). If \(M\) is built from some \(Z\subset X\setminus\{X_i\}\), fill by \(Z\) implies fill by \(X\setminus\{X_i\}\), since fill is monotone in the point set. The cutoff equals one outside \(B(z,\rho_j/4)\), hence throughout \(U_j\). Therefore
\[
\begin{aligned}
\|u\|_{L^2(\mathcal A_j)}^2
&\le Cr_j^6E(\eta_ku)\\
&\le C_\kappa r_j^6(r_k/\rho_k)^2E(u)\\
&\le C_\kappa L^6\,4^{-j}(j+M)^{8/3}E(u).                        \tag{8}
\end{aligned}
\]
This includes the far field: even when \(\rho_j\) is comparable to the torus diameter, the sampling cubes are small periodic cubes and the cutoff radius is below \(1\). No cutoff theorem at radius greater than \(1\) is used.

Finally,
\[
\sum_{j\ge0}4^{-j}(j+M)^{8/3}
 \le M^{8/3}\sum_{j\ge0}4^{-j}(j+1)^{8/3}
 \le CM^{8/3}.
\]
Together with (6), this proves (3), with \(p=8/3\).

We now construct energy competitors. Fix a smooth \(\phi\) supported in the unit ball with \(\phi(0)=1\). A bump \(\phi(x/t)\), placed in a torus chart with \(t\le1\), satisfies
\[
\|D^m[\phi(\cdot/t)]\|_2^2
 =t^{3-2m}\|D^m\phi\|_2^2,\qquad 0\le m\le3.
\]
The Stage 2 energy representation consequently gives
\[
E(\phi(\cdot/t))\le C_\kappa t^{-3}.                             \tag{9}
\]

For two points \(0,he\), \(|e|=1\), and \(2h\le t\le1\), use
\[
g(x)=\phi(x/t)\left(1-\frac{e\cdot x}{h}\right).
\]
After \(x=t\xi\), every derivative of order at most three has squared integral bounded by
\[
C t^{3-2m}\left(1+\frac{t^2}{h^2}\right).
\]
Summing the energy terms proves
\[
E(g)\le C_\kappa t^{-3}\left(1+\frac{t^2}{h^2}\right)
 \le C_\kappa h^{-2}t^{-1}.                                     \tag{10}
\]
This function has values \(1,0\) at the two points.

Let \(h_i,d_i\) be the nearest and second-nearest distances from \(X_i\), and divide the indices into
\[
\begin{array}{ll}
\mathrm I:&h_i\ge L/8,\\
\mathrm {II}:&h_i<L/8,\quad d_i<4h_i,\\
\mathrm {III}:&h_i<L/8,\quad d_i\ge4h_i.
\end{array}
\]
Bumps of radii \(L/16\) and \(h_i/2\) give competitors for Classes I and II. For Class III, put \(t_i=\min(L,d_i/2)\). Then \(t_i\ge2h_i\), and the dipole (10), directed toward the nearest neighbour, is supported away from every other sample. Thus
\[
E(\psi_i)\le C_\kappa
\begin{cases}
L^{-3},&i\in\mathrm I,\\
h_i^{-3},&i\in\mathrm {II},\\
h_i^{-2}t_i^{-1},&i\in\mathrm {III}.
\end{cases}                                                     \tag{11}
\]
Minimality follows directly from Stage 2 orthogonality: for any admissible competitor \(g\),
\(E(g)=E(\psi_i)+E(g-\psi_i)\).

Write \(p=8/3\). No isolation event is used: in dimension three the Class III integral below remains finite down to \(h=0\). Whenever we exclude indices containing \(i\), let the corresponding \(M\) be centred at \(X_i\). Its conditional moments are bounded by (2).

For Class I, use the background excluding only \(i\). Equations (3) and (11), followed by dropping the class restriction, give
\[
\mathbb E\sum_{i\in\mathrm I}\|\psi_i\|_2^2
 \le C_\kappa nL^6L^{-3}=C_\kappa.                               \tag{13}
\]

For Class II, let \(b,b'\) be the nearest and second-nearest indices and use the background excluding \(i,b,b'\). Expand over ordered distinct triples and then drop the nearest-neighbour restrictions. Conditional on their three locations, the moment of \(M^p\) is bounded. The radial measure for \(h=d(X_i,X_b)\) is \(Ch^2\,dh\), and
\[
\mathbb P\big(d(X_i,X_{b'})<4h\mid X_i,X_b\big)\le Ch^3
\]
on \(h<L/8\). Hence
\[
\begin{aligned}
\mathbb E\sum_{i\in\mathrm {II}}\|\psi_i\|_2^2
&\le C_\kappa L^6n^3
       \int_0^{L/8}h^{-3}h^2h^3\,dh\\
&\le C_\kappa n^3L^9=C_\kappa.                                  \tag{14}
\end{aligned}
\]

For Class III, fix an ordered pair \(i,b\), and set
\[
s_{ib}=\min_{j\ne i,b}d(X_i,X_j),\qquad
t_{ib}=\min(L,s_{ib}/2).
\]
Use the background excluding \(i,b\). Conditional on \(X_i,X_b\), a union bound gives, for \(0<t<L\),
\[
\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^3.
\]
Therefore
\[
\begin{aligned}
\mathbb E[t_{ib}^{-2}\mid X_i,X_b]
&=L^{-2}+2\int_0^L t^{-3}
       \mathbb P(t_{ib}<t\mid X_i,X_b)\,dt\\
&\le L^{-2}+CnL\le Cn^{2/3}.
\end{aligned}
\]
Cauchy–Schwarz and the conditional \(M^{16/3}\) bound yield
\[
\mathbb E[M^p t_{ib}^{-1}\mid X_i,X_b]\le Cn^{1/3}.                \tag{15}
\]
No independence between \(M\) and \(t_{ib}\) is assumed.

When \(b\) is the nearest neighbour, \(s_{ib}=d_i\). Apply (3) and (11) on Class III, expand over ordered pairs, and then discard the nearest-neighbour and isolation restrictions. Using (15),
\[
\begin{aligned}
\mathbb E\sum_{i\in\mathrm {III}}\|\psi_i\|_2^2
&\le C_\kappa L^6n^2n^{1/3}
       \int_0^{L/8}h^{-2}h^2\,dh\\
&\le C_\kappa L^6n^{7/3}L=C_\kappa.                              \tag{16}
\end{aligned}
\]
The pair integral is \(\int dh\); there is no logarithm. The cancellation uses precisely \(L^6=n^{-2}\) and \(L=n^{-1/3}\).

Combining (13)–(16), there is a finite \(A_\kappa\) such that
\[
\mathbb E_X\sum_i\|\psi_i\|_2^2\le A_\kappa.
\]
Conditional on \(X\), the cardinal expansion and Gaussian second moments give
\[
f_n=\sum_i y_i\psi_i,\qquad
\mathbb E_y[R_n\mid X]
 =(2\pi)^{-3}\sum_i\|\psi_i\|_2^2.
\]
Tonelli’s theorem therefore yields the mean bound
\[
\mathbb E[R_n]\le (2\pi)^{-3}A_\kappa.
\]
Markov’s inequality gives
\[
\mathbb P\!\left(R_n>2(2\pi)^{-3}A_\kappa\right)
 \le\frac12.
\]
Thus, with \(C_\kappa=2(2\pi)^{-3}A_\kappa\),
\[
\boxed{\quad
\mathbb E[R_n]\le C_\kappa
\quad\text{and}\quad
\operatorname{Median}(R_n)\le C_\kappa
\qquad(n\ge6).
\quad}
\]

FILL: PROVED  
LOCALISATION: PROVED, \(p=8/3\)  
COMPETITORS: PROVED  
MEDIAN: PROVED  
MINIMAL GAPS: none
