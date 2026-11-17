# MOVED.md — material moved out of the ICML submission

`journal_extension.tex` \input's every file below and compiles with `tectonic journal_extension.tex` (118 pages; some cross-references to labels of the submission are unresolved there, which is acceptable). Nothing was deleted: text removed from the submission is either here verbatim, or (for proofs that were condensed) the full original version is here in `original_long_proofs/`.

| Moved item | Where it was in v7 (orig/) | Where it is now |
|---|---|---|
| Footnote-19 discussion and "first contribution" paragraph of the introduction | main.tex, Sec. 1, paragraphs 2–3 | `moved_main_text.tex`, Sec. "Material from v7 Section 1" |
| Theorem 3.1 (2/3 law, with interval version), its proof, and the paragraph after it | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" (a short version of the 2/3 law with full proof is kept in the submission as Remark 3.4) |
| Proposition 3.2 (finite-range Laplace risk, hyperbolic formula) and proof | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" |
| Spacing-control experiment at kappa=3 (0.662, 0.543), single-seed check 0.713 | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" |
| Theorem 3.3 (aliasing integral E(alpha) and the "eigenframework gap" on grids) | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" |
| Proposition 3.4 (E(4) = (56+3 sqrt 3)/70) | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" |
| Table 1 (E(alpha) values) and the alpha=1.5 four-seed Monte Carlo paragraph; grid vs eigenframework paragraph incl. footnote-19 claim | main.tex, Sec. 3 | `moved_main_text.tex`, Sec. "v7 Section 3" |
| Theorem 4.1 (median law with explicit constants c≈2.58e-13, C=3196, cases A/B1/B2/B3, quantile window) and its discussion, empirical medians 0.35–0.69 | main.tex, Sec. 4 | `moved_main_text.tex`, Sec. "v7 Section 4"; in the submission the d=1 median/quantile law is Corollary 3.2, derived from the Lévy limit |
| Appendix A (evaluation of E(2), reduction from Beaglehole et al. Lemma 14(c), proof of Prop. 3.4) | main.tex, App. A | `moved_main_text.tex`, Sec. "v7 Appendix A" |
| Appendix B: full proof of Theorem 4.1 (proof_d1.tex: Lemmas 1–12, isolation events, slope system, Matérn coefficient bounds, numerical checks, "what is not claimed") | appendix/proof_d1.tex | `appendix/proof_d1.tex` (verbatim). Lemmas 4–6 (jet identity, inverse inequality, deterministic lower bound) are re-proved in short form in the submission (Lemmas A.10–A.12) for Proposition 3.3 |
| Appendix B.10: quantile form of Theorem 4.1 | appendix/proof_quantile.tex | `appendix/proof_quantile.tex` (verbatim) |
| Section 7 numerics except the Lévy table: kappa=3 OLS slope 0.944, Spearman 0.583, cubic/Matérn ratio, nu=1/2 control, nu=0.9 smoothness-boundary probe, d=2 exact-risk computation (all-seed medians, residual gate), phase diagram (Fig. 2) | main.tex, Sec. 7 | `moved_main_text.tex`, Sec. "v7 Section 7" |
| Appendix F (extra numerics): phase-diagram notes, Figure mc_levy (Lévy MC figure), Table d=3 (with "frozen eigenframework prediction"), Table d=2 all-seed medians | appendix/extra_numerics.tex | `appendix/extra_numerics.tex` (verbatim). The Lévy MC table (tab:mc) is kept in the submission as Table 3 |
| Appendix G: extension theorems (d>=4 nu=3/2; nu=1/2 d>=2; growth envelope at general smoothness) with proofs | appendix/general_extension.tex, proof_general_ext.tex, proof_ext_phase.tex, proof_ext_nu12.tex, proof_ext_dge4.tex | `appendix/` (verbatim) |
| Two-dimensional geometric-proxy lemma (stated in v7 as unused) and its proof | appendix/proof_limit_d1.tex (lemma after Theorem 1 and final section) | `appendix/geometric_proxy.tex` |
| Remarks from App. C: thin-plate normalisation sentence, ratio statement (5), comments after (48), closing paragraph | appendix/proof_limit_d1.tex | `appendix/geometric_proxy.tex`, Sec. "Remarks moved from v7 Appendix C" (ratio statement (5) is also part of kept Lemma A.9) |
| Conclusion section | main.tex, Sec. 8 | `moved_main_text.tex`, Sec. "v7 Section 8" |
| NeurIPS paper checklist | checklist.tex | `checklist.tex` (verbatim) |
| NeurIPS style file | neurips_2026.sty | `neurips_2026.sty` |
| Figures phase.pdf, mc_levy.pdf, make_phase.py | figures/ | `figures/` (mechanism.pdf is still used in the submission) |
| Original long versions of the kept proofs (Lévy limit; d=2; d=3 Stages 1–3), including the explicit constants rho_star=1/128 and Lambda=254 of the d=3 unisolvent array, Lemma L2's bounds on psi_i (unused duplicate), the "Remarks" of Stage 2, the certified recipe in full | appendix/proof_limit_d1.tex, proof_d2.tex, proof_d3_stage1/2/3.tex | `original_long_proofs/` (verbatim) |
| v7 contributions list, close-pair mechanism paragraph, related-work section, and discussion paragraphs around Theorems 4.2, 5.1, 6.1 (these were rewritten, not copied, in the submission) | main.tex, Secs. 1.1–1.3, 4–6 | `moved_main_text.tex`, last two sections |
| Complete v7 main.tex for reference | main.tex | `original_v7_main.tex.txt` |

Not carried over: the v7 "AI Use Statement" (replaced by the one-sentence AI footnote required by the submission rules); internal flags/comments (\ifdTwotheorem etc.) are kept only inside the moved verbatim files.
