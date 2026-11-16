1. Taking Stages 1–2 as cited, this is a complete proof of E[R_n] ≤ C_κ and Median(R_n) ≤ C_κ for n ≥ 6. I found no mathematical gap.
2. Fill (1)–(2): every constant checks out. Each conditional moment of M is taken over a fixed set of at most three indices after expansion, never after selecting a nearest neighbour.
3. Localisation (3) holds with p = 8/3. Stage 2 is used at the original threshold r_k ≤ ρ⋆ρ_k/4 on the full shell Σ_k with ρ_k < 1, with (V) relative to X\{X_i} and (O) relative to X.
4. The competitor energies and the Class I–III expectations are correct: nL³ = n³L⁹ = n^{7/3}L⁷ = 1. No isolation event is used, and the Class III integral runs over (0, L/8) with no logarithm.
5. Tonelli gives the mean, and Markov bounds every median, not only the lower one. My suggestions are editorial only; none is required.

### 1. Fill parameter

- **Grid.** The mesh δ = 2π/⌈2π/L⌉ lies in [L/2, L], and every point is within √3δ/2 < L of the grid. The count C(1+2^k)³ ≤ C·8^k still holds when the ball wraps: lift to a Euclidean box, whose projection onto the torus is onto.
- **Empty ball.** The step d(g,Z) > h − L ≥ h/2 needs a(k+m)^{1/3} ≥ 2. This holds because a ≥ 2 and m ≥ 1.
- **Ball volume.** h/2 ≤ π√3/2 < π, the injectivity radius, so the ball has Euclidean volume. Its share of the torus is (πh³/6)/(8π³) = h³/(48π²). With N ≥ n/2 and h³ = a³(k+m)/n, the exponent a³(k+m)/(96π²) is correct.
- **Union bound.** Σ_k C·8^k·8^{−(k+m)}·e^{−(k+m)} ≤ Ce^{−m}. P(M > m) ≤ P(m fails) follows from minimality alone; no monotonicity is needed. M exists once aLm^{1/3} > D_T, since Z is non-empty. (2) follows.
- **Conditioning (the point you asked me to attack).** Take a fixed index set S containing i, with |S| ≤ 3. Given (X_s) for s in S, the other n − |S| ≥ n/2 points are i.i.d. uniform and independent of z = X_i, so (1)–(2) apply. That is all the proof uses:
  - Class I: S = {i}.
  - Class II: S = {i, b, b′}, where b, b′ are summation indices after expanding over ordered triples.
  - Class III: a fixed ordered pair.

  (3) holds deterministically for any background Z ⊂ X\{X_i}. So on the event {b = nn(i), b′ = second-nn(i)}, the data-dependent M equals the fixed-triple M, and the conditional moment is taken only after the nearest-neighbour indicators are dropped. **No remainder is claimed to be i.i.d. uniform after a data-dependent exclusion.** The sentence after (2) ("any excluded sample locations") should say "any fixed set of at most three indices". That is a wording fix, not a gap.

### 2. Localisation (3), p = 8/3

- **(4).** Since 2π/(Ar) > 32π, ℓ ∈ [Ar, 2Ar]. Cube diameter √3ℓ ≤ c_0r, so every cube meeting V lies in V_{c_0r}. Also r ≤ ρ⋆ℓ, the zeros stay inside the cube because ρ⋆ℓ < ℓ/4, and ℓ < 1/8 gives Euclidean charts. This matches Lemma 4 as cited: zeros within ρ⋆ℓ of the ten scaled nodes, inside the cube.
- **(5).** The ratio of successive terms is at most 2^{1/3}/2 < 1. At j = K the value is at most C·a·(K_0+1)^{1/3}·2^{−K_0}·(2+M)^{−5/3}, which is small uniformly in M. K + M ≤ CM because M ≥ 1.
- **Inner ball.** c_0r ≤ c_0εR ≤ R/4. (1) at k = K+3 fills B̄(z,8R) ⊃ B̄(z,2R). The branch r ≥ r_0 uses ‖u‖² ≤ κ^{−6}E(u). Then r⁶ ≤ CL⁶M². On the cube containing X_i, only zeros from Z are used, which is legitimate.
- **Annuli.** r_j ≤ εD_T ≤ r_0/2 and (A_j)_{ρ_j/4} ⊂ U_j; (1) at k = j supplies the fill. If r_{K+3} ≥ r_0, then ρ_{K+3} ≥ r_0/ε ≥ 2D_T and every annulus is empty, so the case split is consistent.
- **Cutoff at k = j − 3 ≥ K.**
  - r_k ≤ ερ_k ≤ ρ⋆ρ_k/4, which is the original threshold.
  - Σ_k, and even its r_k-neighbourhood, lies in B̄(z, 8ρ_k).
  - ρ_k < π√3/8 < 1 and 5ρ_k/2 < π, so the shell does not wrap.
  - (V): ψ_i = 0 on X\{X_i}. (O): orthogonality is relative to X.
  - (F) for X\{X_i} follows from Z by monotonicity of fill.
  - (F) is not weakened anywhere.
