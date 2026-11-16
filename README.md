# Paper 10: Interpolation Risk of Kernel and Spline Interpolants on Random Designs

ICML 2027 draft on close-pair overfitting of ridgeless kernel and spline interpolants. In one dimension the piecewise-linear (and periodised Laplace) interpolant has expected \(L^2\) risk exactly \((2/3)\sigma^2\), and for \(C^2\) interpolants (periodised Matérn \(\nu=3/2\) and periodic cubics) the median risk grows linearly in \(n\), with a post-union confirmed distributional limit \(R_n/n \Rightarrow \Lambda = 2a^2/Z^2\). The aliasing integral has the closed form \(E(4)=(56+3\sqrt{3})/70\) (Proposition 3.4). The two-sided \(d=2\) logarithmic median law is a dual-confirmed theorem: the v6 upper bound and the lower bound both stand, and `\dTwotheoremtrue` is on. For periodised Matérn \(\nu=3/2\) on \(\mathbb T^3\), Theorem 5.2 gives a bounded mean and median: \(\mathbb E[R_n]\le C_\kappa\) and \(\mathrm{Median}(R_n)\le C_\kappa\) for every \(n\ge 6\), with `\dThreetheoremtrue` on. The constant is not claimed to be sharp, and the statement is only for this smoothness in \(d=3\). The package value recorded in the 2026-11-16 progress notes stays in the 130–150% band. Comparison note `COMPARE_P1_P10.md` recommends Paper 10 for the single ICML 2027 slot.

## Layout

- `paper10/PROGRESS_Y5.md` — progress notes through 2026-11-16, 14:52 KST
- `paper10/COMPARE_P1_P10.md` — slot comparison against Paper 1
- `paper10/D3_THEOREM_NOTE.pdf` and `paper10/progress/` — short note on the Theorem 5.2 upgrade
- `paper10/paper10_icml2027_latex.zip` — LaTeX source archive
- `paper10/paper/` — named preprint (`main.tex`, `paper_preprint.pdf`) and anonymized submission (`main_anon.tex`, `paper_anon.pdf`), style files, figures, and appendices, including `appendix/proof_d3_stage{1,2,3}.tex`
- `paper10/proofs/` — `PROOF_D1.md`, `PROOF_LIMIT_D1.md`, `PROOF_D2.md`, and `PROOF_D2_UPPER_v4.md` through `PROOF_D2_UPPER_v6.md`
- `paper10/review/` — referee prompts, reports, and logs, including the v4–v6 dual confirmations and the \(d=3\) stage confirmations
- `paper10/y5x/` — numerics, frozen stage texts, and notes (including `LEMMA_E4.md`, `NOTES_D3_SCALING.md`, and `FROZEN_D3_STAGE{1,2,3}.md`)

ICML 2027 draft (2026-11-16): \(d=3\), \(\nu=3/2\) bounded mean/median law is Theorem 5.2
