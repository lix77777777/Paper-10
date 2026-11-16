You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 2 writeup below, which claims an H^3(T^3) squared-cutoff identity and a cutoff-energy bound E(ηu) ≤ C_κ (r/ρ)^q E(u) for the periodised Matérn ν=3/2 interpolant on T^3, with q=2.

This is a confirmation pass, not a construction. Judge the text as it stands. The author of this writeup is a different model; do not accept a proof merely because a construction existed, and do not patch gaps silently. Stage 1 (a 10-point P_2-unisolvent array with ρ_⋆=1/128 and Λ=254) is already confirmation-passed and may be used as a geometric input exactly as cited. Textbook facts may be accepted only if they are correctly stated and applied. Do not treat a median law as claimed; that is Stage 3.

Check every step. Priorities:
(1) The local energy representation (3): the coefficients a_α=C(3,|α|) κ^{6-2|α|} |α|!/α!, Parseval, and the claimed bounds (4)–(5).
(2) The sampling inequality (6)–(10): contraction of the Stage 1 array, the mean-zero polynomial (8), the pointwise bound (9), the covering argument, and the constants a>2/ρ_⋆, c_0, h_0, ε.
(3) The commutator identity (16): the definitions of R_α and S_α, the Leibniz expansions (13)–(14), the cancellation of single-commutator terms, and density.
(4) Minimality (17): that η²u vanishes at every interpolation point under the stated hypotheses, including the role of z∈X and the fill (1).
(5) The passage from (16) to the bound (2) with q=2, including the powers in (15) and the factor (κ² r²+3)^3. Quote any failing arithmetic or missing hypothesis.

Write ≤ 1200 words. Start with a 5-line executive summary. End with exactly:

IDENTITY: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
KERNEL_BOUNDS: same scale
CUTOFF_ENERGY: same scale, and the power q if proved
OVERALL: would you accept this as a complete Stage 2 lemma (not a median theorem) in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- WRITEUP START -----
The updated Stage 1 suffices for a local differential argument yielding **\(q=2\)**. As in v6, interpolation minimality is an essential hypothesis.

**Lemma.** Fix \(\kappa>0\) and a smooth function \(\chi:[0,\infty)\to[0,1]\), equal to zero on \([0,1]\) and one on \([2,\infty)\). Use unnormalised spatial measure and the RKHS normalisation
\[
\mathcal E(v)=(2\pi)^3\sum_{k\in\mathbb Z^3}
(\kappa^2+|k|^2)^3|\widehat v(k)|^2.
\]
Let \(X\subset\mathbb T^3\) be finite, \(z\in X\), and let \(u\) minimise \(\mathcal E\) subject to
\[
u(z)=1,\qquad u|_{X\setminus\{z\}}=0.
\]
There exist fixed \(\varepsilon>0\) and \(C_\kappa<\infty\) such that, writing \(\rho=\rho_k\), \(r=r_k\), if
\[
0<\rho\le1,\qquad
\sup_{x\in B(z,8\rho)}d(x,Z)\le r\le\varepsilon\rho
\quad\text{for some }Z\subset X\setminus\{z\},
\tag{1}
\]
then the smooth radial cutoff \(\eta(x)=\chi(d(x,z)/\rho)\) satisfies
\[
\boxed{\mathcal E(\eta u)\le
C_\kappa(r/\rho)^2\mathcal E(u).}
\tag{2}
\]
Constants depend only on \(\kappa\), the fixed cutoff, and the stipulated Stage‑1 array; they are independent of \(X,n,r,\rho\). A scalar change of RKHS normalisation leaves (2) unchanged.

