# Stage 1 draft: a 10-point \(P_2\)-unisolvent array in the unit cube

**Status (2026-11-16, 12:45 KST).** Author draft of the Stage 1 lemma only, written independently of the running Opus / Codex constructions and not yet confirmation-passed. It is not a \(d=3\) median theorem. A computational check is recorded in `y5x/d3_unisolvence_check.json`. Do not switch any paper flag on the basis of this file.

## Lemma

Let \(\mathcal P_2(\mathbb R^3)\) be the \(10\)-dimensional space of real polynomials of total degree at most \(2\). Let \(v_0=\bigl(\tfrac14,\tfrac14,\tfrac14\bigr)\), \(v_1=\bigl(\tfrac34,\tfrac14,\tfrac14\bigr)\), \(v_2=\bigl(\tfrac14,\tfrac34,\tfrac14\bigr)\), \(v_3=\bigl(\tfrac14,\tfrac14,\tfrac34\bigr)\), and let \(\xi_1,\dots,\xi_{10}\) be the principal lattice of order \(2\) on the tetrahedron with these vertices: the four vertices themselves, together with the six edge midpoints
\[
\frac{v_i+v_j}{2},\qquad 0\le i<j\le 3.
\]
These ten points lie in the closed cube \(\bigl[\tfrac14,\tfrac34\bigr]^3\subset(0,1)^3\). Their minimum separation is \(\tfrac14\), so the half-separation is \(\tfrac18\). There exist \(\rho_\star\in\bigl(0,\tfrac18\bigr)\) and a finite Lebesgue constant \(\Lambda\) such that:

(i) the array is \(\mathcal P_2\)-unisolvent;

(ii) the open balls \(B(\xi_\ell,\rho_\star)\) are pairwise disjoint and contained in \(\bigl(\tfrac18,\tfrac78\bigr)^3\subset(0,1)^3\);

(iii) every perturbed array with \(\xi'_\ell\in B(\xi_\ell,\rho_\star)\) remains \(\mathcal P_2\)-unisolvent, with Lebesgue constant at most \(\Lambda\) (the map from the ten values to \(\|\cdot\|_{L^\infty([0,1]^3)}\) on \(\mathcal P_2\) is uniformly bounded).

## Proof

The three edge vectors from \(v_0\) are \(\tfrac12 e_1\), \(\tfrac12 e_2\), \(\tfrac12 e_3\), so the four vertices are affinely independent and furnish barycentric coordinates \(\lambda_0,\lambda_1,\lambda_2,\lambda_3\) on \(\mathbb R^3\), uniquely determined by \(x=\sum_{i=0}^3\lambda_i v_i\) and \(\sum_i\lambda_i=1\). The ten listed points are exactly the principal lattice of order \(2\): the points whose barycentric coordinates are of the form \(a/2\) with \(a\in\{0,1,2\}^4\) and \(\sum a_i=2\).

The ten functions \(\{\lambda_i^2\}_{0\le i\le 3}\) and \(\{\lambda_i\lambda_j\}_{0\le i<j\le 3}\) lie in \(\mathcal P_2\) and are ten in number. We claim they form a basis, which will follow once it is shown that a linear combination vanishing at the ten nodes is identically zero (hence the ten functions are linearly independent, and therefore a basis of the ten-dimensional space \(\mathcal P_2\)). Write
\[
p=\sum_{i=0}^3\alpha_i\lambda_i^2+\sum_{0\le i<j\le 3}\beta_{ij}\lambda_i\lambda_j.
\]
At the vertex \(v_k\) one has \(\lambda_i(v_k)=\delta_{ik}\), so \(p(v_k)=\alpha_k\). At the midpoint \(m_{ij}=(v_i+v_j)/2\) one has \(\lambda_i=\lambda_j=\tfrac12\) and the other barycentric coordinates vanish, so
\[
p(m_{ij})=\frac{\alpha_i}{4}+\frac{\alpha_j}{4}+\frac{\beta_{ij}}{4}.
\]
If \(p\) vanishes at all ten nodes, then \(\alpha_k=0\) for every \(k\), and then \(\beta_{ij}=4p(m_{ij})=0\). Thus \(p\equiv 0\). In particular the unperturbed array is unisolvent, which is (i).

The minimum pairwise distance among the ten points is \(\tfrac14\): each edge of the tetrahedron has length \(\tfrac12\), so a vertex and the midpoint of an incident edge are at distance \(\tfrac14\), and a direct check of the remaining pairs (opposite midpoints, etc.) gives distances \(\tfrac14\), \(\tfrac12\), or \(\tfrac{\sqrt2}{4}>\tfrac14\). Hence any \(\rho_\star<\tfrac18\) makes the open balls \(B(\xi_\ell,\rho_\star)\) pairwise disjoint. The unperturbed points lie in \(\bigl[\tfrac14,\tfrac34\bigr]^3\), whose distance to the complement of \((0,1)^3\) is \(\tfrac14>\tfrac18\), so those balls are contained in \(\bigl(\tfrac18,\tfrac78\bigr)^3\). This is (ii), once \(\rho_\star\) is chosen as in the next paragraph.

Let \(V(\xi)\) be the \(10\times 10\) Vandermonde matrix of the array in the monomial basis \(\{1,x,y,z,x^2,y^2,z^2,xy,xz,yz\}\). By (i), \(\det V(\xi)\ne 0\). The determinant is a polynomial in the thirty coordinates of the ten points, hence continuous. There is therefore a neighbourhood of the unperturbed array on which \(\det V\ne 0\). Choose \(\rho_\star\in\bigl(0,\tfrac18\bigr)\) small enough that every array with \(\xi'_\ell\in \overline{B(\xi_\ell,\rho_\star)}\) lies in that neighbourhood. The set of such arrays is compact, so \(|\det V|\) attains a positive minimum and \(\|V^{-1}\|\) attains a finite maximum. The Lebesgue constant (values in \(\ell^\infty\) to \(L^\infty([0,1]^3)\), or to any fixed norm on the finite-dimensional space \(\mathcal P_2\)) is therefore uniformly bounded, which is (iii). \(\square\)

## Computational check (not part of the proof)

On the unperturbed array, the monomial Vandermonde matrix has \(2\)-norm condition number \(\approx 271.5\) and smallest singular value \(\approx 1.46\cdot 10^{-2}\) (`y5x/d3_unisolvence_check.json`). An \(800\)-draw uniform-in-ball perturbation probe at radii \(1/16\), \(1/12\), \(1/10\), and \(1/8-10^{-6}\) found no singular matrix (minimum singular value at least \(3\cdot 10^{-5}\)). A \(21^3\) grid bound on the unperturbed Lebesgue constant on \([0,1]^3\) was \(127\). These figures support existence of a comfortable \(\rho_\star\), but the proof above uses only continuity and compactness and does not rely on them.

