You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 1 lemma below, which claims a 10-point P_2(R^3)-unisolvent array in the unit cube with a uniform Lebesgue constant under small perturbations.

This is a confirmation pass, not a construction. Judge the text as it stands. The author of this lemma is a different model; do not accept a proof merely because a construction existed, and do not patch gaps silently. Do not treat a numerical check as a substitute for the algebra.

Check every step. Priorities:
(1) Unisolvence: the Newton inversion formulae for A, B_i, C_i, D_{ij} on the integer nodes Θ, the verification that they recover the prescribed values, and the transfer p(x,y,z)=q(4x-1,4y-1,4z-1).
(2) The coefficient bounds |A|≤u, |B_i|≤4u, |C_i|≤2u, |D_{ij}|≤4u, the affine-substituted monomial coefficient bounds, and the claim ||V_0^{-1}||_∞≤64.
(3) Geometry: minimum separation 1/4, half-separation 1/8, ρ_⋆=1/1920, disjointness and containment of the open balls.
(4) The perturbation argument: the entrywise bounds on E=V'-V_0, the row-sum ||E||_∞≤15 ρ_⋆, the product 64·15·(1/1920)=1/2, the Neumann series, ||(V')^{-1}||_∞≤128, and Λ=1280 on [0,1]^3.
(5) That the lemma does not claim a d=3 median law.

Quote any failing step. Write ≤ 1000 words. Start with a 5-line executive summary. End with exactly:

UNISOLVENCE: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
RHO_STAR / LEBESGUE: same scale
ARITHMETIC: CLEAN / ERROR
OVERALL: would you accept this as a complete short lemma in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- LEMMA START -----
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