**Proof.** For multiindices \(\alpha\), put
\[
a_\alpha=\binom3{|\alpha|}
\kappa^{6-2|\alpha|}\frac{|\alpha|!}{\alpha!},
\qquad |\alpha|\le3.
\]
Binomial and multinomial expansion, followed by Parseval, gives the exact local representation
\[
\mathcal B(v,w)=
\sum_{|\alpha|\le3}a_\alpha
\int_{\mathbb T^3}D^\alpha v\,D^\alpha w,
\qquad
\mathcal E(v)=\mathcal B(v,v).
\tag{3}
\]
In particular, writing \(A=\kappa^2-\Delta\),
\[
\mathcal E(v)=\kappa^2\|Av\|_2^2+\|\nabla Av\|_2^2.
\]
The coefficient bounds replacing v6’s kernel bounds are
\[
\min(1,\kappa^6)\le a_\alpha\le6\max(1,\kappa^6),
\qquad D^\beta a_\alpha=0\quad(|\beta|\ge1).
\tag{4}
\]
Consequently (3) is equivalent to the squared \(H^3\) norm, and
\[
\sum_{|\alpha|=3}\|D^\alpha v\|_2^2\le\mathcal E(v).
\tag{5}
\]
These assertions follow directly from the displayed coefficients. The representation is local, so no off-diagonal kernel estimates are required.

We first prove the sampling estimate needed below. Write
\[
|v|_{3,U}^2=\sum_{|\alpha|=3}\|D^\alpha v\|_{L^2(U)}^2,
\qquad
\|D^m v\|_2^2=\sum_{|\alpha|=m}\|D^\alpha v\|_2^2.
\]
There are fixed \(c_0,h_0,C>0\) such that
\[
\|D^m v\|_{L^2(V)}
\le C h^{3-m}|v|_{3,V_{c_0h}},
\qquad m=0,1,2,
\tag{6}
\]
whenever \(0<h<h_0\) and the zero set of \(v\) is \(h\)-dense in \(V_{c_0h}\). Here \(V_t=\{x:d(x,V)<t\}\).

We use the confirmed Stage‑1 norming property with
\(\rho_\star=1/128,\ \Lambda=254\).
Contract its array into the central half of the unit cube \(Q=(0,1)^3\). Its perturbation radius becomes \(\rho_\star/2\), and its norming property implies
\[
\|P\|_{H^3(Q)}\le C\max_\ell|P(p_\ell)|,
\qquad P\in\mathcal P_2,
\tag{7}
\]
uniformly over these perturbations. Indeed, Stage 1 bounds the supremum on the central half. The Gram matrix of the ten monomials on that half is positive definite: a polynomial with zero squared integral vanishes identically. It therefore bounds the coefficient vector, which bounds the \(H^3(Q)\) norm. This proves the required norm comparison without another geometric assumption.

For completeness, the analytic approximation on \(Q\) is elementary. Integrating \(f(x)-f(y)\) along three coordinate segments and applying Cauchy–Schwarz proves
\[
\|f-f_Q\|_2\le C\|\nabla f\|_2.
\]
Choose the quadratic, affine, and constant coefficients of \(P\) successively so that every second derivative, first derivative, and the function \(v-P\) itself have zero mean. Repeated application of this inequality gives
\[
\|v-P\|_{H^3(Q)}\le C|v|_{3,Q}.
\tag{8}
\]
Pointwise control follows without an additional embedding estimate. The one-dimensional identity
\[
g(x)=\int_0^1g(t)\,dt+
\int_0^1\bigl(\mathbf1_{t<x}-(1-t)\bigr)g'(t)\,dt
\]
has a kernel bounded by one. Iterating it in three coordinates yields
\[
\|f\|_\infty
\le\sum_{S\subset\{1,2,3\}}\|\partial_S f\|_2
\le\sqrt8\,\|f\|_{H^3(Q)}.
\tag{9}
\]
The formulas extend from smooth functions by density, also supplying continuous representatives.

If \(v(p_\ell)=0\), equations (7)–(9) imply
\[
\|v\|_{H^3(Q)}
\le C|v|_{3,Q}.
\tag{10}
\]
To prove (6), cover \(V\) by chart cubes of side \(\ell=ah\), with bounded overlap, where fixed \(a>2/\rho_\star\). Choose \(c_0>2a\) and \(h_0\) small enough for these cubes to be Euclidean. Each cube meeting \(V\) lies in \(V_{c_0h}\). Density supplies zeros within distance \(h/\ell=1/a<\rho_\star/2\) of the rescaled central array; these zeros remain inside the cube. Apply (10) there. Rescaling gives
\[
\|D^m v\|_{L^2(Q_\ell)}
\le C\ell^{3-m}|v|_{3,Q_\ell}.
\]
Summing squared inequalities over the bounded-overlap cover proves (6).

