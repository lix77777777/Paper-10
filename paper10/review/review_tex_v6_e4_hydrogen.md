Both Proposition 3.4 (`prop:Efour`) and `proof_d2.tex` (Parts I and II) are mathematically sound and support the main-text two-sided theorem (`\dTwotheoremtrue`).
In Proposition 3.4, the corrected recurrence count ("one application" for $S_4$, "two further applications" for $S_8$), the polynomial $p(c)$, the partial-fraction expansion, and the closed form $(56+3\sqrt3)/70$ check out identically.
Part I of `proof_d2.tex` gives a complete proof of the $\Omega(\log n)$ median lower bound via $5$-isolated-pair competitors, Gagliardo--Slobodeckij super/subadditivity, and local Gagliardo--Nirenberg inequalities.
Part II faithfully transcribes the $v6$ squared-cutoff energy identity and localization proof for the matching $O(\log n)$ upper bound for all $n\ge 2$, with no dropped factors, wrong exponents, broken displays, or mathematical gaps across (1)--(35).
Only minor notation/transcription slips remain (`f` for `f_n` before (35), strict $\rho_k<D_{\mathbb T}/8$ before (26), fourfold reuse of `t`, implicit `J` in `M_{i,J}`, cross-part symbol reuse, and internal `\tag{1}`--`\tag{35}`), none compromising validity.

---

### 1. Review of Proposition 3.4 (`prop:Efour`, Appendix A)

Every algebraic and analytic step as written in the TeX is exact:
- **Recurrence**: From $S_s(t)=\zeta(s,t)+\zeta(s,1-t)$ on $(0,1)$ and $\partial_a\zeta(s,a)=-s\,\zeta(s+1,a)$, one obtains $S_s''(t)=s(s+1)S_{s+2}(t)$. Setting $u=\sin^{-2}(\pi t)$ gives $S_2(t)=\pi^2 u$; one application yields $S_4(t)=\pi^4(u^2-\tfrac23 u)=\pi^4\frac{2+\cos(2\pi t)}{3\sin^4(\pi t)}$. Two further applications yield $S_6(t)=\pi^6(u^3-u^2+\tfrac2{15}u)$ and
  \[
  S_8(t)=\pi^8\Bigl(u^4-\frac43 u^3+\frac25 u^2-\frac4{315}u\Bigr)
  =\pi^8\frac{p(\cos(2\pi t))}{\sin^8(\pi t)}.
  \]
  Substituting $u^{-1}=\sin^2(\pi t)=\frac{1-c}{2}$ ($c=\cos(2\pi t)$) gives exact coefficients $p(c)=\frac{136}{315}+\frac{33}{70}c+\frac{2}{21}c^2+\frac{1}{630}c^3$ (consistent at $c=1,0,-1,-1/2$ with $1$, $\frac{8 S_8(1/2)}{\pi^8}=\frac{136}{315}$, $\frac{S_8(1/2)}{\pi^8}=\frac{17}{315}$, and $\frac{81}{256}\frac{S_8(1/3)}{\pi^8}=\frac{123}{560}$).
- **Ratio and expansion**: Dividing by $S_4(t)^2=\pi^8\frac{(2+c)^2}{9\sin^8(\pi t)}$ gives $\frac{9p(c)}{(2+c)^2}$, extending continuously to $1$ at $t\to 0,1$ ($p(1)=1$). Expanding $p(u-2)=Au^3+Bu^2+Cu+D$ correctly gives $A=\frac{1}{630}$, $B=\frac{3}{35}$, $C=\frac{23}{210}$, $D=-\frac17$.
- **Integration**: With $\theta=2\pi t$ and parity, $E(4)=\frac9\pi\int_0^\pi\frac{p(\cos\theta)}{(2+\cos\theta)^2}\,d\theta$. The four integrals ($2\pi$, $\pi$, $\pi/\sqrt3$, $2\pi/(3\sqrt3)$) yield
  \[
  9\Bigl(\frac{2}{630}+\frac{3}{35}+\frac{23}{210\sqrt3}-\frac{2}{21\sqrt3}\Bigr)
  =9\Bigl(\frac{4}{45}+\frac{1}{70\sqrt3}\Bigr)
  =\frac45+\frac{3\sqrt3}{70}
  =\frac{56+3\sqrt3}{70}.
  \]

---

### 2. Review of `proof_d2.tex` — Part I (Lower Bound)

