# Paper 1 vs Paper 10 (addendum, 16 Nov 2026, 14:52 KST, Asia/Seoul)

The firm single-slot recommendation remains Paper 10. The d=3, ν=3/2 tempered law is now a confirmation-passed theorem (mean and median O(1) for every n≥6). The official score stays in the 130–150% band, now more firmly toward the upper end of that band: the floor is still the confirmed d=1 Lévy limit, and the two-sided d=2 log-n law plus this d=3 O(1) law sit on top of it. Residual risks are unchanged (E(4) has not had a second-round clean YES; the official d=2 exact-risk cleanup is still inconclusive; no sharp constants; no claim in d>3 or at other smoothness). This note does not invent a score above 150%.

# Paper 1 vs Paper 10 for one ICML 2027 slot

**Firm recommendation as of 12:19 KST, 16 Nov 2026 (Asia/Seoul): submit Paper 10.** The two-sided \(d=2\) law is a confirmation-passed theorem; the post-upgrade TeX transcription and \(E(4)\) proposition were judged PROVED / YES by Codex xhigh and Hydrogen xhigh; the one leftover contradiction (Appendix B still calling the \(d=2\) law a conjecture) was found and fixed. Residual caveat: the requested Opus max main-text pass hit a 64k output cap and returned no verdict; a compact retry is running and has not been collected.

Date: 2026-11-16, 10:21 KST (UTC+9). Written from files under `/workspace/p1final` (Paper 1 v13) and `/workspace/paper10` (Paper 10). Updated after a fresh Opus max + Codex xhigh re-confirmation of the fully patched d=2 Part II. No number or citation is invented here. This is a decision note, not a claim that either paper has been accepted.

Context, from Paper 1's materials list (`p1final/src/00_材料清单.md`, checked against the ICML 2027 CFP on 2026-11-15): abstract registration 2027-01-14 AoE, full paper 2027-01-22 AoE, 8-page main text, required AI Use Statement. If no co-author has a qualifying prior publication (listed venues include TMLR), an author may submit only one paper to ICML 2027. This note assumes that one-slot constraint.

---

## What each paper actually has

**Paper 1** (`p1final`, v13, *Efficient Replicable Prediction with Expert Advice*). A polynomial-time adversarially ρ-replicable algorithm for n experts with expected regret \(110\sqrt{T}\ln^2(2n)\ln(4T)\sqrt{\ln(4nT)}/\rho^3\). For two experts and \(T^{-1/2}\le\rho\le\min\{T^{-1/6},0.06\}\) (\(T\ge278\)), the minimax regret is \(\Theta(T^{3/4}/\sqrt{\rho})\), with matching constants \(2\) (upper) and \(10^{-4}\) (lower) in that window. The package is a finished ICML 2027 draft: 53 pages, main text pp. 1–8, references 9–10, appendix 11–53; 0 undefined refs, 0 overfull boxes; constant-checking scripts in the supplement. Multi-model verification (`VERIFICATION_LOG.md`): no issue was found in the headline theorem (Appendix B) or Appendix A by any checker. A supporting MIX-n sketch was found false as written and was demoted to a Remark, used nowhere. The paper itself credits Prajapati (unrefereed manuscript, 22 Oct 2026) as first to claim a square-root rate up to logs at fixed n and ρ, and credits Prajapati (26 Oct 2026) as first for the many-expert lower-bound *order*. Its claimed advance is the dependence on n and ρ, near-linear expected runtime, and the two-expert lower bound with the small-ρ minimax interval. Open: literal \(O(\sqrt{T})\) without log factors; a gap between upper and lower bounds for \(\rho\in(T^{-1/6},0.06]\); high-probability vs expected regret; a remaining \(\mathrm{polylog}\,n\) gap in the many-expert lower bound.

