### Executive Summary
1. **Core theorem holds, but the text contains two substantive fixable gaps in the lower bounds and several minor technical omissions.**
2. **All cubic and Matérn upper bounds (Lemmas 8–12), including the moment bound for $m_0$ in (B2) and the all-gap Matérn bounds, are algebraically and probabilistically sound.**
3. **Fatal-as-written flaw in $\mathcal{E}_{\mathrm{low}}^0$ (Lemma 3/7):** omitting $S_n\le 2n$ invalidates $h_2,h_n\ge\pi/(100n)=L$, breaking Lemma 7's claim at $n\ge 1600$ unless fixed by replacing $S_n\ge n/2$ with $S_n\in[n/2,2n]$.
4. **Unjustified explicit $N_0$ in Case (A) lower bound (Lemma 7):** $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ allows $\kappa h$ up to $2$, whereas Lemma 4 only proves $|A(\kappa h)|,|B(\kappa h)|$ bounded for qualitatively "sufficiently small" $\kappa h$.
5. **Minor gaps in Lemma 1 (B2 Euler–Lagrange), Lemmas 4–5 (denominator confusion), and §6 (quantile re-budgeting of $E_{\min}\ge 1/(8n)$)** prevent immediate acceptance without revision, though all are cleanly fixable.

---

### Specific Errors, Gaps, and Incomplete Steps

