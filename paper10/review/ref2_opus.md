**Referee report on PROOF_D1.md: a two-sided median law for ridgeless C¹ interpolants in one dimension**

**Executive summary**
1. The core cubic-spline argument (case B3) is sound. The jet identity, sharp endpoint inverse inequalities and C² matching give the lower bound; a truncated-moment Markov argument gives the upper bound. Every constant I recomputed checks out.
2. One stated number is wrong. The failure probabilities of the isolation event 𝓔_low add up to 0.432 + 1011/n, not ≤ 0.42. P(𝓔_low) > ½ still holds, but N₀ is far above 1600 as written.
3. The Matérn lower bound is right in substance. The basis it names degenerates at z = 0, and monotonicity of the constants in L is asserted rather than proved. Both have one-line fixes.
4. The (B2) upper bound rests on a moment bound (E[1·m₀²] = O(1)) that is quoted from an earlier draft and not proved here. The Case A upper bound is openly a sketch.
5. I would accept this for (B3), (B1) and the Case A lower bound after minor revision. I would not accept it as a complete proof of Theorem 1.

---

### A. Errors and gaps

**A1. Lemma 3, probability budget: the stated number is false, but the conclusion survives.**
The text says: "Summing failure probabilities yields P(𝓔_low^c) ≤ 0.42."
- The terms that do not vanish with n are 1−e^{−1/8} = 0.1175, e^{−4} = 0.0183, 2(1−e^{−0.01}) = 0.0199 and erf(¼) = 0.2763. Their sum is **0.4320**.
- The remaining terms add (4+1+1004+2)/n = 1011/n.
- With the bounds the text actually writes (1/8, 0.02, 0.02, 0.30), the sum is 0.465.

So the union bound gives P(𝓔_low) ≥ 0.568 − 1011/n. That exceeds ½ only for n ≳ 1.5·10⁴ (≳ 2.9·10⁴ with the crude bounds). It never reaches 0.58.

Two repairs are available:
- **Use independence.** The events {1/(8n) ≤ E_{i*} ≤ 4/n}, {Ẽ_{i*±1} ≥ 0.01} and {|Δy| ≥ ½} are independent. Their joint probability is (e^{−1/8}−e^{−4})·e^{−0.02}·(1−erf ¼) ≈ 0.613, so P(𝓔_low) ≥ 0.58 for n ≳ 3·10⁴.
- **Prune the event (better).** Lemma 7 never uses E_min, E_max, ΣE⁵ or max|y_j|, provided A3(a) below is adopted. Dropping them leaves a failure probability of 0.3145 + 4/n, so P ≥ 0.68 already at n = 1600.

**A2. Lemma 5, Matérn basis (fixable).**
The text says: "e^{±κx}, xe^{±κx} … have power series in z that converge to {1,x,x²,x³}."
- This is false. As z → 0 these functions tend to {1,1,x,x}, and their Gram matrix is singular at z = 0.
- The fallback ("Hydrogen's even/odd bases") is not in this document.
- Fix: use cosh(zt), sinh(zt)/z, t·sinh(zt)/z and 3(t·cosh(zt) − sinh(zt)/z)/z². These are entire in z² with limits 1, t, t², t³. Then G(z) tends to the Hilbert Gram matrix, and C_i(z)² = v_iᵀ G⁻¹ v_i is continuous.
- Lemma 4 needs the same normalisation of its odd pair.
- Lemma 4 proves the identity only for small z, not "for every solution".

**A3. Lemma 6 (fixable).**
- (a) "The inverse inequalities worsen as the length decreases" is trivial for polynomials. For Matérn it is unproved, because C_i depends on the length through z. Fix: apply Lemma 5 on the sub-interval of length exactly L next to the node. The restricted function stays in the same ODE solution space, and its L² norm can only drop. This makes Lemma 7's "κL → 0" sufficient as stated.
- (b) The hypothesis "four-dimensional space" excludes the degree-4 case (B1)/(B2), which the lemma itself invokes.
- (c) In Case A, C′ must include the coefficients |A(κh)| and |B(κh)| from Lemma 4. Also, "κL ≤ z₀" conflicts with the earlier definition z = κL/2.

