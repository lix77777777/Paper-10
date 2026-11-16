**Executive Summary**
1. The cubic-spline (B3) core is mathematically sound: the Hilbert-inverse constants, isolation-event scaling ($c \approx 2.584 \times 10^{-13}$ for $n\ge 1600$), cyclic tridiagonal Neumann bound, and repaired $3196n$ Markov bound all check out, modulo minor arithmetic/cross-reference slips.
2. Case (B1) follows cleanly via Lemma 2 and the raised $6392n$ threshold (once $\mathcal{E}_{\mathrm{up}}$ is defined), whereas Case (B2) relies on an **unproved** $O(1)$ second-moment bound for $m_0$ outsourced to `Hydrogen`.
3. The Matérn (Case A) lower bound has three local, fixable gaps in Lemmas 5–7: a collapsing basis at $z=0$, applying Lemma 5 to intervals of length $h_{\mathrm{adj}} \ge L$ while only controlling $\kappa L$, and omitting $A(\kappa h), B(\kappa h)$ from $C'(\kappa)$.
4. The Matérn (Case A) upper bound (Lemma 12) is explicitly a sketch; neither route derives the slope system, uniform $O((\kappa h)^2)$ error on $\mathcal{E}'$, or the Matérn interval $L^2$ upper bound.
5. Overall, the paper is **not ready for acceptance** as a complete COLT/ICML appendix until Lemma 12, the (B2) $m_0$ bound, and the Case A continuity/probability gaps are written out in full.

---

