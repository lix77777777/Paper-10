1. The D1 argument for the cubic interpolant is correct. I re-derived the Hermite algebra, the bulk constants, the Lévy transform, the transfer bound (41) and both analytic bounds on λ, and found nothing that affects Theorem 1.
2. Repairs (2) and (3) are correct and add no new errors.
3. Repair (1) adds a sentence that is false as written: spacings ordered from a fixed origin are not Dirichlet(1,…,1). (9) still holds, but only because R_n does not change under cyclic relabelling.
4. Repair (4) is correct in substance but cites the wrong bounds for the step about marks outside a compact set. A union bound, or dominated convergence inside Lemma 6, fixes it.
5. The remaining issues are editorial: R_n is never defined, Lemma 4 is set on the finite circle, and some references point outside the document. I would accept after one-sentence edits.

**The four repairs**

**(1) Lemma 1 — failing sentence.** *"The ordered circular spacings of n i.i.d. uniform points on 𝕋 are equal in distribution to 2π(E_0,…,E_{n−1})/S_n."*
- **Why it fails:** under the standard reading (X₍₂₎−X₍₁₎, …, 2π−X₍ₙ₎+X₍₁₎), the wrap-around arc is 2π·Beta(2,n−1), not 2π·Beta(1,n−1). The arc covering the origin is size-biased.
- **Unproved claim:** "this is the law of the normalised circular spacings" is asserted without proof.
- **Fix:** read the spacings cyclically starting at X₁. Given X₁, the other n−1 points are i.i.d. uniform. Their order statistics have constant density, and the map to spacings has unit Jacobian.
- **Then add:** the cubic risk does not change under rotation or cyclic relabelling, which gives (9). The claim about the labels is fine, because the relabelling depends only on the X's.

**(2) Lemma 4 — accepted.** The map u ↦ ½(a_j u_{j−1}+b_j u_{j+1}), with u₀=1, sends the closed set {0≤u_j≤2^{−j}} into itself. Two one-line steps are missing:
- "w^{(K)}→w" is only asserted ("Hence"). It follows from ‖Tw−T_Kw‖_∞≤2^{−K−1} and the ½-contraction, which give ‖w−w^{(K)}‖_∞≤2^{−K}. Alternatively, cite (45).
- The argument gives w_j≥0, not "0<w_j". Strict positivity follows from w_j≥(a_j/2)w_{j−1}. Nothing later needs it.

**(3) Lemma 6 — accepted.**
- Non-overlap now means |i−i′|≥2D+2≥2, so the label pairs {Y_i,Y_{i+1}} used by different windows are disjoint.
- The weaker condition |i−i′|≥2D+1 fails exactly at D=0, where Cov(Δ_i,Δ_{i+1})=−1.
- Overlapping tuples number O_{m,D}(n^{m−1}) and each has probability ≤(M/n)^m, so their contribution vanishes. No new error.

**(4) Lemma 7 — failing justification.** *"The contribution of the noncompact mark region can be made arbitrarily small, uniformly in n, by the moment bounds already used for (16) and (26)."*
- **Why it fails:** (16) is a deterministic quadratic-form inequality and (26) is a localisation estimate. Neither controls the marks.
- **Correct line:** P(∃i∈I_n : marks∉C) ≤ 𝔼N_n·P(marks∉C) ≤ M·P(marks∉C), uniformly in n.
- **Finishing the argument:** take C to be a box. Because the mark law is absolutely continuous, the limiting process almost surely puts no points on the boundary of C. Then combine uniform convergence of (30) on C (jointly in u∈[ε,M]) with tightness of N_n.
- **Cleaner alternative:**
  - The expansion (28) uses only 1−e^{−φ}∈[0,1]. So Lemma 6 holds as written for unbounded, n-dependent φ_n=tF_n≥0.
  - In ∫_ε^M e^{−u/n}𝔼[1−e^{−tF_n(u,·)}]du, bounded convergence handles the n-dependence. F_n→F_∞ pointwise because the finite Neumann polynomial is continuous at E_i=0.
  - This gives the Laplace transform of the finite-range sum directly.

**Rest of the argument (checked, no errors found)**

