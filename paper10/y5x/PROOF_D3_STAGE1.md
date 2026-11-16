# Stage 1: a 10-point \(P_2\)-unisolvent array in the unit cube

**Status (2026-11-16, 12:58 KST, Asia/Seoul).** Two independent constructions of the *same* 10-point array, plus an author check of both writeups. This is **not** a confirmation-passed lemma (each model constructed its own argument; a later run must freeze one text and have the other model referee it). It is not a \(d=3\) median theorem. Do not flip any paper switch. Stages 2–3 have not been started.

## The array (agreed)

\[
\xi_\theta=\Bigl(\tfrac14,\tfrac14,\tfrac14\Bigr)+\frac\theta4,
\qquad
\theta\in\bigl\{0,\,e_i,\,2e_i,\,e_i+e_j:1\le i\le 3,\,1\le i<j\le 3\bigr\}.
\]
These are the four vertices and six edge midpoints of the right tetrahedron with vertices \((1/4,1/4,1/4)\), \((3/4,1/4,1/4)\), \((1/4,3/4,1/4)\), \((1/4,1/4,3/4)\), and they lie in \([1/4,3/4]^3\). Minimum separation \(1/4\), half-separation \(1/8\).

## The two writeups

| | Codex xhigh (12:45 KST, exit 0) | Opus max (12:57 KST, exit 0) |
|---|---|---|
| File | `review/construct_d3_s1_codex.md` (also the body below) | `review/construct_d3_s1_opus.md`, copy `PROOF_D3_STAGE1_OPUS.md` |
| Unisolvence | Explicit Newton inversion of \(q\) on the integer nodes \(\Theta\), transferred by \(p(x)=q(4x-1)\) | Quadratic Bernstein–Bézier Lagrange basis \(\lambda_i(2\lambda_i-1)\), \(4\lambda_i\lambda_j\), plus an elimination check |
| \(\rho_\star\) | \(1/1920\), open balls | \(1/128\), including closed balls |
| \(\Lambda\) | \(1280\), from \(\|V_0^{-1}\|_\infty=64\) (attained) and a monomial Neumann argument \(64\cdot15\cdot(1/1920)=1/2\) | Unperturbed constant *exactly* \(127\) (attained at \((1,1,1)\)); perturbed bound \(127\cdot 64/39<209\), taken as \(\Lambda=254\) |
| Author check | Formulas vs \(V^{-1}\) residual \(\sim10^{-15}\); \(\|V_0^{-1}\|_\infty=64\) attained; Neumann arithmetic checked | Lagrange matrix at the nodes is \(I\); \(\sum|L_k(1,1,1)|=127\); barycentric formulae, row-sum arithmetic \(28\sqrt{3}t+128t^2\), and \(49/128+1/128=25/64\) checked. A 2000-draw closed-ball probe gave \(\|M-I\|_\infty\le0.2578<0.3906=25/64\) |

No logical gap was found in either writeup. The recommended text to freeze for a later confirmation pass is the Opus lemma (`PROOF_D3_STAGE1_OPUS.md`): same array, a strictly larger \(\rho_\star\), a strictly smaller \(\Lambda\), and an exact unperturbed Lebesgue constant. The Codex writeup remains a valid alternative with more conservative constants. An earlier barycentric existence draft (no explicit constants) is in `PROOF_D3_STAGE1_DRAFT.md`. A perturbation probe even near the half-separation \(1/8\) found no singular matrix (`d3_unisolvence_check.json`); the lemmas do not rely on that probe.

The Codex construction follows, unchanged.

---

Use the ten integer nodes \(\theta\in\mathbb Z_{\ge0}^3\) with \(\theta_1+\theta_2+\theta_3\le2\).  
Translate and dilate by \(\xi=(1/4,1/4,1/4)+\theta/4\), placing them in \([1/4,3/4]^3\).  
Axis values determine the constant, linear, and pure quadratic coefficients; the remaining values determine the mixed coefficients.  
The minimum separation is \(1/4\), and the half-separation is \(1/8\).  
An explicit inverse-matrix estimate gives \(\rho_\star=1/1920\) and a uniform Lebesgue bound \(\Lambda=1280\).

**Lemma.** Let \(e_1,e_2,e_3\) be the standard coordinate vectors, and enumerate
\[
\Theta=\{0,e_1,2e_1,e_2,2e_2,e_3,2e_3,e_1+e_2,e_1+e_3,e_2+e_3\}.
\]
Define
\[
\xi_\ell=(1/4,1/4,1/4)+\theta_\ell/4,\qquad
Q_0=[1/4,3/4]^3,\qquad
\rho_\star=\frac1{1920},\qquad \Lambda=1280.
\]
Then:

(i) The array \(\{\xi_\ell\}_{\ell=1}^{10}\subset Q_0\) is \(P_2(\mathbb R^3)\)-unisolvent in the monomial basis
\[
\{1,x,y,z,x^2,y^2,z^2,xy,xz,yz\}.
\]

(ii) Its minimum separation is \(1/4\), with half-separation \(1/8>\rho_\star\). The open Euclidean balls \(B(\xi_\ell,\rho_\star)\) are pairwise disjoint and contained in \((0,1)^3\).