**Paper 10** (`paper10`, *Close-Pair Overfitting*). Confirmed theorems: for every distinct 1D design, the piecewise-linear interpolant has expected risk exactly \((2/3)\sigma^2\); on equispaced grids the aliasing integral \(E(\alpha)\) equals \(2/3\) at \(\alpha=2\), lies in \((0,1)\) for \(\alpha>1\), and tends to \(1\) as \(\alpha\to\infty\), so the eigenframework prediction \(\alpha-1\) is qualitatively wrong on 1D grids (this answers Mallinar et al. 2022 footnote 19 *on 1D grids*, with \(c=2/3\) not \(1\)); a two-sided median law \(cn\le\mathrm{Median}(R_n)\le Cn\) for periodised Matérn \(\nu=3/2\) and periodic cubics, with a universal Lévy limit \(R_n/n\Rightarrow 2a^2/Z^2\) (post-union grokx: limit, Lévy identification, Matérn transfer, and analytic envelopes all PROVED). Finite-range Laplace risk is strictly below \(2/3\), with an explicit formula (added this stretch after a referee catch). In d=2, a logarithmic lower bound is a theorem; a matching upper bound remains a conjecture (`\ifdTwotheorem` off). A fresh Opus max + Codex xhigh re-confirmation of the fully patched Part II (10:13–10:20 KST) did not yield a clean PROVED / YES from both models, so the two-sided law was not upgraded. Codex (`review/confirm_d2_partII_codex_v3.md`, exit 0): D2 UPPER **PROVED-WITH-MINOR-GAPS**, Overall **NO**, notation CLEAN — the parenthetical that half the six-node separation equals \(1/2\) in the unit square is false (after placement in the central half it is \(1/8\)); that parenthetical has now been deleted. Opus (`review/confirm_d2_partII_opus_v3.md`, exit 0): D2 UPPER **PROVED**, Overall **YES**, but notation **RESIDUAL COLLISIONS** (overloaded \(\rho\), \(\Delta\), \(a\), \(b\)) and the same parenthetical. Official exact-risk cleanup in d=2, ν=3/2 is INCONCLUSIVE; the ν=0.9 smoothness-boundary probe is INCONCLUSIVE. Official package score, recorded in `REPORT_Y5.md`: **100–120%** of a median ICML paper, floor 100% from the confirmed d=1 limit, not a firm claim well above 100% while the two-sided d=2 law is unconfirmed. The compiled draft (10:21 KST) is 34 pages, main text and figures on pp. 1–8, references 8–9, appendix from p. 10; two versions (named preprint and anonymous submission). The earlier Gmail draft of the 09:28 PDFs was sent by the author (msg `1a1e1c1e4e0979e1`); no new email in this stretch, because d=2 was not upgraded.

---

## Strength

Paper 1's distinctive theorem is a *tight* two-expert minimax interval, plus an efficient many-expert upper bound with explicit constants and a clear complexity improvement over the contemporaneous manuscript it compares against. That is a complete theory paper in a sharply defined model.

Paper 10's distinctive theorems are an elementary but previously unevaluated constant, a qualitative breakdown of a widely used spectral formula on 1D grids, and an explicit distributional (1/2-stable) limit for \(C^1\) interpolants of noise. The Lévy limit is a stronger *kind* of theorem than a rate. The geometric close-pair mechanism is easy to state. The 2/3 law is, by the paper's own admission, the evaluation of a fact already called easy; it should not be sold as a conceptual breakthrough, and the paper does not try to.

On raw scientific punch, the d=1 package in Paper 10 is at least as interesting to a general ICML audience as Paper 1's expert-advice bounds. Paper 1 is stronger as a *closed* theory contribution (matching bounds in a window). Paper 10 is weaker in d=2 and d=3, where it has a lower bound, a conjecture, and mixed or inconclusive numerics, not a two-sided law.

---

## Risk

**Paper 1.** Correctness risk on the headline results looks low given the verification log: no checker found an issue in Appendix A or B, and the one real error (MIX-n) was demoted and is unused. The main *external* risk is priority and novelty: a near-square-root upper bound at fixed n, ρ was already claimed in an unrefereed manuscript two months before a January deadline, and the paper is careful but cannot erase that. Reviewers who think the remaining improvement is incremental may score it down. Presentation risk is low: v13 is polished to the page limit, with scripts for constants.