**A4. Lemma 7, last sentence (delete it).**
The (B1)/(B2) "transfer" sentence is redundant. The direct degree-4 route is already complete, giving c = 1/(2.048·10⁹(6810 + 1680√15)) ≈ 3.7·10⁻¹⁴. The sentence also cites the wrong lemma (12 instead of 11) and, for (B2), would depend on the unproved moment bound in A6.

**A5. Lemma 10 display (cosmetic).**
"4 + (72/35π)(2π + 384πn) = 144/35 + …" drops the 4. The correct value is 284/35 + (27648/35)n. That is still ≤ 799n for every n ≥ 1, so nothing downstream changes.

**A6. Lemma 11.**
- **𝓔_up is never defined** in Lemma 3. It must also include S_n ≤ 2n, which is needed for the lower bound on Σh_i⁵.
- **The (B2) moment bound is not proved.** "Hydrogen's expansion … E[1_{𝓔_up} m₀²] ≤ M₀² = O(1)" is the crux of (B2). Cauchy–Schwarz alone (m₀² ≤ 2π‖f₀‖²) only gives a median of order n(log n)⁴. T_j is undefined in this text.
- **I believe it is provable in about half a page.** Write m₀ = Σ y_i(h_{i−1}+h_i)/2 + (1/12)Σ s_i(h_i² − h_{i−1}²). Then use that the covariance of (w_j) is banded (|j−k| ≤ 2), Lemma 8's majorant, and the same "drop to E_b ≥ 1/(8n)" step with E[E_a⁴] = 24. This gives Σ_{a≠b} 2^{−d}·O(1/n) = O(1).

**A7. Lemma 12 (a sketch, as labelled).**
- Route 1 uses p, q, α(z) and m_i, none of which is defined here.
- The claims "q + p > max(4/h, 2κ)" and "α = 12/h²·(1 + O((κh)²))" are only "checked in high precision". A numerical check on a grid proves neither an inequality for all h nor an O(·) remainder.
- There is no Matérn version of Lemma 9, and no derivation of the moment bound on w^{(A)}.
- Route 2 says the comparison holds "with probability tending to one on 𝓔_low". On 𝓔_low it holds deterministically, and 𝓔_low (probability ≈ 0.6) is the wrong event to run Markov on. Use 𝓔′ ∩ {E_max ≤ 2 log n}, which has probability ≥ ¾ − 1/n and on which κ·h_max → 0.
- Route 2 is the shorter repair. It needs three facts:
  1. The Matérn Hermite basis converges uniformly to the cubic Hermite basis as κh → 0.
  2. The slope-system coefficients are within O(z²) of the cubic ones, so the off-diagonal row sums are ≤ ρ < 1.
  3. E[(w_j^{(A)})² | X] ≤ C(h_{j−1}⁻² + h_j⁻²).

**A8. Minor issues.**
- **Cross-references:**
  - §0 cites Lemmas 8 and 11; these should be 7 and 10.
  - The Remark cites "Lemma 9"; it should be 8.
  - §1 and Lemma 7 cite "Lemma 12"; it should be 11.
- **Arithmetic slips:**
  - 1/1.536 = 125/192 = 0.65104166…, so the Remark's constant is 6.5104\overline{6}·10⁻¹³, not 6.510\overline{3}·10⁻¹³.
  - The divisor in Lemma 8 should be 4(h_{i−1}⁻¹ + h_i⁻¹), not 2(…).
- **Labelling and coupling:**
  - The spacing law requires the cyclic labelling to start at a sample point (say X₁). Starting from angle 0 makes the wrap-around gap size-biased.
  - 𝓔′ and 𝓔_low involve S_n, which is not a function of the design. State that you work on the exponential coupling, with the labels independent of the E_j.
- **Unproved claim:** the "any quantile" clause in Theorem 1. It is true with q-dependent isolation parameters; prove it or delete it.
- **External appeals:** remove all references to Hydrogen, Codex, "the first referee" and the verification scripts.

**Uniformity (your item 8).** Two "large n" thresholds are not explicit: N₀ from A1, and Case A's N₀(κ), which comes from a non-explicit z₀. Every other "large n" or O(·) is explicit and uniform on the relevant event. The Remark's o(1) is O(√(log n)/n).

---