No mathematical gaps or broken displays were found:
- **Theorem alignment**: The preamble and theorem statement match `\ifdTwotheorem` in the main text, and the Fourier transform $6\pi\kappa^3(\kappa^2+|\xi|^2)^{-5/2}$ of $(1+\kappa|x|)e^{-\kappa|x|}$ on $\mathbb R^2$ is exact.
- **Lemma L1**: Parseval on $\mathbb T^2$ with $\frac12|k|^4\le\sum_{|\alpha|=2}k^{2\alpha}\le|k|^4$ and the rescaled integral $\int_{[-\pi,\pi)^2}\frac{4\sin^2(k\cdot z/2)}{|z|^3}\,dz\asymp |k|$ proves norm equivalence. Disjoint superadditivity is immediate. In (3), splitting $\mathbb T^2\times\mathbb T^2$ over $B_0,\dots,B_M$ ($r_m\le\pi/4$ prevents wrap-around), bounding $\int_{\mathbb T^2\setminus B_m}d(x,y)^{-3}\,dy\le 2\pi/r_m$, and lower-bounding the annulus integral by $\pi/(9r_m)$ yields $1+4\cdot(2\pi)/( \pi/9)=73$.
- **Competitor & Lemma L2**: Disjointness of dilated balls $B(\cdot,R/3)$ holds in all three pairings ($\frac45>\frac23$ for vertex-disjoint 5-isolated pairs, $\frac9{10}>\frac23$ for singleton vs pair). Scaling $[D^2(u(\cdot/r))]_{H^{1/2}}^2=r^{-3}[D^2 u]_{H^{1/2}}^2$ gives the local and $\psi_i$ bounds. On $\{h_{\min}\ge\delta/n\}$ ($\delta=1/2$, $\mathbb P(h_{\min}<\delta/n)\le\delta^2/(8\pi)<0.01$), all four sample-geometry sums bound cleanly by $O(n^{5/2})$ for singletons and $O(n^{5/2}\log n)$ for 5-isolated pairs.
- **Lemma L3 & Final Proof**: Rescaling to $B(0,1)$, applying a Stein/higher-order-reflection extension, and optimizing $\Lambda_0=(\|g\|_{\dot H^{5/2}}/\|g\|_{L^2})^{2/5}$ in Fourier Cauchy--Schwarz gives the stated Gagliardo--Nirenberg exponent $(1/5, 4/5)$ and cancels exterior $R$ powers. In the main proof, the even-$m_n$ checkerboard ($K_n=(m_n/2)^2\ge 9n/64$, $R=\tfrac34 s_n<\pi/4$ for $n\ge 64$) gives $\mathbb E[S]\ge c_1\log n$, $\operatorname{Var}(S)=o((\mathbb E[S])^2)$, and $\mathbb P(\Omega_n)>1/2$. On $\Omega_n$, good/bad cell splitting with non-circular parameter ordering ($C_{\mathrm{hi}}$ before $\varepsilon$) yields $R_n\ge\frac{\varepsilon c_1}{16\pi^2}\log n$.

---

### 3. Review of `proof_d2.tex` — Part II (v6 Transcription, Upper Bound)

The transcription faithfully preserves all constants, exponents, scalings, and edge-case fixes:
- **(1)--(4)**: Heat-kernel representation (1), kernel derivative bounds (2) and lower bound $W_\kappa(z)\ge c\,d(z,0)^{-3}$, and (4) are exact. In (3), the explicit $P_2$-unisolvent nodes $\xi_\ell\in[1/4,3/4]^2$ (separation $1/4$, $\rho_\star<1/8$, $a_{\mathrm{cov}}>1/\rho_\star$, $c_0=2a_{\mathrm{cov}}$) force distinct zeros inside $(1/8,7/8)^2$ with uniform Lebesgue constant $\Lambda$, and working directly on small covering squares $Q$ avoids large-chart wrap-around. The constant-selection order $\rho_\star\to a_{\mathrm{cov}}\to(c_0,h_0)\to\varepsilon\to b_\star\to K_0$ (with $a_{\mathrm{fill}}\to b_\star$) is acyclic.
- **(5)--(26) (Fill & Localization)**: Grid-cover union bound gives (5)--(6), valid conditionally after excluding $\le 3$ indices when $n\ge 6$ ($N\ge n-3\ge n/2$). Under $K=\lceil 2\log_2(2+M)\rceil+K_0$, (9)--(13) hold because $c_0 r_j<\rho_j/2$ keeps sampling neighbourhoods inside $U_j\subset B(z,3\rho_j)\subset B(z,8\rho_j)$. Commutator interpolation (14), the squared-cutoff identity (15) via $(s-t)(\mu^2 s-\nu^2 t)=(\mu s-\nu t)^2-st(\mu-\nu)^2$, noncore bounds (17)--(19), and core integration by parts (20)--(22) (exploiting $d(x,y)\ge c\rho_j$ on $\operatorname{supp}\zeta$ so $\rho_j^{-5}\le \rho_k^{-2}\rho_j^{-3}$ and $\rho_j^{-4}\rho_k^{-1}\le\rho_k^{-2}\rho_j^{-3}$) yield $\mathcal E(\eta u)\le C(r_k/\rho_k)\mathcal E(u)$ in (24). Summing (25) (covering both $r_{K+3}\ge h_0$ and $r_{K+3}<h_0$ even if $B(z,\rho_{K+3})=\mathbb T^2$) and (26) produces (8) with $L^5 M^3$.
- **(27)--(35) (Expected trace & Median)**: Three-class energy bounds (27) match 2D $H^{5/2}$ scaling. Class I (29) gives $O(n L^2)=O(1)$; Class II (30) gives $O(L^5 n^3 \int_0^{L/8} h^{-3} h\,h^2\,dh)=O(n^3 L^6)=O(1)$. For Class III, (31)--(33) apply layer-cake representation to $t_{ib}^{-3/2}$ ($\le Cn^{3/4}$) and Hölder $(3,3/2)$ with $\mathbb E[M_{i,J}^9\mid X_i,X_b]\le C$ to obtain $Cn^{1/2}$ without assuming independence of $M_{i,J}$ and $t_{ib}$. On $G$, (34) cancels $L^5 n^{5/2}=1$ to give $O(\log n)$, (35) gives $\mathbb P(R_n>4C_\kappa\log n)\le\frac18+\frac14<\frac12$ for $n\ge 6$, and $2\le n<6$ follows from a.s. invertibility of the strictly positive-definite Matérn Gram matrix.