- **Hermite signs.**
  - p″(0) and p″(h) are correct, and equating them reproduces (10).
  - (14) is the standard Hermite mass matrix, reordered. Its slope block has eigenvalues 1/420 and 1/60.
  - The alternating signs turn −3st into +3w_kw_{k+1} in (2).
  - The collapsed-gap system gives v₀=v₁=1, and removing the signs gives (1).
- **Localisation and bulk removal.**
  - In Lemma 5 the sum over vertices is ≤(K+2)4^{−K}, and (27) equals (9/60)·6·2.
  - For (19): (3/5)n[4+96n/M]=(6/5)n(2+48n/M). The j=i term correctly uses 𝔼[E·1{E>M/n}]≤1.
  - (18) checks: 312/420=26/35.
  - The triangle inequality on norms handles all cross terms.
- **Cutoffs.** (32) and (33) are correct. The order of limits is the right one for the standard approximation lemma: K→∞ at fixed (ε,M), then the cutoffs.
- **Lévy identification.**
  - ∫₀^∞(1−e^{−b/u²})du=√(πb) and 𝔼|D|=2/√π, which give the exponent 2a√s.
  - 𝔼e^{−2sa²/Z²}=e^{−2a√s} holds.
  - The CDF erfc(a/√x), the quantile formula and the tail 2a/√(πx) are correct.
- **Transfer.**
  - The rescalings b_n and c_n are right, and (37)–(39) hold.
  - The Legendre derivative norms 2(2k+1)k(k+1)=12, 60, 168 sum to 240, so the error is O_p(log³n/n).
  - The Matérn transform 4κ³/(κ²+ω²)² gives β=2κ², γ=κ⁴.
  - A thin-plate kernel with zero weight at frequency zero is exactly the cubic spline (β=γ=0), so that case is covered trivially.
- **Analytic bounds on λ.**
  - Γ(7/2)=15√π/8, and ∫₀¹√(1−3U(1−U))dU=½+arsinh√3/(4√3).
  - From these, a₀≈0.2238 and 0.220≲λ≲1.340, matching (48).
- **Simulation error bound.** The supersolution 2^{−2K−2+j} gives the factor a/4+b≤1, and the gradient bound is 5.5/210<1/30. So (44) and (46) hold.

**Remaining minor issues (not caused by the repairs)**

- **(a) R_n is never defined.** (9) implicitly fixes R_n=(2π)^{−1}∫_𝕋f_n². If R_n=∫_𝕋f_n² instead, the limit is 2πΛ, i.e. a is replaced by √(2π)a.
- **(b) Lemma 4's setting.** It is stated on the finite n-point circle but describes half-line responses. State it in the bi-infinite exponential environment, which is how Lemma 7 uses it.
- **(c) Overlap in Lemma 7.** "Overlapping response supports" must include adjacent supports (vertex supports at distance ≤1), because Q couples s_j and s_{j+1}. The probability is still O_K(M²/n).
- **(d) External references.** "B1", "in the question" and "compatible with all the empirical medians in the question" point outside the document. Define B1, and either quote the medians or delete that sentence.

Theorem 2 is correct as a geometric statement ((50)–(52) check), and the text correctly says it is not a risk result.

D1 LIMIT: **PROVED-WITH-MINOR-GAPS** (each gap is a one-sentence fix; none threatens the statement)
LÉVY IDENTIFICATION: **PROVED**
MATÉRN TRANSFER: **PROVED**
FOUR REPAIRS: **INCOMPLETE — (1) and (4)**, one corrected sentence each; **(2) and (3) ACCEPTED**. None is wrong in substance.
ANALYTIC BOUNDS ON λ: **PROVED** (re-derived: ≈0.220 ≤ λ ≤ ≈1.340)
OVERALL: **Yes, accept after these minimal changes:**
1. Lemma 1: say the spacings are read cyclically from X₁, add the one-line uniform-on-the-simplex (Dirichlet) argument, and note that the risk does not change under cyclic relabelling.
2. Lemma 7: replace the "(16) and (26)" sentence with the bound M·P(marks∉C), or with the φ_n=tF_n dominated-convergence remark.
3. Lemma 4: add ‖w−w^{(K)}‖_∞≤2^{−K} and w_j≥(a_j/2)w_{j−1}>0.
4. Define R_n.
5. In Lemma 7, count adjacent supports as overlapping.
6. Define or remove the external references (B1, "the question", the empirical medians).
