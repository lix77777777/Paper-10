The upper bound is correct in substance and fails only as a finished text.
Identity (15) is an exact squared-cutoff cancellation; the near-diagonal integral is \(O(1/\rho)\); the same \(\eta\) controls both \(\eta Au\) and \(\eta u\).
Sampling (3) has the right scaling and separates \(a_{\mathrm{cov}}\) from \(a_{\mathrm{fill}}\), but distinct zeros are not secured by disjoint balls.
Competitors, the Hölder bound on \(M^3 t_{ib}^{-1}\), the logarithmic integral, and Markov’s step to the median check.
Undefined \(K_1\) and \(K_2\) remain in (15), (16), and the line before (24), so the appendix is not yet acceptable.

**Sampling (3).** The exponent is right. On a square of side \(\ell\), \([D^2\tilde v]^2=\ell^3[D^2v]^2\) and \(\|D^m\tilde v\|_2^2=\ell^{2m-2}\|D^mv\|_2^2\), so an \(O(1)\) unit-square bound becomes \(\ell^{5-2m}\). With \(\ell=a_{\mathrm{cov}}h\) this is (3). The kernel of the seminorm is exactly \(P_2\), and \(H^{5/2}\hookrightarrow C^0\) on the square supplies point values. Setting \(c_0=2a_{\mathrm{cov}}\) puts each square inside \(V_{c_0h}\) because the diagonal is at most \(\sqrt2\,a_{\mathrm{cov}}h\). The order \(a_{\mathrm{cov}}\to(c_0,h_0)\to\varepsilon\to b\to K_0\) is acyclic: \(b\ge a_{\mathrm{fill}}\) does not create (9); a large fixed \(K_0\) does, uniformly in \(M\), since \(2^j\) with \(j\ge 2\log_2(2+M)+K_0\) beats \(b\sqrt{j+M}\). The grid constant \(a_{\mathrm{fill}}\) in (5)–(6) is not \(a_{\mathrm{cov}}\), and \(t_i\) is not \(\rho_k\).

