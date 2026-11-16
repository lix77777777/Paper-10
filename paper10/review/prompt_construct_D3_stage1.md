You are writing a short, self-contained lemma for an ICML/COLT appendix, not a full paper. Do NOT browse the web. Do NOT use tools. Do not invent citations. Write the lemma in full, with a complete proof.

CONTEXT. A confirmed d=2 upper bound (PROOF_D2_UPPER_v6.md) uses a P_2-unisolvent 6-point array on the unit square to get a local zeros estimate. The 2D construction, quoted for analogy only, is:

  Take a P_2-unisolvent array ξ_1,…,ξ_6 in the central half [1/4,3/4]^2 of the unit square, given explicitly by the translate-dilate ξ_ℓ=(1/4,1/4)+(1/4) θ_ℓ of the integer nodes θ_ℓ ∈ {(0,0),(1,0),(2,0),(0,1),(1,1),(0,2)}. The minimum separation of these six nodes is 1/4, so half that separation is 1/8. By continuity of the Vandermonde determinant there is ρ_⋆>0 such that any ξ'_ℓ ∈ B(ξ_ℓ,ρ_⋆) remains unisolvent with Lebesgue constant at most a fixed Λ. Shrink this ρ_⋆ if needed so that it is also strictly smaller than 1/8, so the open balls B(ξ_ℓ,ρ_⋆) are pairwise disjoint and the selected zeros will be distinct.

TASK (Stage 1 only). Produce the three-dimensional analogue needed for a prospective H^3(T^3) localisation lemma. Let P_2(R^3) be the 10-dimensional space of real polynomials of total degree at most 2, with the monomial basis
  {1, x, y, z, x^2, y^2, z^2, xy, xz, yz}.
Construct an explicit 10-point array in a compact subset of the open unit cube (0,1)^3, and prove the following.

LEMMA (to be proved as written, up to inessential tightening of constants). There exist an explicit 10-point array ξ_1,…,ξ_10 in a closed cube Q_0 ⊂ (0,1)^3 (give the coordinates, or an explicit translate-dilate of integer / barycentric nodes), a radius ρ_⋆>0, and a finite Lebesgue constant Λ, such that:
(i) the array is P_2-unisolvent (the 10×10 Vandermonde matrix in the monomial basis is invertible; equivalently, the only p∈P_2 vanishing at all ten points is p≡0);
(ii) the open balls B(ξ_ℓ,ρ_⋆) are pairwise disjoint and contained in (0,1)^3;
(iii) every perturbed array with ξ'_ℓ ∈ B(ξ_ℓ,ρ_⋆) remains P_2-unisolvent, with Lebesgue constant at most Λ (the operator that reconstructs p∈P_2 from its ten values is bounded uniformly for all such perturbations, from ℓ^∞ on the values to L^∞ on the unit cube, or equivalently to any fixed finite-dimensional norm on P_2).

Record the minimum separation of the unperturbed array and the half-separation, and make ρ_⋆ strictly smaller than the half-separation.

REQUIREMENTS.
- The unisolvence proof must be self-contained. You may use barycentric coordinates on a tetrahedron, a leading-principal-minor / elimination argument, or an explicit nonzero determinant. Do not merely cite a finite-element handbook.
- Give explicit coordinates (or explicit nodes plus an explicit translate-dilate, as in the 2D case).
- Do not prove the H^3 Poincaré / cutoff identity, and do not prove a median bound. This file is only the unisolvence lemma.
- Notation: use ρ_⋆ for the unisolvence radius; do not overload it with other radii.
- Write ≤ 1500 words. Start with a 5-line executive summary of the array and the proof idea. Then the lemma, then the proof. End with exactly:

UNISOLVENCE: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
ARRAY: list the ten points (or the node set and the translate-dilate)
RHO_STAR: a strictly positive number, or an explicit positive lower bound, or "existence only"
LEBESGUE: uniform Λ for all perturbations in the open balls, or not
MINIMAL GAPS: list only.

Begin now.
