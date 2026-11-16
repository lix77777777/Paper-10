1. I checked (1)–(35) line by line and found no mathematical error. The exponents, identity (15), the core/non-core split, (27), (29)–(34) and the median step are all correct.
2. The localization lemma (8) is complete. (15) is exact, the cutoff enters only as (η(x)−η(y))², q_η = O(1/ρ_k), the commutators are Ξ_t, and one η handles both ηw in 𝓑 and ηu in H^{5/2}.
3. The competitor and expectation argument is complete, including (32)–(33), the meaning of s_{ib}, the median step and n < 6.
4. The proof of (3) is right in substance, but as written it runs the unit-square step on v (ṽ is defined later), never states the unit-square inequality it "scales back", and defines ṽ using "a corner".
5. The collisions you listed are gone, but H, D and c each still have two meanings. Together with the slips in (3), I would not accept the text as written. Each fix is one line.

---

### 1. Sampling inequality (3)

**Verified:**
- The θ_ℓ form the degree-2 principal lattice, so the array is unisolvent: a quadratic vanishing at (0,0), (1,0), (2,0) is y times a linear factor, and the non-collinear nodes (0,1), (1,1), (0,2) force that factor to zero.
- ξ_ℓ ∈ [1/4,3/4]², the minimum separation is 1/4, and ρ_⋆ < 1/8 makes the six balls disjoint.
- Q ⊂ V_{c₀h} holds for squares meeting V, since √2·a_cov h < 2a_cov h.
- The scalings [D²ṽ]² = ℓ_Q³[D²v]² and ‖D^mṽ‖² = ℓ_Q^{2m−2}‖D^mv‖² are correct and give ℓ_Q^{5−2m}.
- The order ρ_⋆ → a_cov → (c₀,h₀) → ε → b_⋆ → K₀ is acyclic. a_fill is a separate starting constant that must come before b_⋆; this is harmless.

**Failing as written:**
- "produces a quadratic polynomial P such that ‖v−P‖_{H^{5/2}} is bounded by [D²v]_{H^{1/2}}". On the unit square this must be ṽ, which is only introduced three sentences later.
- "Thus ‖P‖_{L^∞(Q)} is bounded by the values of v−P at those zeros, where v=0." This is followed directly by "Scaling back, … give precisely …". The unit-square inequality ‖D^mṽ‖_{L²([0,1]²)} ≤ ‖D^m(ṽ−P)‖ + ‖D^mP‖ ≤ C[D²ṽ]_{H^{1/2}([0,1]²)} (using Λ and norm equivalence on 𝒫₂) is never stated, yet it is exactly what gets scaled back.
- "let x_Q be a corner of Q, and define … ṽ(x):=v(x_Q+ℓ_Q x) on the unit square". Only the lower-left corner of an axis-parallel chart square makes this map [0,1]² onto Q.
- a_cov = 1/ρ_⋆ is allowed. Then h-density only gives a zero at rescaled distance ≤ ρ_⋆, which can lie outside an open B(ξ_ℓ,ρ_⋆). Require a_cov > 1/ρ_⋆, or use closed balls. Also, max(4,1/ρ_⋆) = 1/ρ_⋆, so the "4" is redundant.

None of these affects whether (3) is true; each is a missing or wrong clause.

### 2. Localization lemma (8) and identity (15)

- The scalar identity holds and the κ∫η²w² terms cancel. With 0 = 𝓑(w, η²w − Ξ₂) this gives (15) exactly. All the double integrals converge absolutely (w and η²w are in H^{1/2}, and q_η ≤ C/ρ_k).
- No estimate of ∫W|η(x)²−η(y)²|dy appears anywhere. The only cutoff weight is q_η.
- (17): the near-diagonal part is ∫₀^{ρ_k} t^{−3}(t²/ρ_k²)t dt = 1/ρ_k, and the far part is ≤ C/ρ_k. (18) correctly uses d(x,y) ≥ d(x,z)/2.
- (19): the annuli k−1, k, k+1 need (12) at j ≥ K−1, which is why (9) starts at K−1. The tail is ∑2^{−3(j−k)}√((j+M)/(k+M)), which converges.
- (20)–(22): W(x−·)ζ is smooth because d(x,y) ≥ ρ_j/4. (21) absorbs the κ² term since ρ_k ≤ D. The sum is C(r_k/ρ_k)³.
- (14): the lower-order terms are absorbed using r_k ≤ ερ_k, and interpolation gives r_k/ρ_k.
- (24) reuses the same η through Ξ₁, as required.
- (9): 2^j/√(j+M) increases in j, so checking j = K−1 is enough, uniformly in M.
- (26): 2ρ_{j−3} = ρ_j/4 < ρ_j/2, so η_{j−3} ≡ 1 on U_j, and r_j⁵r_{j−3}/ρ_{j−3} ≤ CL⁵(j+M)³2^{−j}.

