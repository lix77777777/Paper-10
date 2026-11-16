# A two-sided logarithmic median law in two dimensions

**Status (2026-11-16, Korea time).** This file merges a lower bound, taken from an independent Hydrogen xhigh construction and corrected for three bookkeeping items requested by a Codex xhigh referee who did not write that construction, with the already typographically repaired upper bound of `PROOF_D2_UPPER.md` (Codex xhigh repair of a divergent cutoff, subsequently refereed by Hydrogen xhigh as **PROVED-WITH-MINOR-GAPS**, with no hidden divergence). The three lower-bound corrections, in place below, are: the area fraction is \(p_\alpha=9s_n^2/(64\pi)\); in the competitor expectation, the omitted singleton band \(\ell/5<r_i^{(1)}<\ell\) is estimated by \(R_i^{-3}\le 125\ell^{-3}\) and contributes \(O(n^{5/2})\); and the notation \(M_i^{(\emptyset)}\) from an earlier unused upper-bound draft is not used. This is not yet a two-model confirmation-passed theorem.  Codex xhigh Part II confirmation (`review/confirm_d2_partII_codex.md`) judged the upper bound **PROVED-WITH-MINOR-GAPS** and Overall Part II ``not yet as written''; the four requested nits (perturbed six-point unisolvent array and containment order in (3); restriction of the chart-seminorm identification; neighbourhood containment attributed to (9) rather than to enlarging \(b\); class-III support wording) are now in place. Opus max Part II confirmation (`review/confirm_d2_partII_opus.md`, exit 0) also judged the upper bound **PROVED-WITH-MINOR-GAPS** and Overall Part II ``not as written'', with five minimal changes; the remaining mathematical nits (Q itself rather than an enlargement, \(c_0:=2a_{\mathrm{cov}}\) after fixing \(a_{\mathrm{cov}}\), unit-square rescaling and a uniform Lebesgue constant, the lower bound \(W_\kappa(z)\ge c d(z,0)^{-3}\) in (4), and the two-case form of (25)) are now in place. Notation collisions in Part II were cleaned (dyadic radii \(\rho_k\), isolation radii \(t_i,t_{ib}\), annuli \(\mathcal A_j\), commutators \(\Psi_t\), third-nearest distances \(\Delta_{ib}\)). A fresh grokx (grok-4.7 high) re-confirmation (`review/confirm_d2_partII_grokx.md`, exit 0, 09:41 KST) judged the upper bound **PROVED-WITH-MINOR-GAPS**, Overall Part II **NO**, and notation **RESIDUAL COLLISIONS**: leftover \(K_1,K_2\) in the orthogonality display, (15), (16), and the line before (24), plus a missing disjointness clause for the six unisolvent balls in (3). Those two nits were applied, and a further fresh re-confirmation of the fully patched Part II (`review/confirm_d2_partII_opus_v3.md` and `review/confirm_d2_partII_codex_v3.md`, both exit 0, 10:13–10:20 KST) did not yield a clean PROVED / YES from both models: Codex xhigh judged D2 UPPER **PROVED-WITH-MINOR-GAPS** and Overall Part II **NO** (false parenthetical that half the six-node separation is \(1/2\) in the unit square; after placement in the central half the half-separation is \(1/8\)); Opus max judged D2 UPPER **PROVED** and Overall Part II **YES**, but with **RESIDUAL COLLISIONS** (overloaded \(\rho\), \(\Delta\), \(a\), \(b\)) and the same false parenthetical. The false parenthetical is deleted below. Because both models did not return a clean PROVED / YES, the two-sided law is not recorded as a theorem. Official scoring remains as in `REPORT_Y5.md` until independent confirmations of both parts close.

---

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

Since \(d(X_a,m_{ab})=h_{ab}/2\le R_{ab}/10=\tfrac35 r_{ab}\) and \(\phi\equiv 1\) on \(B(0,3/5)\), the corresponding piece equals the prescribed value at \(X_a\) and \(X_b\). Every other piece vanishes at those points because the dilated balls are pairwise disjoint and each cutoff is supported in its own ball of radius \(r\). Thus \(g(X_j)=y_j\) for all \(j\). Scaling to \(B(0,1)\) (using \([D^2(u(\cdot/r))]_{H^{1/2}}^2=r^{-3}[D^2 u]_{H^{1/2}}^2\) and \(r\le\ell\le 1\)) gives
\[
\|g_i\|_{L^2}^2+[D^2 g_i]_{H^{1/2}(B(X_i,2r_i))}^2\le C y_i^2 R_i^{-3},
\]
\[
\|g_{\{a,b\}}\|_{L^2}^2+[D^2 g_{\{a,b\}}]_{H^{1/2}(B(m_{ab},2r_{ab}))}^2
\le C\Bigl(\frac{y_a^2+y_b^2}{R_{ab}^3}+\frac{(y_b-y_a)^2}{h_{ab}^2 R_{ab}}\Bigr)
\le C'\frac{y_a^2+y_b^2+(y_b-y_a)^2}{h_{ab}^2 R_{ab}},
\]
where the last step uses \(R_{ab}\ge 5h_{ab}\). Setting \(y_j=\delta_{ij}\) gives the stated bounds on \(\|\psi_i\|_{\mathcal H_\kappa}^2\).