The unisolvent step is short one clause. Continuity of the Vandermonde gives a \(\rho>0\) for which every \(\xi'_\ell\in B(\xi_\ell,\rho)\) stays unisolvent with Lebesgue constant \(\le\Lambda\), and \(a_{\mathrm{cov}}\ge\max(4,1/\rho)\) puts an \(h\)-zero in each such ball and inside \(Q\). The text then says “The selected zeros are distinct.” Disjointness is not arranged. If \(\rho\) exceeds half the node separation, the balls can meet, and one zero can be the only zero in two balls. Shrink \(\rho\) below half that separation before fixing \(a_{\mathrm{cov}}\).

**Localization and (15).** The algebraic identity \((a-b)(\alpha^2 a-\beta^2 b)=(\alpha a-\beta b)^2-ab(\alpha-\beta)^2\), fed into (1), gives exactly
\[
\|\eta a\|_{\mathcal B}^2=\mathcal B(a,\Psi_2)+\frac12\iint W_\kappa(x-y)a(x)a(y)(\eta(x)-\eta(y))^2\,dx\,dy.
\]
The weight is \((\eta(x)-\eta(y))^2\). The old integrand \(\int W_\kappa(x-y)|\eta(x)^2-\eta(y)^2|\,dy\) does not appear. With \(|\nabla\eta|\le C/\rho\), the near piece is at most
\[
C\int_0^\rho t^{-3}\cdot\frac{t^2}{\rho^2}\cdot t\,dt=C/\rho,
\]
and the tail \(\int_\rho^\infty t^{-2}\,dt\) is also \(C/\rho\), so (17) holds. The far bound (18), the annulus split (19), and the geometric factor \(\sqrt{1+j-k}\,2^{-3(j-k)}\) are correct. On the core, \(\operatorname{supp}\zeta\subset\{\eta=0\}\) kills \(\zeta(x)\zeta(y)\); separation \(d(x,y)\ge\rho/4\) justifies (20); (21) dominates every term in \(A_y(W_\kappa\zeta)\) for \(|\alpha|\le 2\). Cauchy–Schwarz and (11)–(12) turn the core into \(O(r^3/\rho^3)\), which is \(O(r/\rho)\) once \(r\le\varepsilon\rho\). Thus (23) is proved.

The same \(\eta\) gives (24): \(\|\Psi_1\|_{\mathcal B}\le C(r/\rho)H\) from (14), while \(\|\eta Au\|_{\mathcal B}\) is only \(O((r/\rho)^{1/2})H\), and \((r/\rho)^2\) is absorbed. The \(H^1\) bound on \(\Psi_t\) is terse but true: after (9), every term \(D^3\eta\cdot u\), \(D^2\eta\cdot\nabla u\), \(D\eta\cdot D^2u\) is \(O(r^{1/2}\rho^{-1})H\), and interpolation produces (14). Summing (25)–(26) closes (8), using \(r_{K+3}^5\le CL^5M^{5/2}\) and \(\sum_j 2^{-j}(j+M)^3\le CM^3\).

As printed, those lines are not well-formed. The argument defines \(\Psi_t\), then writes
\[
0=\langle u,\eta^2u\rangle_{\mathcal E}=\mathcal B(Au,\eta^2 Au-K_2),
\]
invokes \(K_2\) in (15) and (16), and writes \(A(\eta u)=\eta Au-K_1\) before (24). Under the stated rename, \(K_1\) and \(K_2\) are undefined.

**Competitors and the median.** The bump scalings in (27) are the right \(H^{5/2}(\mathbb T^2)\) energies, and \(t_i\ge 2h_i\) on class III because \(h_i<L/8\). Excluding at most three points preserves the uniform moments of \(M\) for \(n\ge 6\). Class I contributes \(O(1)\) after \(\mathbb E[M^3]<\infty\). Class II, summed over triples with density \(h\,dh\) and \(\mathbb P(d(X_i,X_c)<4h)\le Ch^2\), is \(n^3L^5\int_0^{L/8}dh=O(1)\). For class III, (32) at \(p=3/2<2\) is \(O(n^{3/4})\), and Hölder with exponents \(3\) and \(3/2\) gives (33) without independence. Indicators of \(G\) and of isolation are at most 1, so dropping them upper-bounds (34). The powers \(L^5 n^2 n^{1/2}\) cancel, and \(\int_{\delta/n}^{L/8}dh/h=\frac12\log n+O(1)\). Then \(\mathbb E_y[R_n\mid X]=(2\pi)^{-2}\sum_i\|\psi_i\|_2^2\), so (35) holds after absorbing the \(O(1)\) classes into \(C_\kappa\log n\). With (28),
\[
\mathbb P(R_n>4C_\kappa\log n)\le\frac18+\frac14<\frac12
\]
for \(n\ge 6\). For \(2\le n<6\), \(R_n<\infty\) a.s. and each median is finite.

**Notation.** \(\rho_k\), \(t_i\), \(t_{ib}\), \(\Delta_{ib}\), and \(\mathcal A_j\) are used consistently. \(R_n\) is only the risk. The commutator rename is not: \(K_1,K_2\) survive beside the integer \(K_0\).

D2 UPPER: PROVED-WITH-MINOR-GAPS
LOCALIZATION / IDENTITY (15): PROVED-WITH-MINOR-GAPS
SAMPLING INEQUALITY (3): PROVED-WITH-MINOR-GAPS
COMPETITORS: PROVED
NOTATION: RESIDUAL COLLISIONS
OVERALL PART II: NO
Replace \(K_1,K_2\) by \(\Psi_1,\Psi_2\) in the orthogonality display, (15), (16), and the line before (24). In the proof of (3), take \(\rho\) smaller than half the minimum separation of the six nodes before choosing \(a_{\mathrm{cov}}\).