No gap.

### 3. Competitors, expectation, median

- (27): g(X_b) = 0, and every other point is at distance ≥ d_i ≥ 2t_i. Since t_i ≥ 2h_i, t^{−3}(1+t²/h²) ≤ Ch^{−2}t^{−1}.
- (29): nL² = 1.
- (30): ∫₀^{L/8} h^{−3}·h·h² dh ≍ L and n³L⁶ = 1. Given X_i, M_{i,J} is independent of (X_b, X_c).
- (32) is an exact layer-cake identity because t_{ib} ≤ L, and L^{−3/2} = nL^{1/2} = n^{3/4}.
- (33): Hölder with exponents (3, 3/2) gives n^{1/2} without using independence.
- s_{ib} is the distance to the nearest sample other than X_b, and equals d_i when b is the nearest neighbour.
- (34): for b the nearest neighbour, 1_G ≤ 1{d(X_i,X_b) ≥ δ/n}, which is a function of (X_i, X_b). Then n²·n^{−5/2}·n^{1/2}·log(√n/8δ) ≤ C log n.
- Markov gives 1/8 + 1/4 < 1/2, which bounds every median. The cases n < 6 are fine because R_n is almost surely finite and its law depends only on (n, κ).

No gap.

### 4. Notation

**Resolved:**
- There is no bare ρ.
- Δ appears only as the operator.
- There is no bare a.
- p is not used for 3/2.
- Ξ_t and ψ_i are distinct.
- The integer nodes are θ_ℓ, not v.
- s_{ib} is not called "third-nearest".
- b/b_⋆ and ℓ/ℓ_Q are decorated symbols, which is acceptable.

**Residual:**
- **H:** "Set H=𝓔(u)^{1/2}" coexists with Sobolev spaces. The display "‖Ξ_t‖_{H¹} ≤ C(r_k^{1/2}/ρ_k)H" uses both meanings at once. "H²" means 𝓔(u) in (16), (19) and (22), but a Sobolev space in "a pure H² thin-plate comparison".
- **D:** "D=π√2 its diameter" is used alongside "‖D^m v‖" and "[D²v]", so "D²" could mean a Hessian or 2π².
- **c:** "let b,c be the nearest and second-nearest indices" clashes with the generic constant c in "Ce^{−cm}", "W_κ(z) ≥ c d(z,0)^{−3}" and "d(x,y) ≥ cρ_j". This is the same problem that was just fixed for b.
- **Lesser:**
  - k is both a Fourier frequency and the dyadic index.
  - ξ is both the Fourier variable and the node symbol.
  - K_κ (the kernel) and K (the dyadic threshold) share a letter.
  - m is a lattice index, a derivative order and a tail level.
  - s and t are scalars in the identity, while s_{ib} and t_i are distances and radii.
  - t is also the heat time and the power in Ξ_t and η^t.
  - v stands for ṽ on the unit square.

D2 UPPER: PROVED-WITH-MINOR-GAPS
LOCALIZATION / IDENTITY (15): PROVED
SAMPLING INEQUALITY (3): PROVED-WITH-MINOR-GAPS
COMPETITORS: PROVED
NOTATION: RESIDUAL COLLISIONS
OVERALL: NO. Minimal changes: (i) in the proof of (3), define ℓ_Q, x_Q (lower-left corner) and ṽ first, run the unit-square step on ṽ, add the line ‖D^mṽ‖_{L²([0,1]²)} ≤ C[D²ṽ]_{H^{1/2}([0,1]²)} (triangle inequality, Λ, finite dimension of 𝒫₂), and require a_cov > 1/ρ_⋆; (ii) rename H := 𝓔(u)^{1/2}; (iii) rename the diameter D, or write ∇^m for derivatives; (iv) rename the second-nearest index c (e.g. b′); (v) give the Fourier frequency and variable, the lattice index, the kernel K_κ, the power in Ξ_t and the identity's scalars letters distinct from k, ξ, m, K, s, t.
