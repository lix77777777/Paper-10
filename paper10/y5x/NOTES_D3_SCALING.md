# Scaling for a tempered median in \(d=3\), \(\nu=3/2\)

**Status (2026-11-16, 12:25 KST).** This is a scaling calculation, not a proof. It records why the Class I–III expectation in the confirmed \(d=2\) upper bound (`PROOF_D2_UPPER_v6.md`) would give a median bound \(O(1)\) in three dimensions, *if* the localisation lemma and the bump/dipole energy estimates carry over with the natural \(H^3(\mathbb T^3)\) exponents. The analytic work needed to turn this into a theorem is listed at the end and is not attempted in this note. No confirmation referee has seen this file.

## Setup

On \(\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3\), the periodised Matérn kernel of order \(\nu=3/2\) has Fourier weights proportional to \((\kappa^2+|k|^2)^{-3}\). The RKHS is a multiple of \(H^3(\mathbb T^3)\). Write \(\mathcal E(u)\) for a squared RKHS energy (a constant multiple of \(\|u\|_{H^3}^2\)), and \(R_n=(2\pi)^{-3}\int f_n^2\) for the noise risk of the ridgeless interpolant, as in the \(d=2\) writeup. Let \(L=n^{-1/3}\) be the typical mesh and let
\[
G=\Bigl\{\min_{i\ne j}d(X_i,X_j)\ge\delta\,n^{-2/3}\Bigr\}
\]
be a minimum-separation event at the natural closest-pair scale. A union bound and the volume of a 3-ball give \(\mathbb P(G^c)\le C\delta^3\), so \(\delta>0\) may be fixed small enough that \(\mathbb P(G^c)\le 1/8\).

## Energy of bumps and dipoles

A height-one bump of radius \(t\le 1\) in \(H^3(\mathbb T^3)\) has energy \(O(t^{-3})\): \(\|D^3 u\|_2\sim t^{-3}t^{3/2}=t^{-3/2}\). This is the same power as the \(H^{5/2}(\mathbb T^2)\) bound used for (27) in v6, because \(2s-d=2\nu=3\) in both cases.

The same comparison as v6, with a bump of radius \(L/16\) or \(h_i/2\), would therefore give
\[
\mathcal E(\psi_i)\le CL^{-3}\quad(i\in\mathrm I),\qquad
\mathcal E(\psi_i)\le Ch_i^{-3}\quad(i\in\mathrm{II}).
\]
For an isolated close pair (class III), the Euclidean dipole
\[
g(x)=\chi(x/t_i)\bigl(1-e\cdot x/h_i\bigr)
\]
is a unit bump plus a height-\(O(t/h)\) bump. The two contributions scale as \(t^{-3}\) and \(t^{-1}h^{-2}\) respectively, hence
\[
\mathcal E(g)\le Ct_i^{-3}\Bigl(1+\frac{t_i^2}{h_i^2}\Bigr)\le Ch_i^{-2}t_i^{-1}
\]
once \(t_i\ge 2h_i\), which is the same bound as v6 (27).

These three comparisons are elementary once the \(H^3\) scaling of a bump is granted. They are not the obstruction.

## Localisation, if it holds

In \(d=2\), the zeros estimate (3) and the cutoff identity (15)–(24) produce
\[
\|u\|_2^2\le C_\kappa L^5 M^3\mathcal E(u).
\]
The power \(L^5\) is \(L^{2s}\) for \(s=5/2\). The same Poincaré-with-zeros scaling on a cube of side \(h\) in \(d=3\), \(s=3\), would read \(\|v\|_{L^2(Q)}^2\le C h^6|v|_{\dot H^3(Q)}^2\). The dyadic fill in a 3-volume is \(r_j\asymp L(j+M)^{1/3}\) rather than \(L\sqrt{j+M}\). Substituting into the v6 summation (25)–(26) would replace \(M^3\) by a (still polynomial) power, e.g. \(M^{7/3}\) up to the precise exponent coming from \(r_j^6\cdot(r_j/\rho_j)\). The conclusion would be a bound of the form
\[
\|u\|_2^2\le C_\kappa L^6 M^{p}\mathcal E(u)\qquad\text{for some fixed }p<\infty,
\]
conditionally on a fill parameter \(M\) whose moments, after excluding at most three indices, remain bounded exactly as in v6 (5)–(6). This localisation statement is *not* proved here: it needs a 3-dimensional unisolvent array for \(\mathcal P_2\) (dimension 10), a 3-dimensional squared-cutoff energy identity, and kernel bounds for the \(H^3\) bilinear form.