**Paper 10.** Correctness risk on the d=1 limit is also low after a post-union confirmation (Codex appendix C: Lévy / Matérn transfer / envelopes all PROVED, no nits). The surrounding package is less settled. The d=2 upper bound has now been judged PROVED-WITH-MINOR-GAPS / “not as written” three times (Codex, Opus, then grokx on the patched text); the latest remaining nits were applied after that verdict, so the argument is still one clean re-confirm short of a theorem. The official d=2 exact-risk experiment is inconclusive and will be a target. Hostile review this morning found further real errors that had to be fixed: the appendix-A boundedness proof used a false \(\sup_t S_\alpha=\infty\) comparison (the conclusion \(E(\alpha)\to 1\) is still true; the proof is now \(S_{2\alpha}\le S_\alpha^2\) and DCT); the compiled text rendered \(\P\) as a pilcrow; seed totals said “8000 seeds each” in the figure caption after the table had been corrected; several sentences treated the d=2 upper bound as fact (“only a logarithmic \(L^2\) mass”, “Equivalently”); and a four-seed Monte Carlo at \(\alpha=1.5\) (means 0.474 / 0.463) had been written as if it matched the exact integral 0.458. Those were verified against files and fixed. The phase-diagram graphic was regenerated at 10:06 KST so that the \(d=1\), \(\nu=5/2\) cell reads “exact-risk numerics” with descriptive log-log slope 1.35 (\(n\in[50,400]\), 12 seeds), not “grows like \(n\)” or “H-CONFIRMED”. A scarce slot should still not depend on catching the next such mismatch in January. Cubic median constants are twelve orders of magnitude from the Monte Carlo scale; honest, but unsatisfying. The 2/3 result can be undercut by a referee who says it is elementary.

Deadline risk is milder for both: about nine weeks remain until the full-paper deadline. Paper 1 does not need those weeks to become submittable. Paper 10 can use them to polish and, if it happens, to confirm d=2, but it should not be planned around a hoped-for upgrade.

---

## Reviewer-fit

Paper 1 sits in replicable / online learning. That area has a clear ICML and COLT constituency (Impagliazzo, Ahmadi–Bhandari–Blum, Kalavasis, etc.), but it is narrower, and some of the closest comparators are contemporaneous or unrefereed. A reviewer from core overfitting or deep-learning theory may find the problem formal and slightly off-centre for ICML.

Paper 10 sits in kernel interpolation and the benign / tempered / catastrophic taxonomy, next to Mallinar et al. (NeurIPS 2022), Beaglehole–Belkin–Pandit, Rakhlin–Zhai, Haas et al. That is core ICML theory. A typical ICML reviewer in kernels, Gaussian processes, or overfitting is more likely to open footnote 19 and care about the answer than to referee a replicable-experts tight bound. The risk on this axis is the opposite: a reviewer may accept the 2/3 law as easy and then judge the paper by whether they believe the Lévy proof and the d=2 discussion.

Neither paper is a methods/experiments paper. Both are theory submissions with approved AI-use statements.

---

## Recommendation

If the slot must be filled by a paper that is already in submit-ready shape, with a tight two-sided theorem and a low chance of a last-minute correctness scare, **submit Paper 1**.

If the aim is the paper more likely to be read by a typical ICML theory reviewer, **Paper 10's d=1 theorems are the better scientific hook**, even with d=2 left as a clearly labelled conjecture and the exact-risk cleanup disclosed as inconclusive. That is a complete ICML paper only if the d=1 proofs stay confirmed and the main text stays conservative. It is not a complete paper if d=2 is sold as a two-sided theorem without a clean confirmation.

**Choice as of 16 Nov 2026, 10:21 KST, with Paper 10's d=2 still a conjecture after a fourth-round (Opus max + Codex xhigh) re-confirm that was not a clean PROVED / YES from both models:** I would give the single ICML 2027 slot to **Paper 1**, and keep Paper 10 as a preprint / later-venue (or a later ICML) candidate while confirmation and polishing continue. That is a readiness and risk decision, not a judgement that Paper 1 is the deeper result. The expanded draft has now survived a full-paper review round only after further serious presentation and proof-writing errors were caught and fixed; that does not yet meet the earlier “survives without further serious errors” bar for revisiting the slot. If, before the January deadline, the d=2 upper bound is confirmed cleanly on a frozen text *and* a subsequent full-paper pass finds no new serious errors, I would revisit this and lean to Paper 10.

Do not wait on a hoped-for d=2 upgrade to make the slot decision. Do not submit both under the one-paper quota described above.



## Update 11:15 KST, 16 Nov 2026

The \(d=2\) upper bound was rewritten as `PROOF_D2_UPPER_v4.md` and then `PROOF_D2_UPPER_v5.md`, and re-confirmed. Codex xhigh returned a clean PROVED / YES on both frozen texts. Opus max returned PROVED / YES with residual collisions on v4, and PROVED-WITH-MINOR-GAPS / NO on v5 (writing order in the proof of (3), and remaining letter overloads). The switch `\ifdTwotheorem` remains off. The recommendation is unchanged: give the single ICML 2027 slot to **Paper 1**; keep Paper 10 as a preprint / later-venue candidate until a frozen upper-bound text receives a clean dual PROVED / YES and a subsequent full-paper pass is clean.


