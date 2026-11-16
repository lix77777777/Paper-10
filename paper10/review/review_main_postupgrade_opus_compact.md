**Executive summary**
1. The 1-D results hold up. Thm 3.1 is an exact second-moment identity. Prop 3.2's r(t), its leading numerator term −(8/15)t⁵ and its expansion 2/3−(4/45)t² all recompute, and the α=2 cotangent identity is correct.
2. Prop 3.4 is correct. S₈/S₄² is a rational function of sin²πt, and the averages ⟨(1−⅔sin²πt)⁻¹⟩=√3 and ⟨(1−⅔sin²πt)⁻²⟩=2√3 give 4/5+3√3/70≈0.874231, which matches Table 1. Table 1's α=16 entry also agrees with 1−E(α)≈1/(2α)−π²/(24α³) to within 10⁻⁶.
3. Thm 4.2 is internally consistent: the Laplace transform, the median formula, a₀≈0.2238, √(32/105)≈0.5521, λ∈[0.220,1.340], λ̂, its interval and every Table 2 prediction recompute from â. Thm 4.1, however, is titled for C¹ interpolants while the abstract and sketch say C². Matérn interpolants with ν∈(1/2,1) are also C¹, and the paper says they are unresolved.
4. With the switch ON, the abstract, introduction, Thm 5.1 and the Fig. 3 caption all state a two-sided law. The caption therefore matches the theorem status, and no reference to thm:d2lower or conj:d2 is left dangling. However, three passages outside the switch still treat the upper bound as open, and the only main-text support for that bound is one vague sentence.
5. The preamble comment allows the switch to be ON only if two unnamed Part II confirmations pass. The only d=2 exact-risk confirmation the paper reports is officially inconclusive, so the paper should say explicitly that the upper bound rests solely on the appendix proof.

**Verdict:** REVISE. The 1-D results are acceptable with minor fixes. The d=2 wording must match whatever the appendix referee certifies. phase.pdf does not change with the switch, so its in-figure labels need a separate check.

**Errors (three quoted)**
1. §7: "Whether the $d=2$ upper bound holds" contradicts Thm 5.1.
2. §5, opening: "not a proof of a matching upper bound" is wording left over from the conjecture version, outside the switch.
3. §1.1, bullet 4: "A logarithmic lower bound in two dimensions." The heading contradicts the two-sided bound stated beneath it.
4. The sentence after Thm 4.2 lists the weights |k|⁻⁴ (the cubic again) where it should say (1+k⁴)⁻¹.
5. The abstract and Thm 3.3 give E(α)∈(0,1), but §3 and §7 give (0,1]. The strict bound E(α)<1 holds because the cross terms are positive.
6. §4 says Thm 4.2 identifies the finite-n tail exactly. A limit in distribution only identifies the tail of the limit.

MAIN CLAIMS: REVISE
2/3 LAW: ACCEPT-WITH-NITS
LEVY LIMIT STATEMENT: ACCEPT-WITH-NITS
D2 STATUS: REVISE
E4 STATEMENT: ACCEPT
NUMBERS: Inconsistent: the range of E(α); the kernel list after Thm 4.2. Too many digits: λ̂=0.39543 and â=0.299914 in the abstract and introduction, given the paper's own 95% intervals (0.3924–0.3985 and 0.29876–0.30107). Missing or unsourced: N₀ for the cubic lower-bound constant (1600 implied); the d=2 ν=5/2 residual-gate failures and the d=2 float64 medians (no counts or table); the four-seed α=1.5 grid means (exact finite-n values are computable); pre-registered windows and cuts with no registration record; the single-seed value 0.713. Recomputed and consistent: c≈2.58·10⁻¹³; a₀; the bounds on λ; Table 2 predictions and CI widths; Table 3 ratios; d=2 slopes 0.209 (SE 0.118, r²=0.51) and 0.558; −0.257; ν=0.9 slope and SE; ν=5/2 slope 1.35; 0.029967; E(4).
MINIMAL FIXES: (1) rewrite the §7 open-questions sentence, the §5 hedge and the bullet-4 heading, and move every sentence that depends on the d=2 status under the switch; (2) confirm that both Part II checks passed, or set the switch OFF; (3) add a 3–4-line main-text sketch of the Thm 5.1 upper bound (where log n arises and how the closest-pair tail is excluded), and fix the Gagliardo–Nirenberg/Slobodeckij superadditivity wording; (4) change C¹ to C² in Thm 4.1's title, §1.2, Fig. 1 and §2; (5) replace |k|⁻⁴ with (1+k⁴)⁻¹ after Thm 4.2; (6) use (0,1) throughout; (7) report â≈0.2999±0.0012 and λ̂≈0.395±0.003; (8) state N₀ for the cubic constant c; (9) replace the α=1.5 grid Monte Carlo with exact values, and remove the 0.713 anecdote, the script path and backticks, and the source-report wording; (10) check phase.pdf against the switch, say "median" in its caption, and justify the colour of the d=2 ν=1/2 cell; (11) limit the footnote-19 answer to the periodised kernel analysed; (12) reword the claim that the tail is identified exactly; (13) anonymise for submission.