For the global expectation on \(\{h_{\min}\ge\delta/n\}\): since \(f_n\) is the minimum-norm interpolant of the same data, \(\|f_n\|_{\mathcal H_\kappa}^2\le\|g\|_{\mathcal H_\kappa}^2\). Lemma L1 then yields \(\|g\|_{\mathcal H_\kappa}^2\le C_\kappa\bigl(\|g\|_{L^2}^2+73\sum_{\mathrm{terms}}[D^2 g_{\mathrm{term}}]_{H^{1/2}}^2\bigr)\). Taking the Gaussian expectation in the labels first:
- Singletons with \(R_i=\ell\), i.e. \(r_i^{(1)}\ge\ell\), contribute at most \(C n\ell^{-3}=C n^{5/2}\).
- Singletons with \(\ell/5<r_i^{(1)}<\ell\) have \(R_i=r_i^{(1)}>\ell/5\), hence \(R_i^{-3}\le 125\ell^{-3}\). There are at most \(n\) such points, so they contribute at most \(C n\cdot 125\ell^{-3}=O(n^{5/2})\) in expectation.
- Singletons with \(r_i^{(1)}\le\ell/5\) (hence \(r_i^{(2)}<6r_i^{(1)}\)) are bounded by summing, over ordered triples \((i,b,c)\) of distinct indices, the indicator \(\{d(X_b,X_i)\le\ell/5,\ d(X_c,X_i)<6d(X_b,X_i)\}\) times \(d(X_b,X_i)^{-3}\). The expectation of this sum is at most
  \[
  n^3\int_0^{\ell/5}r^{-3}\frac{2\pi r\,dr}{4\pi^2}\frac{\pi(6r)^2}{4\pi^2}
  =\frac{9n^3}{2\pi^2}\cdot\frac{\ell}{5}=O(n^{5/2}).
  \]
- 5-isolated pairs are bounded by summing over unordered pairs with \(h_{ab}\in[\delta/n,\ell/5]\). Conditioning on \(X_a,X_b\) with \(h=h_{ab}\), write \(D\) for the distance from the pair to the nearest third sample point (the nearest-neighbour distance to either endpoint) and extend the formula \(R=\min(\ell,D)\) to every pair. The union of two radius-\(r\) disks has perimeter at most \(4\pi r\), hence area derivative at most \(4\pi r\), so the density of \(D\) is at most \(nr/\pi\). Consequently, without an exponential survival factor,
  \(\mathbb E[R^{-1}\mathbf 1_{\{R\ge 5h\}}\mid X_a,X_b]\le \ell^{-1}+(n/\pi)\int_{5h}^{\ell}\,dr=O(\sqrt n)\). Dropping any remaining isolation restrictions only enlarges the expectation. Integrating over \(h\in[\delta/n,\ell/5]\) gives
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