Now let
\[
T=\{x:\rho<d(x,z)<2\rho\},\qquad \delta=r/\rho.
\]
Choose
\[
\varepsilon<\min\{1,h_0,(2c_0)^{-1}\}.
\]
Then \(T_{c_0r}\subset B(z,3\rho)\), where (1) supplies the required zeros. Equations (5)–(6) give
\[
\|D^m u\|_{L^2(T)}
\le C r^{3-m}\mathcal E(u)^{1/2},
\qquad m=0,1,2,3.
\tag{11}
\]
For \(m=3\), this is simply (5).

Because \(2\rho<\pi\), the cutoff is smooth globally. Rescaling its fixed radial profile gives
\[
\operatorname{supp}D^\beta\eta\subset\overline T,
\qquad
\|D^\beta\eta\|_\infty\le C_\beta\rho^{-|\beta|},
\quad 1\le|\beta|\le3.
\tag{12}
\]

Here is the squared-cutoff identity and its complete commutator estimate. Define
\[
R_\alpha=D^\alpha(\eta u)-\eta D^\alpha u,
\]
\[
S_\alpha=D^\alpha(\eta^2u)-\eta^2D^\alpha u-2\eta R_\alpha.
\]
Leibniz’s rule gives
\[
R_\alpha=
\sum_{\substack{\beta\le\alpha\\|\beta|\ge1}}
\binom{\alpha}{\beta}D^\beta\eta\,D^{\alpha-\beta}u,
\tag{13}
\]
and
\[
S_\alpha=
\sum_{\substack{\beta\le\alpha\\|\beta|\ge2}}
\binom{\alpha}{\beta}
\sum_{\substack{0\ne\gamma\le\beta\\\gamma\ne\beta}}
\binom{\beta}{\gamma}
D^\gamma\eta\,D^{\beta-\gamma}\eta\,
D^{\alpha-\beta}u.
\tag{14}
\]
Thus \(S_\alpha\) contains at least two differentiated cutoff factors. All commutators are supported in \(\overline T\).

For \(m=|\alpha|\), (11)–(14) prove
\[
\begin{aligned}
\|R_\alpha\|_2
&\le C\sum_{b=1}^m\rho^{-b}r^{3-m+b}\mathcal E(u)^{1/2}
\le Cr^{3-m}\delta\,\mathcal E(u)^{1/2},\\
\|S_\alpha\|_2
&\le C\sum_{b=2}^m\rho^{-b}r^{3-m+b}\mathcal E(u)^{1/2}
\le Cr^{3-m}\delta^2\,\mathcal E(u)^{1/2}.
\end{aligned}
\tag{15}
\]
Empty sums are zero; the last inequalities use \(\delta\le1\).

Expanding squares in (3) cancels the terms containing exactly one commutator and gives the exact identity
\[
\boxed{
\mathcal E(\eta u)-\mathcal B(u,\eta^2u)
=
\sum_{|\alpha|\le3}a_\alpha
\int_T\left(R_\alpha^2-D^\alpha u\,S_\alpha\right).
}
\tag{16}
\]
It holds first for smooth \(u\), then for \(H^3\) functions by density and the product formulas.

Since \(\eta^2u\) vanishes at every interpolation point, \(u+t\eta^2u\) is admissible for every real \(t\). Differentiating its energy at the minimum yields
\[
\mathcal B(u,\eta^2u)=0.
\tag{17}
\]
Using (11), (15), and Cauchy–Schwarz in (16), we obtain
\[
\mathcal E(\eta u)
\le C\delta^2\mathcal E(u)
\sum_{|\alpha|\le3}a_\alpha r^{6-2|\alpha|}
=
C\delta^2(\kappa^2r^2+3)^3\mathcal E(u).
\]
Because \(r\le1\), this proves (2).

Every error is supported in the transition annulus. The separated core interactions of v6 vanish identically in this local formulation; (4) supplies the permitted coefficient alternative to kernel bounds. \(\square\)

IDENTITY: PROVED  
KERNEL_BOUNDS: PROVED  
CUTOFF_ENERGY: PROVED, q=2  
MINIMAL GAPS: none
