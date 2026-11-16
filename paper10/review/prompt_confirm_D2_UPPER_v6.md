You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained d=2 upper-bound writeup below, for the periodised Matérn ν=3/2 interpolant of i.i.d. N(0,1) labels at i.i.d. uniform points on T^2, with R_n := (2π)^{-2} ∫ f_n². The claimed conclusion is Median(R_n) ≤ C_κ log n for every n ≥ 2.

Judge the text as it stands. Do not accept a proof merely because a previous referee was close; require a complete argument. Do not treat leftover notation or a missing clause as automatically repaired unless it is actually repaired in the text below.

Notation in this rewrite (check consistency against the table and the body, not just the legend):
- A = κ² − Δ is the shifted Laplacian; Δ is used only in this operator sense.
- Dyadic radii are ρ_k = 2^k L; there is no bare-radius shorthand ρ = ρ_k.
- The unisolvence radius in the proof of (3) is ρ_⋆, distinct from every ρ_k.
- The covering constant satisfies the strict inequality a_cov > 1/ρ_⋆, so h-density supplies zeros in the open balls B(ξ_ℓ, ρ_⋆).
- The torus diameter is D_𝕋 = π√2, distinct from derivatives D^m.
- Energy factors are written E(u)^{1/2} and E(u); there is no bare symbol H for either. Sobolev spaces remain H^s.
- The enlargement constant is b_⋆; nearest- and second-nearest-neighbour indices are b and b'. The letter c is reserved for generic constants.
- Isolation radii are t_i and t_{ib}. The distance from X_i to the nearest sample other than X_b is s_{ib}; when b is the nearest neighbour, s_{ib}=d_i.
- Cutoff commutators are Ξ_t; Lagrange functions are ψ_i; w = Au; p_t is the heat kernel.
- In the proof of (3), ρ_⋆ is fixed first; then a_cov is chosen; then each square Q is rescaled by ℓ_Q := a_cov h from its lower-left corner x_Q, and ṽ(x) := v(x_Q + ℓ_Q x) is defined before the unit-square Poincaré and interpolation steps. The unit-square bound ‖D^m ṽ‖_{L²([0,1]²)} ≤ C [D²ṽ]_{H^{1/2}([0,1]²)} is stated explicitly.