*Proof.* Rescale \(\tilde f(z):=f(z_0+Rz)\) on \(B(0,1)\). Let \(E:H^{5/2}(B(0,1))\to H^{5/2}(\mathbb R^2)\) be a Stein / higher-order-reflection extension, bounded on the intrinsic Sobolev space \(H^{5/2}(B(0,1))\). The full \(H^{5/2}\) norm on the disk is equivalent to \(\|\tilde f\|_{L^2(B(0,1))}+[D^2\tilde f]_{H^{1/2}(B(0,1))}\): if the Gagliardo seminorm of \(D^2\tilde f\) vanishes then \(D^2\tilde f\) is constant, hence \(\tilde f\) is quadratic, and a compactness / quotient argument on the orthogonal complement of the quadratics gives the estimate. Thus \(\|E\tilde f\|_{L^2(\mathbb R^2)}\le C_E\|\tilde f\|_{L^2(B(0,1))}\) and \(\|E\tilde f\|_{\dot H^{5/2}(\mathbb R^2)}\le C_E\bigl(\|\tilde f\|_{L^2(B(0,1))}+[D^2\tilde f]_{H^{1/2}(B(0,1))}\bigr)\). For any \(g\in H^{5/2}(\mathbb R^2)\) and \(\Lambda_0>0\), Cauchy–Schwarz in Fourier space gives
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
hence \(\mathbb E[S]\ge c_1\log n\). The implied constant is uniform for all large \(n\): \((1-p_\alpha)^{n-2}\to e^{-9\pi/16}>0\), \(K_n=(m_n/2)^2\ge 9n/64\), and \(\log(ns_n/8)\ge\tfrac12\log n-\log(4/\pi)\). For the second moment, \(\mathbb E[W_\alpha^2]\le\binom n2\cdot 12\cdot(s_n^2/(4\cdot 4\pi^2))\int_{1/n}^{s_n/8}(2\pi h\,dh)/(4\pi^2 n^4 h^4)=O(1/n)\), using that in this upper bound \(X_{a_\alpha}\) may range over the full inner square of area \(s_n^2/4\), so \(\sum_\alpha\mathbb E[W_\alpha^2]=O(1)\). For \(\alpha\neq\beta\), the balls are disjoint and \(1-p_\alpha-p_\beta\le(1-p_\alpha)(1-p_\beta)\), whence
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
satisfies \(\mathbb P(\Omega_n)>1/2\) for all large \(n\). Concretely, the choice \(C_{\mathrm{hi}}=10\,C_{\mathrm{comp}}\) makes the Markov failure probability at most \(0.01+1/10=0.11\); the Chebyshev tail on \(S\) is \(o(1)\). Probability strictly larger than \(1/2\) is all that the median comparison requires. On \(\Omega_n\), let \(\mathcal A\) be the set of active cells and split \(\mathcal A=\mathcal A_{\mathrm{good}}\cup\mathcal A_{\mathrm{bad}}\), where \(\alpha\in\mathcal A_{\mathrm{good}}\) if and only if \(\|f_n\|_{L^2(B_\alpha)}^2>\varepsilon W_\alpha\), with \(\varepsilon>0\) small, to be chosen. Write \(A=\|f_n\|_{L^2(B_\alpha)}\), \(T=[D^2 f_n]_{H^{1/2}(B_\alpha)}\), and \(q=|\Delta y_\alpha|/h_\alpha\). Concavity \((a+b)^{4/5}\le a^{4/5}+b^{4/5}\) in Lemma L3 gives
\[
q\le C_{\mathrm{GN}}R^{-2}A+C_{\mathrm{GN}}A^{1/5}T^{4/5}.
\]
On a bad cell, \(A\le\sqrt\varepsilon\,q/n\), so the first term is at most \(C_{\mathrm{GN}}\varepsilon^{1/2}q/(nR^2)\). Because \(nR^2=(9\pi^2/4)\,n/m_n^2\ge 9\pi^2/4\), the single \(n\)-independent threshold \(\varepsilon<(2C_{\mathrm{GN}})^{-2}(9\pi^2/4)^2\) absorbs that term and yields
\[
q^{5/2}\le(2C_{\mathrm{GN}})^{5/2}A^{1/2}T^2,
\]
hence \([D^2 f_n]_{H^{1/2}(B_\alpha)}^2\ge(c_2/\varepsilon^{1/4})n^{5/2}W_\alpha\). (Choose \(C_{\mathrm{hi}}\) first, then \(\varepsilon\); there is no circularity.) Summing over bad cells and applying Lemma L1(1)–(2),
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

## Part II. An \(H^{5/2}\) energy identity and the matching upper bound

**Notation in this part (to avoid collisions).** The risk remains \(R_n\). Dyadic radii are written \(\rho_k=2^k L\) (formerly \(R_k\)). Isolation radii of competitors are \(t_i\) and \(t_{ib}\) (formerly \(R_i\), \(R_{ib}\)). Third-nearest distances are \(\Delta_{ib}\) (formerly \(D_{ib}\)). Dyadic annuli are \(\mathcal A_j\) (formerly \(A_j\)). Cutoff commutators are \(\Psi_t\) (formerly \(K_t\)). The operator \(A\), the energy \(\mathcal E\), the kernel weight \(W_\kappa\), the cutoff index \(K_0\), and the derivatives \(D^m\) are unchanged.


This part is the typographically repaired Codex localization argument from `PROOF_D2_UPPER.md`. Equation numbers (1)–(35) are internal to this part. The divergent absolute-value cutoff of the earlier Hydrogen Lemma 2.5 is not used: the argument relies on the squared cutoff identity (15) below.

**Proof of the upper bound.** All spatial norms in this part use unnormalised Lebesgue measure; the factor \((2\pi)^{-2}\) is absorbed into constants. The conclusion of this part is \(\operatorname{Median}(R_n)\le C_\kappa\log n\) for every \(n\ge 2\). Write
\[
A=\kappa^2-\Delta,\qquad
\mathcal E(u)=\|A^{5/4}u\|_2^2,
\qquad
\mathcal B(v,w)=\langle v,A^{1/2}w\rangle.
\]
Thus
\[
\mathcal E(u)=\mathcal B(Au,Au).
\]
The given RKHS norm is a constant multiple of \(\mathcal E^{1/2}\), so its minimum-norm interpolants are exactly the minimisers of \(\mathcal E\).

Let \(d\) denote torus distance and \(D=\pi\sqrt2\) its diameter. Constants below may depend on \(\kappa\) and on fixed cutoffs, but not on \(n\) or the point configuration.

We first establish the analytic and geometric estimates used in the proof.

