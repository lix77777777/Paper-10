# Referee report on PROOF_D1.md (revised): median law cn ≤ Median(R_n) ≤ Cn

## Executive summary

1. Case (B3) is sound, and I found no arithmetic errors. I recomputed by hand the Hilbert-inverse entries, (C′)², c ≈ 2.584·10⁻¹³, 27648/35, 284/35, 799n, 3196n, 0.3146 and 0.68.
2. There is one real error, and it is cheap to fix. The pruned event E⁰_low drops the condition S_n ≤ 2n, but the lower bound needs h₂, h_n ≥ π/(100n), which depends on it. This affects every lower bound. Adding the condition costs nothing in probability.
3. The Case A lower bound is correct in qualitative form, but the explicit N₀ is not supported. Lemma 4 bounds A and B only for "sufficiently small" κh, while the stated N₀ allows κh₁ as large as 2.
4. Lemmas 11 and 12 are correct in substance. Several of the reasons given do not establish their conclusions, although the conclusions are true. Some index bookkeeping is skipped.
5. The quantile extension is only a sketch, and some unproved material needs to be removed. Recommendation: minor revision.

---

## Defects, most serious first

**D1. E⁰_low is missing S_n ≤ 2n (Lemma 3, used in Lemma 7). Fixable at no cost.**

- **The problem.** The text defines "E⁰_low = {S_n ≥ n/2, E_{i*} ≤ 4/n, E_{i*±1} ≥ 0.01, |y_{i*+1}−y_{i*}| ≥ 1/2}" and then claims "On E⁰_low … h_n, h₂ ≥ π/(100n)". But h₂ = 2πE_{i*+1}/S_n ≥ 0.02π/S_n, so the claim requires S_n ≤ 2n, and that condition is not in the event. Without it, Lemma 6's hypothesis that both adjacent gaps are ≥ L fails, in all five cases.
- **Two false side claims.** The same sentence also asserts max|y_j| ≤ 2√(log n) and h_max ≤ 8π log n/n on E⁰_low. Neither holds there, although the main line does not use them.
- **Fix.** Require S_n ∈ [n/2, 2n]. The 4/n term is already the two-sided Chebyshev bound, so the 0.3146 + 4/n budget and P ≥ 0.68 at n ≥ 1600 are unchanged.
- **Smaller points.** "h₁ ≤ h₂ ∧ h_n for n ≥ 1600" says nothing, because h₁ = h_min by definition; what n ≥ 1600 actually gives is h₁ ≤ L. Lemma 7 is stated "on E_low" but proved on E⁰_low; make these match.

**D2. Lemma 4 is not quantitative, but Case A claims N₀ = max(1600, ⌈κπ/200⌉). Fixable.**

- **The problem.** Lemma 4 says A and B "remain bounded (say |A|≤1, |B|≤1/6) for all sufficiently small κh". Lemma 7 then says "κh ≤ 16πκ/n² is even smaller, so A, B remain in the bounded range". At the stated N₀, κ ≤ 200n/π, so κh₁ ≤ 3200/n, which equals 2 at n = 1600. No threshold that covers this range was ever proved.
- **Wrong justification.** The parenthetical "invertible for every z>0, because the denominators of Lemma 12 never vanish" does not follow. Those denominators invert the (value, slope) Hermite map. The map needed here is F ↦ (F′(−½)+F′(½), F″(½)−F″(−½)) on odd functions, which is different.
- **Repair (my own computation; please verify).** Work on [−½, ½] with κ = z and odd basis sinh(zu), u·cosh(zu). The determinant is 2z²(sinh z + z) > 0, and
  - A(z) = 2(cosh z − 1)/(z(sinh z + z)),
  - B(z) = −(sinh z − z)/(z²(sinh z + z)).
- **Consequence.** Comparing power series term by term gives 0 < A ≤ ½ and −1/12 ≤ B < 0 for every z > 0. With this, the explicit N₀ holds and C′_A is universal for z ≤ 1. If N₀ is allowed to depend on κ, as Theorem 1 permits, the qualitative argument is already enough.

**D3. Lemma 5: the conclusion is right, but the reason is wrong. Presentational.**

