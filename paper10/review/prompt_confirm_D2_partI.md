You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY Part I (the lower bound) of the two-sided d=2 argument below, for the periodised Matérn ν=3/2 interpolant of i.i.d. N(0,1) labels at i.i.d. uniform points on T^2, with R_n := (2π)^{-2} ∫ f_n². The claimed conclusion of this part is Median(R_n) ≥ c_κ log n for all large n.

Check every step. Priorities:
(1) Lemma L1: Fourier–Gagliardo equivalence, superadditivity, and the constant 73 in the separated-support estimate.
(2) Lemma L2 (competitor): disjointness of dilated balls; the three singleton regimes, including the band ℓ/5 < r_i^{(1)} < ℓ with R_i^{-3} ≤ 125 ℓ^{-3} contributing O(n^{5/2}); the triple-integral bound; the isolated-pair ∫ dh/h logarithm; and Markov’s 0.01 + 1/4 < 1/2 budget.
(3) The area fraction p_α = |B_α|/(4π²) = 9 s_n²/(64π), and the first and second moment calculations for S.
(4) Lemma L3 (local Gagliardo–Nirenberg) and the good/bad splitting that produces a uniform positive fraction of the L² mass.

Quote any failing step. Write ≤ 1200 words. Start with a 5-line executive summary. End with exactly:

D2 LOWER: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
LEMMA L1: same scale
LEMMA L2: same scale
LEMMA L3: same scale
AREA FRACTION AND MOMENTS: same scale
OVERALL PART I: would you accept this lower bound as a complete proof in an ICML/COLT appendix? If not, list only the remaining minimal changes.

----- PART I STARTS -----
**Theorem.** Fix \(\kappa>0\). Let \(X_1,\dots,X_n\) be i.i.d. uniform on \(\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2\), and let \(y_1,\dots,y_n\) be i.i.d. \(\mathcal N(0,1)\), independent of the \(X\)'s. Almost surely the points are distinct. Let \(f_n\) be the ridgeless interpolant of \((X_i,y_i)\) for the periodised Matérn kernel with Fourier weights proportional to \((\kappa^2+|k|^2)^{-5/2}\), and write \(R_n:=(2\pi)^{-2}\int_{\mathbb T^2}f_n^2\ge 0\). There exist constants \(0<c_\kappa\le C_\kappa<\infty\) and an integer \(N_0\ge 2\), depending only on \(\kappa\), such that for every \(n\ge N_0\),
\[
\boxed{\,c_\kappa\log n\le\operatorname{Median}(R_n)\le C_\kappa\log n.}
\]
The upper bound in fact holds for every \(n\ge 2\), with a possibly larger constant.

The kernel may equivalently be written as the periodisation
\[
K_\kappa(x)=\sum_{m\in\mathbb Z^2}(1+\kappa|x+2\pi m|)e^{-\kappa|x+2\pi m|}.
\]
Its Euclidean Fourier transform is \(6\pi\kappa^3(\kappa^2+|\xi|^2)^{-5/2}\), so the RKHS is a multiple of \(H^{5/2}(\mathbb T^2)\). The argument works directly in this space; a pure \(H^2\) thin-plate comparison is not used.

---

## Part I. The lower bound

Throughout this part, constants \(c,C,c_0,C_0,\dots>0\) depend at most on \(\kappa\). Write \(d(\,\cdot\,,\,\cdot\,)\) for torus distance, and for a measurable \(\Omega\subset\mathbb T^2\) define the intrinsic Gagliardo–Slobodeckij seminorm
\[
[D^2 u]_{H^{1/2}(\Omega)}^2
:=\sum_{|\alpha|=2}
\iint_{\Omega\times\Omega}
\frac{|D^\alpha u(x)-D^\alpha u(y)|^2}{d(x,y)^3}\,dx\,dy.
\]

**Lemma L1 (norm equivalence, disjoint superadditivity, and separated subadditivity).**
1. *Norm equivalence.* There exist \(0<c_*\le C_*<\infty\), depending only on \(\kappa\), such that for all \(u\in H^{5/2}(\mathbb T^2)\),
   \[
   c_*\bigl(\|u\|_{L^2(\mathbb T^2)}^2+[D^2 u]_{H^{1/2}(\mathbb T^2)}^2\bigr)
   \le \|u\|_{\mathcal H_\kappa}^2
   \le C_*\bigl(\|u\|_{L^2(\mathbb T^2)}^2+[D^2 u]_{H^{1/2}(\mathbb T^2)}^2\bigr).
   \]
