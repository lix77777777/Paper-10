**Executive summary**
1. The main-text maths I could redo is correct: the 2/3 identity, the hyperbolic Laplace formula with r(t)<2/3, E(2)=2/3, Table 1 at α=4, and every Lévy-law constant.
2. Theorems 4.1, 4.2 and 5.1 are proved only in the appendix. Nothing here contradicts them, but the sketch of the median lower bound does not establish it as written.
3. The 2/3 law is modestly framed. The Conclusion misstates it, and the footnote-19 answer rests on the wrong theorem.
4. The d=2 theorem/conjecture split is honest in the compiled text, but three sentences treat the conjectured upper bound as fact.
5. About fifteen sentences overclaim or are loose, and several numbers have no source. All of it can be fixed in the text.

## Checked and consistent
- **Thm 3.1.** Each interval contributes (2/3)σ²L_i in expectation. Correct.
- **Prop 3.2.** Integrating sinh² gives r(t). The numerator series Σ_{k≥1}(2t)^{2k+1}(2−2k)/[(2k)!(2k+1)] is zero at k=1 and negative for every k≥2. The −4t²/45 term is right.
- **E(α).** S₄/S₂²=1−(2/3)sin²πt is correct. For |k|⁻² the finite-n grid sum equals exactly 2/3 at every n≥2. From the cotangent closed form of S₈ I get E(4)=0.87423, matching Table 1. E(8) and E(16) agree with 1−E(α)≈1/(2α). That E(α) lies in (0,1) follows from Σa_m²<(Σa_m)²; add this line, because the appendix pointer covers only E(2).
- **Lévy numbers.**
  - â gives λ̂=0.39543, and the interval for a maps onto 0.3924–0.3985.
  - q₁₀, q₂₅, q₇₅ and P(Λ>1) all follow from â.
  - The envelopes check: a₀=0.22381, √(32/105)=0.55205, λ∈[0.2202, 1.3398], all rounded outward.
  - c=2.584·10⁻¹³, so "twelve orders of magnitude" is right.
- **Heuristic check of Thm 4.2.** From your own ingredients: rescaled close gaps v form a rate-1 Poisson process, the slope is Δy·n²/(2πv), and each pair adds Δy²A/v² to R_n/n. The Laplace exponent is then √π·E|Δy|·E√A·√s = 2a√s, which is the stated law.
- **Table 2.** Seed totals add up. The CI widths (≈0.040 at 8000 seeds, ≈0.08 at 2000) match 1/(2f(median)√N) under the predicted law.
- **Other numerics.** All nine Table 3 ratios are right. The d=2 cleanup figures check: slope 0.209, SE 0.118, r²=0.51, difference −0.257, early slope 0.558. The ν=0.9 slope 0.270974 and SE 0.0585 check. The d=2 ν=1/2 "slope 0.029967" is the two-point slope.

## False or overclaimed sentences
1. "In one dimension, the noise risk of a linear interpolant is exactly 2/3 for every design" (Conclusion). R_n is random. What equals (2/3)σ² is the *expected* risk of the *piecewise*-linear interpolant.
2. "On equispaced grids the same constant is recovered from the aliasing integral of a power-law symbol" (Abstract). This holds only at α=2; say so.
3. Three uses of "certified" for the estimate of a: "A certified Monte Carlo…" (Intro), "A certified evaluation of a predicts…" (Contributions), "it is a certified evaluation of an explicit functional" (§4). These contradict Thm 4.2's own "do not include a formal sampling-error certificate". Use "truncation-certified".
4. "Two independent constructions give the same law" (Intro). The two constructions are never named, so this reads as leftover two-model-confirmation language. Delete it, or name them with pointers.
5. "Fully analytic envelopes, obtained from the first interval on each half-line." Every summand of A is a positive-definite form, at least (7/8)w_k². Dropping later intervals therefore gives only the *lower* envelope. The upper envelope √(32/105) needs the tail; it is exactly what the ½-contraction plus Jensen deliver. Say which argument gives which side.
6. "…median lower bound by restricting to an isolation event of uniformly positive probability" (§1.2, repeated in §4). An event of probability p₀ bounds only the (1−p₀)-quantile. A median bound needs p₀≥½, and the claim for all quantiles needs probability at least 1−δ. State the probability.
7. "so an isolated C¹ response produces only a logarithmic L² mass" (§1.2), and "yields a logarithmic L² mass" (§5). The word "only" states the conjectured upper bound as fact. Your own scale count s²ℓ^{d+2}, with s≍n and ℓ≍n^{−1/2}, gives O(1) for a single closest pair, so the logarithm presumably comes from summing pairs across scales. Rewrite both sentences as heuristics.
8. The bullet heading "A logarithmic law in two dimensions", and in Conj 5.2, "Equivalently, c_κ log n ≤ …". The upper bound alone is not equivalent to the two-sided bound; write "together with Theorem 5.1 this would give". Retitle the bullet as a lower bound.
9. "ν=5/2 is H-CONFIRMED as growing like n … (descriptive log-log slope 1.35 …)", and the Fig. 3 caption "supported by a frozen exact-risk confirmation". A slope of 1.35 over n∈[50,400] with 12 seeds is not "like n". H-CONFIRMED is never defined, and there is no table.
10. "inside or at the edge of a pre-registered NULL window [0.85,1.15]". Both 0.890 and 0.969 are strictly inside. The thing worth reporting is that the ν=1/2 ratio drifts 0.984→0.919→0.890 toward the lower edge.
11. "A ν=1/2 control is flat" (0.331792 → 0.414877). That is a 25% rise; call it slowly increasing.
12. "The interpolant is C¹ (in fact C² for the cubic spline)" and "(or nearly C²)". The kernel (1+κ|x|)e^{−κ|x|} is C², so the 1D Matérn-3/2 interpolant is also C².
13. "for a C¹-unlike (order-of-n favoured) regime" contradicts itself.
14. "Three questions are left open." Four items are listed, and the d=2 upper bound is missing. "A sharp constant for the two-dimensional logarithm" assumes a rate that is not proved.
15. "Stored samples recomputed independently had absolute difference 0." Identical output shows reproducibility, not independence.

