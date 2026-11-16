1. **Mathematics:** I checked every display from (1) to (35) and found no error and no missing estimate. Median(R_n) ≤ C_κ log n is established for all n ≥ 2.
2. **Sampling inequality (3):** The node placement, the separation of 1/4, ρ_⋆ < 1/8, Q ⊂ V_{c₀h}, zeros landing inside Q, the scaling exponents and the order of constants are all correct.
3. **Localization:** (15) is an exact identity and q_η ≤ C/ρ_k. The core term is O((r_k/ρ_k)³), and one η gives both (23) and (24). No |η(x)²−η(y)²| estimate appears.
4. **Competitors and median:** The competitors, the 3/2-moment bound (32)–(33), the event G, the Markov/median step and the n < 6 case are correct.
5. **What fails as written is notation only:** ℓ is both a node index and an undefined side length. v is both the function and the lattice nodes. s_{ib} is wrongly called "third-nearest".

---

### 1. Sampling inequality (3)

- **Placement and separation:** The nodes are (¼,¼), (½,¼), (¾,¼), (¼,½), (½,½) and (¼,¾). All lie in [¼,¾]². The minimum separation is ¼ (diagonal pairs are √2/4 apart).
- **Unisolvence:** A quadratic vanishing on the six nodes has three zeros on y = ¼, so it equals (y−¼)λ with λ linear. Then λ vanishes at three non-collinear nodes, so λ ≡ 0.
- **Disjointness and zeros inside Q:** Since ρ_⋆ < 1/8, the six balls are pairwise disjoint. In unit coordinates each selected zero lies within 1/a_cov ≤ ρ_⋆ < 1/8 of its node ξ_ℓ, so it lies in [1/8, 7/8]² ⊂ Q.
- **Containment, scaling and summation:** √2·a_cov h ≤ 2a_cov h = c₀h gives Q ⊂ V_{c₀h}. At side a_cov h, the exponents 3 and 2m−2 give h^{5−2m}. Bounded overlap of the sets Q×Q closes the sum.
- **Order of constants:** ρ_⋆ (with Λ) → a_cov → (c₀, h₀) → ε → b_⋆ → K₀ is acyclic. a_fill is fixed independently in (5) and enters only through b_⋆ ≥ a_fill.
- **Applications:** In (11), B(z, 3ρ_j + c₀r_j) ⊂ B(z, 8ρ_j). In (13), c₀r_j < ρ_j/2. Both cases of (25) are correct.
- **Non-blocking nit:** "a_cov ≥ max(4, 1/ρ_⋆)" allows a zero at distance exactly ρ_⋆. Read B(ξ_ℓ, ρ_⋆) as a closed ball; the continuity argument permits this.

### 2. Localization

- **(1):** The constant (½)/Γ(½) = 1/(2√π) is correct.
- **(15):** Both sides of the scalar identity equal μ²s² + ν²t² − st(μ²+ν²). Orthogonality gives 𝓑(w, η²w) = 𝓑(w, Ξ₂), so (15) holds exactly. The remainder is absolutely integrable, since |w(x)w(y)| ≤ ½(w(x)² + w(y)²) and q_η is bounded.
- **(17)–(18):** The near-diagonal part is Cρ_k⁻²∫₀^{ρ_k} dt = C/ρ_k, which is O(1/ρ_k) as required. The far part is C∫_{ρ_k}^D t⁻² dt ≤ C/ρ_k. (18) is correct.
- **(19):** It uses (12) at j = k−1 ≥ K−1, which is exactly why (9) starts at K−1.
- **Core term, (20)–(22):** η = 0 on supp ζ, so the weight becomes η(x)². In (20), y ↦ W_κ(x−y)ζ(y) is smooth because x and supp ζ are at distance ≥ ρ_k/4. In (21), κ²W is absorbed using ρ_k ≤ D. The j = k term of (22) gives (r_k/ρ_k)³.
- **(14) and (24):** The L² and H¹ bounds come from (11) at j = k, and interpolation gives r_k/ρ_k. Commutators are written Ξ_t throughout. (24) uses the same η through Ξ₁.
- **(26):** η_{j−3} = 1 on U_j, because 2ρ_{j−3} = ρ_j/4 < ρ_j/2. Also (j+M)^{5/2}(j−3+M)^{1/2} ≤ (j+M)³.
- **No absolute-value cutoff:** No such bound occurs; the only mention is the disclaimer.
- **Nit:** The sentence after (9) uses 𝒜_j and U_j before they are defined.