2. *Superadditivity.* For any pairwise disjoint open balls \(B_1,\dots,B_M\subset\mathbb T^2\),
   \(\sum_{m=1}^M [D^2 u]_{H^{1/2}(B_m)}^2\le [D^2 u]_{H^{1/2}(\mathbb T^2)}^2\).
3. *Subadditivity for separated supports.* If \(u=\sum_{m=1}^M u_m\) with \(u_m\in C_c^\infty\bigl(B(z_m,r_m)\bigr)\), \(r_m\le\pi/4\), and the dilated balls \(B_m:=B(z_m,2r_m)\) are pairwise disjoint, then \(\|u\|_{L^2(\mathbb T^2)}^2=\sum_m\|u_m\|_{L^2(\mathbb T^2)}^2\) and
   \[
   [D^2 u]_{H^{1/2}(\mathbb T^2)}^2
   \le 73\sum_{m=1}^M [D^2 u_m]_{H^{1/2}(B_m)}^2.
   \]

*Proof.* (1) By translation invariance on \(\mathbb T^2\),
\[
[D^2 u]_{H^{1/2}(\mathbb T^2)}^2
=(2\pi)^2\sum_{k\in\mathbb Z^2}\Bigl(\sum_{|\alpha|=2}k^{2\alpha}\Bigr)|\hat u_k|^2
\int_{[-\pi,\pi)^2}\frac{4\sin^2(k\cdot z/2)}{|z|^3}\,dz.
\]
For \(k\neq 0\), the substitution \(w=|k|z\) shows that the integral lies between two positive multiples of \(|k|\), and \(\tfrac12|k|^4\le\sum_{|\alpha|=2}k^{2\alpha}\le|k|^4\). Equivalence with \(\sum_k(\kappa^2+|k|^2)^{5/2}|\hat u_k|^2\), hence with the RKHS norm, follows.
(2) The products \(B_m\times B_m\) are pairwise disjoint subsets of \(\mathbb T^2\times\mathbb T^2\), and the integrand is nonnegative.
(3) Partition \(\mathbb T^2\) into \(B_1,\dots,B_M\) and \(B_0:=\mathbb T^2\setminus\bigcup_m B_m\) (where \(u_0\equiv 0\)). Since \(\operatorname{supp}(D^\alpha u_m)\subset B(z_m,r_m)\subset B_m\), splitting the domain of integration and using \(|A-B|^2\le 2A^2+2B^2\) gives
\[
[D^\alpha u]_{H^{1/2}(\mathbb T^2)}^2
\le\sum_m[D^\alpha u_m]_{H^{1/2}(B_m)}^2
+4\sum_m\int_{B(z_m,r_m)}|D^\alpha u_m(x)|^2
\Bigl(\int_{\mathbb T^2\setminus B_m}d(x,y)^{-3}\,dy\Bigr)dx.
\]
For \(x\in B(z_m,r_m)\) and \(y\notin B(z_m,2r_m)\), one has \(d(x,y)\ge r_m\), so the inner integral is at most \(\int_{|w|\ge r_m}|w|^{-3}\,dw=2\pi/r_m\). On the annulus \(A_m=B(z_m,2r_m)\setminus B(z_m,r_m)\) (area \(3\pi r_m^2\)), \(D^\alpha u_m=0\) and \(d(x,y)\le 3r_m\), whence
\[
[D^\alpha u_m]_{H^{1/2}(B_m)}^2
\ge\int_{B(z_m,r_m)}|D^\alpha u_m(x)|^2\Bigl(\int_{A_m}(3r_m)^{-3}\,dy\Bigr)dx
=\frac{\pi}{9r_m}\|D^\alpha u_m\|_{L^2(B(z_m,r_m))}^2.
\]
Thus the off-diagonal term is at most \(4\cdot(2\pi/r_m)=8\pi/r_m\) times \(\|D^\alpha u_m\|_2^2\), which is \(72\) times the local seminorm because \(8\pi/r_m=72\cdot(\pi/(9r_m))\). Adding the diagonal term produces the constant \(73\). \(\square\)

