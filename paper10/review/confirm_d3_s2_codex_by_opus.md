; the kernel equals t (for t < x) or −(1−t), so it is bounded by one. Iterating gives |f(x)| ≤ Σ_S‖∂_S f‖_{L¹(Q)} ≤ Σ_S‖∂_S f‖_{L²(Q)}, since |Q| = 1. The √8 is Cauchy–Schwarz over 8 terms. Correct.
- **(10).** ‖P‖_{H³} ≤ C max|(P−v)(p_ℓ)| ≤ C√8‖v−P‖_{H³} ≤ C|v|₃, then the triangle inequality. Correct.
- **Covering.** Correct.
  - Cube diameter √3ah < 2ah < c₀h, so cubes meeting V lie in V_{c₀h}.
  - 1/a < ρ⋆/2, so perturbed points stay in [¼−1/256, ¾+1/256]³ ⊂ Q.
  - Scaling gives exactly ℓ^{3−m}.
  - A coordinate grid has bounded overlap (at most 8-fold at the seams).
  - The chosen zeros need not be shown distinct, because Stage 1 holds for every admissible perturbation.
- **Notation.** "h-dense" should be defined as sup_{x∈V_{c₀h}} d(x, v⁻¹(0)) ≤ h, since the zeros may lie outside V_{c₀h}. Also, ℓ is used both for the side length and as the array index.
- **ε, h₀.** c₀r ≤ c₀ερ < ρ/2 gives T_{c₀r} ⊂ B(z, 5ρ/2), and r ≤ ε < h₀. Correct. h₀ should be given explicitly (e.g. √3ah₀ < 1). Only radius 5ρ/2 of the 8ρ in (1) is used.
- **(11).** Correct; the case m = 3 is (5).

**(3) Commutators**
- **(13)** is the Leibniz rule.
- **(14).** D^β(η²) = 2ηD^βη + Σ_{0≠γ<β} C(β,γ)D^γη D^{β−γ}η. The γ ∈ {0, β} terms produce 2ηR_α. For |β| = 1 the inner sum is empty, so S_α starts at |β| = 2. Correct.
- **(16).** 𝓔(ηu) and 𝓑(u, η²u) both contain Σa_α∫(η²(D^αu)² + 2ηD^αu R_α). These cancel exactly, leaving Σa_α∫(R_α² − D^αu S_α).
  - All supports lie in T̄, and ∂T has measure zero.
  - Extension to H³ is immediate by the weak Leibniz rule with smooth η.

**(4) Minimality (17)**
- η(z) = χ(0) = 0 and u = 0 on X∖{z}, so η²u ∈ H³ vanishes on all of X. Point evaluation is continuous by (9).
- t ↦ 𝓔(u) + 2t𝓑(u, η²u) + t²𝓔(η²u) is minimised at t = 0, so 𝓑 = 0. Correct.
- z ∈ X matters only because the single nonzero constraint sits where η vanishes. Neither the fill (1) nor ρ ≤ 1 is used here.
- The text asserts the vanishing without citing η(z) = 0; it should add that half-line.

**(5) From (16) to (2)**
- **Powers in (15).** For |α| = m, ρ^{−b}r^{3−m+b} = r^{3−m}δ^b. This is ≤ r^{3−m}δ for b ≥ 1 and ≤ r^{3−m}δ² for b ≥ 2, since δ ≤ ε < 1.
- **Cauchy–Schwarz.** a_α(‖R_α‖² + ‖D^αu‖_{L²(T)}‖S_α‖) ≤ C a_α r^{6−2|α|} δ² 𝓔(u).
- **The factor (κ²r²+3)³.** Summing by order gives κ⁶r⁶ + 9κ⁴r⁴ + 27κ²r² + 27 = (κ²r²+3)³, because Σ_{|α|=j} j!/α! = 3^j. Correct.
- **Constant.** With r < 1, C_κ = C(κ²+3)³, where C depends only on χ and Stage 1. So q = 2.

**Non-blocking edits**
1. Delete the undefined ρ_k, r_k and n, and the "v6" / "updated Stage 1" references.
2. State T³ = ℝ³/2πℤ³ and the v̂ convention; both (3) and "2ρ < π" depend on them.
3. Restate Stage 1. Add one sentence identifying 𝓔 with the Matérn-3/2 RKHS norm and u with its Lagrange function.
4. Replace "Consequently" before (5), and cite η(z) = 0 in (17).
5. The proof actually gives the local form 𝓔(ηu) ≤ C_κ δ² |u|²_{3,T_{c₀r}}. Stage 3 should cite that form if it iterates.

IDENTITY: PROVED
KERNEL_BOUNDS: PROVED (as the coefficient bounds (4)–(5); no pointwise kernel estimates are proved or needed)
CUTOFF_ENERGY: PROVED, q = 2
OVERALL: YES