### B. Steps I checked and believe correct
- **Lemma 1:**
  - The Fourier transform K̂₀ = 4κ³/(κ²+ξ²)², the coefficients a_k, the RKHS energy, and α = c₁/(2πc₀).
  - C² regularity, and the piecewise ODE / piecewise-quartic structure.
  - Positive definiteness via a Vandermonde argument.
- **Your item 6:** the restriction of the Matérn interpolant f_A to an adjacent interval does lie in the 4-dimensional ODE space. f_A = Σ c_j K_A(·−x_j) and (κ²−D²)²K_A = 4κ³δ, so f_A solves the ODE on each gap.
- **Lemma 2:**
  - The formula for f_α and the Poincaré bound h⁴/π⁴.
  - The constant 120 (from ‖w‖² = h⁵/120) and 720 (from ∫b = h⁵/30, ∫b″² = 4h⁵/5).
  - The factor α·h_max⁴/(√30·π).
- **Lemma 3:**
  - Each individual tail bound, and P((𝓔′)^c) ≤ ¼ for n ≥ 32.
  - The gap bounds 16π/n², π/(100n) and n²/(32π), and the threshold n ≥ 1600.
- **Lemma 4:**
  - Exact for degree ≤ 4; it fails at x⁵.
  - The odd-part reduction, the determinant 12, and A(0) = ½, B(0) = −1/12.
- **Lemma 5:** the inverse Hilbert entries 1200, 6480, 4800 and 79380. These are the sharp constants 20√3, 72√5, 40√3 and 252√5.
- **Lemma 6:**
  - The √2 factor from the two disjoint adjacent intervals.
  - h ≤ L absorbs the second-derivative term.
  - (C′)² = 960 + 240√15.
- **Lemma 7:** L³/h² = πn/(2.56·10⁸) and c ≈ 2.584·10⁻¹³.
- **Lemma 8:** the row sums are exactly ½, K_ij ≤ 2^{1−d}, and Σ_j K_ij = 2.
- **Lemma 9 and the Remark:**
  - The Beta values 1/105 and 1/140.
  - The completed square: 9/1680 + 7/1680 = 1/105.
  - The bound 1/60 ≤ 2/105.
- **Lemma 10:**
  - The bound on E[w_j² | X] and the factor 6 (1+1+2+2).
  - The dropping step, which is valid because the integrand is non-negative and E_a, E_b are independent for a ≠ b.
  - The constants 192π, Σ_{a≠b} 2^{−d} ≤ 2n, and 27648/35.
  - The thresholds 3196 = 4·799 and 6392 = 8·799, the latter giving ⅜.
- **Remark, 2×2 block:** the coupling terms are O(n√(log n)), against |Δ₁| ≥ n²/(32π).
- **Lemma 12:** g′(u) = 2·sinh u·(sinh u − u) > 0.

---

### C. Verdict
- **LOWER BOUND (B3, cubic spline): PROVED-WITH-MINOR-GAPS** (A1, A3(b), A8)
- **UPPER BOUND (B3): PROVED** (typos only)
- **CASES (B1) and (B2):**
  - (B1): **PROVED-WITH-MINOR-GAPS**
  - (B2): lower bound **PROVED-WITH-MINOR-GAPS**; upper bound **SKETCH-ONLY** (A6)
- **CASE A (Matérn) LOWER: PROVED-WITH-MINOR-GAPS** (A2, A3)
- **CASE A (Matérn) UPPER: SKETCH-ONLY** (A7)
- **OVERALL:** I would not accept this as a complete proof of Theorem 1 as stated. I would accept it, after minor revision, for (B3), (B1) and the Case A lower bound.

**Minimal changes that would make me accept it:**
1. Fix A1, either by independence or by pruning 𝓔_low, and state N₀.
2. Use the normalised analytic bases (A2) and the sub-interval restriction (A3(a)), and correct the hypotheses of Lemma 6.
3. Prove E[1_{𝓔_up} m₀²] = O(1), or drop (B2).
4. Write out Route 2 for the Case A upper bound with the three estimates above, or drop the Case A upper bound.
5. Define 𝓔_up, and fix the cross-references and the arithmetic slips.
6. Specify the labelling and the coupling, prove or delete the "any quantile" clause, and remove the external citations.