## Class I–III expectations, under that bound

Write \(L=n^{-1/3}\), so \(L^6=n^{-2}\). Sum over ordered tuples and drop class restrictions, exactly as in v6 (29)–(34).

- Class I:
  \[
  \mathbb E\sum_i\|\psi_i\|_2^2
  \le C L^6 L^{-3}n
  = C L^3 n
  = C.
  \]
- Class II: the radial density of a fixed pair is \(\le C h^2\,dh\), and \(\mathbb P(d(X_i,X_{b'})<4h\mid X_i,X_b)\le C h^3\). Thus
  \[
  \mathbb E\sum\|\psi_i\|_2^2
  \le C L^6 n^3\int_0^{L/8}h^{-3}\,h^2\,h^3\,dh
  = C n^3 L^6\int_0^{L}h^2\,dh
  = C n^3 L^9
  = C.
  \]
- Class III: \(\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^3\), hence
  \[
  \mathbb E[t_{ib}^{-1}\mid X_i,X_b]
  \le L^{-1}+C n\int_0^L t\,dt
  \le C L^{-1}+C n L^2
  = C n^{1/3}.
  \]
  Hölder against a bounded (or polynomially bounded) moment of \(M\), as in v6 (31)–(33), leaves a factor \(n^{1/3}\). The pair density is \(h^2\,dh\), and the dipole energy contributes \(h^{-2}\), so
  \[
  \mathbb E\Bigl[\mathbf 1_G\sum_{i\in\mathrm{III}}\|\psi_i\|_2^2\Bigr]
  \le C L^6 n^2 n^{1/3}\int_{\delta n^{-2/3}}^{L/8}h^{-2}\,h^2\,dh
  = C n^{-2}n^{7/3}\int_{\delta n^{-2/3}}^{L/8}\,dh.
  \]
  The integrand is \(1\), not \(1/h\). The length of the interval is \(O(L)=O(n^{-1/3})\), and
  \[
  n^{-2}\cdot n^{7/3}\cdot n^{-1/3}=1.
  \]
  Thus the Class III contribution is \(O(1)\), with no logarithm.

Together with Markov and \(\mathbb P(G^c)\le 1/8\), this would give \(\mathrm{Median}(R_n)\le C_\kappa\) for all large \(n\).

The logarithm in \(d=2\) is exactly the integral \(\int_{\delta/n}^{L} dh/h\). In \(d=3\) the corresponding measure is \(\int dh\), which remains bounded as \(n\to\infty\). That is the whole content of the calculation.

## What is missing (not a theorem)

1. A local zeros estimate on cubes in \(\mathbb T^3\), with a unisolvent 10-point array for \(\mathcal P_2\) and a uniform Lebesgue constant after a small perturbation (the analogue of v6 (3)).
2. A squared-cutoff energy identity and commutator bounds for the \(H^3\) bilinear form, including the decay of the associated kernel weight (the analogue of v6 (1), (2), (15)–(24)). The Fourier symbol \((\kappa^2+|k|^2)^{-3}\) is integer-order, so the identity may be cleaner than in \(H^{5/2}\), but it has not been written.
3. A high-probability fill bound with finite moments of \(M\) after excluding three indices (the analogue of v6 (5)–(7)), with \(r_k\asymp L(k+M)^{1/3}\).
4. A complete writeup, then a clean dual confirmation (Opus max and Codex xhigh) on a frozen text, before the paper’s “\(d=3\) tempered law” can be switched from a conjecture to a theorem.

Until (1)–(3) are written and confirmed, the paper correctly records the \(d=3\) tempered law as a conjecture. The official \(d=3\), \(\nu=3/2\) numerics (medians \(0.671,0.774,0.849\) at \(n=1000,2000,4000\), ratios to the eigenframework \(1.000,0.999,0.969\), few seeds) are consistent with a bounded or slowly growing median, and are not a proof.

## Exact-risk cleanup, briefly

A 45-minute attempt to close the frozen \(d=2\) exact-risk cell is not promising. The official validity rule (`relres<10^{-10}`) drops high-spike seeds and downward-biases the valid-only large-\(n\) median; that bias is already disclosed. A 20-step extra refinement of the unresolved \(n=2000/4000\) seeds moved the risks by only \(10^{-6}\)–\(10^{-5}\) and left `relres` above the gate. A 128-bit run at \(n=200\) already extrapolates to about 33 minutes, above the frozen 10-minute probe, and is useless at \(n=4000\) or \(n=8000\) on one CPU thread. Changing the frozen gate after seeing the data would not be an official confirmation. No exact-risk rerun is launched in this window.


## Addendum, 12:58 KST (Stage 1 constructions collected; not a theorem)

Missing item (1) now has two independently constructed writeups of the same 10-point array, recorded in `PROOF_D3_STAGE1.md` and `PROOF_D3_STAGE1_OPUS.md`. They are author-checked but not confirmation-passed. Items (2)–(4) (the \(H^3\) cutoff identity, localisation / fill, and a complete median writeup with dual confirmation) remain open. A Stage 2 construction prompt is drafted at `review/prompt_construct_D3_stage2.md` and has not been launched. Cheap exact-risk numerics consistent with an \(O(1)\) median are in `NOTES_D3_NUMERICS.md`. The paper's \(d=3\) status remains a conjecture.


## Addendum, 13:08 KST (Stage 1 confirmation-passed)

Missing item (1) is now confirmation-passed. Frozen text: `y5x/FROZEN_D3_STAGE1.md` (Opus lemma, ρ_⋆=1/128, Λ=254), Codex xhigh PROVED / YES at 13:02 KST. The alternative Codex construction of the same array was also refereed by Opus max, PROVED / YES at 13:07 KST. Items (2)–(4) remain open. Stage 2 construction was launched at 13:07 KST. The paper's d=3 status remains a conjecture.


## Addendum, 13:42 KST (Stage 2 confirmation-passed; Stage 3 still open)

Missing item (2) is now confirmation-passed. Frozen text: `y5x/FROZEN_D3_STAGE2.md` (Opus construction of a local H^3 squared-cutoff identity and E(ηu) ≤ C_κ (r/ρ)^2 E(u), under a fill hypothesis). Codex xhigh PROVED / YES at 13:25 KST. The alternative Codex construction was also refereed by Opus max, PROVED / YES at 13:40 KST. Items (3)–(4) (high-probability fill / localisation on T^3, Class I–III expectations, and a complete median writeup with dual confirmation) remain open. The paper's d=3 status remains a conjecture.


## Addendum, 14:31 KST (Stage 3 not confirmation-passed)

Dual constructions of a median bound were written (`y5x/PROOF_D3_STAGE3_CODEX.md`, recovered `y5x/PROOF_D3_STAGE3_OPUS.md`). Cross-refereeing did not yield a clean dual PROVED / YES: Opus accepted the Codex writeup (YES, p=8/3, n≥6); Codex rejected the Opus writeup (NO) because of an adaptive nearest-neighbour exclusion that destroys i.i.d. uniformity of the remainder. Items (3)–(4) therefore remain open as a confirmed theorem. The paper's d=3 status remains a conjecture.