### 4. Specific Minor Slips / Residual Collisions Quoted

1. **Dropped subscript before (35)**: `f=\sum_i y_i\psi_i` omits the subscript `_n` on `f_n` used in the theorem and Part I.
2. **Strict vs non-strict inequality in (26)**: Before (26), `"For a nonempty \mathcal A_j, j\ge K+3, apply (24) at k=j-3. Its radius satisfies \rho_k<D_{\mathbb T}/8"`. If $\rho_j=D_{\mathbb T}$ exactly, $\mathcal A_j=\{\rho_j\le d(x,z)<2\rho_j\}$ is a single point (nonempty, measure zero), giving $\rho_k=D_{\mathbb T}/8$ rather than strict `<`. Harmless because $|\mathcal A_j|=0$ and (24) holds for $\rho_k\le D_{\mathbb T}/8$.
3. **Implicit set-neighbourhood notation**: `V_{c_0 h}` in (3) and `(\mathcal A_j)_{c_0 r_j}` before (9) are introduced only verbally via `"a c_0h-neighbourhood of a region V"`.
4. **Overloading of `t` in Part II**: `t` denotes heat-kernel time (`W_\kappa`, `p_t`), discrete exponent `t=1,2` (`"For t=1,2, put \Xi_t=..."`), radial/bump variable (`\int_0^{\rho_k} t^{-3}...`), and CDF threshold (`\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^2`) right beside `t_{ib}`.
5. **Overloading of `J` in `M_{i,J}`**: `"For any excluded index set containing i, let M_{i,J} denote the fill parameter centred at X_i, using the retained indices J"` leaves `J` varying implicitly across Class I (`\{i\}^c`), Class II (`\{i,b,b'\}^c`), and Class III (`\{i,b\}^c`).
6. **Cross-part symbol reuse & hardcoded internal tags**: Between Part I and Part II, `R` (ball radius $3s_n/4$ vs risk $R_n$), `D` (third-point distance in Lemma L2 vs $D_{\mathbb T}, D^m$), `A_\alpha` vs `A=\kappa^2-\Delta`, `W_\alpha` vs `W_\kappa`, and `K_n` vs `K, K_0` reuse letters across subsections; Part II also uses hardcoded `\tag{1}`--`\tag{35}` (`"Equation numbers (1)--(35) are internal to this part"`), which may duplicate main-text equation numbers in the compiled PDF.

PROP E4 (TEX): PROVED
D2 PART I TEX: PROVED
D2 PART II TEX (v6 transcription): PROVED
TRANSCRIPTION ERRORS: `f=\sum_i y_i\psi_i` (dropped subscript on `f_n` before (35)); `\rho_k<D_{\mathbb T}/8` before (26) should be `\rho_k\le D_{\mathbb T}/8` (or exclude the measure-zero equality $\rho_j=D_{\mathbb T}$).
NOTATION: RESIDUAL COLLISIONS
OVERALL APPENDIX D+E4: YES
MINIMAL FIXES:
1. Replace `f=\sum_i y_i\psi_i` before (35) with `f_n=\sum_i y_i\psi_i`.
2. Change `\rho_k<D_{\mathbb T}/8` before (26) to `\rho_k\le D_{\mathbb T}/8` (noting `|\mathcal A_j|=0` when $\rho_j=D_{\mathbb T}$).
3. Define `V_\delta:=\{x\in\mathbb T^2: d(x,V)<\delta\}` explicitly when introducing `V_{c_0 h}`.
4. Disambiguate `t` in Part II (e.g., use `\Xi_p` for $p=1,2$ in (14)--(16), `u` or `\tau` in the radial/CDF bounds around (17) and (32), reserving `t` for heat time and `t_i,t_{ib}` for isolation radii).
5. Write `M_{i,\{i\}^c}`, `M_{i,\{i,b,b'\}^c}`, `M_{i,\{i,b\}^c}` (or define `J` explicitly in each class) and optionally prefix internal Part II tags (e.g., `(D.1)`--`(D.35)`) to avoid colliding with main-text equation numbers.
