# Numerics toward a sharp d=1 constant (2026-11-16, Korea time)

Proxy: exact periodic cubic-spline risk \(R_n^{\mathrm{cub}}=\frac1{2\pi}\int f^2\). Frozen designs already showed median(cubic/Matérn) = 1.091, 1.028, 1.006, 1.002, 1.0005 at n=50..800, so the leading constant, if it exists, is the same.

## High-seed Monte Carlo (script `sharp_cubic_mc_hi.py`, stream seeds 20261116+40..42)

| n | seeds | median(R_n/n) | bootstrap 95% CI | q10 | q25 | q75 | q90 | P(R_n/n>1) | P(>10) | P(>100) |
|---|---|---|---|---|---|---|---|---|---|---|
| 400 | 2000 | 0.4326 | (0.3784, 0.4690) | 0.0742 | 0.1530 | 2.0934 | 14.11 | 0.344 | 0.122 | 0.042 |
| 800 | 2000 | 0.3851 | (0.3493, 0.4290) | 0.0720 | 0.1396 | 1.7995 | 12.29 | 0.318 | 0.114 | 0.034 |
| 1600 | 1500 | 0.3636 | (0.3147, 0.4149) | 0.0704 | 0.1401 | 1.8098 | 9.71 | 0.329 | 0.098 | 0.037 |

A first, smaller-k pass (`sharp_cubic_mc.py`, 80–200 seeds, n=50..6400) had wandering medians 0.29–0.55, which is expected: the law is heavy-tailed, so a 24- or 200-seed median is noisy. That is also why the frozen Matérn medians 0.69, 0.42, 0.47, 0.35, 0.41 at n=50..800 (16–24 seeds) should not be read as a failure of convergence.

With 1500–2000 seeds the median is stable at the scale of 0.35–0.45, with a mild downward drift 0.433 → 0.385 → 0.364 whose 95% intervals still overlap neighbours. Lower quantiles are stabler: q25 stays near 0.14, q10 near 0.07. The previously quoted empirical window 0.35–0.69 was a small-sample artefact of a heavy tail, not evidence against a limit.

## Heavy tail, infinite mean

Hill estimates of the tail index of \(R_n/n\) on the first pass (top 8–30 order statistics, n=800..3200) cluster around α≈0.5. This matches the close-pair calculation: writing the smallest exponential spacing as \(U/n\) with \(U=O_p(1)\), one has \(R_n/n \asymp 1/U^2\), hence
\[
\mathbb{P}(R_n/n > t) \asymp \mathbb{P}(U < t^{-1/2}) \asymp t^{-1/2}.
\]
So \(\mathbb{E}[R_n]=\infty\) is the typical, not exceptional, behaviour; the median (or any q-quantile with q<1) is the correct summary. This is consistent with Theorem 1 being stated only for medians.

## The limit should be a sum over spacings, not only the closest pair

On the first-pass samples, Spearman(\(R_n\), \(\sum_i L_{\mathrm{avg},i}^3 \Delta y_i^2 / h_i^2\)) is 0.92–0.95, versus 0.69–0.81 for the single closest-pair term. The median ratio
\[
\frac{R_n}{\sum_i \bigl(\tfrac12(h_{i-1}+h_{i+1})\bigr)^3 \Delta y_i^2 / h_i^2}
\]
is 0.0092–0.0120 for n=50..6400 (0.0092 at n=6400, 0.0100 at n=3200, 0.0110 at n=1600). A Hermite-cubic calculation giving a prefactor near \(1/(30\pi)\approx 0.0106\), or \(2/(105\pi)\approx 0.00606\) per adjacent side, is in the same range; this is a consistency check, not a proof of the prefactor.

## What is not yet shown

- A proved distributional limit \(R_n/n\Rightarrow\Lambda\).
- An explicit or even a fully specified simulatable functional \(\Lambda\) whose median matches 0.36–0.43 (the empirical prefactor 0.01 times the spacing sum is a candidate, but the ratio is not yet constant to two digits, and the two-sided/Hermite structure must be written).
- Whether the mild downward drift of the median continues past n=1600, or has already settled.
- Anything rigorous in d=2.

Files: `sharp_cubic_mc.py`, `sharp_cubic_mc.jsonl` (1330 samples), `sharp_cubic_mc_hi.py`, `sharp_cubic_mc_hi.jsonl` (5500 samples), and this note.

## Codex limiting functional, evaluated (not yet refereed)

Codex (gpt-6-astra xhigh) proposed, independently of these Monte Carlo numbers (the prompt only gave the small-k frozen medians 0.35–0.69), the law
\[
R_n/n\Rightarrow\Lambda,\qquad
\Lambda\stackrel{d}{=}2a^2/Z^2,\quad Z\sim\mathcal N(0,1),\qquad
a=\mathbb E\sqrt{A},
\]
with \(A=A_-+A_+\) built from two independent Exp(1) half-line cubic responses (formulae (1)–(3) and the certified recurrence (42) in `review/sharp_codex.md`). The Laplace transform is \(\mathbb E e^{-s\Lambda}=\exp(-2a\sqrt{s})\). This is a positive 1/2-stable (Lévy) law, hence Hill index 1/2 and infinite mean, matching the Monte Carlo tail.

