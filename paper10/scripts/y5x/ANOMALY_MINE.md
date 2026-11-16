# Anomaly mine of saved Paper 10 experiments

**Status (2026-11-16, Korea time).** All numbers below are from saved jsonl / official reports, or from fresh CPU-only recomputation this stretch (nice 19, one thread). Nothing here upgrades the \(d=2\) upper bound; none of the anomalies is used as an input to `PROOF_D2_UPPER_v4.md`. The \(n=4096\) cells in `y5x/main.jsonl` are **grid** designs and must not be pooled with the random-point slopes.

Sources: `y5x/main.jsonl` (66 rows: 60 random + 6 grid), `y5x/hp1d.jsonl`, `y5x/d2.jsonl`, `y5x/d2clean_parta.jsonl`, `y5x/nu.jsonl`, `y5x/spacing.jsonl`, `y5x/REPORT_Y5X.md`, `y5x/VERDICT_Y5X_D2CLEAN.md`, `y5x/VERDICT_Y5X_NU.md`, `b2/y5/eq15.py`, and the aliasing-integral definition in the Paper 10 notes.

---

## Candidates that could become a new result

### 1. Closed form \(E(4)=(56+3\sqrt{3})/70\)  — strongest side lemma

Already a theorem: \(E(2)=2/3\). This stretch: the identity
\[
E(4)=\frac{56+3\sqrt{3}}{70}=\frac45+\frac{3\sqrt{3}}{70}
\]
was derived from the recurrence \(S_{s+2}=S_s''/(s(s+1))\) starting at \(S_2=\pi^2/\sin^2(\pi t)\), reduced to an elementary integral of \(p(\cos\theta)/(2+\cos\theta)^2\), and checked at 40 decimal digits (trigonometric integrand minus closed form: difference \(0.0\)). Writeup: `y5x/LEMMA_E4.md`. Not yet in the LaTeX paper; not yet confirmation-refereed. Does not bear on the \(d=2\) upper bound. A natural sequel is a closed form for other even integers \(E(2m)\).

Fresh high-precision values (Hurwitz quadrature, dps=40; \(E(2)\) and \(E(4)\) are better read from the exact identities):
\(E(1.25)=0.2679103006220719037340779\), \(E(1.5)=0.4584225472104346508001112\), \(E(3)=0.8199926591542526709280816\), \(E(6)=0.9179687107985430120170851\), \(E(8)=0.9382334190570756665900494\), \(E(16)=0.9688495072283485928642471\).

### 2. Configuration dependence for \(\alpha\neq 2\)

Only \(\alpha=2\) (piecewise-linear / periodised Laplace in \(d=1\)) is design-independent, by the \(2/3\) law. For \(\alpha=1.5\), `b2/y5/eq15.py` (seeds 7000–7003, \(2^{16}\) test points) recorded grid means \(0.474\) at \(n=500\) and \(0.463\) at \(n=2000\), versus random-point means \(0.368\) and \(0.381\), versus the exact expectation \(E(1.5)=0.45842254721\ldots\). The grid Monte Carlo sits close to \(E(1.5)\); random points sit clearly lower. This is already disclosed in the paper as a 4-seed Monte Carlo, not an exact expectation. A fresh one-thread replay this stretch (`y5x/eq15_n500_refresh.out`, 99 s) reproduced the official n=500 four-seed means as 0.4743 (grid) and 0.3678 (random). Extending to seeds 7000-7015 gives grid mean 0.4549 (se 0.0076), now consistent with E(1.5), and random mean 0.3800 (se 0.0093), still clearly below. The original four-seed grid mean was a slightly high sample; the configuration gap (random below the aliasing integral) is confirmed. It is a genuine phenomenon (configuration matters once the interpolant is not piecewise linear) and a useful illustration, not a new theorem until a statement with a proved constant or a limit law for random designs at \(\alpha\neq 2\) is written.

### 3. Grid versus random in \(d=2,3\) (already in `main.jsonl`, do not pool)

The six \(n=4096\) rows are `design='grid'` (one seed each: \(64^2\) or \(16^3\)). Official random-point tables used only \(n=1000,2000,4000\). From `y5x/REPORT_Y5X.md` and a fresh read of `main.jsonl`:

| d | ν | n=4096 grid (1 seed) | n=4000 random median (k=2) | frozen pred (n=4000) |
|---|---|----------------------|----------------------------|----------------------|
| 2 | 1/2 | 0.444203 | 0.4079 | 0.490 |
| 2 | 3/2 | 0.730355 | 3.179 | 1.483 |
| 2 | 5/2 | 0.814342 | 19.07 | 2.475 |
| 3 | 1/2 | 0.284892 | 0.2261 | 0.254 |
| 3 | 3/2 | 0.594164 | 0.8223 | 0.849 |
| 3 | 5/2 | 0.710664 | 1.860 | 1.454 |

This is consistent with the close-pair mechanism (a lattice has no tiny gaps) and was already noted as descriptive in `REPORT_Y5X.md`. It is a clean numerical illustration, not a new theorem. Pooling grid \(n=4096\) into random-point log-log slopes would be a mistake: the \(d=2\), \(\nu=3/2\) grid value \(0.730\) is not on the same curve as the random medians near \(3\).

### 4. Systematic eigenframework miss at \(d=3\), \(\nu=5/2\)

