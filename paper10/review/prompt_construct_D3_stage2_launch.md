UPDATE (2026-11-16, 13:07 KST, Asia/Seoul). Stage 1 is now confirmation-passed. The frozen text is y5x/FROZEN_D3_STAGE1.md (the Opus lemma), refereed by Codex xhigh: UNISOLVENCE PROVED, RHO_STAR / LEBESGUE PROVED, ARITHMETIC CLEAN, OVERALL YES. Constants: ρ_⋆=1/128 and Λ=254, with unperturbed Lebesgue constant exactly 127. The alternative Codex construction of the same array (ρ_⋆=1/1920, Λ=1280) was also confirmed by Opus max (PROVED / YES) and may be cited as a valid alternative with more conservative constants. You may treat Stage 1 as a confirmed geometric input. Ignore any later sentence in this prompt that still says Stage 1 is not confirmation-passed.

You are constructing Stage 2 of a possible d=3 upper bound, not refereeing a finished theorem and not claiming a median law.

Context. On the flat torus T^3 = (R/2πZ)^3, the periodised Matérn kernel of order ν=3/2 has Fourier weights proportional to (κ²+|k|²)^{-3}. The RKHS is a multiple of H^3(T^3). Write E(u) for a squared RKHS energy equivalent to ||u||_{H^3}^2. The confirmed d=2 argument is the frozen file PROOF_D2_UPPER_v6.md (do not rewrite it). There the energy of a cutoff is controlled by a squared-cutoff identity (15) coming from the heat-kernel bilinear form (1), kernel bounds (2), commutators Ξ_t in (14), and the core/noncore estimates (16)–(24), yielding E(ηu) ≤ C (r_k/ρ_k) E(u) when the fill-to-radius ratio is small. In d=2 the Sobolev index is s=5/2 (fractional). In d=3 the symbol (κ²+|k|²)^3 is integer-order, so the identity may be cleaner, but it has not been written.

A 10-point P_2-unisolvent array in the unit cube has been confirmation-passed: see the UPDATE above and y5x/FROZEN_D3_STAGE1.md, with ρ_⋆=1/128 and Λ=254 (an alternative confirmed writeup has ρ_⋆=1/1920 and Λ=1280). You may cite it as a standing geometric input. Do not redo Stage 1, and do not assemble a median bound (that is Stage 3).

Task. Write a self-contained lemma (or short cluster of lemmas) giving the H^3(T^3) analogues of v6 (1), (2), and (15)–(24): an energy / bilinear representation, kernel or coefficient bounds, a squared-cutoff (or commutator) identity, and the resulting bound
  E(η u) ≤ C_κ (r_k/ρ_k)^q E(u)
for a smooth radial cutoff η that vanishes on B(z,ρ_k) and equals 1 outside B(z,2ρ_k), under a fill hypothesis of the same shape as v6 (r_k/ρ_k small; you may track the explicit power q, which need not be 1). Use only estimates that are proved in the writeup. If a local differential form of the H^3 energy is used, state it precisely and prove the commutator bounds. If a kernel representation is used, prove the decay of the weight, including derivatives needed for the core term. Constants may depend on κ and on fixed cutoff shape functions, not on n or the configuration. Prefer explicit constants when they are cheap; otherwise existence of C_κ is enough.

Constraints:
- At most 2000 words.
- Do not invent numerical simulation values or citations.
- Do not claim a d=3 median theorem, and do not treat Stage 1 as confirmation-passed.
- End with the labels (each one line):
  IDENTITY: PROVED or GAP
  KERNEL_BOUNDS: PROVED or GAP
  CUTOFF_ENERGY: PROVED or GAP, and the power q if proved
  MINIMAL GAPS: none, or a precise list