(iii) Every array satisfying \(\xi'_\ell\in B(\xi_\ell,\rho_\star)\) is \(P_2\)-unisolvent. For every \(v\in\mathbb R^{10}\), its unique interpolating polynomial \(I_{\xi'}v\) satisfies
\[
\|I_{\xi'}v\|_{L^\infty([0,1]^3)}
\le \Lambda\|v\|_{\ell^\infty}.
\]

**Proof.** First consider interpolation on \(\Theta\). Write
\[
q(t)=A+\sum_{i=1}^3 B_it_i+\sum_{i=1}^3 C_it_i^2
       +\sum_{1\le i<j\le3}D_{ij}t_it_j.
\]
Denote the prescribed values at \(0,e_i,2e_i,e_i+e_j\) by \(v_0,v_i,v_{2i},v_{ij}\), respectively. Evaluation at these nodes gives
\[
\begin{aligned}
A&=v_0,\\
C_i&=\frac{v_{2i}-2v_i+v_0}{2},&
B_i&=\frac{4v_i-v_{2i}-3v_0}{2},\\
D_{ij}&=v_{ij}-v_i-v_j+v_0.
\end{aligned}
\]
These formulas uniquely determine all ten coefficients, and substitution verifies every prescribed value. In particular, zero data force \(q\equiv0\). The invertible affine change
\[
p(x,y,z)=q(4x-1,4y-1,4z-1)
\]
preserves total degree and transfers this conclusion to the array \(\{\xi_\ell\}\), proving (i).

We next obtain a quantitative inverse bound. Put \(u=\|v\|_{\ell^\infty}\). The displayed formulas imply
\[
|A|\le u,\qquad |B_i|\le4u,\qquad |C_i|\le2u,
\qquad |D_{ij}|\le4u.
\]
After the affine substitution, the constant coefficient of \(p\) is
\[
A-\sum_iB_i+\sum_iC_i+\sum_{i<j}D_{ij},
\]
whose absolute value is at most \(31u\). Its coefficient of the \(i\)-th coordinate is
\[
4B_i-8C_i-4\sum_{j\ne i}D_{ij},
\]
where \(D_{ji}=D_{ij}\); its absolute value is at most \(64u\). The pure quadratic coefficients are \(16C_i\), bounded by \(32u\), and the mixed coefficients are \(16D_{ij}\), bounded by \(64u\).

Let \(V_0\) be the Vandermonde matrix with rows indexed by \(\xi_\ell\) and columns in the stated monomial order. With the matrix norm induced by the vector \(\ell^\infty\) norm, these coefficient bounds give
\[
\|V_0^{-1}\|_\infty\le64.
\]

For the geometry, distinct integer nodes in \(\Theta\) have Euclidean distance at least \(1\), with equality for \(0,e_1\). The affine map therefore gives minimum separation exactly \(1/4\) and half-separation \(1/8\). Each coordinate of every \(\xi_\ell\) lies in \([1/4,3/4]\). Since
\[
0<\rho_\star=\frac1{1920}<\frac18<\frac14,
\]
the balls are pairwise disjoint and contained in the open unit cube. This proves (ii).

Now fix any permitted perturbed array and let \(V'\) be its Vandermonde matrix. Write \(E=V'-V_0\). Each coordinate changes by less than \(\rho_\star\), and both original and perturbed coordinates lie in \([0,1]\). Consequently, each linear monomial changes by at most \(\rho_\star\), each pure quadratic by at most \(2\rho_\star\), and each mixed quadratic by at most \(2\rho_\star\). For example,
\[
|x'y'-xy|
\le |x'|\,|y'-y|+|y|\,|x'-x|
\le2\rho_\star.
\]
The constant monomial does not change. Summing the absolute changes across each row yields
\[
\|E\|_\infty
\le3\rho_\star+3(2\rho_\star)+3(2\rho_\star)
=15\rho_\star.
\]
Thus
\[
\|V_0^{-1}E\|_\infty
\le64\cdot15\rho_\star=\frac12.
\]
The convergent Neumann series
\[
(I+V_0^{-1}E)^{-1}
=\sum_{k=0}^{\infty}(-V_0^{-1}E)^k
\]
has norm at most \(2\). Since \(V'=V_0(I+V_0^{-1}E)\), the matrix \(V'\) is invertible and
\[
\|(V')^{-1}\|_\infty\le128.
\]
Hence the coefficient vector \(c\) of \(I_{\xi'}v\) satisfies
\(\|c\|_\infty\le128\|v\|_{\ell^\infty}\).
All ten monomials have absolute value at most \(1\) on \([0,1]^3\), so
\[
\|I_{\xi'}v\|_{L^\infty([0,1]^3)}
\le10\|c\|_\infty
\le1280\|v\|_{\ell^\infty}.
\]
This proves the uniform Lebesgue bound and (iii). \(\square\)

UNISOLVENCE: PROVED  
ARRAY: \(\Theta=\{0,e_1,2e_1,e_2,2e_2,e_3,2e_3,e_1+e_2,e_1+e_3,e_2+e_3\}\), \(\xi=(1/4,1/4,1/4)+\theta/4\)  
RHO_STAR: \(1/1920\)  
LEBESGUE: uniform \(\Lambda=1280\) for all perturbations in the open balls  
MINIMAL GAPS: none
