- **Repairs (i)–(ii) succeed:** $\mathcal{E}_{\mathrm{low}}^0$ now includes $S_n\le 2n$ without claiming $\max|y|$ or $h_{\max}$, and Lemma 4 proves $A(t)\in(0,1/2]$, $B(t)\in[-1/12,0)$ for all $t>0$, justifying $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$.
- **Repair (iii) is half-fixed:** Re-budgeting $\mathcal{E}_{\mathrm{low}}^0$ closes the lower-bound quantile gap, but the upper-bound (B2) quantile argument uses the unscaled $M_0$ instead of $M_0(\delta)=\Theta(\delta^{-1/2})$.
- **One proof slip in Lemma 1 (B1):** Its proof cites the (B3)/(A) ODE phrasing rather than the true (B1) Euler–Lagrange equation $f_\alpha^{(4)}=-\alpha\int_0^{2\pi}f_\alpha$.
- **Core calculations verified:** All Hermite/Hilbert inverse constants, Neumann majorants, truncated expectations, and Matérn Step 1–3 bounds check out.
- **Readiness:** B3 and Case A are proved; (B1)/(B2) need two small local fixes (plus stripping internal file/experiment notes) before an ICML/COLT appendix.

---

### Check of the Three Repairs

**(i) Pruned event $\mathcal{E}_{\mathrm{low}}^0$:** Closed. Defining $\mathcal{E}_{\mathrm{low}}^0=\{S_n\in[n/2,2n],\,E_{i^*}\le 4/n,\,E_{i^*\pm 1}\ge 0.01,\,|y_{i^*+1}-y_{i^*}|\ge 1/2\}$ uses two-sided Chebyshev $\mathbb{P}(|S_n-n|>n/2)\le 4/n$, yielding $\mathbb{P}((\mathcal{E}_{\mathrm{low}}^0)^c)\le e^{-4}+2(1-e^{-0.01})+\mathrm{erf}(1/4)+4/n\le 0.3146+4/n\le 0.32$ for $n\ge 1600$. Both $h_1\le 16\pi/n^2$ and $h_2,h_n\ge\pi/(100n)$ hold, and neither $\max_j|y_j|$ nor $h_{\max}$ is claimed on $\mathcal{E}_{\mathrm{low}}^0$ or used in Lemma 7 ($\mathcal{E}_{\mathrm{low}}$ is confined to the unused alternatives).

**(ii) Lemma 4 and Case (A) cutoff:** Closed. From Lemma 12 Step 1 (which does not depend on earlier lemmas), $f''_{\mathrm{odd}}(a)=2q(z)v_+-\alpha(z)u_-$ rearranges with $t=\kappa h=2z$ to $A(t)=\frac{2(\cosh t-1)}{t(\sinh t+t)}$ and $B(t)=\frac{t-\sinh t}{t^2(\sinh t+t)}$ with $A(0)=1/2$, $B(0)=-1/12$. For $t>0$, $\psi^{(4)}(t)=t\sinh t>0$ with $\psi^{(0..3)}(0)=0$ proves $A(t)\in(0,1/2]$, and $\xi(t)=\sum_{m\ge 2}\frac{4m^2+2m-12}{(2m+1)!}t^{2m+1}>0$ proves $B(t)\in[-1/12,0)$. Combined with Lemma 5's uniform bounds on $z=\kappa L/2=\kappa\pi/(200n)\le 1$, Lemma 7's cutoff $N_0=\max(1600,\lceil\kappa\pi/200\rceil)$ is rigorous.

**(iii) Quantile extension (§6):** Partially closed. For the lower bound, re-budgeting $\mathcal{E}_{\mathrm{low}}^0$ avoids the non-vanishing $\{E_{\min}\ge 1/(8n)\}$ tail: relaxing $4/n$ and tightening $0.01$, $1/2$, and Chebyshev gives $\mathbb{P}(\mathcal{E}_{\mathrm{low}}^0)\ge 1-\delta/2>1-q$ for $q\in[\delta,1-\delta]$ and $n\ge N_0(\delta,\kappa)$. However, a new scaling slip appears in the upper-bound (B2) quantile step (quoted below).

---

### Remaining Gaps and Imprecisions