Official `REPORT_Y5X` valid residuals, random points, \(\kappa=3\): \(R_{\mathrm{med}}/\mathrm{pred}\) equals \(1.306\), \(1.376\), \(1.279\) at \(n=1000,2000,4000\) (k=4,4,2; all relres valid). By contrast, \(d=3\), \(\nu=3/2\) is \(1.000\), \(0.999\), \(0.969\), and \(d=3\), \(\nu=1/2\) is \(0.984\), \(0.919\), \(0.890\). The \(\nu=5/2\) miss is a roughly constant factor \(\approx 1.3\), with valid residuals, and the grid value \(0.711\) sits *below* the prediction \(1.454\). This could become a quantitative \(d=3\) refinement of the close-pair story (a residual close-pair correction at this smoothness), but the seed counts are small and there is no proved constant. Not a theorem.

### 5. Drift of \(d=3\), \(\nu=1/2\) toward a factor \(c<1\)

The ratios \(0.984\to 0.919\to 0.890\) at \(n=1000,2000,4000\) are a downward drift of the measured/predicted ratio, while the measured medians themselves still rise (\(0.1702\), \(0.1995\), \(0.2261\)) more slowly than the frozen predictions (\(0.173\), \(0.217\), \(0.254\)). This is the only saved cell that even slightly resembles a higher-dimensional analogue of footnote 19 / a \(c<1\) Laplace factor. It is **not** a result: only 4+4+2 seeds, \(n\le 4000\), and the official window \([0.85,1.15]\) still calls it consistent with the eigenframework. Worth a later larger-\(n\) check; not to be sold now.

### 6. \(d=1\), \(\nu=5/2\) median growth is heavy-tailed and window-sensitive

Official medians from `spacing.jsonl` (12 seeds): \(503.46\), \(1696.12\), \(6142.32\), \(7346.55\) at \(n=50,100,200,400\). Log-log slope of those four medians: \(1.3458\) (se \(0.265\), \(r^2=0.928\)). Leave-one-out slopes: \(1.057\) (drop \(n=50\)), \(1.363\) (drop \(100\)), \(1.256\) (drop \(200\)), \(1.804\) (drop \(400\)). Max/median is extreme (at \(n=400\), max \(1.42\times 10^{10}\) versus median \(7347\)). The `hp1d.jsonl` 6-seed subset is even wilder and is **not** the official table. The short-window slope \(1.35\) is descriptive only and is already qualified in the paper; it is not evidence of a theorem “growth like \(n\)”, nor of a stable superlinear exponent.

---

## Already used, or not a new result

- The \(2/3\) law and the aliasing integral \(E(\alpha)\) (including boundedness and \(E(\alpha)\to 1\)).
- Qualitative failure of the eigenframework on 1D grids (bounded \(E(\alpha)\) versus diverging \(\alpha-1\)).
- The \(d=1\) Lévy limit and the high-seed cubic Monte Carlo agreement.
- The \(d=2\) logarithmic *lower* bound (theorem) and the close-pair mechanism.
- Residual-gate downward bias in the frozen \(d=2\) exact-risk cleanup (methodological disclosure, already in `VERDICT_Y5X_D2CLEAN.md`). Recomputed from `d2clean_parta.jsonl` with the official rule “valid iff relres \(<10^{-10}\)”: valid counts \(16/16\), \(16/16\), \(16/16\), \(14/16\), \(3/8\), \(0/4\) at \(n=250,\ldots,8000\); valid medians \(1.591630\), \(1.924533\), \(2.364694\), \(2.342756\), \(2.107574\); valid-only slope versus \(\ln n\) over \(n=250..4000\) is \(0.209\) (se \(0.118\), \(r^2=0.51\)); all-seed medians at \(n=2000,4000,8000\) are \(2.50448\), \(2.47062\), \(5.77366\) (the \(n=8000\) cell includes a seed at \(32.87\)). This bias does **not** prove a logarithmic upper bound, and it does not disprove one: a heavy right tail is compatible with a log law for the median.
- \(d=2\), \(\nu=1/2\) control: official medians \(0.331792\) (\(n=500\), 4/4 valid) and \(0.414877\) (\(n=8000\), 4/4 valid), two-point slope versus \(\ln n\) equal to \(0.029967\), inside the frozen \(|\mathrm{slope}|<0.08\) gate. Slowly increasing, not “flat”, and not a counterexample.

---

## Outliers and cautions

- \(d=2\), \(\nu=3/2\), `main.jsonl` seed 2 at \(n=1000\): measured risk \(7.76\) versus a four-seed median \(2.69\). Heavy tails, not a data error.
- \(d=2\), \(\nu=5/2\) is UNRESOLVED as a quantitative rate by the frozen validity rule (relres failures at \(n=2000,4000\)), even though every measured value is many times the eigenframework prediction.
- Official \(\nu=0.9\) slope \(0.270974\) (se \(0.0585\)) remains INCONCLUSIVE (`VERDICT_Y5X_NU.md`). Including \(n=25\) would change the slope; the protocol window is the official one.
- Extreme spikes in `hp1d.jsonl` and `spacing.jsonl` are consistent with the infinite-mean close-pair regime; they should be summarised by medians, not means.

---

## Relation to the \(d=2\) upper bound

None of the anomalies supplies a missing estimate in `PROOF_D2_UPPER_v4.md`. The closest numerical friend of that conjecture is the all-seed \(d=2\) cleanup at large \(n\) (median \(5.77\) at \(n=8000\)), which is compatible with logarithmic growth of the median but is not a proof, and is not a valid official cell.