#### 1. Pruned isolation event $\mathcal{E}_{\mathrm{low}}^0$ and Lemma 7 (Fixable gap)
* **Quote (Lemma 3):** `$\mathcal{E}_{\mathrm{low}}^{0}=\bigl\{S_n\ge n/2,\ E_{i^*}\le 4/n,\ E_{i^*\pm 1}\ge 0.01,\ |y_{i^*+1}-y_{i^*}|\ge 1/2\bigr\}$` followed by `"On $\mathcal{E}_{\mathrm{low}}^{0}$ (and likewise on $\mathcal{E}_{\mathrm{low}}$)... $h_n,h_2\ge\frac{\pi}{100n},\dots,\max_j|y_j|\le 2\sqrt{\log n}$, and $h_{\max}\le 8\pi\log n/n$."`
* **Why it fails:** $\mathcal{E}_{\mathrm{low}}^0$ has no upper bound on $S_n$. Since $h_i = 2\pi E_i / S_n$, if $S_n > 2n$ on $\mathcal{E}_{\mathrm{low}}^0$, then $h_2$ and $h_n$ can fall strictly below $\pi/(100n)$. Consequently, Lemma 7's choice $L=\pi/(100n)$ fails Lemma 6's hypothesis $L \le h_2 \wedge h_n$ on $\mathcal{E}_{\mathrm{low}}^0$. (Additionally, $\max_j|y_j|\le 2\sqrt{\log n}$ and $h_{\max}\le 8\pi\log n/n$ do not hold on $\mathcal{E}_{\mathrm{low}}^0$ at all, only on $\mathcal{E}_{\mathrm{low}}$.)
* **Severity & fix:** Fixable with zero cost to the probability budget or $N_0$: change $S_n\ge n/2$ to $S_n\in[n/2,2n]$ in $\mathcal{E}_{\mathrm{low}}^0$ (and restrict the $\max|y_j|$ and $h_{\max}$ claims to $\mathcal{E}_{\mathrm{low}}$). Since $\{S_n\notin[n/2,2n]\}\subset\{|S_n-n|\ge n/2\}$ already obeys the exact same Chebyshev tail $\le 4/n$, the bound $0.3146+4/n$ and $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^0)\ge 0.68$ at $n\ge 1600$ remain valid. (Note that Theorem 1's asymptotic statement already holds on $\mathcal{E}_{\mathrm{low}}$ for $n\ge 158000$, where $S_n\le 2n$ is enforced.)

#### 2. Case (A) explicit threshold $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ (Fixable gap)
* **Quote (Lemma 7):** `"and at $n\ge\max(1600,\lceil\kappa\pi/200\rceil)$ in Case (A)."` Proof: `"The inverse constants of Lemma 5 are bounded on $z=\kappa L/2\in[0,1]$, i.e. as soon as $n\ge\max(1600,\lceil\kappa\pi/200\rceil)$, and $\kappa h\le 16\pi\kappa/n^2$ is even smaller, so the coefficients $A,B$ of Lemma 4 remain in the bounded range."`
* **Why it fails:**
  1. Lemma 4 only proves boundedness of $A(\kappa h), B(\kappa h)$ qualitatively `"with $\kappa h$ sufficiently small"` (`"say $|A|\le 1$ and $|B|\le 1/6$"`). At $\kappa = 200\cdot 1600/\pi$, one has $N_0=1600$, and at $n=1600$ the bound $16\pi\kappa/n^2$ equals $2$ (not "arbitrarily small"). Without an explicit bound on $A, B$ over $(0,2]$, $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ is unjustified.
  2. Lemma 4's parenthetical (`"the two-endpoint jet map is invertible for every $z>0$, because the denominators of Lemma 12 never vanish"`) conflates the Hermite endpoint map $(f(\pm a), f'(\pm a))$ of Lemma 12 (denominators $\sinh z\cosh z\pm z$) with the odd jet map $(s_a+s_b, q_b-q_a)$ of Lemma 4 (whose inversion via Lemma 12's formula $f''_{\mathrm{odd}}(a)=2q(z)v_+-\alpha(z)u_-$ divides by $\alpha(z)$, i.e., denominator $\sinh(2z)+2z$).
* **Severity & fix:** Fixable. Using Lemma 12's formula gives explicitly $A(\kappa h)=\frac{2q(z)}{\alpha(z)h}=\frac{\cosh(2z)-1}{z(\sinh(2z)+2z)}\in(0,1/2]$ and $B(\kappa h)=-\frac{1}{\alpha(z)h^2}=-\frac{\sinh(2z)-2z}{4z^2(\sinh(2z)+2z)}\in[-1/12,0)$ for all $z=\kappa h/2>0$; proving this in Lemma 4 makes $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ valid.

#### 3. Lemma 5 extraneous denominator remark (Minor expository defect)
* **Quote (Lemma 5):** `"because the non-collapsing basis below is jointly continuous on the compact rectangle $[0,1]\times[-1,1]$ and remains a basis, and the two-endpoint jet map is invertible at every $z\in[0,1]$ (Lemma 12's denominators for $z>0$, and the cubic Hermite theorem at $z=0$)."`
* **Why it is incomplete/misplaced:** Boundedness of $C_1(z), C_2(z)$ on $z\in[0,1]$ follows purely from continuity and positive definiteness of the Gram matrix $G(z)$ together with continuity of $\partial_u\Phi_k(z,\pm 1),\partial_u^2\Phi_k(z,\pm 1)$. Invertibility of the Hermite endpoint map is neither needed nor relevant here (it belongs to Lemma 12 Step 2). Harmless once noted.

#### 4. Lemma 1: (B2) Euler–Lagrange and (B3) spline existence (Minor gaps)
* **Quote (Lemma 1 proof):** `"Testing against compactly supported test functions in each $I_i$ gives the ODE. Integrating by parts against a general vanishing-at-nodes variation leaves only the jumps of $f''$ at the nodes, which must vanish, so $f\in C^2(\mathbb{T})$."`
* **Why it is incomplete:** In (B2), admissible variations $\phi$ must satisfy $\int_0^{2\pi}\phi=0$, so testing with mean-zero functions supported in $I_i$ gives $f_\infty^{(4)}=\text{const}_i$ (Lagrange multiplier) rather than $f_\infty^{(4)}=0$, and $C^2$ matching requires choosing $\phi\in H^2(\mathbb{T})$ vanishing at nodes with $\int_{I_k}\phi=0$ on each interval (still valid, since $f_\infty|_{I_i}$ has degree $\le 4$ and $f_\infty\in C^2(\mathbb{T})$). Also, existence of a (B3) minimizer $f_0$ is stated without proof in Lemma 1 (though it follows retroactively from invertibility of $(I+F)$ in Lemma 8).

#### 5. Quantile extension in §6 (Fixable omission)
* **Quote (§6):** `"the isolation constraints (the thresholds $4/n$, $0.01$, and $1/2$, and the Chebyshev tails) may be relaxed or tightened so that $\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 1-\delta/2>1-q$ for all large $n$"`
* **Why it fails as stated:** $\mathcal{E}_{\mathrm{low}}$ contains $\mathcal{E}_{\mathrm{up}}$, which enforces $E_{\min}\ge 1/(8n)$—an event with non-vanishing complementary probability $1-e^{-1/8}\approx 0.1175$. Thus $\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 1-\delta/2$ is impossible for $\delta<0.23$ unless one either works on the (corrected) $\mathcal{E}_{\mathrm{low}}^0$ or also relaxes $1/(8n)$ to $\delta/(8n)$ (which is likewise needed in $\mathcal{E}_{\mathrm{up}}$ for the (B1)/(B2) upper bound at small $\delta$). Also, for Lemma 11(B2) at quantile $1-\delta$, the truncation $\{|m_0|\le 10M_0\}$ must be tightened to $\{|m_0|\le M_0/\sqrt{\delta/4}\}$, and $N_0=N_0(\delta)$ depends on $\delta$ (and $\kappa,\alpha$), though it is uniform over $q\in[\delta,1-\delta]$.

#### 6. Minor notational slips (Non-fatal)
* **Lemma 9:** Writes $\int A_i^2, \int B_i^2$ for integrals over $[0,1]$ (omitting explicit definition of $A_i(x_i+th_i)=y_i(1-t)^2(1+2t)+y_{i+1}t^2(3-2t)$).
* **Lemma 11:** Writes $|s_i|\le \sum_j K_{ij}|w_j|$ right before bounding $|c_j|$ (actually uses $|(I+F)^{-1}_{ij}|\le K_{ij}$), and writes $d(i-1,j)\ge d(i,j)-1$ where the re-indexing $i-1\mapsto i$ uses $d(i,j)\ge d(i-1,j)-1$ (both true).
* **Lemma 12 Step 3:** Writes $m_i^3(h_{j-1}^{-2}+h_j^{-2}+\kappa^2)$ instead of $(m_{i-1}^3+m_i^3)$ (valid up to a factor of $2$ since $2^{-d(i,j)}\le 2\cdot 2^{-d(i-1,j)}$). Also §6 overstates that Lemma 12's $N_0$ depends on $\kappa$ from the Markov threshold, whereas Step 3's bound holds for all $n\ge 32$ with universal constants.

---

### Steps Checked and Verified Correct

* **Lemma 1 (Matérn RKHS & PD of $K_B$):** $\widehat{K}_0(\xi)=4\kappa^3/(\kappa^2+\xi^2)^2$, $a_k=2\kappa^3/(\pi(\kappa^2+k^2)^2)$, and the RKHS energy formula are exact; Vandermonde on $k=1,\dots,n$ proves strict PD of $K_B$ even for $c_0=0$.
* **Lemma 2 (constant-mode reduction):** Orthogonal splitting, sine-series Poincaré $\|h\|_{L^2(I_i)}^2\le h_i^4\pi^{-4}\|h''\|_{L^2(I_i)}^2$, integration against $p_i(x)=\frac12(x-x_i)(x_{i+1}-x)$ giving $C_\psi\ge 120/\sum h_i^5$, (B1) constant $1/(\sqrt{30}\pi)$, and the $C^1$-matched quartic bubble giving $C_\psi\le 720/\sum h_i^5$ and $720/\pi^4$ are all exact.
* **Lemma 3 (coupling & probabilities):** Starting the cyclic labelling at a uniform sample point eliminates wrap-around size bias and preserves conditional i.i.d. $\mathcal{N}(0,1)$ labels independent of $(E_i)$ and $i^*$. All numerical bounds check out: $\mathbb{P}(\mathcal{E}_{\mathrm{up}}^c)\le 1/8 + 4/n + 1/n + (10!-120^2)/(3600n) = 1/8 + 1009/n$; $\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge (0.835-1009/n)(0.70)-2/n \ge 0.58$ for $n\ge 158000$; $e^{-4}+2(1-e^{-0.01})+\mathrm{erf}(1/4) \approx 0.31454 < 0.3146$; and $0.3146+4/1600=0.3171 \implies P\ge 0.68$.
* **Lemma 5 (Hilbert inverses & Matérn basis):** Exact diagonal inverse Hilbert entries $(G_4^{-1})_{11}=1200$, $4(G_4^{-1})_{22}=25920$, $(G_5^{-1})_{11}=4800$, $4(G_5^{-1})_{22}=317520$ yield $C_1^{(3)}=20\sqrt{3}, C_2^{(3)}=72\sqrt{5}, C_1^{(4)}=40\sqrt{3}, C_2^{(4)}=252\sqrt{5}$. The rescaled basis $\Phi_0,\dots,\Phi_3$ is real-analytic, non-collapsing at $z=0$, and linearly independent on $[0,1]$.
* **Lemma 6 & 7 (deterministic bound & cubic $c$):** Disjointness of adjacent interiors for $n\ge 3$, the $\sqrt{2}$ Cauchy–Schwarz factor, $(C')^2=240(4+\sqrt{15})$, and $c=1/(2.048\cdot 10^9\cdot 240(4+\sqrt{15}))\approx 2.584\cdot 10^{-13}$ are exact. (Remark's $1/105, 1/140, 1/240, 1/480$ are also exact.)
* **Lemmas 8–10 (cubic upper bound):** The slope system $(I+F)s=w$ with $\|F\|_\infty=1/2$, $K_{ij}\le 2^{1-d(i,j)}$, $s_i^2\le 4\sum 2^{-d(i,j)}w_j^2$, pairing factor $6$, valid dropping of remaining constraints in $\mathbf{1}_{\mathcal{E}'}$ to decouple $E_a$ and $E_b$, $\mathbb{E}[E_a^3]=6$, $\int_{1/(8n)}^\infty t^{-2}dt=8n$, and $\frac{284}{35}+\frac{27648}{35}n\le 799n$ ($n\ge 1$) yielding $799n/(3196n)=1/4$ and $\mathbb{P}(R_n>3196n)\le 1/2$ for $n\ge 32$ are all exact.
* **Lemma 11 ((B1), (B2) upper bounds):** $A_1, A_2$ decomposition of $m_0$, $|c_j|\le 6T_j$, $|\beta_k|\le\frac{9}{4}\frac{T_k}{h_k}$, $\mathbb{E}[A_2^2\mid X]\le 4\sum\beta_k^2$, truncated bound $3072\pi^2/n$, Markov on $\{|m_0|\le 10M_0\}$, and $\|\psi\|_2=O((\log n)^2)$ are completely verified.
* **Lemma 12 (Matérn upper bound):** Explicit even/odd Hermite expressions, $f''(a)$, $0<(q-p)/(q+p)<1/2$, $\max(4/h,2\kappa)<q+p\le 5/h+10\kappa$, $\alpha\le 14/h^2+13\kappa^2$, $\beta<\kappa^2$, $L^2$ bounds on both $z\in(0,1]$ (compactness + $\Phi_k$) and $z\ge 1$ ($\sinh z\cosh z\pm z\ge e^{2z}/10$ and exact numerator identity), and Markov on $\mathcal{E}'$ ($n\ge 32$) without small $h_{\max}$ are all verified.

---

### Verdicts

* **LOWER BOUND (B3, cubic spline):** **PROVED-WITH-MINOR-GAPS** (complete on $\mathcal{E}_{\mathrm{low}}$ for $n\ge 158000$; $n\ge 1600$ on $\mathcal{E}_{\mathrm{low}}^0$ lacks $S_n\le 2n$).
* **UPPER BOUND (B3):** **PROVED**
* **CASES (B1) and (B2):** **PROVED-WITH-MINOR-GAPS** (upper bounds **PROVED**; lower bounds have minor (B2) Euler–Lagrange omission in Lemma 1 and the $\mathcal{E}_{\mathrm{low}}^0$ $S_n\le 2n$ bug for $n\ge 1600$).
* **CASE A (Matérn) LOWER:** **PROVED-WITH-MINOR-GAPS** (asymptotically valid for large $n(\kappa)$, but explicit $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ lacks boundedness of $A, B$ up to $\kappa h=2$ plus the $\mathcal{E}_{\mathrm{low}}^0$ bug).
* **CASE A (Matérn) UPPER:** **PROVED**

**OVERALL:** Not acceptable in an ICML/COLT appendix **as written**, but acceptable after the following minimal fixes:
1. Add $S_n\le 2n$ to $\mathcal{E}_{\mathrm{low}}^0$ in Lemma 3 and restrict the $\max|y_j|$ and $h_{\max}$ bounds to $\mathcal{E}_{\mathrm{low}}$.
2. Either prove $|A(\kappa h)|\le 1/2, |B(\kappa h)|\le 1/12$ for all $\kappa h>0$ via Lemma 12's formula, or drop the explicit $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ claim in Case (A).
3. Fix the denominator cross-reference in Lemma 4 and delete the misplaced Hermite-invertibility remark in Lemma 5.
4. In Lemma 1, handle mean-zero test functions in (B2) and note (B3) spline existence via Lemma 8; in §6, use corrected $\mathcal{E}_{\mathrm{low}}^0$ (or relax $E_{\min}\ge 1/(8n)$ in $\mathcal{E}_{\mathrm{low}},\mathcal{E}_{\mathrm{up}}$) and rescale the $m_0$ threshold in (B2).