I evaluated the recurrence with K=40 (truncation bias ≤ √42 · 2^{-40} ≈ 6×10^{-12}) and m=200000 i.i.d. copies, seed 20261116:
- \(\hat a=0.299914\) (empirical 95%: 0.29876–0.30107; Chebyshev 99% bound using their Var≤32/105 is ±0.012, loose).
- Predicted median \(\hat\lambda=2\hat a^2/[\Phi^{-1}(3/4)]^2=0.39543\) (0.3924–0.3985).
- Predicted P(Λ>1)=0.3285.
- Predicted quantiles: q10=0.0665, q25=0.1359, q75=1.772, q90=11.39, q95=45.75.
- Their fully analytic envelope 0.220≤λ≤1.340 is correct as an interval (I recomputed a0 and the 64/105 expression) and contains every empirical median, but is wide.

Comparison with the high-seed cubic MC:

| q | predicted | n=400 | n=800 | n=1600 |
|---|---|---|---|---|
| 0.10 | 0.0665 | 0.0742 | 0.0720 | 0.0704 |
| 0.25 | 0.1359 | 0.1530 | 0.1396 | 0.1401 |
| 0.50 | 0.3954 | 0.4326 | 0.3851 | 0.3636 |
| 0.75 | 1.7718 | 2.0934 | 1.7995 | 1.8098 |
| P(>1) | 0.3285 | 0.344 | 0.318 | 0.329 |

This is close, especially from n=800, and the n=1600 median 0.3636 has bootstrap 95% (0.315, 0.415) which still contains 0.395. It is numerical confirmation of the *formula*, not a proof. The Codex writeup claims the limit is proved; that claim is not accepted until a hostile referee pass (none of whom wrote this version) is clean.

Codex itself rates d=2 as INCONCLUSIVE for the interpolant risk (a marked-pair sum is controlled, the passage to \(R_n\) is not).

## Larger-n high-seed Monte Carlo (16 Nov 2026, later the same morning, Korea time)

Script `sharp_cubic_mc_lg.py`, streams 20261116+60 and +61. Recomputed four stored samples independently: absolute difference 0.

| n | seeds | median(R_n/n) | bootstrap 95% CI | q10 | q25 | q75 | P(>1) |
|---|---|---|---|---|---|---|---|
| 3200 | 2000 | 0.4170 | (0.3756, 0.4616) | 0.0689 | 0.1488 | 1.745 | 0.333 |
| 6400 | 1500 | 0.4033 | (0.3529, 0.4590) | 0.0701 | 0.1361 | 1.906 | 0.335 |

Both median intervals contain the predicted 0.39543. The n=6400 q25 0.1361 matches the predicted 0.1359 to three digits; P(>1) is 0.333–0.335 versus predicted 0.3285. Together with the earlier n=400,800,1600 results, the mild downward drift of the median is consistent with approaching ≈0.395 rather than continuing downward. These are still finite-n samples of a heavy-tailed law, so residual discrepancy of a few hundredths is expected.


## Additional large-n seeds (16 Nov 2026, later the same morning, Korea time)

Script `sharp_cubic_mc_lg2.py`, new streams 20261116+62 (n=3200, 6000 seeds) and +63 (n=6400, 6500 seeds). Did not overwrite `sharp_cubic_mc_lg.jsonl`. Six stored samples independently recomputed: absolute difference 0. Combined with the earlier 2000+1500 seeds from streams 60/61, the totals are 8000 seeds at each of n=3200 and n=6400. nice-19, one thread; wall 14.2s.

| n | seeds | streams | median(R_n/n) | bootstrap 95% CI | q10 | q25 | q75 | P(>1) |
|---|---|---|---|---|---|---|---|---|
| 3200 | 6000 | 62 | 0.4015 | (0.3788, 0.4259) | 0.0679 | 0.1363 | 1.801 | 0.329 |
| 6400 | 6500 | 63 | 0.3852 | (0.3676, 0.4086) | 0.0660 | 0.1341 | 1.711 | 0.325 |
| 3200 | 8000 | 60+62 | 0.4041 | (0.3848, 0.4247) | 0.0681 | 0.1392 | 1.792 | 0.330 |
| 6400 | 8000 | 61+63 | 0.3877 | (0.3699, 0.4106) | 0.0670 | 0.1346 | 1.755 | 0.327 |

Predicted: median 0.39543, q10=0.0665, q25=0.1359, q75=1.772, P(>1)=0.3285. Every combined (and every new-stream) median CI contains 0.39543. At n=6400 with 8000 seeds, q25=0.1346 versus 0.1359 and P(>1)=0.327 versus 0.3285. The combined n=6400 CI width is about 0.041, versus 0.106 on the earlier 1500-seed interval. Finite-n medians still wander by a few hundredths, as expected for this heavy-tailed law; the tighter intervals remain consistent with the predicted median.
