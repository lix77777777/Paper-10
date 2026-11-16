You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do not invent citations or numbers. You may read only the file /workspace/paper10/review/sharp_hydrogen.md (and, if useful for comparison of the d=1 functional, /workspace/paper10/review/sharp_codex.md). Review the Hydrogen writeup.

It claims two theorems:

Theorem 1 (d=1): R_n/n ⇒ Λ = 2 μ_sp² / G², G~N(0,1), μ_sp = E √(W_+ + W_-), with W an explicit half-line Poisson cubic energy, and 0.20<λ<1.00.

Theorem 2 (d=2): for periodised Matérn ν=3/2 on T², c log n ≤ Median(R_n) ≤ C log n. (A second, independent writeup, sharp_codex.md, called the d=2 interpolant-risk statement INCONCLUSIVE. Do not defer to that label; check the Hydrogen d=2 argument on its own merits.)

Check, in particular:
1. Consistency of the Hermite energy (Lemma 1.2 has a minus 1/70 s_i s_{i+1} term, while W uses a plus 1/70 r_m term).
2. The Lévy identification: why a sum of marked close pairs is exactly 2μ_sp²/G² and not a mixture over the random W's.
3. Bulk neglect and tightness.
4. Transfer to Matérn ν=3/2 and (B1)/(B2).
5. Theorem 2 lower bound: localisation of the energy of an isolated close pair; whether disjoint pairs add; control of triples; the range of scales that produces log n.
6. Theorem 2 upper bound: the Markov-on-truncated-mean argument (the text claims E[R_n 1_{h_min≥δ/n}] ≤ C_up log n and P(h_min<δ/n) small, then Median ≤ 4 C_up log n). Is the kernel-energy / Lagrange-function estimate correct for Matérn ν=3/2 in d=2? Are the Hölder exponents and the integral ∫ dh/h justified? Does the residual-floor / ill-conditioning issue of earlier experiments affect the proof (it should not, if the proof is analytic), or does the proof quietly assume a comparison that is only numerical?

Quote any failing step. Write ≤ 1200 words. Start with a 5-line executive summary. End with:

D1 LIMIT: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
D1 LÉVY IDENTIFICATION: same scale
D1 MATÉRN TRANSFER: same scale
D2 LOWER: same scale
D2 UPPER: same scale
OVERALL D2: would you accept Median(R_n) ≍ log n as a complete proof? If not, list only the remaining minimal changes.

Do not write code. Do not use the web.