- The text says the basis "remains a basis, and the two-endpoint jet map is invertible at every z∈[0,1]". The jet map's invertibility plays no role.
- What the inverse inequalities actually need is that Φ₀,…,Φ₃(·; z) are linearly independent on [−1,1] for every z ∈ [0,1]. That is true: for z > 0 they span {cosh, sinh, u sinh, u cosh}, and at z = 0 they are the monomials. So the Gram matrix G(z) is continuous and positive definite, and ℓ(z)ᵀG(z)⁻¹ℓ(z) is bounded on the compact set [0,1].
- The numerical remark "the proof uses only boundedness near z=0" contradicts Lemma 7, which uses every z ≤ 1.
- "C₁(z)L^{3/2}" is not scale-invariant; this looks like a typo.

**D4. Lemma 12. Minor.**

- (a) "Their derivatives at 0 vanish" is false for sinh z cosh z + z, whose derivative at 0 is 2. Its positivity is obvious anyway.
- (b) Step 2 for z ≤ 1 rests on compactness, with C₀ never given. That is acceptable, but the text should say so.
- (c) Step 3 hides two index shifts: s_i carries the weight m³_{i−1} + m³_i, and there is a j−1 shift. As in Lemma 10, these cost at most a factor of 6. Write it out.
- (d) The closing paragraph is unproved: the "Young repair", the bound ‖ψ₂‖² ≥ m³/48000 "once |ψ_k″| ≤ … is available", and the expansions for α₁. Delete it or label it a conjecture.
- (e) Several symbols are reused for different things: α (in J_α and in α(z)), B, D and C′.

**D5. Lemma 11. Minor; the mathematics is correct.**

- It cites "Lemma 2(2)", which does not exist under that label.
- §6 promises a "similarly explicit N₀" for (B1)/(B2), but none is computed.
- The "already-charged half of Chebyshev" sentence is confusing. The clean statement is P(E_up^c) ≤ 1/8 + 1009/n.

**D6. Normalisation of ψ in Lemma 2. Minor.** "Mean-one" has to mean ∫ψ = 1. If it meant (1/2π)∫ψ = 1, both the formula for f_α and the bound C_ψ ≥ 120/Σh⁵ would change by powers of 2π.

**D7. §6 quantile extension: only a sketch.**

- It lists the thresholds to relax but leaves out E_min ≥ 1/(8n). That condition sits inside E_up ⊂ E_low and costs 1/8, and none of the listed adjustments reduces that cost. The re-budgeting has to use the corrected pruned event instead.
- For the upper bound, a gap threshold of η/n turns the factor 8n into n/η, so C(δ) grows like δ⁻².
- Cases A, B1 and B2 are not redone. The argument is routine but is not written.

**D8. Median convention. Trivial.** "P(R_n > Cn) ≤ 1/2" only controls the lower median. Strict inequality is in fact available, since P(E′^c) ≤ 0.2425 at n = 32 and the expectation bound is strict. Say so.

**D9. Material that is not proof.**

- The references to `y5x/…`, the frozen designs, the empirical medians and the quadrature checks are not part of the proof.
- The §3 Remark's 2×2 reduction is only sketched. It omits the s₃ coupling in row 2 and the λ₁Δ_n term on the right-hand side.
- Move this material to an experiments section or mark it as unproved.

---

## Steps I checked and believe correct

- **Lemma 1:**
  - K̂₀ = 4κ³/(κ²+ξ²)², obtained as −∂_κ of 2κ/(κ²+ξ²);
  - a_k and the 1/(4κ³) energy;
  - C² regularity;
  - α = c₁/(2πc₀);
  - uniqueness of the interpolant via the Vandermonde argument.
- **Lemma 2:**
  - ‖p_i‖ = h^{5/2}/(2√30) and C_ψ ≥ 120/Σh⁵;
  - the bubble function's energy is (4/5)h⁵, which gives 720;
  - the (B1) bound α²h⁸/(30π²).
- **Lemma 3:**
  - the Dirichlet representation started at a sample point;
  - the exponential race argument;
  - 1−e^{−1/8} ≤ 1/8 and 1004/n = (10!−120²)/(3600n);
  - the factorisation by independence of labels from design;
  - 0.5845 and the n ≥ 158000 threshold;
  - erf(¼) ≈ 0.2763, the total 0.31454, and 0.6829 at n = 1600.