## 2/3: scope and framing
- **Which theorem answers footnote 19.** The footnote concerns Laplace, which is α=2 in d=1. Thm 3.1 with Prop 3.2 already gives a mean tending to 2/3 for *any* 1D design whose largest gap shrinks, including uniform random points. Pinning the answer on grids and Thm 3.3 undersells it. Meanwhile the Intro's "nor … for random designs at symbols other than α=2" implicitly claims random designs at α=2. Make the scope consistent, and state which kernel and design the footnote concerns.
- **"Qualitatively wrong on grids."** The eigenframework is a random-design prediction, so a mismatch on grids is expected. Your own Thm 4.1 is the sharper result: on random 1D designs at α=4 the eigenframework errs in the opposite direction, predicting 3 against a Θ(n) median. Table 1 also gives E(1.25)=0.268 against α−1=0.25, so on grids the discrepancy does not even have one sign. Say this.
- **"matching direct grid checks (0.474 at n=500, 0.463 at n=2000)".** For a pure power symbol, the finite-n grid risk is a Riemann sum of the same continuous periodic integrand. Near 0 that integrand behaves like 1−4ζ(α)t^α, so the sum should differ from the integral by far less than 0.016 at n=500. If these are exact expectations, they contradict (3.3). If they are single noise draws or use a κ-modified symbol, say so and give the seed counts.

## Lévy statement
The statement and its constants are consistent. The Monte Carlo value, the seed and the intervals do not belong inside a theorem; move them to a remark. "Universal" is shown for three kernels only, so qualify it.

## d=2
- The compiled text is honest.
- The source still contains an `\ifdTwotheorem` branch asserting "The upper bound holds for every n≥2", switched by a comment about "Part II confirmations". Delete that dead branch: whether something is a theorem depends on the proof, not on a switch.
- "Not certified to the same standard" is vague for a proof. Name the step that is unverified, or remove the candidate proof.

## Phase diagram against the tables
- The d=3 text and cells match Table 3.
- The cells d=1 ν=5/2, d=2 ν=1/2 and d=2 ν=5/2 have no table. "Every number is from a frozen file" and "the frozen tables in the accompanying reports" give the reader nothing to check; cite appendix tables instead.
- The green d=3 "tempered" cells rest on at most 4 seeds and medians that rise monotonically. Label them "consistent with the eigenframework".
- §6 says "mean ratio 1.279" but the Table 3 column is R_med. They coincide at k=2, but use one term.

## Citations
- "The d=3 cells … sit in that milder regime", placed after Cheng et al., is your inference, not their result.
- You summarise Joshi et al.'s L² catastrophe as coming "from tight spacing". That is the close-pair mechanism, so position §4 against their work, not only Thm 3.1.
- I cannot verify the quoted footnote text, the footnote number, Beaglehole et al.'s "Lemma 14(c)", or that they "left open" bounded inconsistency. Check the wording and numbering. Also confirm that the belkin2018 entry is the paper Mallinar et al. cite.

## Formatting
- The `[preprint]` option with the author's name and e-mail is not anonymous.
- The Table 1 caption describes an earlier draft.
- "Officially", "frozen", "H-CONFIRMED" and "NULL window" are undefined protocol terms.

MAIN CLAIMS: ACCEPT-WITH-NITS (conditional on the appendix proofs of Thms 4.1, 4.2, 5.1)
2/3 LAW: ACCEPT-WITH-NITS
LEVY LIMIT STATEMENT: ACCEPT-WITH-NITS
D2 STATUS: ACCEPT-WITH-NITS — honest in the compiled text, with three leaks: "only a logarithmic", the "A logarithmic law" heading, "Equivalently"
NUMBERS: Inconsistent: 0.474/0.463 against E(1.5)=0.458423 (unexplained); slope 1.35 described as "like n"; "at the edge" for 0.890/0.969; "flat" for a 25% rise. Unsourced: d=1 ν=5/2 medians; d=2 ν=5/2 cell; random-point 0.37–0.38 (n and seeds missing); truncation bias 5.9·10⁻¹²; "accompanying reports". Every other number checked is consistent.
MINIMAL FIXES:
- Conclusion: say "expected", "piecewise-linear", "(2/3)σ²".
- Abstract: add "at α=2".
- Change "certified" to "truncation-certified" in three places; move the Monte Carlo numbers and seed out of Thm 4.2.
- Delete or substantiate "Two independent constructions".
- Say which argument gives each envelope.
- State the probability of the isolation event.
- d=2: rewrite the §1.2 and §5 sentences as heuristics; retitle the bullet; replace "Equivalently".
- Soften the ν=5/2, "flat" and "edge" wording; add tables for the untabulated cells.
- Explain the α=1.5 grid checks; give n and seeds for the random-point values.
- Rest the footnote-19 answer on Prop 3.2 and make the scope consistent; add the Σa²<(Σa)² line.
- Say Matérn-3/2 interpolants are C²; fix "C¹-unlike", "Three questions" and "independently".
- Position §4 against Joshi et al.; drop the Cheng et al. inference; verify the quotes and lemma numbers.
- Anonymise; remove the draft history; delete the `\ifdTwotheorem` branch.