**Competitor construction.** Assume \(n\ge 64\) and set \(\ell:=n^{-1/2}\le\pi/4\). Let \(h_{ab}:=d(X_a,X_b)\). Call an unordered pair \(\{a,b\}\) *5-isolated* if \(h_{ab}\le\ell/5\) and every \(c\notin\{a,b\}\) satisfies \(\min\bigl(d(X_c,X_a),d(X_c,X_b)\bigr)\ge 5h_{ab}\). For each 5-isolated pair, let \(m_{ab}\) be the geodesic midpoint of \((X_a,X_b)\), let \(e_{ab}=(X_b-X_a)/h_{ab}\) in local flat coordinates about \(m_{ab}\), and
\[
R_{ab}:=\min\Bigl(\ell,\ \min_{c\notin\{a,b\}}\min\bigl(d(X_c,X_a),d(X_c,X_b)\bigr)\Bigr)\in[5h_{ab},\ell].
\]
For every index \(i\) not belonging to any 5-isolated pair, let \(r_i^{(1)}\) be the distance from \(X_i\) to its nearest neighbour, \(r_i^{(2)}\) the distance to its second-nearest neighbour, and \(R_i:=\min(r_i^{(1)},\ell)\). If \(i\) is not in a 5-isolated pair and \(r_i^{(1)}\le\ell/5\), writing \(b\) for the nearest neighbour, failure of 5-isolation supplies some \(c\notin\{i,b\}\) with \(\min\bigl(d(X_c,X_i),d(X_c,X_b)\bigr)<5h_{ib}\), hence \(d(X_c,X_i)<6h_{ib}\), i.e. \(r_i^{(2)}<6r_i^{(1)}\).

Fix \(\phi\in C_c^\infty(B(0,1))\) with \(\phi\equiv 1\) on \(B(0,3/5)\) and \(0\le\phi\le 1\). For each 5-isolated pair, with \(r_{ab}:=\tfrac16 R_{ab}\), set
\[
g_{\{a,b\}}(x)
:=\Bigl(\frac{y_a+y_b}{2}+\frac{y_b-y_a}{h_{ab}}(x-m_{ab})\cdot e_{ab}\Bigr)\phi\Bigl(\frac{x-m_{ab}}{r_{ab}}\Bigr).
\]
For each remaining singleton \(i\), with \(r_i:=\tfrac16 R_i\), set \(g_i(x):=y_i\,\phi\bigl((x-X_i)/r_i\bigr)\).

**Lemma L2 (competitor energy bound).** Let \(g:=\sum_{\{a,b\}\ \mathrm{5-isol.}}g_{\{a,b\}}+\sum_{i\ \mathrm{sing.}}g_i\). Then \(g(X_j)=y_j\) for all \(j\), the dilated balls \(B(\cdot,2r)\) are pairwise disjoint, and, for \(\delta=\tfrac12\) and \(h_{\min}:=\min_{i<j}d(X_i,X_j)\),
\[
\mathbb P\bigl(h_{\min}<\delta/n\bigr)\le\frac{\delta^2}{8\pi}<0.01,
\qquad
\mathbb E\bigl[\|f_n\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge\delta/n\}}\bigr]
\le\mathbb E\bigl[\|g\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge\delta/n\}}\bigr]
\le C_{\mathrm{comp}}n^{5/2}\log n.
\]
Moreover, writing \(\psi_i\) for the minimal-\(\|\cdot\|_{\mathcal H_\kappa}\) Lagrange function at \(X_i\),
\[
\|\psi_i\|_{\mathcal H_\kappa}^2
\le C
\begin{cases}
R_{ib}^{-3}+h_{ib}^{-2}R_{ib}^{-1}\le\tfrac{26}{25}h_{ib}^{-2}R_{ib}^{-1}
& \text{if }\{i,b\}\text{ is 5-isolated},\\
R_i^{-3} & \text{otherwise.}
\end{cases}
\]