## Update 11:35 KST, 16 Nov 2026

The \(d=2\) upper bound on the frozen text `PROOF_D2_UPPER_v6.md` received a clean dual confirmation: Opus max and Codex xhigh both returned D2 UPPER **PROVED**, notation **CLEAN**, Overall **YES** (`review/confirm_d2_upper_opus_v6.md`, 11:31 KST; `review/confirm_d2_upper_codex_v6.md`, 11:23 KST). `\ifdTwotheorem` is now on. The two-sided logarithmic median law is recorded as Theorem 5.1, and the v6 proof is in the appendix.

A subsequent hostile full-paper pass has **not** yet been run on the upgraded sources (including the TeX transcription of v6 and the new \(E(4)\) proposition). Paper 10 is now the stronger scientific story for ICML 2027. The previous recommendation (give the single slot to Paper 1 on readiness/risk) should be revisited, but is not automatically flipped until that full-paper pass is clean.


## Update 12:19 KST, 16 Nov 2026 — firm slot recommendation

Post-upgrade hostile pass (launched 11:39 KST):

- Codex xhigh on the TeX of `PROOF_D2_UPPER_v6.md` plus Proposition 3.4 (`review/review_tex_v6_e4_codex.md`, exit 0, 11:49 KST): PROP E4 **PROVED**, D2 PART I **PROVED**, D2 PART II **PROVED**, transcription errors **none**, notation **CLEAN**, Overall **YES**. Minimal fixes: none.
- Hydrogen xhigh, same package (`review/review_tex_v6_e4_hydrogen.md`, exit 0, 11:49 KST): all three **PROVED**, Overall **YES**. Two typographical nits, both verified against the TeX and fixed: \(f=\sum_i y_i\psi_i\) before (35) is now \(f_n\); \(\rho_k<D_{\mathbb T}/8\) before (26) is now \(\le\), with a parenthetical that equality can occur only on a measure-zero annulus. Remaining Hydrogen items were optional notation polish and were not applied, so as not to rewrite a confirmation-passed argument.
- An independent read of the compiled 11:34 KST PDFs found a leftover sentence in Appendix B, §8 (“What is not claimed”) that still recorded “the \(d=2\) logarithmic law and the \(d=3\) tempered law as conjectures, not theorems,” contradicting Theorem 5.1. That sentence is now gated by `\ifdTwotheorem`: the \(d=2\) law is cited as `\cref{thm:d2,app:d2}`, and only the \(d=3\) tempered law remains a conjecture. The compiled 12:18 KST PDFs have **0** broken `??` and no leftover “\(d=2\) is a conjecture” wording.
- Opus max on the upgraded main text (`review/review_main_postupgrade_opus.md`) hit Claude’s 64k output-token cap after 32 minutes and returned no review. A compact retry with a 128k cap (`review/review_main_postupgrade_opus_compact.md`) was launched at 12:18 KST and had not finished when this note was written. The pre-upgrade main text had already been reviewed (Opus: ACCEPT-WITH-NITS). No post-upgrade mathematical error was found in the new appendix material by the two models that completed.

**Choice:** I would now give the single ICML 2027 slot to **Paper 10**, and keep Paper 1 as the backup / later-venue paper. This is no longer only a scientific-hook argument: the reserved confirmation condition on the two-sided \(d=2\) law has been met, the TeX transcription of that proof and the new \(E(4)\) proposition survived a hostile appendix pass, and the one serious consistency error found in the upgraded compilation was fixed. The residual risk is the uncollected Opus main-text verdict and the still-inconclusive official exact-risk cleanup in \(d=2\). That risk is real, but it is no longer large enough, in my judgement, to keep the scarce slot on Paper 1.

Both PDFs were recompiled at 12:18 KST (35 pages). Official package value remains **130–150%** of a median ICML paper: the floor is the confirmed \(d=1\) Lévy limit plus the confirmation-passed two-sided \(d=2\) law; the cap is because the Opus main-text pass did not complete, \(E(4)\) was added after a typo fix rather than a second-round clean YES, and the exact-risk cleanup remains inconclusive.