### 3. Competitors, expectation, median

- **(27):** t_i ≥ 2h_i uses both h_i < L/8 and d_i ≥ 4h_i. supp g ⊂ B(X_i, t_i) with t_i < d_i.
- **(29):** nL² = 1.
- **(30):** n³L⁶ = 1. Given X_i, X_b, X_c, the n−3 ≥ n/2 retained points are i.i.d. uniform.
- **(32):** The layer-cake formula is exact because t_{ib} ≤ L, and L^{−3/2} = nL^{1/2} = n^{3/4}.
- **(33):** Hölder with exponents (3, 3/2) gives (n^{3/4})^{2/3} = n^{1/2}. No independence is used.
- **(34):** t_{ib} = t_i when b is the nearest neighbour. The bound is n²·n^{−5/2}·n^{1/2}·log(√n/8δ) ≤ C log n.
- **(28):** (n²/2)·πδ²/(4π²n²) = δ²/(8π).
- **Median:** Markov gives 1/8 + 1/4 < 1/2. For n < 6, the median of an almost surely finite variable depends only on (κ, n), and there are finitely many such n.

### 4. Notation

The collisions you asked me to check are all gone:
- there is no bare ρ;
- Δ is used only as an operator;
- the only "a" symbols are a_fill and a_cov;
- b_⋆ is distinct from the index b;
- p appears only as p_t;
- Ξ_t is distinct from ψ_i.

**Residual collisions (these fail as written):**

- **(i) ℓ and ṽ:** The proof of (3) uses ℓ as the node index ("ξ_ℓ = (¼,¼) + ¼v_ℓ"). It then writes "Scaling back, [D²ṽ]² = ℓ³[D²v]² and ‖D^mṽ‖² = ℓ^{2m−2}‖D^mv‖²". Here ℓ is an undefined side length that collides with the index, and ṽ is never defined.
- **(ii) v:** The same paragraph uses v for the function ("v ∈ H^{5/2} vanishes…") and for the "integer nodes v_ℓ".
- **(iii) s_{ib}:** The legend says "The third-nearest distance is s_{ib}". But s_{ib} = min_{j≠i,b} d(X_i, X_j), which equals d_i whenever b is the nearest neighbour. The text itself calls d_i the second-nearest distance.

**Optional, non-blocking cleanups:**
- D is both the diameter and the derivative in D^m.
- H = 𝓔(u)^{1/2} clashes with H^s, and H² is used in both roles.
- c is a generic constant and also the index c in (30).
- t is the heat-kernel time, the Ξ_t index, a scalar in the identity and a radial variable.
- The legend says "competitors are ψ_i", but the competitors are the bumps and g.

None of these collisions changes any inequality. My NO below rests only on your "not as written" rule.

D2 UPPER: PROVED

LOCALIZATION / IDENTITY (15): PROVED

SAMPLING INEQUALITY (3): PROVED

COMPETITORS: PROVED

NOTATION: RESIDUAL COLLISIONS

OVERALL: NO — notation only; no mathematical change is needed. Minimal changes: (a) in the proof of (3), let x_Q be the corner of Q, define ṽ(x) := v(x_Q + a_cov h·x), and replace ℓ³ and ℓ^{2m−2} by (a_cov h)³ and (a_cov h)^{2m−2}; (b) rename the integer nodes v_ℓ (e.g. θ_ℓ); (c) relabel s_{ib} as "distance from X_i to the nearest point other than X_b (= d_i when b is the nearest neighbour)".
