# REPORT — Paper 10, ICML 2027 compression (v8)

## Page counts (main.pdf, compiled with `tectonic -X compile main.tex`)
- Total: **23 pages** (hard max 32; owner's target 25–30, see "Risks" below).
- Main text: pp. 1–6. The body (Sections 1–7) ends in the left column of p. 6, followed by the unnumbered Impact Statement; i.e. about 5.5 of the allowed 8 pages.
- References: start in the right column of p. 6, end on p. 7.
- Appendix (one-column, as allowed by the ICML template and as in the reference papers barzilai24a/cheng24g): pp. 8–23 (16 pages). A: pp. 8–13, B: pp. 13–17, C: pp. 17–21, D: pp. 21–22, E: pp. 22–23.
- No undefined references or citations; no "??" in the PDF. Only one 1pt overfull box remains.

## Format
- ICML 2027 style (`icml2027.sty`, `icml2027.bst`), anonymous mode (author "Anonymous Author", placeholders only; the name/e-mail present in `icml_template_reference_main_anon.tex` were not reused). `neurips_2026.sty` and the NeurIPS checklist were moved to `journal_extension/`.
- AI disclosure: exactly one footnote (p. 1), plural, anonymous, no model or company named. The v7 "AI Use Statement" (which mentioned verification by a second model) was removed.
- Impact Statement: unnumbered section after the main text, two sentences.

## What was moved to journal_extension/
Full list with provenance in `journal_extension/MOVED.md`; `journal_extension/journal_extension.tex` \input's everything and compiles with tectonic (121 pages; some references to labels of the submission are unresolved there). Summary:
- v7 Section 3 entirely: 2/3 theorem (long form, interval version), Proposition 3.2 (finite-range Laplace formula), Theorem 3.3 (grid aliasing integral E(α), "eigenframework gap" on grids), Proposition 3.4 (E(4) closed form), Table 1, the α=1.5 four-seed runs, the single-seed 0.713 check, the κ=3 spacing-control experiment, the footnote-19 claims; v7 Appendix A (aliasing proofs).
- v7 Theorem 4.1 (median law with explicit constants c≈2.58e-13, C=3196, cases A/B1/B2/B3) and its full proof (proof_d1.tex), and the quantile-window proof (proof_quantile.tex).
- All numerics except the d=1 Lévy Monte Carlo table: κ=3 slopes and Spearman correlation, ν=0.9 probe, ν=1/2 controls, d=2 exact-risk computation and residual-gate table, d=3 table, phase diagram figure, mc_levy figure.
- Extension appendix (d≥4, ν=1/2, growth envelope) with proofs (general_extension, proof_general_ext, proof_ext_phase, proof_ext_nu12, proof_ext_dge4).
- The unused two-dimensional geometric-proxy lemma and assorted remarks from v7 App. C.
- v7 intro/related-work/discussion paragraphs (rewritten in the submission), v7 conclusion, NeurIPS checklist.
- The original long-form versions of all kept proofs (Lévy limit; d=2; d=3 Stages 1–3), including the explicit d=3 array constants ρ⋆=1/128, Λ=254, and Lemma L2's (unused) ψ_i bounds.

## What was rewritten or added
- **Reframing.** New title ("Close-Pair Overfitting in Low Dimensions: A Lévy Limit, a Logarithmic Law, and Bounded Risk"), new abstract and introduction led by the close-pair heuristic (per-pair contribution L^{d+2}/r² vs pair density n²r^{d−1}, eq. (1.1)), the trichotomy, and the main theorems; Table 1 (scale count), Table 2 (ingredients of the three proofs), Figure 1 (v7 mechanism schematic).
- **2/3 law** demoted to Remark 3.4 with its complete three-line proof.
- **Eigenframework** (Remark 3.5): only the random-design α=4 contrast, quoting the formula as the original states it ("power-law spectra λ_i∼i^{-α} give limiting ridgeless test error ασ², excess (α−1)σ²"), stated as adding to existing evidence (Barzilai–Shamir; Cheng et al.; Tomasini et al.). The "answers footnote 19" claim was removed.
- **d=1 median law** is now Corollary 3.2, derived in a few lines from the Lévy limit (quantile convergence; every quantile in [δ,1−δ] lies in [λ_δ n/2, 2λ_{1−δ} n] for n≥N0(δ); median/n → λ ∈ [0.220,1.340]). Checked that the Lévy proof uses no lemma of the moved proof_d1.tex.
- **New: Proposition 3.3** (E R_n = ∞ for the periodic cubic spline, every n≥3), with a complete proof (Lemmas A.10–A.12 + a density argument). Stated for the cubic spline only.
- **Shared machinery for d=2,3 proved once** (Appendix B): energy and cardinal functions (B.1), bump/dipole competitors (B.2, B.3), stable P2-unisolvent simplex arrays (B.4, continuity argument, one proof for both d), a zeros lemma with an abstract top-order seminorm (B.5), a sampling inequality via a periodic cube partition (B.6, replaces d2 eq. (3) and d3 Stage 2 Lemma 4 / Stage 3 eq. (4)), the random local fill parameter (B.7, replaces d2 (5)–(6) and d3 (1)–(2)), and the class I/II/III trace assembly (B.8, replaces d2 (27)–(35) and d3 (11)–(16), Hölder exponent q=(d+1)/2).
- **Gaps flagged by Review A closed:** the "compactness/quotient" norm equivalence on the disk is replaced by an explicit Poincaré + cutoff argument (Lemma C.3, Steps 1–2, using only Poincaré–Wirtinger and an elementary H¹⊂H^{1/2} bound); the heat-kernel bounds on W_κ and its derivatives are now proved (Lemma C.4); the fractional Poincaré step is a one-line Jensen inequality (proof of B.6 and C.3); the unused lower bound on W_κ was dropped (eq. (4) of v7 now follows from Lemma C.1). Standard facts used are listed in Appendix E with citations already in the bib.
- **Roadmaps** of at most one page at the start of Appendices A, C, D (steps, lemma roles, probability budget). Unified numbering (Lemma A.x, B.x, C.x, D.x; equations by section); no "§0"/"Lemma 1 of this file" references remain.
- **Related work:** RBF/scattered-data stability (Narcowich–Ward 1991, Schaback 1995, Wendland 2005, Hangelbroek–Narcowich–Ward 2010 — the four allowed additions), plus a paragraph in Section 4 on what is new relative to Lagrange-function localisation for quasi-uniform centres. Joshi–Vardi–Srebro kept.
- **Numerics:** only the d=1 Lévy Monte Carlo table (all numbers from v7), plus the formal Chebyshev certificate (46) of v7 evaluated at the reported K=40, m=200000, δ=0.05 (half-width ≤ 0.0056; arithmetic from the v7 formula).
- Scope stated once (end of the contributions paragraph); defensive repetitions, status labels and version notes removed.

## Kept results and where their complete proofs are
| Result | Proof |
|---|---|
| Theorem 3.1 (Lévy limit; cubic, Matérn ν=3/2, (1+k⁴)^{-1}, k^{-4} with positive zero mode; bounds on a) | App. A: Lemmas A.1–A.9 and "Proof of Theorem 3.1" |
| Corollary 3.2 (linear quantile law) | App. A, "Proof of Corollary 3.2" |
| Proposition 3.3 (E R_n = ∞, cubic spline, n≥3) | App. A.6: Lemmas A.10–A.12 and "Proof of Proposition 3.3" |
| Remark 3.4 (2/3 law for piecewise-linear interpolation) | in the remark itself (main text) |
| Remark 3.5 (eigenframework comparison) | no new claim beyond Cor. 3.2 and the quoted formula |
| Theorem 4.1 (d=2, c log n ≤ Median ≤ C log n) | App. C: lower bound (Lemmas C.1–C.3, "Proof of the lower bound"), upper bound (Lemmas C.4, C.5, B.1–B.8, "Proof of the upper bound") |
| Lemma 4.2, Proposition 4.3 (restatements) | = Lemma C.3, Lemma C.5 |
| Theorem 5.1 (d=3, E R_n ≤ C and Median ≤ C, n≥6) | App. D: Lemmas D.1–D.3 with B.1–B.8, "Proof of Theorem 5.1" |
| Certified evaluation bounds (A.13)–(A.14) for a | App. A, subsection "Certified evaluation of a" |
| Lemmas B.1–B.8, C.1–C.5, D.1–D.3, A.1–A.12 | each proved immediately after its statement |

## Remaining risks
- **Total length 23 pages is below the owner's 25–30 target** (and the main text uses ~5.5 of 8 pages). I did not pad. Restoring the moved explicit-constant d=1 proof would add ~10 pages and re-introduce the verification burden criticised by both reviews.
- The unified Appendix B arguments and the new proofs (Lemma B.4 by continuity, B.6 by periodic partition, C.3 without an extension operator, C.4 heat-kernel bounds, Proposition 3.3) are rewritten; they were checked by hand and by an independent audit against the original proofs (no logical gaps found; its eight precision fixes — torus-ball isometry wording, symbol clashes, the lower bound in Lemma C.1(1), stating E Λ = ∞ in Lemma A.8, n ≥ 64 in the d=2 lower bound, n > 2K+3 in Lemma A.5, a constant in Lemma C.3, Appendix E cross-references — were applied), but they are new text and have not had the external scrutiny of the originals.
- The d=3 array constants are now non-explicit (existence by continuity); the explicit values ρ⋆=1/128, Λ=254 are in the journal extension.
- Standard facts are cited rather than proved (Appendix E): Poincaré–Wirtinger on the cube/disk, H²⊂C in d≤3 (Brenner–Scott), the Fourier form of the Gagliardo seminorm (Di Nezza et al., Prop. 3.4), minimum-norm interpolation (Wendland, Ch. 13), Poisson Laplace functionals.
- The eigenframework formula is quoted as the v7 text states it; no equation number from Mallinar et al. is given because v7 did not give one and I could not verify it.
- No code or raw Monte Carlo data are released (as in v7).

- Some symbols are still reused across appendices with different meanings (e.g. A for the random energy in App. A and the local L² mass in App. C; S for S_n, the d=2 statistic, and the bound in Lemma B.5); within each proof they are unambiguous.
- `icml_template_reference_main_anon.tex` (the supplied template reference) contains a real author name and e-mail; it is not used by main.tex, but it must not be uploaded with the submission.

## Bibliographic correction after the v8 reviews
Three entries that the original source listed only as arXiv were updated to their published versions (page count unchanged at 23):
- Barzilai & Shamir: ICML 2024, PMLR 235:3096–3132 (was arXiv:2312.15995).
- Cheng, Lucchi, Kratsios & Belius: ICML 2024, PMLR 235:8141–8162 (was arXiv:2402.01297).
- Beaglehole, Belkin & Pandit: SIAM Journal on Mathematics of Data Science 5(4):854–872, 2023 (was arXiv:2205.13525).
The compressed-version reviews were run on the pre-correction PDF; only the bibliography lines changed.