1. **§6 (B2) quantile truncation uses unscaled $M_0$:**
   > "the (B2) truncation may be tightened to $\{|m_0|\le M_0/\sqrt{\delta/4}\}$"
   When $\mathcal{E}_{\mathrm{up}}$ is re-budgeted to $E_{\min}\ge\eta(\delta)/n$ with $\eta(\delta)=\Theta(\delta)$, Lemma 11's estimate $\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}(\delta)}h_i^4/h_k^2]\le\frac{384\pi^2}{n\eta(\delta)}$ inflates the truncated second moment of $m_0$ to $M_0(\delta)^2=\Theta(1/\delta)$. Using the fixed $M_0$ from $\eta=1/8$ only bounds the truncation failure probability by $O(1)$, not $\delta/4$; the threshold must be $M_0(\delta)/\sqrt{\delta/4}=\Theta(1/\delta)$.

2. **§6 quantile failure budget is non-strict:**
   > "so that $\mathbb{P}(R_n>C(\delta)n)\le\delta\le 1-q$."
   At $q=1-\delta$, $\le\delta$ gives $\mathbb{P}(R_n\le C(\delta)n)\ge 1-\delta=q$, which permits an upper quantile $>C(\delta)n$ if the CDF has an atom or flat spot at $C(\delta)n$. Budgeting the failure sum strictly below $\delta$ (e.g., $\le 3\delta/4<\delta$) removes this edge case.

3. **Lemma 1 proof (B1) ODE and integration by parts:**
   > "Testing against compactly supported test functions in each $I_i$ gives the ODE in Cases (A) and (B1)/(B3)."
   No ODE is stated for (B1) in Lemma 1, and the Euler–Lagrange equation of $J_\alpha$ on $I_i$ is $f_\alpha^{(4)}=-\alpha\int_0^{2\pi}f_\alpha$ (a constant), not $0$. Consequently, the subsequent integration by parts against vanishing-at-nodes variations $\phi$ in (B1) must retain the $\alpha(\int f_\alpha)(\int\phi)$ term to cancel $\int f_\alpha^{(4)}\phi$.

4. **Minor presentation/precision points (non-fatal):**
   - Lemma 11: `"(numerically $M_2\le(81/4)\cdot 3\cdot 6144\pi^2$, plus a vanishing diagonal contribution $\sum_i h_i^2=O((\log n)/n)$ on $\mathcal{E}_{\mathrm{up}}$)"` has inverted phrasing ($M_2$ must exceed the sum of both terms; using $\sum_i h_i^2\le 4\pi^2$ yields a clean finite $M_2$ for all $n\ge 3$).
   - §6: Claiming $N_0=9000$ for (B1) works only because Theorem 1 permits $C$ to depend on $c_0/c_1$ (absorbing the $\alpha$-dependent $1+o(1)$ factor of Lemma 11 at $n=9000$); this should be stated explicitly. Conversely, `"plus a $\kappa$-dependent but finite $n$ for the upper bound of Lemma 12, coming only from the Markov threshold"` is overly conservative, as Lemma 12 Step 3's constants are uniform in $\kappa$ and $n\ge 32$ already suffices.
   - Internal paths (`y5x/...`) and §8 experimental status notes do not belong in a published ICML/COLT appendix.

---

### Verdicts

- **LOWER BOUND (B3):** PROVED
- **UPPER BOUND (B3):** PROVED
- **(B1) and (B2):** PROVED-WITH-MINOR-GAPS
- **CASE A LOWER:** PROVED
- **CASE A UPPER:** PROVED

**OVERALL:** Not as currently written; **accept after the following minimal changes:**
1. In Lemma 1's proof, state the (B1) Euler–Lagrange equation $f_\alpha^{(4)}=-\alpha\int_0^{2\pi}f_\alpha$ and retain $\alpha(\int f_\alpha)(\int\phi)$ in the integration by parts for $C^2$ continuity.
2. In §6, replace $M_0$ by $M_0(\delta)=\Theta(\delta^{-1/2})$ in $\{|m_0|\le M_0(\delta)/\sqrt{\delta/4}\}$ and budget the upper-bound quantile failure probability strictly below $\delta$ (e.g., $\le 3\delta/4$).
3. Clean up the Lemma 11 $M_2$ parenthetical, note that $C$ absorbs the $\alpha$-dependence at $N_0=9000$ in (B1), and remove internal script/experiment references (`y5x/...`, §8 status notes).
