**Executive summary**
1. I checked every display, exponent and index range by hand. No step fails, so there is nothing to quote as failing. Median(R_n) ≤ C_κ log n is proved as written.
2. Sampling inequality (3): ρ_⋆ < 1/8 is fixed first, then a_cov > 1/ρ_⋆ (strict), then c_0 and h_0. ṽ is defined before the unit-square steps, and the scaling exponents are correct.
3. Localization: (15) is an exact identity and only squared cutoff differences appear. The core term is handled by integration by parts, and the sum over annuli gives L⁵M³.
4. Competitors and expectation: the class energies, s_{ib} and t_{ib}, excluding b′, Hölder with exponents (3, 3/2), the powers of n and the median step all check out.
5. Notation: every promise in the table holds. A few harmless overloads of local symbols remain; none affects the verdict.

**1. Sampling inequality (3)**

- **Order.** The text says "The unisolvent array and the radius ρ_⋆ are fixed first … Then choose a_cov > 1/ρ_⋆ … Set c_0 := 2a_cov, then choose h_0". After that come ε < min(h_0/D_𝕋, 1/(2c_0)), then b_⋆ ≥ a_fill, then K_0 = K_0(b_⋆, ε). a_fill and δ are chosen independently of everything else. Nothing depends on a later constant, so the order is acyclic.
- **Zeros.** The node x_Q + ℓ_Q ξ_ℓ lies in Q ⊂ V_{c_0h}, because √2·a_cov·h < c_0·h.
  - h-density gives a zero within torus distance h of that node. After rescaling, that is distance at most 1/a_cov < ρ_⋆, so the zero lies in the open ball. This is exactly where the strict inequality is needed.
  - The nodes are 1/4 apart and ρ_⋆ < 1/8, so the open balls are disjoint.
  - The six zeros are therefore distinct, lie in (1/8, 7/8)², and are unisolvent with Lebesgue constant at most Λ.
- **Unit square.** The Poincaré chain gives a quadratic P with ‖ṽ − P‖_{H^{5/2}} ≲ [D²ṽ]. Then H² ↪ C⁰ and the Lebesgue constant Λ give ‖P‖_∞ ≲ [D²ṽ]. The bound ‖D^m ṽ‖ ≤ C[D²ṽ] is stated explicitly, as required.
- **Scaling.** ‖D^m ṽ‖² = ℓ_Q^{2m−2}‖D^m v‖², and [D²ṽ]² = ℓ_Q^{4+3−4}[D²v]² = ℓ_Q³[D²v]². Together these give h^{5−2m}. The summation uses Σ_Q ∬_{Q×Q} ≤ N_ov ∬_{V_{c_0h}×V_{c_0h}}, and on each Q the Euclidean and torus distances coincide.

**2. Localization lemma and identity (15)**

- **Formula (1).** It follows from √a = (2√π)⁻¹ ∫₀^∞ (1 − e^{−at}) t^{−3/2} dt, and W_κ ≍ d^{−3} holds.
- **Identity (15).** Expanding (s−t)(μ²s − ν²t) = (μs − νt)² − st(μ−ν)² confirms the scalar identity. Inserted into (1), it gives B(w, η²w) = ‖ηw‖²_B − ½∬ W_κ w(x)w(y)(η(x)−η(y))².
  - Orthogonality, B(w, η²w) = B(w, Ξ₂), is valid because η(X_i) = 0, so η²u vanishes at all n nodes.
  - The error integrand is at most a constant times |w(x)w(y)|·d^{−1}ρ_k^{−2}, which is integrable in two dimensions.
- **No absolute-value cutoff estimate reappears.** q_η uses (η(x)−η(y))², whose near-diagonal integral is ∫₀^{ρ_k} t^{−3}(t/ρ_k)² t dt = ρ_k⁻¹. A weight |η(x)² − η(y)²| would instead give ρ_k⁻¹ ∫₀ dt/t = ∞. In the core terms η vanishes on the support of ζ, so the factor is exactly η(x)², and (20)–(21) need only bounds on W_κ away from the diagonal.
- **Exponents.**
  - (14): the geometric mean of r_k^{3/2}/ρ_k and r_k^{1/2}/ρ_k is r_k/ρ_k.
  - (19): Σ_{j≥k+2} ρ_k² r_j/ρ_j³ = (r_k/ρ_k) Σ 8^{−(j−k)} r_j/r_k, which converges.
  - (22): ρ_k⁻¹ r_k^{5/2} Σ_j ρ_j^{−2} r_j^{1/2} ≲ (r_k/ρ_k)³.
  - (23) and (24) then follow, using r_k/ρ_k ≤ ε.
