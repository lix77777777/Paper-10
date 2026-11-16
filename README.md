# Paper 10: Interpolation Risk of Kernel and Spline Interpolants on Random Designs

ICML 2027 draft on close-pair overfitting of ridgeless kernel and spline interpolants. In one dimension the piecewise-linear (and periodised Laplace) interpolant has expected \(L^2\) risk exactly \((2/3)\sigma^2\), and for \(C^2\) interpolants (periodised Matérn \(\nu=3/2\) and periodic cubics) the median risk grows linearly in \(n\), with a post-union confirmed distributional limit \(R_n/n \Rightarrow \Lambda = 2a^2/Z^2\). The two-sided \(d=2\) logarithmic median law is not confirmation-passed: the lower bound is a theorem and the matching upper bound stays a conjecture (`\ifdTwotheorem` remains off). The package value recorded in the 2026-11-16 progress notes is 100–120%, with named and anonymized PDFs recompiled after review fixes. Comparison note `COMPARE_P1_P10.md` recommends Paper 1 for the single ICML 2027 slot and keeps this draft as a preprint.

## Layout

- `paper10/PROGRESS_Y5.md` — progress notes through 2026-11-16
- `paper10/COMPARE_P1_P10.md` — slot comparison against Paper 1
- `paper10/paper10_icml2027_latex.zip` — LaTeX source archive
- `paper10/paper/` — named preprint (`main.tex`, `paper_preprint.pdf`) and anonymized submission (`main_anon.tex`, `paper_anon.pdf`), style files, figures, and appendices
- `paper10/proofs/` — `PROOF_D1.md`, `PROOF_LIMIT_D1.md`, `PROOF_D2.md`
- `paper10/review/` — referee prompts, reports, and logs
- `paper10/scripts/` — numerics under `y5x/` and `b2/y5/`

ICML 2027 draft (2026-11-16); d=2 upper bound stated as a conjecture
