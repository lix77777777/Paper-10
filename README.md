# Paper 10: Close-Pair Overfitting in Low Dimensions

ICML 2027 anonymous submission (v8). The noise-only \(L^2\) risk of ridgeless kernel interpolation at i.i.d. uniform points on the torus has a dimensional trichotomy for Matérn \(\nu=3/2\): in \(d=1\), \(R_n/n\) converges in distribution to a positive \(1/2\)-stable (Lévy) law and every quantile, including the median, grows linearly in \(n\); in \(d=2\) the median is of order \(\log n\); in \(d=3\) both the mean and the median stay bounded.

## Layout

- `paper10_v8/latex/` — conference paper (`main.tex`, ICML 2027 style, appendices A–E). Compile from `paper10_v8/` or `paper10_v8/latex/` with `./compile.sh`, or `tectonic -X compile --keep-logs main.tex` inside `latex/`. Expected output: `main.pdf`, 23 pages (body through the Impact Statement on about pp. 1–6, within the 8-page limit; references on pp. 6–7; one-column appendices A–E on pp. 8–23).
- `paper10_v8/paper10_v8.pdf` — the same submission PDF. Upload a single PDF (`paper10_v8.pdf` or `latex/main.pdf`).
- `paper10_v8/journal_extension/` — material removed from the submission and kept for a later journal version (long proofs, numerics, the NeurIPS checklist, and the original v7 text). It is not part of the conference upload. See `journal_extension/MOVED.md`.
- `paper10_v8/README.txt` and `paper10_v8/REPORT.md` — package notes and the compression report.

Do not upload `journal_extension/` with the submission.