**The fractional energy and a local zeros estimate.** The heat-kernel representation gives
\[
\mathcal B(v,w)
=\kappa\int vw+
\frac12\iint W_\kappa(x-y)(v(x)-v(y))(w(x)-w(y))\,dx\,dy,
\tag{1}
\]
where
\[
W_\kappa(z)=\frac1{2\sqrt\pi}
\int_0^\infty e^{-\kappa^2t}p_t(z)t^{-3/2}\,dt
\]
and \(p_t\) is the torus heat kernel. In particular, \(W_\kappa\ge0\), and
\[
|\partial^\alpha W_\kappa(z)|
\le C_\kappa d(z,0)^{-3-|\alpha|},
\qquad |\alpha|\le2,\quad z\ne0.
\tag{2}
\]
These bounds follow by differentiating the periodised Gaussian heat kernel and integrating in \(t\). Formula (1) follows from
\[
\sqrt{\kappa^2+\lambda}-\kappa
=\frac1{2\sqrt\pi}\int_0^\infty
e^{-\kappa^2t}(1-e^{-\lambda t})t^{-3/2}\,dt.
\]
Also, \(\mathcal B(v,v)^{1/2}\) is equivalent to \(\|v\|_{H^{1/2}}\).

For an open set \(U\subset\mathbb T^2\), define the Gagliardo-type seminorm by
\[
[D^2v]_{H^{1/2}(U)}^2
:=\sum_{|\alpha|=2}
\iint_{U\times U}
\frac{|\partial^\alpha v(x)-\partial^\alpha v(y)|^2}{d(x,y)^3}\,dx\,dy,
\]
using the torus distance \(d\). On any subset of an injectivity-radius chart whose pairwise displacements realise the torus distance (in particular, on all sufficiently small squares used in the proof of (3)), this agrees with the Euclidean Gagliardo seminorm. Two points in a large chart may have a shorter periodic displacement, so the identification is not claimed for arbitrary chart subsets.

We use the following local sampling inequality. There are fixed constants \(c_0,C,h_0>0\) with this property: if \(v\in H^{5/2}\) vanishes on a set that is \(h\)-dense in a \(c_0h\)-neighbourhood of a region \(V\), and \(h<h_0\), then
\[
\|D^m v\|_{L^2(V)}^2
\le C h^{5-2m}[D^2v]_{H^{1/2}(V_{c_0h})}^2,
\qquad m=0,1,2.
\tag{3}
\]