- **Index ranges.**
  - (19) uses (12) at j = k−1, which is why (9) starts at K−1.
  - In (26), k = j−3 ≥ K and ρ_{j−3} = ρ_j/8 ≤ D_𝕋/8.
  - η_{j−3} = 1 on U_j, because 2ρ_{j−3} = ρ_j/4 < ρ_j/2.
  - r_j⁵·r_{j−3}/ρ_{j−3} ≲ L⁵(j+M)³2^{−j}, as claimed.
  - (25) handles both r_{K+3} ≥ h_0 and V = 𝕋².
  - B(z, ρ_{K+3}) together with the annuli 𝒜_j for j ≥ K+3 covers 𝕋², which gives (8) with M³.

**3. Competitors, expectation and median**

- **Class III competitor in (27).** Rescaling gives E(g) ≲ t_i^{−3}(1 + t_i/h_i)² ≲ h_i^{−2} t_i^{−1}, since h_i ≤ t_i ≤ 1. The support B(X_i, t_i), with t_i ≤ d_i/2, excludes every point except X_b, and the affine factor makes g vanish at X_b.
- **Class I, (29).** n·L⁵·L^{−3} = 1.
- **Class II, (30).**
  - Excluding b′ is exactly what makes the indicator 1{d(X_i, X_{b′}) < 4h} usable under the conditioning.
  - ∫₀^{L/8} h^{−3}·h·h² dh = L/8, and n³L⁶ = 1.
  - n ≥ 6 gives N ≥ n/2 after excluding three indices.
- **Class III, (32)–(34).**
  - (32): the layer-cake formula is right (it uses t_{ib} ≤ L), and L^{−3/2} = n·L^{1/2} = n^{3/4}.
  - (33): (n^{3/4})^{2/3} = n^{1/2}. The text correctly assumes no independence: M_{i,J} and t_{ib} both depend on the retained points X_J.
  - (34): when b is the nearest neighbour of X_i, s_{ib} = d_i, so t_{ib} = t_i. The indicator of G is bounded by 1{d(X_i, X_b) ≥ δ/n}, which depends only on X_i and X_b. L⁵·n^{5/2} = 1, and the log integral is at most ½ log n + log(1/(8δ)).
- **Median.** (28), (35) and Markov's inequality give P(R_n > 4C_κ log n) ≤ 1/8 + 1/4 < 1/2. For 2 ≤ n < 6 the median is finite almost surely and is absorbed into C_κ.

**4. Notation**

Every promise in the table holds:
- every H is a Sobolev space H^s; there is no bare energy-H;
- D appears only as D^m, D² or D_𝕋;
- c appears only as a generic constant, c_0 or c_κ, never as a neighbour index;
- the neighbour indices are b and b′;
- there is no bare ρ, and ρ_⋆ is distinct from every ρ_k.

Some local symbols are reused, but harmlessly and without contradicting the table:
- ξ is both the Fourier variable and the nodes ξ_ℓ;
- k is both the Fourier frequency and the dyadic index;
- t is heat time, the label in Ξ_t, and the radii t_i;
- h is both the mesh size and the nearest-neighbour distance h_i;
- ℓ is both a node index and part of ℓ_Q;
- the kernel K_κ sits next to the dyadic cutoff K.

**Optional editorial suggestions** (the verdict does not depend on them):
- State that each covering square Q meets V.
- Introduce η_k, the cutoff at scale k, before writing η_{j−3}.
- Define ⟨u, v⟩_E := B(Au, Av).
- Attach the range "j ≥ K−1, ρ_j < D_𝕋" to (13).

The standard facts — (2), the equivalence of B with the H^{1/2} norm, the Poincaré chain and Lebesgue-constant continuity — are justified in one line each, which is adequate for an appendix.

D2 UPPER: PROVED
LOCALIZATION / IDENTITY (15): PROVED
SAMPLING INEQUALITY (3): PROVED
COMPETITORS: PROVED
NOTATION: CLEAN
OVERALL: YES