*Proof.* Disjointness of the dilated balls \(B(\cdot,R/3)\) holds deterministically.
1. Two singletons \(i\neq j\): \(d(X_i,X_j)\ge\max(R_i,R_j)>\tfrac13(R_i+R_j)\).
2. Two distinct 5-isolated pairs \(\{a,b\}\neq\{c,d\}\) are vertex-disjoint (if they shared a vertex, then \(h_{ab}\ge 5h_{cd}\) and \(h_{cd}\ge 5h_{ab}\), which is impossible); hence \(d(m_{ab},m_{cd})\ge\max(R_{ab},R_{cd})-(h_{ab}+h_{cd})/2\ge\tfrac45\max(R_{ab},R_{cd})>\tfrac13(R_{ab}+R_{cd})\).
3. A singleton \(i\) and a 5-isolated pair \(\{a,b\}\): \(d(X_i,X_a)\ge\max(R_i,R_{ab})\), so \(d(X_i,m_{ab})\ge\max(R_i,R_{ab})-\tfrac1{10}R_{ab}\ge\tfrac9{10}\max(R_i,R_{ab})>\tfrac13(R_i+R_{ab})\).

Since \(d(X_a,m_{ab})=h_{ab}/2\le R_{ab}/10=\tfrac35 r_{ab}\) and \(\phi\equiv 1\) on \(B(0,3/5)\), one has \(g(X_j)=y_j\) for all \(j\). Scaling to \(B(0,1)\) (using \([D^2(u(\cdot/r))]_{H^{1/2}}^2=r^{-3}[D^2 u]_{H^{1/2}}^2\) and \(r\le\ell\le 1\)) gives
\[
\|g_i\|_{L^2}^2+[D^2 g_i]_{H^{1/2}(B(X_i,2r_i))}^2\le C y_i^2 R_i^{-3},
\]
\[
\|g_{\{a,b\}}\|_{L^2}^2+[D^2 g_{\{a,b\}}]_{H^{1/2}(B(m_{ab},2r_{ab}))}^2
\le C\Bigl(\frac{y_a^2+y_b^2}{R_{ab}^3}+\frac{(y_b-y_a)^2}{h_{ab}^2 R_{ab}}\Bigr)
\le C'\frac{y_a^2+y_b^2+(y_b-y_a)^2}{h_{ab}^2 R_{ab}},
\]
where the last step uses \(R_{ab}\ge 5h_{ab}\). Setting \(y_j=\delta_{ij}\) gives the stated bounds on \(\|\psi_i\|_{\mathcal H_\kappa}^2\).

For the global expectation on \(\{h_{\min}\ge\delta/n\}\): Lemma L1 yields \(\|f_n\|_{\mathcal H_\kappa}^2\le\|g\|_{\mathcal H_\kappa}^2\le C_\kappa\bigl(\|g\|_{L^2}^2+73\sum_{\mathrm{terms}}[D^2 g_{\mathrm{term}}]_{H^{1/2}}^2\bigr)\). Taking the Gaussian expectation in the labels first:
- Singletons with \(R_i=\ell\), i.e. \(r_i^{(1)}\ge\ell\), contribute at most \(C n\ell^{-3}=C n^{5/2}\).
- Singletons with \(\ell/5<r_i^{(1)}<\ell\) have \(R_i=r_i^{(1)}>\ell/5\), hence \(R_i^{-3}\le 125\ell^{-3}\). There are at most \(n\) such points, so they contribute at most \(C n\cdot 125\ell^{-3}=O(n^{5/2})\) in expectation.
- Singletons with \(r_i^{(1)}\le\ell/5\) (hence \(r_i^{(2)}<6r_i^{(1)}\)) are bounded by summing, over ordered triples \((i,b,c)\) of distinct indices, the indicator \(\{d(X_b,X_i)\le\ell/5,\ d(X_c,X_i)<6d(X_b,X_i)\}\) times \(d(X_b,X_i)^{-3}\). The expectation of this sum is at most
  \[
  n^3\int_0^{\ell/5}r^{-3}\frac{2\pi r\,dr}{4\pi^2}\frac{\pi(6r)^2}{4\pi^2}
  =\frac{9n^3}{2\pi^2}\cdot\frac{\ell}{5}=O(n^{5/2}).
  \]
