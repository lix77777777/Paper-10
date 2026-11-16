# Comparison of d=1 median-R ≍ n proof routes (2026-11-16 KST)

Three writeups were produced against the same frozen target in `review/proof_prompt.md`. This note is a first-pass comparison, not an acceptance of any "PROVED" claim.

## Status of the three jobs

- Hydrogen (`review/proof_hydrogen.md`, finished 04:54 KST, exit 0): full two-sided median law for (A) and all three conventions of (B). Self-verdict: LOWER PROVED, UPPER PROVED. ~6.5k words, explicit constants (very small, e.g. 6×10^{-13} n).
- Codex (`review/proof_codex.md`, finished ~04:53 KST): in-probability two-sided law P(c_ε n ≤ R_n ≤ C_ε n)≥1-ε, hence the median law, for (A) and (B). Self-verdict: LOWER PROVED, UPPER PROVED. Shorter, existence constants only.
- Opus (`review/proof_opus.jsonl`): still thinking at the time of this note (stream-json, only thinking-token events so far).
- Local sketch (`review/proof_sketch_local.md`): gap-labelled route plus exact-arithmetic checks; does **not** claim a theorem.
- A hostile grokx (grok-4.7, high) referee of Hydrogen is running (`review/ref_hydrogen_grokx.md`).

## Where the two finished proofs agree (and I checked)

1. Both start from the variational characterisation: Matérn ν=3/2 interpolants are C² exponential splines for (κ²-D²)²; kernel (B) is a periodic cubic (or degree ≤4) spline after a constant-mode reduction.
2. Both use the standard circular-spacing representation h = 2π E / Σ E, with E_i iid Exp(1), and the memoryless fact that the argmin, the minimum (Exp(n)), and the residual exponentials are independent. This is a standard fact; both write a density factorisation.
3. Both get the lower bound on an isolation event of probability bounded away from 1/2: h_min ≲ 1/n², adjacent gaps ≳ 1/n, |Δy| ≳ const, max |y| ≲ √log n.
4. Both get the upper bound from a nodal-slope tridiagonal system with geometrically decaying inverse (diagonal dominance / Neumann series) plus a truncated moment of the 1/h² tail (P(E < u)≤u makes E[1/E² 1_{E≥δ/n}] finite).
5. Both treat the constant Fourier mode in (B) as a rank-one correction controlled by max-gap / Σ h_i^5.

I checked, by hand, the following pieces and believe they are correct in both writeups, up to minor wording:

- Hydrogen Lemma 3, Case (B3): the slope system matches the standard periodic cubic-spline equation; F has row sum *exactly* 1/2 (not strictly less, contrary to the introduction). ||F||_∞=1/2 still gives ||(I+F)^{-1}||_∞≤2 and K_{i,j}≤2^{1-d(i,j)}.
- Hydrogen Lemma 4: completing the square, ∫B² ≥ h² s_i²/240 independently of s_{i+1}; then (1/2)B²-A² ≤ (A+B)² yields the 1/480 lower bound.
- Hydrogen Lemma 6 and the numerical budget P(E_low)≥0.58 (loose but has slack).
- Hydrogen §5 (B3) upper bound: the comparison E[1_{E'} h_a³/h_b²]≤192π uses independence of (E_a,E_b) after *dropping* the remaining coordinates from the indicator and replacing S_n by n/2 on {S_n≥n/2}; this is a valid upper bound, not an equality. Σ_{a≠b} 2^{-d}≤2n is correct. Markov then gives Median ≤ 3196 n for n≥32.
- Codex identity (2) for degree ≤4 polynomials: f(b)-f(a)=(h/2)(s_a+s_b)-(h²/12)(q_b-q_a). True for 1,x,x²,x³,x⁴ (and hence all such polynomials).
- Codex scaling (4) and the deduction of (1): |Δy|≤C h L^{-3/2}||f||_2 on the isolation event, hence ||f||₂² ≥ c |Δy|² L³/h². This is the cleanest lower-bound engine of the two, and it does not require solving a 2×2 close-pair system.
- Codex tail argument (9)–(10): if P(Z_j>t)≤C t^{-1/2} uniformly, truncation at M n² plus Markov yields P(Σ Z_j > M n²)≤C'/√M. The *proof* that the tail is uniform is thinner than Hydrogen’s truncated-expectation calculation.

## Where they differ

- **Lower bound engine.** Hydrogen solves the 2×2 block of (I+F)s=w at the close pair, gets s_2=Δ_1(1+o(1)), then applies the 1/480 cubic (or Matérn ψ) integral on the adjacent interval. Codex never computes the slope: C² matching plus a trace inverse inequality on the adjacent interval already converts a large Δy into a large L² mass. The two arguments are complementary; if either has a hole, the other may still stand.
- **Matérn transfer.** Hydrogen writes explicit p,q,α,β formulas and expands them as h→0 (this is the heaviest algebra, and the most likely place for a slip). Codex argues that the Matérn fundamental system, after rescaling, converges to the cubic basis, so Gram matrices and stiffness matrices stay uniformly equivalent for κh small (which holds on the isolation event for large n, since adjacent gaps are Θ(1/n)). Codex also needs max h_i ≤ h_* for the upper bound, which holds w.h.p.
- **Length / explicitness.** Hydrogen is closer to an appendix (explicit events, explicit if loose constants). Codex is closer to a paper-style proof (existence constants, some “these estimates persist” steps that a referee would ask to expand).

## Residual risks (not claimed fatal)

1. Hydrogen Lemma 5 (Matérn L² bounds) and Lemma 3(2) (the p,q,α,β system and the §6 Case A expansions w^{(A)}=3/2 Δ_1(1+O_κ(1/n))) need a line-by-line check. I did not re-derive the exponential-spline matching formulas.
2. Codex “endpoint inverse inequalities” for the Matérn 4-dimensional space are standard in spirit but written quickly; the constant must be uniform for all z=κL≤z_*.
3. Codex (9): the tail bound for Z_j is sketched with a sentence about E a_j √(E H_j^-) that is not a complete estimate (a_j is a Gaussian, so moments exist, but the writeup should be tightened).
4. Neither proof has been independently refereed yet. Self-verdicts of PROVED are not accepted as such.
5. Exact-arithmetic evidence is consistent with both proofs: for the frozen ν=3/2 `spacing.jsonl` designs, median(cubic-spline risk / Matérn risk)→1 (1.091, 1.028, 1.006, 1.002, 1.0005 at n=50..800), Spearman 0.9987, and median(R)/n is 0.69, 0.42, 0.47, 0.35, 0.41.

## Working stance

Treat the d=1 median law as **a complete proof attempt with two independent routes, backbone checked, algebra and Matérn expansions not fully re-derived**. Upgrade to “theorem” only after a hostile referee (grokx / Opus / Codex-on-Hydrogen) fails to find a fatal gap, or after any identified gaps are patched.

## Opus (`review/proof_opus.md`, finished 05:05 KST)

Also self-verdicts LOWER PROVED and UPPER PROVED, with explicit but extremely crude constants (c≈3.3×10^{-29} n). The lower bound uses MVT plus a global-energy inequality 2π R ≥ σ*^8/(384 E³), which is much lossier than the local Hermite / inverse-trace arguments of Hydrogen and Codex; Opus itself flags this and points to the 2×2+Hermite fix as the way to get a reasonable c. The writeup is shorter and leaves n₀ uncomputed, λ_0=0 as an “easy” gap, and the limit law of R_n/n OPEN. Useful as a third independent confirmation of the *strategy*, weaker than Hydrogen/Codex as a closed appendix.

## Hostile referee of Hydrogen (grokx grok-4.7 high, `review/ref_hydrogen_grokx.md`, finished 05:16 KST)

Executive verdict: the cubic skeleton is a proof; Case A and the (B1)/(B2) upper medians need short patches; would ask for a revision, not a rejection.

- LOWER BOUND: PROVED-WITH-MINOR-GAPS
- UPPER BOUND: PROVED-WITH-MINOR-GAPS
- CASE A transfer: PROVED-WITH-MINOR-GAPS

Concrete findings that I agree with:
- Lemma 3 at row-sum exactly 1/2 is harmless (Neumann majorant still holds). The 2×2 close-pair reduction, including O(1/n) matrix perturbations, is accepted. Lemma 4’s 1/480 identity is accepted for all real s_{i+1}. Lemma 6 and the 0.58 budget are accepted. Case A coefficient expansions (α=12/h²(1+O(h²)), w^{(A)}=3/2 Δ_1(1+O_κ(1/n)), F=1/2−O_κ(1/n)) were checked and accepted.
- Load-bearing hole in Lemma 5: the ψ1–ψ2 (and ψ3–ψ4) cross term is dropped. Fixable by Young; the patch is written in `review/patch_lemma5_young.md`.
- §5 writes an independence sentence that is false as stated, but the inequality E[1_{E'} h_a³/h_b²]≤192π is repairable by dropping 1_{E'} down to 1_{E_b≥1/(8n)} and replacing S_n by n/2; the (B3) median bound 3196 n stands. (B1)/(B2) “whence Median≤Cn” overshoots the 1/2 budget by a 5/n term; fix by raising the Markov threshold.
- The claim of “no remaining mathematical gaps” is false.

Working stance after the referee: treat the **periodic cubic-spline (B3) two-sided median law as proved**, up to explicit-constant bookkeeping that a revision would tidy. Treat the **Matérn ν=3/2 law as proved modulo the written Young patch and one unexpanded |ψ4''| bound**, which a careful appendix should still spell out. Do not yet sell the result as a finished, referee-accepted theorem in the paper report.