*Proof of (3).* Work in a Euclidean chart of injectivity-radius size (permitted for \(h<h_0\) small; only a local chart per square is required, not one chart for all of \(V\)). The covering constant \(a_{\mathrm{cov}}\) is chosen after the unisolvence radius \(\rho\) below, large enough that \(a_{\mathrm{cov}}\ge\max(4,1/\rho)\). Set \(c_0:=2a_{\mathrm{cov}}\), then choose \(h_0\) small enough that each square lies in a chart whose pairwise displacements realise torus distance. Cover \(V\) by squares \(Q\) of side \(a_{\mathrm{cov}}h\), with bounded overlap, and work on \(Q\) itself (no enlargement). The containment actually used is \(Q\subset V_{c_0h}\), which holds with this \(c_0\) because the diagonal of \(Q\) is at most \(\sqrt2\,a_{\mathrm{cov}}h\le c_0h\). Rescale each \(Q\) to the unit square before invoking constants: on the unit square, the fractional Poincaré inequality for the Gagliardo seminorm of \(D^2v\), followed by ordinary Poincaré inequalities up to order two, produces a quadratic polynomial \(P\) such that \(\|v-P\|_{H^{5/2}}\) is bounded by \([D^2v]_{H^{1/2}}\) with a scale-free constant; Sobolev embedding \(H^{5/2}\hookrightarrow C^{1}\) likewise bounds \(\|v-P\|_{L^\infty}\). Density of the zero set of \(v\) in the \(c_0h\)-neighbourhood of \(V\) supplies zeros near prescribed nodes, not necessarily at those nodes. Take a \(P_2\)-unisolvent array \(\xi_1,\dots,\xi_6\) in the central half of the unit square, equivalently a translate-dilate of \((0,0),\ (1,0),\ (2,0),\ (0,1),\ (1,1),\ (0,2)\). By continuity of the Vandermonde determinant there is \(\rho>0\) such that any \(\xi'_\ell\in B(\xi_\ell,\rho)\) remains unisolvent with Lebesgue constant at most a fixed \(\Lambda\). Shrink this \(\rho\) if needed so that it is also strictly smaller than half the minimum separation of the six nodes as placed in the central half of the unit square, so the balls \(B(\xi_\ell,\rho)\) are pairwise disjoint and the selected zeros are distinct. Then choose \(a_{\mathrm{cov}}\ge\max(4,1/\rho)\), after which \(h\)-density supplies such zeros inside \(Q\). Thus \(\|P\|_{L^\infty(Q)}\) is bounded by the values of \(v-P\) at those zeros, where \(v=0\). Scaling back, \([D^2\tilde v]^2=\ell^3[D^2v]^2\) and \(\|D^m\tilde v\|^2=\ell^{2m-2}\|D^mv\|^2\) give precisely \(\|D^mv\|_{L^2(Q)}^2\le C h^{5-2m}[D^2v]_{H^{1/2}(Q)}^2\). Summing over the cover, using bounded overlap of the double integrals, proves (3). The argument does not require a minimal separation of the original zero set. The remaining constants are then chosen in the acyclic order \(\rho\to a_{\mathrm{cov}}\to(c_0,h_0)\to\varepsilon\to b\to K_0\).

The global \(H^{5/2}\) norm is equivalent to \(\mathcal E^{1/2}\), and
\[
[D^2v]_{H^{1/2}(U)}^2\le C_\kappa\mathcal E(v).
\tag{4}
\]
The comparison uses the pointwise lower bound \(W_\kappa(z)\ge c\,d(z,0)^{-3}\) on \(d(z,0)\le D\), which follows from the heat-kernel representation \(p_t\ge(4\pi t)^{-1}e^{-d(z,0)^2/4t}\) or from a Fourier comparison.

**A random local fill parameter.** Put
\[
L=n^{-1/2},\qquad \rho_k=2^kL,\quad k\ge0.
\]
Suppose \(z\) is fixed and \(Z\) consists of \(N\ge n/2\) independent uniform points. There is an integer-valued \(M=M(z,Z)\ge1\) such that, simultaneously for every \(k\ge0\),
\[
\sup_{x\in B(z,8\rho_k)}d(x,Z)
\le aL\sqrt{k+M},
\tag{5}
\]
where \(a\) is a fixed constant, and
\[
\mathbb P(M>m)\le C e^{-cm}.
\tag{6}
\]
Consequently every fixed moment of \(M\) is bounded uniformly in \(n,z,N\).

To prove this, take a torus grid of mesh comparable to \(L\). At most \(C4^k\) grid points lie within distance \(L\) of \(B(z,8\rho_k)\). If the fill distance there exceeds
\[
h=a_{\mathrm{fill}}L\sqrt{k+m},
\]
then, for \(a_{\mathrm{fill}}\) sufficiently large, one of those grid points has an empty ball of radius \(h/2\). Unless \(h\) already exceeds the diameter, that ball has area at least \(ch^2\); hence its probability of being empty is at most
\[
e^{-cNh^2}\le e^{-c a_{\mathrm{fill}}^2(k+m)}.
\]
A union bound over the grid and then over \(k\) proves (6) when \(a_{\mathrm{fill}}\) is chosen sufficiently large. Define \(M\) as the least integer for which (5) holds.

The same moment bounds hold conditionally on any excluded sample points: the retained points remain independent and uniform. We will use this after excluding at most three indices, with \(n\ge6\).

Fix a constant \(b\ge a_{\mathrm{fill}}\). (Enlarging \(b\) enlarges the neighbourhoods of the annuli \(\mathcal A_k\), so it is not by taking \(b\) large that those neighbourhoods are forced inside the region where (5) supplies zeros; that containment is (9), obtained by choosing \(K_0\) after \(b\), \(c_0\), and \(\varepsilon\).) Write
\[
r_k=bL\sqrt{k+M}.
\tag{7}
\]
(The letter \(a_{\mathrm{fill}}\) is the grid constant in (5); it is not the covering constant \(a_{\mathrm{cov}}\) in the proof of (3). The later competitor radius \(t_i=\min(L,d_i/2)\) in (27) is likewise not the dyadic radius \(\rho_k\).)

**Repaired localization lemma.** Let \(u=\psi_i\) be the Lagrange function at \(z=X_i\). Let \(Z\) be any subset of the other interpolation points satisfying (5). Then
\[
\boxed{\quad
\|u\|_2^2\le C_\kappa L^5M^3\mathcal E(u).
\quad}
\tag{8}
\]

We prove this completely, including the core interaction and the exterior Hessian estimate.

Choose
\[
K=\left\lceil2\log_2(2+M)\right\rceil+K_0,
\]
where the fixed \(K_0\) is sufficiently large that
\[
r_j\le\varepsilon \rho_j\qquad(j\ge K-1)
\tag{9}
\]
for a fixed \(\varepsilon\in\bigl(0,\min(h_0/D,1/(2c_0))\bigr)\). This forces \(r_j<h_0\) and \((\mathcal A_j)_{c_0 r_j}\subset U_j\) whenever \(\rho_j<D\). Notice that
\[
K\le C\log(2+M),\qquad K+M\le CM.
\tag{10}
\]

Set \(H=\mathcal E(u)^{1/2}\), and define
\[
\mathcal A_j=\{\rho_j\le d(x,z)<2\rho_j\}.
\]
From (3)–(5), whenever \(j\ge K-1\) and \(\rho_j<D\),
\[
\|D^m u\|_{L^2(B(z,3\rho_j))}
\le C r_j^{5/2-m}H,\qquad m=0,1,2.
\tag{11}
\]
In particular, using \(r_j\le\varepsilon D\),
\[
\|Au\|_{L^2(\mathcal A_j)}\le C r_j^{1/2}H.
\tag{12}
\]
The local version of (3) also gives
\[
\|u\|_{L^2(\mathcal A_j)}^2
\le C r_j^5[D^2u]_{H^{1/2}(U_j)}^2,
\qquad
U_j=\{\rho_j/2<d(x,z)<3\rho_j\}.
\tag{13}
\]
All sampling neighbourhoods fit inside the regions where (5) supplies the required zeros.

Fix \(k\ge K\) with \(\rho=\rho_k\le D/8\), and put \(r=r_k\). Choose a smooth cutoff
\[
\eta=0\ \text{on }B(z,\rho),\qquad
\eta=1\ \text{outside }B(z,2\rho),
\]
with
\[
|D^m\eta|\le C_m\rho^{-m}.
\]
These are ordinary radial cutoffs inside the injectivity radius, and one may take \(0\le\eta\le1\).

For \(t=1,2\), put
\[
\Psi_t=2\nabla(\eta^t)\cdot\nabla u+\Delta(\eta^t)u.
\]
Thus
\[
A(\eta^tu)=\eta^tAu-\Psi_t.
\]
Their supports lie in the transition annulus. By (11), (9), and direct differentiation,
\[
\|\Psi_t\|_2\le C\frac{r^{3/2}}{\rho} H,
\qquad
\|\Psi_t\|_{H^1}\le C\frac{r^{1/2}}{\rho} H.
\]
Interpolation therefore yields
\[
\|\Psi_t\|_{\mathcal B}
:=\mathcal B(\Psi_t,\Psi_t)^{1/2}
\le C\frac r\rho H,\qquad t=1,2.
\tag{14}
\]

Since \(\eta^2u\) vanishes at every interpolation point, minimality gives
\[
0=\langle u,\eta^2u\rangle_{\mathcal E}
=\mathcal B(Au,\eta^2Au-\Psi_2).
\]
Write \(a=Au\). The identity
\[
(a-b)(\alpha^2a-\beta^2b)
=(\alpha a-\beta b)^2-ab(\alpha-\beta)^2
\]
and (1) imply the exact formula
\[
\|\eta a\|_{\mathcal B}^2
=\mathcal B(a,\Psi_2)
+\frac12\iint W_\kappa(x-y)a(x)a(y)
             (\eta(x)-\eta(y))^2\,dx\,dy.
\tag{15}
\]
It can first be applied with the diagonal deleted and then passed to the limit. The squared cutoff difference makes the error absolutely integrable. By (14),
\[
|\mathcal B(a,\Psi_2)|\le C\frac r\rho H^2.
\tag{16}
\]

We now bound the double integral in (15).

Choose \(\zeta\) with
\[
\zeta=1\ \text{on }B(z,\rho/2),\qquad
\operatorname{supp}\zeta\subset B(z,3\rho/4),
\qquad |D^m\zeta|\le C_m\rho^{-m},
\qquad 0\le\zeta\le1.
\]
On its support, \(\eta=0\). Splitting
\[
1=(1-\zeta(x))(1-\zeta(y))
+\zeta(x)+\zeta(y)-\zeta(x)\zeta(y)
\]
separates the double integral into a noncore term and two equal core terms; the last displayed product contributes zero.

For the noncore term, define
\[
q_\eta(x)=\int W_\kappa(x-y)(\eta(x)-\eta(y))^2\,dy.
\]
The Lipschitz bound on \(\eta\), together with (2), gives
\[
q_\eta(x)\le \frac C\rho.
\tag{17}
\]
Indeed, the near-diagonal radial integral is bounded by
\[
C\int_0^\rho t^{-3}\frac{t^2}{\rho^2}\,t\,dt,
\]
and the complementary integral is bounded by \(C/\rho\). If \(d(x,z)\ge4\rho\), then \(\eta(x)=1\), so only \(y\in B(z,2\rho)\) contributes, giving the sharper bound
\[
q_\eta(x)\le C\frac{\rho^2}{d(x,z)^3}.
\tag{18}
\]
Using \(|a(x)a(y)|\le(a(x)^2+a(y)^2)/2\), symmetry, and (12), the noncore contribution is bounded by
\[
\begin{aligned}
C\int_{d(x,z)>\rho/2}a(x)^2q_\eta(x)\,dx
&\le CH^2\left(
\frac{1}{\rho}\sum_{j=k-1}^{k+1}r_j
+\sum_{j\ge k+2}\frac{\rho^2r_j}{\rho_j^3}
\right)\\
&\le C\frac r\rho H^2.
\end{aligned}
\tag{19}
\]
Empty annuli are omitted. The last sum converges geometrically, since \(r_j/r_k\) grows at most like \(\sqrt{1+j-k}\).

For a core term, the integrand has the form
\[
\eta(x)^2a(x)
\int W_\kappa(x-y)\zeta(y)Au(y)\,dy,
\qquad d(x,z)\ge \rho.
\]
Integration by parts in \(y\) gives
\[
\int W_\kappa(x-y)\zeta(y)Au(y)\,dy
=
\int u(y)A_y\!\left(W_\kappa(x-y)\zeta(y)\right)\,dy.
\tag{20}
\]
There is no boundary term, and the kernel is smooth on this separated region. If \(x\in \mathcal A_j\), \(j\ge k\), then \(d(x,y)\ge c\rho_j\) on \(\operatorname{supp}\zeta\). Thus (2) gives
\[
\left|A_y\!\left(W_\kappa(x-y)\zeta(y)\right)\right|
\le C \rho^{-2}\rho_j^{-3}.
\tag{21}
\]
This single bound includes the derivatives of both \(W_\kappa\) and \(\zeta\).

By (11), (12), and the area bounds for balls and annuli,
\[
\|u\|_{L^1(B(z,3\rho/4))}\le C\rho r^{5/2}H,
\qquad
\|a\|_{L^1(\mathcal A_j)}\le C\rho_j r_j^{1/2}H.
\]
Consequently the absolute core contribution is at most
\[
\begin{aligned}
CH^2\sum_{j\ge k}
\rho^{-2}\rho_j^{-3}\,
(\rho r^{5/2})(\rho_j r_j^{1/2})
&\le CH^2\frac{r^3}{\rho^3}.
\end{aligned}
\tag{22}
\]

Combining (15)–(22) and \(r/\rho\le\varepsilon\) proves
\[
\|\eta Au\|_{\mathcal B}^2
\le C\frac r\rho\mathcal E(u).
\tag{23}
\]

The passage to exterior second derivatives is now direct. Using the same \(\eta\), rather than introducing another cutoff,
\[
A(\eta u)=\eta Au-\Psi_1.
\]
Equations (14) and (23) yield
\[
\boxed{\quad
\mathcal E(\eta u)
\le C\frac r\rho\mathcal E(u).
\quad}
\tag{24}
\]
In particular, because \(\eta u=u\) outside \(B(z,2\rho)\), (4) gives the required exterior \(D^2u\) control. No additional multiplication estimate for a merely restricted \(Au\) norm is needed.

It remains to sum the spatial regions. The local zeros estimate is applied in two cases, giving
\[
\|u\|_{L^2(B(z,\rho_{K+3}))}^2
\le C r_{K+3}^5\mathcal E(u)
\le CL^5M^{5/2}\mathcal E(u).
\tag{25}
\]
If \(r_{K+3}\ge h_0\), the first inequality follows from the global norm bound: \(\|u\|_2^2\le C\mathcal E(u)\le C h_0^{-5}r_{K+3}^5\mathcal E(u)\). If \(r_{K+3}<h_0\), (3) applies directly, even when \(B(z,\rho_{K+3})=\mathbb T^2\); the restriction \(\rho_j<D\) in (11) was used only to secure \(r_j<h_0\).

For a nonempty \(\mathcal A_j\), \(j\ge K+3\), apply (24) at \(k=j-3\). Its radius satisfies \(\rho_k<D/8\), and its cutoff equals one throughout \(U_j\). Equations (13), (4), and (24) give
\[
\begin{aligned}
\|u\|_{L^2(\mathcal A_j)}^2
&\le Cr_j^5\mathcal E(\eta_{j-3}u)\\
&\le Cr_j^5\frac{r_{j-3}}{\rho_{j-3}}\mathcal E(u)\\
&\le CL^5\frac{(j+M)^3}{2^j}\mathcal E(u).
\end{aligned}
\tag{26}
\]
Since \(M\ge1\),
\[
\sum_{j\ge0}2^{-j}(j+M)^3\le CM^3.
\]
Together with (25), this proves (8).

**Energy competitors.** We next record the elementary comparison estimates needed to use (8).

Let \(h_i\) and \(d_i\) be the distances from \(X_i\) to its nearest and second-nearest other points. For \(n\ge6\), on the almost-sure event that the points are distinct, divide the indices into three classes:
\[
\begin{array}{ll}
\mathrm{I}:& h_i\ge L/8,\\
\mathrm{II}:& h_i<L/8,\quad d_i<4h_i,\\
\mathrm{III}:& h_i<L/8,\quad d_i\ge4h_i.
\end{array}
\]
Then
\[
\mathcal E(\psi_i)\le
\begin{cases}
CL^{-3},&i\in\mathrm{I},\\
Ch_i^{-3},&i\in\mathrm{II},\\
Ch_i^{-2}t_i^{-1},&i\in\mathrm{III},
\end{cases}
\qquad
t_i=\min(L,d_i/2).
\tag{27}
\]

For the first two estimates, use a smooth bump equal to one at \(X_i\), supported respectively in a ball of radius \(L/16\) or \(h_i/2\). A bump of radius \(t\le1\) has energy at most \(Ct^{-3}\), by \(H^{5/2}\) scaling in dimension two.

For the third estimate, let \(b\) be the nearest neighbour and use local Euclidean coordinates centred at \(X_i\), with \(X_b=h_ie\). The function
\[
g(x)=\chi(x/t_i)\left(1-\frac{e\cdot x}{h_i}\right),
\]
where \(\chi\) is supported in the unit ball and \(\chi(0)=1\), has the required interpolation values. Its support excludes points other than \(X_i\) and possibly \(X_b\); the affine factor enforces the value zero at \(X_b\). Also \(t_i\ge2h_i\). Scaling gives
\[
\mathcal E(g)
\le Ct_i^{-3}\left(1+\frac{t_i^2}{h_i^2}\right)
\le Ch_i^{-2}t_i^{-1}.
\]
Minimality proves (27). These scaling estimates also follow directly from the local fractional seminorm and the lower-order Sobolev terms.

**Expected trace on a minimum-separation event.** Let
\[
G=\left\{\min_{i\ne j}d(X_i,X_j)\ge\delta/n\right\},
\]
where \(\delta>0\) is a sufficiently small fixed constant. The union bound and the area of a small torus ball imply
\[
\mathbb P(G^c)\le C\delta^2\le\frac18.
\tag{28}
\]

For any excluded index set containing \(i\), let \(M_{i,J}\) denote the fill parameter centred at \(X_i\), using the retained indices \(J\). Its conditional moments are bounded whenever at most three indices have been excluded.

For class \(\mathrm I\), apply (8) using all points except \(i\), and then (27). Dropping the class restriction,
\[
\mathbb E\sum_{i\in\mathrm I}\|\psi_i\|_2^2
\le CL^5L^{-3}n
= C.
\tag{29}
\]

For class \(\mathrm{II}\), let \(b,c\) be the nearest and second-nearest indices, and apply (8) using all points except \(i,b,c\). Sum over all ordered triples, dropping the nearest-neighbour restrictions. Conditional moments of \(M_{i,J}^3\) are bounded given \(X_i,X_b,X_c\). The radial density of \(h=d(X_i,X_b)\) is bounded by \(Ch\,dh\) on the relevant range, and
\(\mathbb P(d(X_i,X_c)<4h\mid X_i,X_b)\le Ch^2\). Hence
\[
\begin{aligned}
\mathbb E\sum_{i\in\mathrm{II}}\|\psi_i\|_2^2
&\le CL^5n^3\int_0^{L/8}h^{-3}\,h\,h^2\,dh\\
&\le Cn^3L^6=C.
\end{aligned}
\tag{30}
\]

For class \(\mathrm{III}\), fix an ordered pair \(i,b\), and set
\[
\Delta_{ib}=\min_{j\ne i,b}d(X_i,X_j),
\qquad
t_{ib}=\min(L,\Delta_{ib}/2).
\]
Use the background excluding \(i,b\). Conditional on \(X_i,X_b\),
\[
\mathbb E[M_{i,J}^9\mid X_i,X_b]\le C.
\tag{31}
\]
For \(0<t<L\), a union bound gives
\[
\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^2.
\]
Thus, for \(p=3/2\),
\[
\begin{aligned}
\mathbb E[t_{ib}^{-p}\mid X_i,X_b]
&=L^{-p}+p\int_0^L
t^{-p-1}\mathbb P(t_{ib}<t\mid X_i,X_b)\,dt\\
&\le L^{-p}+CnL^{2-p}
\le Cn^{p/2}.
\end{aligned}
\tag{32}
\]
Hölder, with exponents \(3\) and \(3/2\), now gives
\[
\mathbb E[M_{i,J}^3t_{ib}^{-1}\mid X_i,X_b]
\le Cn^{1/2}.
\tag{33}
\]
No independence between \(M_{i,J}\) and \(t_{ib}\) is asserted or needed.

On \(G\), the nearest-neighbour distance is at least \(\delta/n\). Applying (8) and (27), expanding over ordered pairs, and then dropping the remaining isolation restrictions, we obtain
\[
\begin{aligned}
\mathbb E\left[
\mathbf1_G\sum_{i\in\mathrm{III}}\|\psi_i\|_2^2
\right]
&\le CL^5n^2n^{1/2}
\int_{\delta/n}^{L/8}\frac{dh}{h}\\
&\le C_\kappa\log n.
\end{aligned}
\tag{34}
\]
The integral is taken as zero when its interval is empty. The powers of \(n\) cancel because \(L^5=n^{-5/2}\).

Finally,
\[
f=\sum_i y_i\psi_i,\qquad
\mathbb E_y[R_n\mid X]
=(2\pi)^{-2}\sum_i\|\psi_i\|_2^2.
\]
Equations (29), (30), and (34) therefore prove
\[
\mathbb E[R_n\mathbf1_G]\le C_\kappa\log n.
\tag{35}
\]
Markov’s inequality and (28) imply
\[
\mathbb P(R_n>4C_\kappa\log n)
\le\frac18+\frac14<\frac12.
\]
This proves the median bound for \(n\ge6\). For each of the finitely many cases \(2\le n<6\), the interpolation matrix is invertible almost surely and \(R_n<\infty\) almost surely, so enlarging \(C_\kappa\) proves the stated theorem for all \(n\ge2\). \(\square\)