- 5-isolated pairs are bounded by summing over unordered pairs with \(h_{ab}\in[\delta/n,\ell/5]\). Conditioning on \(X_a,X_b\) with \(h=h_{ab}\), for \(r\in[5h,\ell)\) one has \(\mathbb P(R_{ab}>r\mid X_a,X_b)\le\bigl(1-\pi r^2/(4\pi^2)\bigr)^{n-2}\le e^{-c_0 n r^2}\), and the boundary density at \(r\) is at most \(nr/\pi\), so \(\mathbb E[R_{ab}^{-1}\mathbf 1_{R_{ab}\ge 5h}\mid X_a,X_b]\le 1/\ell+(n/\pi)\int_0^\infty e^{-c_0 nr^2}\,dr=O(\sqrt n)\). Integrating over \(h\in[\delta/n,\ell/5]\) gives
  \[
  \binom n2\int_{\delta/n}^{\ell/5}\frac{O(\sqrt n)}{h^2}\frac{2\pi h\,dh}{4\pi^2}
  \le C n^{5/2}\int_{\delta/n}^{\ell/5}\frac{dh}{h}
  \le C'n^{5/2}\log n.
  \]
Finally, \(\mathbb P(h_{\min}<\delta/n)\le\binom n2\cdot\pi(\delta/n)^2/(4\pi^2)\le\delta^2/(8\pi)<0.01\) for \(\delta=1/2\). \(\square\)

**Lemma L3 (local Gagliardo–Nirenberg inequality on a ball).** There is a universal constant \(C_{\mathrm{GN}}<\infty\) such that for any \(R\in(0,\pi/4)\), any \(f\in H^{5/2}(B(z_0,R))\), and any two points \(X_a,X_b\in B(z_0,R/2)\) with \(h=d(X_a,X_b)>0\) and \(\Delta y=f(X_b)-f(X_a)\),
\[
\frac{|\Delta y|}{h}
\le C_{\mathrm{GN}}\|f\|_{L^2(B(z_0,R))}^{1/5}
\Bigl(R^{-5/2}\|f\|_{L^2(B(z_0,R))}+[D^2 f]_{H^{1/2}(B(z_0,R))}\Bigr)^{4/5}.
\]

*Proof.* Rescale \(\tilde f(z):=f(z_0+Rz)\) on \(B(0,1)\). Let \(E:H^{5/2}(B(0,1))\to H^{5/2}(\mathbb R^2)\) be a bounded Stein / higher-order-reflection extension, with \(\|E\tilde f\|_{L^2(\mathbb R^2)}\le C_E\|\tilde f\|_{L^2(B(0,1))}\) and \(\|E\tilde f\|_{\dot H^{5/2}(\mathbb R^2)}\le C_E\bigl(\|\tilde f\|_{L^2(B(0,1))}+[D^2\tilde f]_{H^{1/2}(B(0,1))}\bigr)\). For any \(g\in H^{5/2}(\mathbb R^2)\) and \(\Lambda_0>0\), Cauchy–Schwarz in Fourier space gives
\[
\|\nabla g\|_{L^\infty(\mathbb R^2)}
\le\frac1{(2\pi)^2}\int_{\mathbb R^2}|\xi||\hat g(\xi)|\,d\xi
\le\bigl(\|g\|_{L^2}^2\Lambda_0^5+\|g\|_{\dot H^{5/2}}^2\bigr)^{1/2}
\Bigl(\frac1{(2\pi)^2}\int_{\mathbb R^2}\frac{|\xi|^2}{\Lambda_0^5+|\xi|^5}\,d\xi\Bigr)^{1/2}.
\]
The radial integral equals \(C_1\Lambda_0^{-1}\). Choosing \(\Lambda_0=(\|g\|_{\dot H^{5/2}}/\|g\|_{L^2})^{2/5}\) yields \(\|\nabla g\|_{L^\infty}\le C_2\|g\|_{L^2}^{1/5}\|g\|_{\dot H^{5/2}}^{4/5}\). By the mean value theorem on the segment \([X_a,X_b]\subset B(z_0,R/2)\),
\[
R\frac{|\Delta y|}{h}\le\|\nabla\tilde f\|_{L^\infty(B(0,1/2))}\le\|\nabla(E\tilde f)\|_{L^\infty(\mathbb R^2)}.
\]
Substituting \(\|\tilde f\|_{L^2(B(0,1))}=R^{-1}\|f\|_{L^2(B(z_0,R))}\) and \([D^2\tilde f]_{H^{1/2}(B(0,1))}=R^{3/2}[D^2 f]_{H^{1/2}(B(z_0,R))}\) cancels the exterior powers of \(R\) and yields the claim. \(\square\)