- **η_k ≡ 1 on U_j.** This is robust: U_j starts at ρ_j/2 = 4ρ_k, beyond Σ_k's outer radius 5ρ_k/2. Lemma 1 then gives ‖D³u‖²_{U_j} ≤ E(η_k u).
- **Arithmetic.**
  - r_j⁶(r_k/ρ_k)² = a⁸L⁶(j+M)²(j−3+M)^{2/3}·4^{3−j} ≤ CL⁶·4^{−j}(j+M)^{8/3}.
  - Summing over j gives at most CM^{8/3}.
  - {d < ρ_{K+3}} ∪ ⋃_{j≥K+3} A_j = T³ up to null sets. So (3) holds with p = 8/3.

### 3. Competitors

- (9) is exact scaling, and t ≤ 1 gives t^{3−2m} ≤ t^{−3}.
- (10): after rescaling, g = φ(ξ)(1 − (t/h)e·ξ), whose derivatives are at most C(1 + t/h). With t ≥ 2h, t^{−3}(1 + t²/h²) ≤ 2h^{−2}t^{−1}. The values at the two points are 1 and 0.
- **Admissibility.**
  - Class I: other points are at distance ≥ L/8 > L/16.
  - Class II: other points are at distance ≥ h_i > h_i/2.
  - Class III: points other than the nearest neighbour are at distance ≥ d_i ≥ 2t_i > t_i. Also t_i ≥ 2h_i, because h_i < L/8 and d_i ≥ 4h_i.
  - All radii are at most L ≤ 6^{−1/3} < 1.
- Minimality follows from (O).

### 4. Expectations

- **Class I.** C·nL⁶L^{−3} = C.
- **Class II.** The retained indicator {h < L/8, d(X_i, X_{b′}) < 4h} is measurable in (X_i, X_b, X_{b′}). The density 4πh²/(2π)³ is exact for h < π. The total is n³L⁶∫_0^{L/8} h² dh = c·n³L⁹.
- **Class III.**
  - For t < L, t_ib < t exactly when s_ib < 2t, so the probability is at most Cnt³.
  - The layer-cake identity is correct, and E[t_ib^{−2} | ·] ≤ n^{2/3} + CnL.
  - M_ib and t_ib depend on the same background. Cauchy–Schwarz with E[M^{16/3} | ·] ≤ C correctly avoids any independence claim.
  - All terms are nonnegative, so dropping {b = nn(i)} and {d_i ≥ 4h_i} is legitimate.
  - ∫_0^{L/8} h^{−2}h² dh = L/8, and n²·L⁶·n^{1/3}·L = 1.
- The three classes partition the indices almost surely.

### 5. Mean and median

The cardinal expansion and E_y[R_n | X] = (2π)^{−3}Σ‖ψ_i‖² are correct: the points are a.s. distinct and the periodised kernel has strictly positive Fourier coefficients. Tonelli then gives the mean bound.

For the median, set c = 2(2π)^{−3}A_κ, so E[R_n] ≤ c/2. This forces P(R_n > c) < 1/2 strictly: if it were at least 1/2, then E[(R_n − c)·1{R_n > c}] > 0 would push the mean above c/2. Hence every median is ≤ c, not only the lower one.

### Editorial suggestions (not gaps)

- (a) Use "fixed index set" wording after (2). In Class II, introduce the triple sum before naming the background.
- (b) Define "Z fills W at radius r" as sup_{x∈W} d(x, Z) ≤ r.
- (c) Restate Lemma 1, Lemma 4 and the shape of η inline.
- (d) Equation (12) is missing. In Class III, "isolation restrictions" should read "the condition d_i ≥ 4h_i".
- (e) Add the one-line strictness remark for the median.

FILL: PROVED
LOCALISATION: PROVED, p = 8/3
COMPETITORS: PROVED
MEDIAN: PROVED
OVERALL: YES