- **Lemma 4:**
  - the identity on all five monomials;
  - the matrix [[2, 3/2], [0, 6]] with determinant 12;
  - A(0) = ½ and B(0) = −1/12.
- **Lemma 5:**
  - inverse Hilbert entries 1200 and 6480 (4×4) and 4800 and 79380 (5×5), which give 20√3, 72√5, 40√3 and 252√5;
  - the scaling in L;
  - the basis Φ is entire in (z, u) with the correct limits.
- **Lemma 6:**
  - the factor √2 is right, but it needs Cauchy–Schwarz over the two disjoint subintervals (the parenthetical alone would give 2);
  - (C′)² = 240(4+√15).
- **§3 Remark:** the Beta values 1/105 and 1/140, and the coefficients 1/240 and 1/480.
- **Lemma 7:** L³/h² = πn/(2.56·10⁸) and c ≈ 2.5842·10⁻¹³.
- **Lemma 8:**
  - f″ at both ends of each interval;
  - the normalisation of the slope system;
  - K_ij ≤ 2^{1−d(i,j)}.
- **Lemma 9:** the interval L² bound.
- **Lemma 10:**
  - restricting to the indicators {E_b ≥ 1/(8n)} and {S_n ≥ n/2} before using independence is valid;
  - the factor-6 pairing;
  - 192π and Σ2^{−d} ≤ 2n;
  - 27648/35 and 284/35;
  - the Markov step down to ½.
- **Lemma 11:**
  - |c_j| ≤ 6T_j and |β_k| ≤ (9/4)T_k/h_k;
  - Var ≤ 4Σβ_k²;
  - 3072π²/n;
  - ‖ψ‖ = O(log² n).
- **Lemma 12:**
  - the even and odd solutions, and p, q, α, β;
  - the signs in the slope system, which reduce to λ_i/2 and 12/h² in the cubic limit;
  - (q−p)/(q+p) < ½, via g′ = 2 sinh u (sinh u − u);
  - q+p > max(4/h, 2κ);
  - q+p ≤ 5/h + 10κ (the constant is 9.52 < 10);
  - α ≤ 14/h² + 13κ² (the constants are 13.2 and 12.42);
  - the even-numerator identity;
  - S ± z ≥ e^{2z}/10;
  - the κ² terms are bounded using κm_i ≤ 1, so the Markov step on E′ genuinely does not need h_max to be small.

---

## Verdict

- LOWER BOUND (B3): **PROVED-WITH-MINOR-GAPS** (D1)
- UPPER BOUND (B3): **PROVED**
- CASE (B1): lower **PROVED-WITH-MINOR-GAPS** (D1); upper **PROVED-WITH-MINOR-GAPS** (D5)
- CASE (B2): lower **PROVED-WITH-MINOR-GAPS** (D1); upper **PROVED-WITH-MINOR-GAPS** (D5)
- CASE A (Matérn) LOWER: **PROVED-WITH-MINOR-GAPS** (D1, D2, D3)
- CASE A (Matérn) UPPER: **PROVED-WITH-MINOR-GAPS** (D4)
- Quantile extension: **SKETCH-ONLY**

**OVERALL:** Not acceptable as written. I would accept it after these minimal changes:

1. Add S_n ≤ 2n to E⁰_low and correct the list of what holds on that event (D1).
2. Replace the Matérn clause of Lemma 4 with closed forms for A and B and their bounds, or drop the explicit N₀ for Case A (D2).
3. Fix the three justifications that do not support their conclusions: the Lemma 4 parenthetical, Lemma 5, and Lemma 12 (a) (D2, D3, D4a).
4. Write out the index bookkeeping in Step 3 of Lemma 12, and state that the Step 2 constant comes from compactness (D4b, D4c).
5. Delete the unproved Matérn "matching lower bound" paragraph and the §3 Remark, or mark them clearly as heuristic (D4d, D9).
6. Either prove the quantile extension with explicit thresholds using the corrected pruned event, or move it from Theorem 1 to a remark (D7).
7. Fix the ψ normalisation (D6), the median convention (D8) and the "Lemma 2(2)" cross-reference (D5), and remove all references to external files and experiments from the proof.