*Proof of the lower bound.* Let \(m_n:=2\lfloor\sqrt n/2\rfloor\) and partition \(\mathbb T^2\) into \(m_n^2\) squares of side \(s_n=2\pi/m_n\asymp n^{-1/2}\). Retain the checkerboard subgrid of \(K_n=(m_n/2)^2\) squares \(Q_\alpha\) with even row and column indices. For each \(\alpha\), let \(z_\alpha\) be the centre of \(Q_\alpha\), let \(Q_\alpha^{\mathrm{in}}\) be the concentric square of side \(s_n/2\), and set \(B_\alpha:=B(z_\alpha,R)\) with \(R:=\tfrac34 s_n\). Distinct checkerboard centres are separated by at least \(2s_n>2R\), so the balls \(\{B_\alpha\}\) are pairwise disjoint, and \(Q_\alpha^{\mathrm{in}}\subset B(z_\alpha,s_n/(2\sqrt 2))\subset B(z_\alpha,R/2)\) because \(1/(2\sqrt 2)<3/8\).

The area of \(B_\alpha\) is \(\pi R^2=\pi(9/16)s_n^2\). The corresponding area fraction on the torus (which has area \(4\pi^2\)) is therefore
\[
p_\alpha:=\frac{|B_\alpha|}{4\pi^2}=\frac{9s_n^2}{64\pi}\asymp\frac1n.
\]
In particular \(p_\alpha\sim 9\pi/(16n)\), so \((1-p_\alpha)^{n-2}\to e^{-9\pi/16}>0\).

Define the event \(A_\alpha\) that \(Q_\alpha^{\mathrm{in}}\) contains a pair \((X_{a_\alpha},X_{b_\alpha})\) with \(h_\alpha:=d(X_{a_\alpha},X_{b_\alpha})\in[1/n,s_n/8]\) while \(B_\alpha\) contains no other sample points, and set
\[
W_\alpha:=\frac{(y_{b_\alpha}-y_{a_\alpha})^2}{(n h_\alpha)^2}\mathbf 1_{A_\alpha},
\qquad
S:=\sum_{\alpha=1}^{K_n}W_\alpha.
\]
Conditioned on the design, the marks \(\Delta y_\alpha=y_{b_\alpha}-y_{a_\alpha}\) on active cells are independent \(N(0,2)\). Integrating over \(X_{a_\alpha}\) in the concentric inner square of side \(s_n/4\) (so that \(B(X_{a_\alpha},s_n/8)\subset Q_\alpha^{\mathrm{in}}\)) and over \(X_{b_\alpha}\) in the annulus \(h\in[1/n,s_n/8]\),
\[
\mathbb E[W_\alpha]
\ge\binom n2(1-p_\alpha)^{n-2}\cdot\frac{s_n^2/16}{4\pi^2}
\int_{1/n}^{s_n/8}\frac{2}{n^2 h^2}\frac{2\pi h\,dh}{4\pi^2}
\ge\frac{c_0}{n}\log n,
\]
hence \(\mathbb E[S]\ge c_1\log n\). For the second moment, \(\mathbb E[W_\alpha^2]\le\binom n2\cdot 12\cdot(s_n^2/(16\cdot 4\pi^2))\int_{1/n}^{s_n/8}(2\pi h\,dh)/(4\pi^2 n^4 h^4)=O(1/n)\), so \(\sum_\alpha\mathbb E[W_\alpha^2]=O(1)\). For \(\alpha\neq\beta\), the balls are disjoint and \(1-p_\alpha-p_\beta\le(1-p_\alpha)(1-p_\beta)\), whence
\[
\frac{\binom{n}{2,2,n-4}(1-p_\alpha-p_\beta)^{n-4}}{\binom n2^2(1-p_\alpha)^{n-2}(1-p_\beta)^{n-2}}
\le\frac1{(1-p_\alpha)^2(1-p_\beta)^2}=1+O(1/n),
\]
so \(\operatorname{Cov}(W_\alpha,W_\beta)\le O(1/n)\,\mathbb E[W_\alpha]\mathbb E[W_\beta]\). Thus \(\operatorname{Var}(S)\le O(1)+O(1/n)(\mathbb E[S])^2=o((\mathbb E[S])^2)\). Chebyshev’s inequality yields \(\mathbb P(S\ge\tfrac12 c_1\log n)\to 1\).