### Steps Checked and Verified Correct
* **Lemma 1 (characterisation):** $\widehat{K}_0(\xi)=4\kappa^3/(\kappa^2+\xi^2)^2$, $a_k=2\kappa^3/(\pi(\kappa^2+k^2)^2)$, the RKHS norm prefactor $1/(4\kappa^3)$, $C^2(\mathbb{T})$ matching, ODE $(\kappa^2-D^2)^2 f_A=0$, and $\alpha=c_1/(2\pi c_0)$ are exact. Vandermonde on $k=1,\dots,n$ (with $d_i e^{ix_i}$) gives positive definiteness for $c_0\ge 0$.
* **Lemma 2 (constant-mode reduction):** The 1D minimization $f_\alpha = f_0 - \frac{\alpha m_0}{C_\psi+\alpha}\psi$, Poincaré bound $\|h\|_{L^2(I_i)}^2 \le (h_i/\pi)^4 \|h''\|_{L^2(I_i)}^2$, $C_\psi \ge 120/\sum h_i^5$, (B1) bound $\frac{\alpha}{\sqrt{30}\pi} h_{\max}^4 \|f_0\|_{L^2}$, and (B2) bubble test function $C_\psi \le 720/\sum h_i^5$ are all exact.
* **Lemma 4 (polynomials $\le 4$):** $f(b)-f(a) = \frac{h}{2}(s_a+s_b) - \frac{h^2}{12}(q_b-q_a)$ is exact on $1,x,x^2,x^3,x^4$.
* **Lemma 5 (exact Hilbert inverses):** Via shifted orthonormal Legendre polynomials on $[0,1]$, $C_1^{(3)}=20\sqrt{3}$ ($1200$), $C_2^{(3)}=72\sqrt{5}$ ($25920=4\cdot 6480$), $C_1^{(4)}=40\sqrt{3}$ ($4800$), $C_2^{(4)}=252\sqrt{5}$ ($317520=4\cdot 79380$), and $L^{-3/2}, L^{-5/2}$ scalings are exact.
* **Lemma 6 & 7 (cubic constants):** For $n\ge 3$ (disjoint left/right intervals), the $\sqrt{2}$ Cauchy–Schwarz step gives $(C')^2 = 2(10\sqrt{3}+6\sqrt{5})^2 = 240(4+\sqrt{15})$ and degree-$\le 4$ $C'=\sqrt{2}(20\sqrt{3}+21\sqrt{5})$. On $\mathcal{E}_{\mathrm{low}}$, $h_1 \le 16\pi/n^2$ and $h_n, h_2 \ge L=\pi/(100n)$ satisfy $h_1 \le L$ iff $n\ge 1600$, yielding $c=1/(2.048\cdot 10^9(C')^2) \approx 2.584\times 10^{-13}$.
* **Lemmas 8, 9, 10 (cubic upper bound):** $\mathbb{P}((\mathcal{E}')^c)\le 4/n + (1-e^{-1/8})\le 1/4$ for $n\ge 32$. $(I+F)s=w$ with $\|F\|_\infty=1/2$, $K_{ij}\le 2^{1-d(i,j)}$, and $s_i^2 \le 4\sum_j 2^{-d(i,j)} w_j^2$ are valid. Lemma 9's $2h_i(y_i^2+y_{i+1}^2)+\frac{4}{105}h_i^3(s_i^2+s_{i+1}^2)$ is valid. In Lemma 10, $\mathbb{E}[\Delta_k^2\mid X]=2/h_k^2$ and negative correlation of adjacent $\Delta$'s give $\mathbb{E}[w_j^2\mid X]\le \frac{9}{2}(h_{j-1}^{-2}+h_j^{-2})$; pairing shifts yields $6=1+2+2+1$, prefactor $\frac{72}{35\pi}$; dropping $\mathbf{1}_{\mathcal{E}'}\le \mathbf{1}_{\{E_b\ge 1/(8n)\}}$ and $S_n\ge n/2$ with independence of $E_a,E_b$ ($a\neq b$), $\mathbb{E}[E_a^3]=6$, $\int_{1/(8n)}^\infty t^{-2}dt=8n$, and $\sum_{a\neq b}2^{-d(a,b)}\le 2n$ yields the exact leading coefficient $\frac{27648}{35}n$ and valid threshold $3196n = 4\cdot 799n$.

---

### Specific Errors, Unjustified Steps, and Gaps

1. **Case (A) upper bound (Lemma 12 — *Fatal as written / Sketch-only*):**
   Explicitly labeled a *sketch*, neither route is complete:
   * *Route 1:* Never defines $p, q, u, \alpha(z)$ or derives $(I+F^{(A)})s=w^{(A)}$; never proves $q+p>\max(4/h, 2\kappa)$, $\alpha(z)=\frac{12}{h^2}(1+O((\kappa h)^2))$, or $\mathbb{E}[(w_j^{(A)})^2\mid X]\le C(h_{j-1}^{-2}+h_j^{-2}+\kappa^2)$ (relying on `Hydrogen` and high-precision checks). Crucially, $\alpha(z)=\frac{12}{h^2}(1+O((\kappa h)^2))$ is claimed while closing Markov on $\mathcal{E}'$, where $h_i$ can be $\Theta(1)$ so $\kappa h_i$ is not small; uniformity over $h_i\in(0,2\pi]$ is unproved. Moreover, the Matérn analogue of Lemma 9 (interval $L^2$ upper bound using $m_i=\min(h_i/2,1/\kappa)$) is neither stated nor proved.
   * *Route 2:* Gives only a verbal claim that local energy differs from cubic by $O(z^2)$, without proving off-diagonal row sums stay $\le \rho < 1$, bounding the load vector $w^{(A)}$ (which contains non-difference $y$-terms since constants are not annihilated by $(\kappa^2-D^2)^2$), or proving the interval $L^2$ bound. Also invokes $h_{\max}\le h_*$ "with probability tending to one on $\mathcal{E}_{\mathrm{low}}$", whereas $\mathcal{E}_{\mathrm{low}}$ is unnecessary and has probability $<0.73$ (one should work on $\mathcal{E}'\cap\{E_{\max}\le 2\log n\}$).

2. **Case (B2) $m_0$ second-moment bound & undefined $\mathcal{E}_{\mathrm{up}}$ (Lemma 11, Lemma 7 — *Substantive omission / Fixable*):**
   * *Unproved moment:* Lemma 11 asserts `"Hydrogen's expansion of m_0 as a linear form in the labels, together with the same geometric bound on the slope inverse, yields E[1_{E_up} m_0^2] ≤ M_0^2 = O(1)"` and mentions undefined $c_j, T_j$ (`"|c_j| ≤ 4 T_j should be 6 T_j"`). No formula for $m_0$ or proof is given. This is non-trivial because naively bounding $|h_i^2-h_{i-1}^2|\le h_{\max}^2$ against $h_j^{-1}$ loses $(\log n)^4$; one must actually use the $(h_i^2-h_{i-1}^2)$ structure (cancelling $h_j^2/h_j=h_j$ and integrating $h_a^4/h_b^2$ for $a\neq b$ on $\mathcal{E}'$).
   * *Undefined $\mathcal{E}_{\mathrm{up}}$:* Lemma 11 cites `"the event E_up ⊂ E' of Lemma 3 (which includes the bounds on E_max and ∑ E_j^5)"`, which is never defined in Lemma 3. Worse, Lemma 2 gives $\frac{h_{\max}^4}{\sum h_i^5} = \frac{S_n}{2\pi}\frac{E_{\max}^4}{\sum E_i^5}$, so $\mathcal{E}_{\mathrm{up}}$ **must also include $S_n \le 2n$** (missing from Lemma 11's parenthetical) to conclude $\|\psi\|_2=O((\log n)^2)$. Also, the complementary probability is $O(1/n)$ (specifically $\le 1006/n$), not $O((\log n)/n)$ (though adding it to $3/8$ does not double-count $(\mathcal{E}')^c$).
   * *Lemma 7 (B2) lower bound:* Cites `"the (B2) argument of Lemma 12"` (wrong number: Lemma 11) and inherits the unproved $m_0$ bound (even though Lemma 6 with degree-4 constants proves the (B1)/(B2) lower bound directly on $\mathcal{E}_{\mathrm{low}}$ without Lemma 2).

3. **Case (A) lower bound gaps (Lemmas 5, 6, 7 — *Fixable*):**
   * *Collapsing basis in Lemma 5:* The proof claims `"the four fundamental solutions e^{±κx}, xe^{±κx} ... have power series in z that converge to {1,x,x^2,x^3} as z→0"`. False: on $[-1,1]$ with $\kappa x = zu$, $e^{\pm zu}\to 1$ and $u e^{\pm zu}\to u$, so the basis collapses to $\mathrm{span}\{1,u\}$ and $G(0)$ is singular. One must exhibit a non-degenerate basis (e.g. $\cosh(zu)$, $\sinh(zu)/z$, $u\sinh(zu)/z$, $3(zu\cosh(zu)-\sinh(zu))/z^3$).
   * *$L$ vs. $h_{\mathrm{adj}}$ in Lemmas 6 & 7:* Lemma 6 applies Lemma 5 to `"each adjacent interval of length at least L"`, claiming Case (A) holds `"as soon as κL is sufficiently small"`, and Lemma 7 invokes only `"κL→0 on E_low"`. Because $C_j(\kappa h_{\mathrm{adj}}/2)$ depends on $h_{\mathrm{adj}} \ge L$, bounding $\kappa L$ does not bound $\kappa h_{\mathrm{adj}}$! This makes Lemma 6's deterministic Case (A) statement unproved as written. Fix: restrict $f_A$ to subintervals of exact length $L$ inside each adjacent interval (where the ODE still holds and $\|f_A\|_{L^2(\mathrm{sub})}\le \|f_A\|_{L^2(\mathrm{adj})}$), or in Lemma 7 appeal to $\kappa(h_2\vee h_n)\le \kappa h_{\max}\to 0$ on $\mathcal{E}_{\mathrm{low}}$.
   * *Missing $A(\kappa h), B(\kappa h)$ in Lemma 6 and smooth boundary extension:* Lemma 6 uses the cubic $1/2, 1/12$ in $C'$ without accounting for $A(\kappa h), B(\kappa h)$ from Lemma 4 in Case (A), and should note explicitly that $f_A|_{\overline{I_i}}$ extends smoothly to the endpoints (since $e^{\pm\kappa x}, x e^{\pm\kappa x}$ are entire) and $n\ge 3$ makes adjacent intervals disjoint.

4. **Probability budget of $\mathcal{E}_{\mathrm{low}}$ (Lemma 3 — *Fixable arithmetic slip*):**
   The text states: `"Summing failure probabilities yields P(E_low^c) ≤ 0.42 for large n."` Summing its own bounds gives $1/8 + 0.02 + 0.02 + 0.30 = 0.465 > 0.42$ (yielding $0.535 < 0.58$; even exact values give $0.1175+0.0183+0.0199+0.2763 = 0.4320 > 0.42$, i.e. $0.568 < 0.58$). Note that $0.535 > 1/2$ already suffices for the median, and $\ge 0.58$ *is* true via mutual independence of $E_{i^*}$, $\tilde E_{i^*\pm 1}$, and $y_{i^*+1}-y_{i^*}$: $(1-\frac{1}{8}-0.02)(1-0.02)(1-0.30) - O(1/n) \approx 0.5865 - O(1/n)$ (or omit $E_{\min}\ge 1/(8n)$ from $\mathcal{E}_{\mathrm{low}}$).

5. **Unproved quantile extension (Theorem 1 — *Fixable*):**
   `"In particular, the same two-sided bound holds with the median replaced by any quantile in a compact sub-interval of (0,1), after adjusting c,C,N_0."` This is *not* a corollary ("In particular") of a median bound; one must re-parameterize the thresholds in $\mathcal{E}'$ and $\mathcal{E}_{\mathrm{low}}$ to push both probabilities above $1-\delta$ for arbitrary $\delta\in(0,1/2)$.

6. **Minor arithmetic typo and wrong cross-references (*Trivial fixes*):**
   * *Lemma 10:* `4 + 72/(35π)(2π)` equals $\frac{284}{35}$, not $\frac{144}{35}$ (the `$4+$` was dropped; $\frac{284}{35}+\frac{27648}{35}n \le 799n$ still holds for all $n\ge 1$).
   * *Lemma 8:* `"dividing by 2(h_{i-1}^{-1}+h_i^{-1})"` should be $4(h_{i-1}^{-1}+h_i^{-1})$.
   * *§3 Remark:* Computing $\lambda_1 \le 1600/n$ before writing $|s_n|\le 12\sqrt{\log n}/h_1$ hides how $h_1$ cancels; one needs $\lambda_1 \le h_1/h_n$ directly.
   * *Misnumbered lemmas:* §0 cites `(Lemma 8)` and `(Lemma 11)` instead of **Lemma 7** and **Lemma 10**; §3 Remark cites `Lemma 9` twice instead of **Lemma 8**; Lemma 7 cites `Lemma 12` instead of **Lemma 11**.

---

### Verdicts

* **LOWER BOUND (B3, cubic spline):** `PROVED-WITH-MINOR-GAPS`
* **UPPER BOUND (B3):** `PROVED-WITH-MINOR-GAPS`
* **CASES (B1) and (B2):** `SKETCH-ONLY` *(B1 alone is `PROVED-WITH-MINOR-GAPS`, but B2 relies on an unproved $m_0$ bound)*
* **CASE A (Matérn) LOWER:** `PROVED-WITH-MINOR-GAPS`
* **CASE A (Matérn) UPPER:** `SKETCH-ONLY`
* **OVERALL:** **No — I would not accept this as a complete proof in an ICML/COLT appendix as written.**

**Minimal changes required for acceptance:**
1. Write a self-contained proof of **Lemma 12** (Matérn system derivation, row-sum and $q+p$ proofs, Matérn interval $L^2$ upper bound with $m_i$, and uniform $\mathbb{E}[(w_j^{(A)})^2\mid X]$ bound across all $h_i\in(0,2\pi]$, or an explicit Route 2 $O(z^2)$ perturbation proof on $\mathcal{E}'\cap\{E_{\max}\le 2\log n\}$).
2. Prove $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}} m_0^2]=O(1)$ explicitly for **(B2)** (expanding $m_0=\sum c_j y_j$, defining $T_j$, proving $|c_j|\le 6 T_j$), define $\mathcal{E}_{\mathrm{up}}$ (including $S_n\le 2n$) in Lemma 3, and simplify Lemma 7's (B1)/(B2) lower bound to apply Lemma 6 directly.
3. Fix **Case A lower bound**: replace $e^{\pm\kappa x}, x e^{\pm\kappa x}$ in Lemma 5 with a non-collapsing rescaled basis; apply Lemma 5 to length-$L$ subintervals in Lemma 6 (incorporating $A(\kappa h), B(\kappa h)$) and state smooth endpoint extension and $n\ge 3$ disjointness.
4. Fix **Lemma 3**'s $\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 0.58$ justification using independence (or drop $E_{\min}\ge 1/(8n)$ from $\mathcal{E}_{\mathrm{low}}$), and parameterize $\mathcal{E}', \mathcal{E}_{\mathrm{low}}$ by $\delta\in(0,1/2)$ to prove Theorem 1's general-quantile statement.
5. Correct the Lemma 10 `$4+$` omission ($\frac{284}{35}$), Lemma 8's divisor $4$, the four misnumbered lemma references, and remove citations to unpublished drafts/scripts as proof substitutes.