Check every step. Priorities:
(1) The sampling inequality (3), including the order of ṽ, the strict inequality a_cov > 1/ρ_⋆, disjointness of the open balls, and the acyclic order ρ_⋆ → a_cov → (c_0, h_0) → ε → b_⋆ → K_0.
(2) The localization lemma, especially the squared cutoff identity (15) and whether any absolute-value estimate of ∫ W_κ(x-y)|η(x)²−η(y)²| dy has reappeared.
(3) The competitor/expectation argument (including s_{ib} and the index b') and the passage to the median.
(4) That the notation is consistent with the table: no bare energy-H, no diameter D colliding with D^m, and no index c for a second-nearest neighbour.

Quote any failing step. Write ≤ 1200 words. Start with a 5-line executive summary. End with exactly:

D2 UPPER: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
LOCALIZATION / IDENTITY (15): same scale
SAMPLING INEQUALITY (3): same scale
COMPETITORS: same scale
NOTATION: CLEAN / RESIDUAL COLLISIONS
OVERALL: would you accept this upper bound as a complete proof in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or “not as written” is a NO.

----- THEOREM AND PROOF START -----
# A matching upper bound for the two-dimensional logarithmic median law

**Notation (fixed throughout).**

| Symbol | Meaning |
|---|---|
| \(R_n\) | \(L^2\) risk |
| \(A=\kappa^2-\Delta\) | shifted Laplacian; \(\Delta\) is used only in this operator sense |
| \(\mathcal E\), \(\mathcal B\), \(W_\kappa\) | energy, bilinear form, and kernel weight in (1). Energy factors are written \(\mathcal E(u)^{1/2}\) and \(\mathcal E(u)\); there is no bare symbol \(H\) for either quantity. Sobolev spaces remain \(H^s\). |
| \(D_{\mathbb T}=\pi\sqrt2\) | diameter of \(\mathbb T^2\). Derivatives are written \(D^m\) and \(D^2\); these are not the diameter. |
| \(\rho_k=2^k L\), \(\mathcal A_j\) | dyadic radii and annuli. There is no bare-radius shorthand \(\rho=\rho_k\). |
| \(\rho_\star\) | unisolvence radius in the proof of (3), distinct from every \(\rho_k\) |
| \(a_{\mathrm{fill}}\), \(a_{\mathrm{cov}}\) | grid fill constant in (5); covering constant in (3), chosen so that \(a_{\mathrm{cov}}>1/\rho_\star\) |
| \(b_\star\), \(b\), \(b'\) | enlargement constant in (7); nearest-neighbour *index*; second-nearest-neighbour *index*. The letter \(c\) is reserved for generic positive constants (and for \(c_0\), \(c_\kappa\)). |
| \(t_i\), \(t_{ib}\), \(s_{ib}\) | isolation radii, and the distance from \(X_i\) to the nearest sample other than \(X_b\). When \(b\) is the nearest neighbour of \(X_i\), one has \(s_{ib}=d_i\). |
| \(\Xi_t\), \(\psi_i\) | cutoff commutators; Lagrange functions |
| \(w=Au\), \(p_t\) | the image of \(u\) under \(A\); the torus heat kernel |
| \(\ell_Q\), \(x_Q\), \(\tilde v\) | side length \(a_{\mathrm{cov}}h\) of a covering square \(Q\); the lower-left corner of \(Q\); the rescaling \(\tilde v(x):=v(x_Q+\ell_Q x)\) on \([0,1]^2\), defined before the unit-square estimates in the proof of (3) |
| \(\theta_\ell\) | the integer nodes of the unisolvent array |

Equation numbers (1)–(35) are internal to this file. The argument uses a squared cutoff identity (15); it does not use an absolute-value cutoff of the form \(\int W_\kappa(x-y)|\eta(x)^2-\eta(y)^2|\,dy\).

---

**Theorem (upper bound).** Fix \(\kappa>0\). Let \(X_1,\dots,X_n\) be i.i.d.\ uniform on \(\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2\), and let \(y_1,\dots,y_n\) be i.i.d.\ \(\mathcal N(0,1)\), independent of the \(X\)'s. Almost surely the points are distinct. Let \(f_n\) be the ridgeless interpolant of \((X_i,y_i)\) for the periodised Matérn kernel with Fourier weights proportional to \((\kappa^2+|k|^2)^{-5/2}\), and write \(R_n:=(2\pi)^{-2}\int_{\mathbb T^2}f_n^2\ge 0\). There exists a constant \(C_\kappa<\infty\), depending only on \(\kappa\), such that for every \(n\ge 2\),
\[
\operatorname{Median}(R_n)\le C_\kappa\log n.
\]

The kernel may equivalently be written as the periodisation
\[
K_\kappa(x)=\sum_{m\in\mathbb Z^2}(1+\kappa|x+2\pi m|)e^{-\kappa|x+2\pi m|}.
\]
Its Euclidean Fourier transform is \(6\pi\kappa^3(\kappa^2+|\xi|^2)^{-5/2}\), so the RKHS is a multiple of \(H^{5/2}(\mathbb T^2)\). The argument works directly in this space; a pure \(H^2\) thin-plate comparison is not used.

Together with the logarithmic lower bound already recorded as a theorem in `PROOF_D2.md` (Part I), this would give a two-sided law \(c_\kappa\log n\le\operatorname{Median}(R_n)\le C_\kappa\log n\) for all large \(n\). That two-sided statement is not claimed in this file.

---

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

Let \(d\) denote torus distance and \(D_{\mathbb T}=\pi\sqrt2\) its diameter. Constants below may depend on \(\kappa\) and on fixed cutoffs, but not on \(n\) or the point configuration.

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

*Proof of (3).* The unisolvent array and the radius \(\rho_\star\) are fixed first, on the unit square, independently of the cover. Take a \(P_2\)-unisolvent array \(\xi_1,\dots,\xi_6\) in the central half \([1/4,3/4]^2\) of the unit square, given explicitly by the translate-dilate \(\xi_\ell=\bigl(\tfrac14,\tfrac14\bigr)+\tfrac14 \theta_\ell\) of the integer nodes \(\theta_\ell\in\bigl\{(0,0),\ (1,0),\ (2,0),\ (0,1),\ (1,1),\ (0,2)\bigr\}\). The minimum separation of these six nodes is \(1/4\), so half that separation is \(1/8\). By continuity of the Vandermonde determinant there is \(\rho_\star>0\) such that any \(\xi'_\ell\in B(\xi_\ell,\rho_\star)\) remains unisolvent with Lebesgue constant at most a fixed \(\Lambda\). Shrink this \(\rho_\star\) if needed so that it is also strictly smaller than \(1/8\), so the open balls \(B(\xi_\ell,\rho_\star)\) are pairwise disjoint and the selected zeros will be distinct.

Then choose \(a_{\mathrm{cov}}>1/\rho_\star\). Since \(\rho_\star<1/8\), this already yields \(a_{\mathrm{cov}}>8>4\), which is more than enough for the central-half placement to keep the selected zeros inside the unit square. Set \(c_0:=2a_{\mathrm{cov}}\), then choose \(h_0\) small enough that each square of side \(a_{\mathrm{cov}}h\) with \(h<h_0\) lies in a Euclidean chart of injectivity-radius size whose pairwise displacements realise torus distance (only a local chart per square is required, not one chart for all of \(V\)). Cover \(V\) by axis-parallel squares \(Q\) of side \(a_{\mathrm{cov}}h\), with bounded overlap, and work on \(Q\) itself (no enlargement). The containment actually used is \(Q\subset V_{c_0h}\), which holds with this \(c_0\) because the diagonal of \(Q\) is at most \(\sqrt2\,a_{\mathrm{cov}}h\le c_0h\).

Let \(\ell_Q:=a_{\mathrm{cov}}h\) be the side length of \(Q\), let \(x_Q\) be the lower-left corner of \(Q\), and define the rescaled function \(\tilde v(x):=v(x_Q+\ell_Q x)\) on the unit square \([0,1]^2\). All Sobolev and Gagliardo estimates below are applied to \(\tilde v\) on the unit square. On the unit square, the fractional Poincaré inequality for the Gagliardo seminorm of \(D^2\tilde v\), followed by ordinary Poincaré inequalities up to order two, produces a quadratic polynomial \(P\) such that \(\|\tilde v-P\|_{H^{5/2}}\) is bounded by \([D^2\tilde v]_{H^{1/2}}\) with a scale-free constant; Sobolev embedding \(H^{5/2}\hookrightarrow C^{1}\) likewise bounds \(\|\tilde v-P\|_{L^\infty}\). Density of the zero set of \(v\) in the \(c_0h\)-neighbourhood of \(V\), together with \(1/a_{\mathrm{cov}}<\rho_\star\), supplies a zero of \(\tilde v\) in each open ball \(B(\xi_\ell,\rho_\star)\). These zeros lie in \([1/8,7/8]^2\subset(0,1)^2\) and are distinct. Thus \(\|P\|_{L^\infty([0,1]^2)}\) is bounded by the values of \(\tilde v-P\) at those zeros, where \(\tilde v=0\). Finite-dimensional norm equivalence on \(\mathcal P_2\), the uniform Lebesgue constant \(\Lambda\), and the triangle inequality then give
\[
\|D^m\tilde v\|_{L^2([0,1]^2)}\le C[D^2\tilde v]_{H^{1/2}([0,1]^2)},
\qquad m=0,1,2.
\]
Scaling back, \([D^2\tilde v]^2=\ell_Q^3[D^2v]^2\) and \(\|D^m\tilde v\|^2=\ell_Q^{2m-2}\|D^mv\|^2\) give precisely \(\|D^mv\|_{L^2(Q)}^2\le C h^{5-2m}[D^2v]_{H^{1/2}(Q)}^2\). Summing over the cover, using bounded overlap of the double integrals, proves (3). The argument does not require a minimal separation of the original zero set. The remaining constants are then chosen in the acyclic order \(\rho_\star\to a_{\mathrm{cov}}\to(c_0,h_0)\to\varepsilon\to b_\star\to K_0\).

The global \(H^{5/2}\) norm is equivalent to \(\mathcal E^{1/2}\), and
\[
[D^2v]_{H^{1/2}(U)}^2\le C_\kappa\mathcal E(v).
\tag{4}
\]
The comparison uses the pointwise lower bound \(W_\kappa(z)\ge c\,d(z,0)^{-3}\) on \(d(z,0)\le D_{\mathbb T}\), which follows from the heat-kernel representation \(p_t\ge(4\pi t)^{-1}e^{-d(z,0)^2/4t}\) or from a Fourier comparison.

**A random local fill parameter.** Put
\[
L=n^{-1/2},\qquad \rho_k=2^kL,\quad k\ge0.
\]
Suppose \(z\) is fixed and \(Z\) consists of \(N\ge n/2\) independent uniform points. There is an integer-valued \(M=M(z,Z)\ge1\) such that, simultaneously for every \(k\ge0\),
\[
\sup_{x\in B(z,8\rho_k)}d(x,Z)
\le a_{\mathrm{fill}}L\sqrt{k+M},
\tag{5}
\]
where \(a_{\mathrm{fill}}\) is a fixed constant, and
\[
\mathbb P(M>m)\le C e^{-cm}.
\tag{6}
\]
Consequently every fixed moment of \(M\) is bounded uniformly in \(n,z,N\).

To prove this, take a torus grid of mesh comparable to \(L\). At most \(C4^k\) grid points lie within distance \(L\) of \(B(z,8\rho_k)\). If the fill distance there exceeds
\[
h=a_{\mathrm{fill}}L\sqrt{k+m},
\]
then, for \(a_{\mathrm{fill}}\) sufficiently large, one of those grid points has an empty ball of radius \(h/2\). Unless \(h\) already exceeds the torus diameter \(D_{\mathbb T}\), that ball has area at least \(ch^2\); hence its probability of being empty is at most
\[
e^{-cNh^2}\le e^{-c a_{\mathrm{fill}}^2(k+m)}.
\]
A union bound over the grid and then over \(k\) proves (6) when \(a_{\mathrm{fill}}\) is chosen sufficiently large. Define \(M\) as the least integer for which (5) holds.

The same moment bounds hold conditionally on any excluded sample points: the retained points remain independent and uniform. We will use this after excluding at most three indices, with \(n\ge6\).

Fix a constant \(b_\star\ge a_{\mathrm{fill}}\). (Enlarging \(b_\star\) enlarges the neighbourhoods of the annuli \(\mathcal A_k\), so it is not by taking \(b_\star\) large that those neighbourhoods are forced inside the region where (5) supplies zeros; that containment is (9), obtained by choosing \(K_0\) after \(b_\star\), \(c_0\), and \(\varepsilon\).) Write
\[
r_k=b_\star L\sqrt{k+M}.
\tag{7}
\]
The letter \(a_{\mathrm{fill}}\) is the grid constant in (5); it is not the covering constant \(a_{\mathrm{cov}}\) in the proof of (3). The later competitor radius \(t_i=\min(L,d_i/2)\) in (27) is likewise not the dyadic radius \(\rho_k\).

**Localization lemma.** Let \(u=\psi_i\) be the Lagrange function at \(z=X_i\). Let \(Z\) be any subset of the other interpolation points satisfying (5). Then
\[
\boxed{\quad
\|u\|_2^2\le C_\kappa L^5M^3\mathcal E(u).
\quad}
\tag{8}
\]

We prove this completely, including the core interaction and the exterior Hessian estimate.

Define the dyadic annulus and its sampling neighbourhood by
\[
\mathcal A_j=\{\rho_j\le d(x,z)<2\rho_j\},
\qquad
U_j=\{\rho_j/2<d(x,z)<3\rho_j\}.
\]
Choose
\[
K=\left\lceil2\log_2(2+M)\right\rceil+K_0,
\]
where the fixed \(K_0\) is sufficiently large that
\[
r_j\le\varepsilon \rho_j\qquad(j\ge K-1)
\tag{9}
\]
for a fixed \(\varepsilon\in\bigl(0,\min(h_0/D_{\mathbb T},1/(2c_0))\bigr)\). This forces \(r_j<h_0\) and \((\mathcal A_j)_{c_0 r_j}\subset U_j\) whenever \(\rho_j<D_{\mathbb T}\). Notice that
\[
K\le C\log(2+M),\qquad K+M\le CM.
\tag{10}
\]

From (3)–(5), whenever \(j\ge K-1\) and \(\rho_j<D_{\mathbb T}\),
\[
\|D^m u\|_{L^2(B(z,3\rho_j))}
\le C r_j^{5/2-m}\mathcal E(u)^{1/2},\qquad m=0,1,2.
\tag{11}
\]
In particular, using \(r_j\le\varepsilon D_{\mathbb T}\),
\[
\|Au\|_{L^2(\mathcal A_j)}\le C r_j^{1/2}\mathcal E(u)^{1/2}.
\tag{12}
\]
The local version of (3) also gives
\[
\|u\|_{L^2(\mathcal A_j)}^2
\le C r_j^5[D^2u]_{H^{1/2}(U_j)}^2,
\qquad
\text{with \(U_j\) as above.}
\tag{13}
\]
All sampling neighbourhoods fit inside the regions where (5) supplies the required zeros.

Fix \(k\ge K\) with \(\rho_k\le D_{\mathbb T}/8\), and write \(r_k\) for the corresponding fill (7). Choose a smooth cutoff
\[
\eta=0\ \text{on }B(z,\rho_k),\qquad
\eta=1\ \text{outside }B(z,2\rho_k),
\]
with
\[
|D^m\eta|\le C_m\rho_k^{-m}.
\]
These are ordinary radial cutoffs inside the injectivity radius, and one may take \(0\le\eta\le1\).

For \(t=1,2\), put
\[
\Xi_t=2\nabla(\eta^t)\cdot\nabla u+\Delta(\eta^t)u.
\]
Thus
\[
A(\eta^tu)=\eta^tAu-\Xi_t.
\]
Their supports lie in the transition annulus. By (11), (9), and direct differentiation,
\[
\|\Xi_t\|_2\le C\frac{r_k^{3/2}}{\rho_k}\mathcal E(u)^{1/2},
\qquad
\|\Xi_t\|_{H^1}\le C\frac{r_k^{1/2}}{\rho_k}\mathcal E(u)^{1/2}.
\]
Interpolation therefore yields
\[
\|\Xi_t\|_{\mathcal B}
:=\mathcal B(\Xi_t,\Xi_t)^{1/2}
\le C\frac{r_k}{\rho_k}\mathcal E(u)^{1/2},\qquad t=1,2.
\tag{14}
\]

Since \(\eta^2u\) vanishes at every interpolation point, minimality gives
\[
0=\langle u,\eta^2u\rangle_{\mathcal E}
=\mathcal B(Au,\eta^2Au-\Xi_2).
\]
Write \(w=Au\). The scalar identity
\[
(s-t)(\mu^2 s-\nu^2 t)
=(\mu s-\nu t)^2-st(\mu-\nu)^2
\]
and (1) imply the exact formula
\[
\|\eta w\|_{\mathcal B}^2
=\mathcal B(w,\Xi_2)
+\frac12\iint W_\kappa(x-y)w(x)w(y)
             (\eta(x)-\eta(y))^2\,dx\,dy.
\tag{15}
\]
It can first be applied with the diagonal deleted and then passed to the limit. The squared cutoff difference makes the error absolutely integrable. By (14),
\[
|\mathcal B(w,\Xi_2)|\le C\frac{r_k}{\rho_k}\mathcal E(u).
\tag{16}
\]

We now bound the double integral in (15).

Choose \(\zeta\) with
\[
\zeta=1\ \text{on }B(z,\rho_k/2),\qquad
\operatorname{supp}\zeta\subset B(z,3\rho_k/4),
\qquad |D^m\zeta|\le C_m\rho_k^{-m},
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
q_\eta(x)\le \frac{C}{\rho_k}.
\tag{17}
\]
Indeed, the near-diagonal radial integral is bounded by
\[
C\int_0^{\rho_k} t^{-3}\frac{t^2}{\rho_k^2}\,t\,dt,
\]
and the complementary integral is bounded by \(C/\rho_k\). If \(d(x,z)\ge4\rho_k\), then \(\eta(x)=1\), so only \(y\in B(z,2\rho_k)\) contributes, giving the sharper bound
\[
q_\eta(x)\le C\frac{\rho_k^2}{d(x,z)^3}.
\tag{18}
\]
Using \(|w(x)w(y)|\le(w(x)^2+w(y)^2)/2\), symmetry, and (12), the noncore contribution is bounded by
\[
\begin{aligned}
C\int_{d(x,z)>\rho_k/2}w(x)^2q_\eta(x)\,dx
&\le C\mathcal E(u)\left(
\frac{1}{\rho_k}\sum_{j=k-1}^{k+1}r_j
+\sum_{j\ge k+2}\frac{\rho_k^2r_j}{\rho_j^3}
\right)\\
&\le C\frac{r_k}{\rho_k}\mathcal E(u).
\end{aligned}
\tag{19}
\]
Empty annuli are omitted. The last sum converges geometrically, since \(r_j/r_k\) grows at most like \(\sqrt{1+j-k}\).

For a core term, the integrand has the form
\[
\eta(x)^2w(x)
\int W_\kappa(x-y)\zeta(y)Au(y)\,dy,
\qquad d(x,z)\ge \rho_k.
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
\le C \rho_k^{-2}\rho_j^{-3}.
\tag{21}
\]
This single bound includes the derivatives of both \(W_\kappa\) and \(\zeta\).

By (11), (12), and the area bounds for balls and annuli,
\[
\|u\|_{L^1(B(z,3\rho_k/4))}\le C\rho_k r_k^{5/2}\mathcal E(u)^{1/2},
\qquad
\|w\|_{L^1(\mathcal A_j)}\le C\rho_j r_j^{1/2}\mathcal E(u)^{1/2}.
\]
Consequently the absolute core contribution is at most
\[
\begin{aligned}
C\mathcal E(u)\sum_{j\ge k}
\rho_k^{-2}\rho_j^{-3}\,
(\rho_k r_k^{5/2})(\rho_j r_j^{1/2})
&\le C\mathcal E(u)\frac{r_k^3}{\rho_k^3}.
\end{aligned}
\tag{22}
\]

Combining (15)–(22) and \(r_k/\rho_k\le\varepsilon\) proves
\[
\|\eta Au\|_{\mathcal B}^2
\le C\frac{r_k}{\rho_k}\mathcal E(u).
\tag{23}
\]

The passage to exterior second derivatives is now direct. Using the same \(\eta\), rather than introducing another cutoff,
\[
A(\eta u)=\eta Au-\Xi_1.
\]
Equations (14) and (23) yield
\[
\boxed{\quad
\mathcal E(\eta u)
\le C\frac{r_k}{\rho_k}\mathcal E(u).
\quad}
\tag{24}
\]
In particular, because \(\eta u=u\) outside \(B(z,2\rho_k)\), (4) gives the required exterior \(D^2u\) control. No additional multiplication estimate for a merely restricted \(Au\) norm is needed.

It remains to sum the spatial regions. The local zeros estimate is applied in two cases, giving
\[
\|u\|_{L^2(B(z,\rho_{K+3}))}^2
\le C r_{K+3}^5\mathcal E(u)
\le CL^5M^{5/2}\mathcal E(u).
\tag{25}
\]
If \(r_{K+3}\ge h_0\), the first inequality follows from the global norm bound: \(\|u\|_2^2\le C\mathcal E(u)\le C h_0^{-5}r_{K+3}^5\mathcal E(u)\). If \(r_{K+3}<h_0\), (3) applies directly, even when \(B(z,\rho_{K+3})=\mathbb T^2\); the restriction \(\rho_j<D_{\mathbb T}\) in (11) was used only to secure \(r_j<h_0\).

For a nonempty \(\mathcal A_j\), \(j\ge K+3\), apply (24) at \(k=j-3\). Its radius satisfies \(\rho_k<D_{\mathbb T}/8\), and its cutoff equals one throughout \(U_j\). Equations (13), (4), and (24) give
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

For class \(\mathrm{II}\), let \(b,b'\) be the nearest and second-nearest indices, and apply (8) using all points except \(i,b,b'\). Sum over all ordered triples, dropping the nearest-neighbour restrictions. Conditional moments of \(M_{i,J}^3\) are bounded given \(X_i,X_b,X_{b'}\). The radial density of \(h=d(X_i,X_b)\) is bounded by \(Ch\,dh\) on the relevant range, and
\(\mathbb P(d(X_i,X_{b'})<4h\mid X_i,X_b)\le Ch^2\). Hence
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
s_{ib}=\min_{j\ne i,b}d(X_i,X_j),
\qquad
t_{ib}=\min(L,s_{ib}/2).
\]
Thus \(s_{ib}\) is the distance from \(X_i\) to the nearest sample other than \(X_b\). When \(b\) is the nearest neighbour of \(X_i\), one has \(s_{ib}=d_i\).
Use the background excluding \(i,b\). Conditional on \(X_i,X_b\),
\[
\mathbb E[M_{i,J}^9\mid X_i,X_b]\le C.
\tag{31}
\]
For \(0<t<L\), a union bound gives
\[
\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^2.
\]
Thus, with the exponent \(3/2\),
\[
\begin{aligned}
\mathbb E[t_{ib}^{-3/2}\mid X_i,X_b]
&=L^{-3/2}+\frac32\int_0^L
t^{-5/2}\mathbb P(t_{ib}<t\mid X_i,X_b)\,dt\\
&\le L^{-3/2}+CnL^{1/2}
\le Cn^{3/4}.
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