Combine Lemma L2, via Markov’s inequality on \(\|f_n\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge 1/(2n)\}}\), with the event \(S\ge\tfrac12 c_1\log n\): for a sufficiently large constant \(C_{\mathrm{hi}}\), the intersection
\[
\Omega_n:=\bigl\{S\ge\tfrac{c_1}{2}\log n\bigr\}
\cap\bigl\{\|f_n\|_{\mathcal H_\kappa}^2\le C_{\mathrm{hi}}n^{5/2}\log n\bigr\}
\]
satisfies \(\mathbb P(\Omega_n)\ge 0.80\) for all large \(n\). (Here \(0.01+1/4<1/2\), leaving a uniform surplus after Markov’s inequality with a large enough \(C_{\mathrm{hi}}\) and the Chebyshev tail.) On \(\Omega_n\), let \(\mathcal A\) be the set of active cells and split \(\mathcal A=\mathcal A_{\mathrm{good}}\cup\mathcal A_{\mathrm{bad}}\), where \(\alpha\in\mathcal A_{\mathrm{good}}\) if and only if \(\|f_n\|_{L^2(B_\alpha)}^2>\varepsilon W_\alpha\), with \(\varepsilon>0\) small, to be chosen. Choose \(\varepsilon<(2C_{\mathrm{GN}})^{-2}(nR^2)^2\) (note \(nR^2=\Theta(1)\)) so that for \(\alpha\in\mathcal A_{\mathrm{bad}}\), the term \(R^{-5/2}\|f_n\|_{L^2(B_\alpha)}\) in Lemma L3 is at most half the left-hand side, or is absorbed by the Gagliardo term. Raising Lemma L3 to the power \(5/2\) and cancelling \(R^{5/2}\) gives
\[
\Bigl(\frac{|\Delta y_\alpha|}{h_\alpha}\Bigr)^{5/2}
\le(2C_{\mathrm{GN}})^{5/2}\|f_n\|_{L^2(B_\alpha)}^{1/2}[D^2 f_n]_{H^{1/2}(B_\alpha)}^2.
\]
Substituting \(\|f_n\|_{L^2(B_\alpha)}^{1/2}\le\varepsilon^{1/4}(|\Delta y_\alpha|/(n h_\alpha))^{1/2}\) yields \([D^2 f_n]_{H^{1/2}(B_\alpha)}^2\ge(c_2/\varepsilon^{1/4})n^{5/2}W_\alpha\). Summing over bad cells and applying Lemma L1(1)–(2),
\[
\frac{c_2}{\varepsilon^{1/4}}n^{5/2}\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}W_\alpha
\le\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}[D^2 f_n]_{H^{1/2}(B_\alpha)}^2
\le[D^2 f_n]_{H^{1/2}(\mathbb T^2)}^2
\le c_*^{-1}C_{\mathrm{hi}}n^{5/2}\log n.
\]
Choosing \(\varepsilon>0\) small enough that \(c_2^{-1}c_*^{-1}C_{\mathrm{hi}}\varepsilon^{1/4}\le c_1/4\) forces \(\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}W_\alpha\le(c_1/4)\log n\), hence \(\sum_{\alpha\in\mathcal A_{\mathrm{good}}}W_\alpha\ge(c_1/4)\log n\). By disjointness of the balls,
\[
R_n
\ge\frac1{(2\pi)^2}\sum_{\alpha\in\mathcal A_{\mathrm{good}}}\|f_n\|_{L^2(B_\alpha)}^2
\ge\frac{\varepsilon c_1}{16\pi^2}\log n
\]
on \(\Omega_n\), so \(\operatorname{Median}(R_n)\ge(\varepsilon c_1/(16\pi^2))\log n\). \(\square\)

---

----- PART I ENDS -----
