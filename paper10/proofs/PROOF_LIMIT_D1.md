# A distributional limit for ridgeless \(C^1\) interpolants in one dimension

**Status (2026-11-16, Korea time).** This is the Codex xhigh writeup of the \(d=1\) limit law, with the four minimal repairs requested by an independent Hydrogen xhigh referee (who did not write the original text). A second independent referee (a fresh Codex xhigh session, reviewing a parallel Hydrogen writeup of the same theorem) also judged the Lévy identification and the Matérn transfer **PROVED**, and the limit **PROVED-WITH-MINOR-GAPS**. The two-dimensional logarithmic *risk* law is **not** claimed here: the same Hydrogen referee called Codex's self-assessment (inconclusive for \(R_n\)) fair, and the second referee found a divergent cutoff estimate in a competing \(d=2\) upper-bound argument.

The theorem is for the periodic cubic spline, the periodised Matérn kernel of order \(\nu=3/2\), and the kernels specified below. A certified Monte Carlo of the scalar \(a=\mathbb E\sqrt{A}\) (recurrence (42), \(K=40\), \(m=200000\), seed 20261116) gives \(\hat a=0.299914\) and predicted median \(\hat\lambda=0.39543\) (empirical 95% interval \(0.3924\)–\(0.3985\)). This agrees with a high-seed periodic-cubic Monte Carlo of \(R_n/n\) at \(n=400,800,1600\) (medians \(0.433,0.385,0.364\); the \(n=1600\) bootstrap 95% interval \((0.315,0.415)\) contains \(0.395\); predicted \(P(\Lambda>1)=0.3285\) versus empirical \(0.344,0.318,0.329\)). Those numbers confirm the *formula*; they are not part of the proof. A subsequent fresh-model post-union re-read (grokx grok-4.7 high, `review/confirm_limit_postunion_grokx.md`, exit 0, 08:58 KST) judged the one-dimensional limit, the Lévy identification, the Matérn transfer, and the analytic bounds on \(\lambda\) all **PROVED**, and would accept Theorem 1 as a complete ICML/COLT appendix. Its three typographical complaints concerned only the unused two-dimensional geometric proxy (Theorem 2). Those complaints were checked against the definition \(\rho_n=1/(\sqrt n\log n)\): one has \(\log(n\rho_n)=\tfrac12\log n-\log\log n\) and \(n\rho_n^2=1/(\log n)^2\), so the displayed formulae and the conclusion \(\mathbb E W_n^{\mathrm{bad}}\to0\) are consistent with that radius. (The alternatives \(\tfrac12\log\log n\) and \(1/\log n\) would apply to a different radius \(1/\sqrt{n\log n}\).) The Theorem 2 displays are therefore left unchanged. Official scoring is recorded in `REPORT_Y5.md`.

The four repairs, in place below: (1) Lemma 1 now states the Dirichlet/exponential spacing representation; (2) Lemma 4 justifies (23) by invariance of \(\{u:0\le u_j\le 2^{-j}\}\) under the \(1/2\)-contraction; (3) Lemma 6 requires \(|i_r-i_s|>2D+1\) for nonoverlapping windows, so that the endpoint labels \(\Delta_i\) are disjoint; (4) Lemma 7 records mark tightness and uniform convergence on compact mark sets, to pass from the bounded test functions of Lemma 6 to the unbounded functional (30).


A later Hydrogen confirmation of that repaired file accepted item (3) and asked for five typographical or local justifications, which are now also in place: an explicit definition of \(R_n\) in Theorem 1; cyclic spacings taken between sample points (not from the origin) in Lemma 1; a one-line argument for \(w^{(K)}\to w\) and for positivity in Lemma 4, without a duplicated supersolution sentence; disjoint vertex pairs and the restriction \(n>2D+1\) in Lemma 6; and the compact-mark / integrable-majorant split in Lemma 7.

A confirmation Opus max pass (`review/confirm_limit_opus.md`, exit 0, 08:16 KST) reviewed the file as it stood just before those five typographical lines. It independently judged the Lévy identification, the Matérn transfer, and the analytic bounds on \(\lambda\) **PROVED**, and the limit **PROVED-WITH-MINOR-GAPS**, each remaining gap a one-sentence fix. It accepted repairs (2) and (3), and asked for a Dirichlet/Jacobian justification of Lemma 1 anchored at a sample point together with cyclic relabelling invariance of \(R_n\); a union-bound or dominated-convergence line in Lemma 7 in place of a citation of (16) and (26); a setting sentence for Lemma 4 in the bi-infinite exponential environment; adjacent response supports counted as overlapping in Lemma 7, because \(Q\) couples neighbouring slopes; an explicit definition of \(R_n\) (already in Theorem 1); and removal of the leftover external label “B1”. Those remaining one-sentence items are now also in place below. Official scoring is recorded in `REPORT_Y5.md` and `PROGRESS_Y5.md`.
---

**Theorem 1 (a universal one-dimensional limit).** Let \(X_1,\dots,X_n\) be i.i.d. uniform on \(\mathbb T=\mathbb R/2\pi\mathbb Z\), and let \(y_1,\dots,y_n\) be i.i.d. \(\mathcal N(0,1)\), independent of the \(X\)'s. Write \(R_n:=\frac1{2\pi}\int_{\mathbb T}f^2\) for the ridgeless interpolant \(f\) of \((X_i,y_i)\). For the periodic cubic interpolant, the periodised Matérn interpolant at every fixed \(\kappa>0\), and the kernel with Fourier weights \((1+k^4)^{-1}\),
\[
\boxed{\frac{R_n}{n}\ \Longrightarrow\ \Lambda,
\qquad
\mathbb E e^{-s\Lambda}=\exp(-2a\sqrt{s}),\quad s\ge0.}
\]
The constant \(a\in(0,\infty)\) is the expectation of an explicitly defined random variable with finite variance, given below. Equivalently,
\[
\boxed{\Lambda\ \stackrel d=\ \frac{2a^2}{Z^2},\qquad Z\sim N(0,1).}
\]
Consequently, every fixed \(q\in(0,1)\) quantile converges, and
\[
\boxed{
\lambda_q
=\lim_{n\to\infty}\operatorname{Quantile}_q(R_n/n)
=\frac{2a^2}{[\Phi^{-1}(1-q/2)]^2}.
}
\]
In particular,
\[
\boxed{\lambda=\frac{2a^2}{[\Phi^{-1}(3/4)]^2}.}
\]

Here is the definition of \(a\). Take two independent sequences
\[
(L_k^-)_{k\ge0},\qquad (L_k^+)_{k\ge0}
\]
of independent \(\operatorname{Exp}(1)\) variables. For either sequence, let \(w_0=1\) and let \((w_j)_{j\ge1}\) be the unique bounded solution of
\[
2(L_{j-1}+L_j)w_j
=L_jw_{j-1}+L_{j-1}w_{j+1},
\qquad j\ge1.
\tag{1}
\]
Define
\[
A_\pm
=\sum_{k=0}^{\infty}
\frac{(L_k^\pm)^3}{210}
\left(2(w_k^\pm)^2+3w_k^\pm w_{k+1}^\pm
       +2(w_{k+1}^\pm)^2\right),
\qquad A=A_-+A_+,
\tag{2}
\]
and
\[
\boxed{a=\mathbb E\sqrt A.}
\tag{3}
\]
These series converge almost surely. Moreover,
\[
0<a,\qquad \mathbb EA\le \frac{32}{105}.
\tag{4}
\]

The limit \(\Lambda\) has infinite mean and variance. Thus the limiting risk itself cannot be a finite-variance functional. The quantity \(\sqrt A\) used to determine its entire law does have finite variance, and admits certified finite-window simulation.

The theorem also covers periodic thin-plate kernels whose nonzero Fourier weights are proportional to \(k^{-4}\), with an arbitrary fixed positive weight at frequency zero, and scalar normalisations of these kernels. This states precisely the thin-plate normalisation covered here; a different meaning of “a single periodic multiplier” would require its definition.

On the same data, there is also the stronger comparison
\[
\frac{R_n^{\rm Matérn}}{R_n^{\rm cubic}}\longrightarrow1
\quad\text{in probability},
\tag{5}
\]
and the analogous statement holds for the other kernels just specified.

**Theorem 2 (the two-dimensional geometric logarithm).** Let \(V=(2\pi)^2\), let \(d_{ij}\) denote torus distance, and put
\[
\rho_n=\frac{1}{\sqrt n\log n}.
\]
For
\[
W_n=\sum_{i<j}
\frac{(y_i-y_j)^2}{n^2d_{ij}^2}
\,\mathbf 1\{n^{-1}\le d_{ij}\le\rho_n\},
\tag{6}
\]
one has
\[
\boxed{\frac{W_n}{\log n}\longrightarrow\frac{\pi}{V}
=\frac1{4\pi}\quad\text{in }L^2.}
\tag{7}
\]
The same convergence holds in \(L^1\) after retaining only pairs for which no third sample point is within distance \(2\rho_n\) of either endpoint. In addition, the point process of rescaled close-pair distances \(n d_{ij}\), on bounded subsets of \((0,\infty)\), converges to a Poisson point process with intensity
\[
\frac{\pi}{V}\,t\,dt.
\tag{8}
\]

Theorem 2 concerns a geometric proxy, not the interpolant’s risk. A comparison sufficient to prove the proposed two-dimensional risk law is not established below.

---

**Proof of Theorem 1.**

We first prove the cubic result, including the limit identification, and then transfer it by a variational perturbation estimate.

**Lemma 1 (spacing coordinates and spline slopes).** Work on a circle of circumference
\[
S_n=\sum_{i=0}^{n-1}E_i,
\]
with consecutive interval lengths \(E_i\), where the \(E_i\) are independent \(\operatorname{Exp}(1)\). Give its vertices independent \(N(0,1)\) values \(Y_i\). Let \(g_n\) be the periodic cubic interpolant.

Then the original cubic risk satisfies
\[
\frac{R_n}{n}\ \stackrel d=\
\frac{\|g_n\|_{L^2(0,S_n)}^2}{nS_n}.
\tag{9}
\]

Write
\[
\Delta_i=Y_{i+1}-Y_i,\qquad d_i=\frac{\Delta_i}{E_i},
\]
and let \(s_i=g_n'\) at vertex \(i\), with cyclic indices. Set
\[
a_i=\frac{E_i}{E_{i-1}+E_i},
\qquad
b_i=\frac{E_{i-1}}{E_{i-1}+E_i}.
\]
Then
\[
s_i+\frac{a_i}{2}s_{i-1}+\frac{b_i}{2}s_{i+1}
=\frac32(a_id_{i-1}+b_id_i).
\tag{10}
\]
In particular, if \(F\) is the off-diagonal matrix on the left,
\[
\|F\|_{\ell^\infty\to\ell^\infty}=\frac12,
\qquad
(I+F)^{-1}=\sum_{r=0}^{\infty}(-F)^r.
\tag{11}
\]

*Proof.* Let \(X_{(1)}<\cdots<X_{(n)}\) be the sample points ordered on a fundamental interval of \(\mathbb T\). These spacings are not the gaps measured from the fixed origin \(0\): the gap containing a fixed deterministic point is length-biased, and is not \(\operatorname{Dirichlet}(1,\dots,1)\). Instead, start the cyclic order at a designated sample point, e.g. \(X_1\). The risk \(R_n\) is invariant under rotation of \(\mathbb T\) and under cyclic relabelling of the sample points, so this choice does not change the law of \(R_n\). Given \(X_1\), the remaining \(n-1\) points are i.i.d. uniform on the circle; their order statistics have constant density on the ordered simplex, and the map to the \(n\) circular spacings (including the wrap-around gap from \(X_1\) back to itself) has Jacobian \(1\). Hence those spacings are uniform on \(\{s_i>0:\sum s_i=2\pi\}\). Equivalently, if \(E_i\) are i.i.d. \(\operatorname{Exp}(1)\) and \(S_n=\sum E_i\), then \((E_0,\dots,E_{n-1})/S_n\) is uniform on the simplex and independent of \(S_n\), and the circular spacings are equal in distribution to \(2\pi(E_0,\dots,E_{n-1})/S_n\). The labels remain i.i.d. \(\mathcal N(0,1)\) and independent of the spacings, because they are i.i.d. and independent of the \(X\)'s. Rescaling the exponential-coordinate circle of length \(S_n\) by \(2\pi/S_n\) therefore gives (9).

On an interval of length \(h\), the endpoint second derivatives of the Hermite cubic are
\[
p''(0)=\frac{6\Delta}{h^2}-\frac{4s_{\rm left}+2s_{\rm right}}h,
\]
\[
p''(h)=-\frac{6\Delta}{h^2}+\frac{2s_{\rm left}+4s_{\rm right}}h.
\]
Equating the second derivatives at each vertex gives (10). Because \(a_i+b_i=1\), (11) follows by the geometric series in operator norm. \(\square\)

Thus diagonal dominance holds for every positive spacing sequence; no exclusion of adjacent small gaps is needed for invertibility.

For later use, write the solution as
\[
s=\sum_i d_i v^{(i)},
\tag{12}
\]
where
\[
v^{(i)}=(I+F)^{-1}b^{(i)}
\]
and \(b^{(i)}\) has entries \((3/2)b_i\) at vertex \(i\), \((3/2)a_{i+1}\) at vertex \(i+1\), and zero elsewhere.

Let \(\operatorname{dist}(j,\{i,i+1\})\) be cyclic graph distance. Since multiplication by \(F\) moves support by at most one vertex,
\[
\boxed{
|v_j^{(i)}|
\le 3\,2^{-\operatorname{dist}(j,\{i,i+1\})}.
}
\tag{13}
\]

**Lemma 2 (exact interval energy).** Define
\[
\begin{aligned}
H_{00}(t)&=2t^3-3t^2+1,&
H_{01}(t)&=-2t^3+3t^2,\\
H_{10}(t)&=t^3-2t^2+t,&
H_{11}(t)&=t^3-t^2.
\end{aligned}
\]
For endpoint values \(u,v\), endpoint slopes \(s,t\), and interval length \(h\), let
\[
z=(u,v,hs,ht)^\top.
\]
Then
\[
\int_0^h p(x)^2\,dx
=\frac h{420}z^\top
\begin{pmatrix}
156&54&22&-13\\
54&156&13&-22\\
22&13&4&-3\\
-13&-22&-3&4
\end{pmatrix}z.
\tag{14}
\]
In particular, the slope-only contribution has energy
\[
h^3Q(s,t),\qquad
Q(s,t)=\frac{2s^2-3st+2t^2}{210},
\tag{15}
\]
and
\[
\frac{s^2+t^2}{420}\le Q(s,t)\le\frac{s^2+t^2}{60}.
\tag{16}
\]

*Proof.* Substitute
\[
p(ht)=uH_{00}(t)+vH_{01}(t)+hsH_{10}(t)+htH_{11}(t)
\]
and integrate the products of the four displayed polynomials. The eigenvalues of the slope block are \(1/420\) and \(1/60\). \(\square\)

Write
\[
g_n=V_n+\mathcal H_E(s),
\tag{17}
\]
where \(V_n\) uses the endpoint-value terms and \(\mathcal H_E(s)\) uses the slope terms on every interval. Directly from (14),
\[
\mathbb E\|V_n\|_2^2=\frac{26}{35}n.
\tag{18}
\]

**Lemma 3 (uniform removal of the bulk).** For \(M>0\), retain in (12) only sources with \(E_i>M/n\), and denote the resulting slopes by \(s^{>M}\). Then
\[
\boxed{
\mathbb E\frac{\|\mathcal H_E(s^{>M})\|_2^2}{n^2}
\le 60\left(\frac1n+\frac1M\right).
}
\tag{19}
\]

*Proof.* Put
\[
k_{ji}=2^{-\operatorname{dist}(j,\{i,i+1\})}.
\]
For each \(j\),
\[
\sum_i k_{ji}\le4.
\]
Therefore (13) and Cauchy–Schwarz give, for any selected set \(J\),
\[
|s_j^J|^2
\le36\sum_{i\in J}k_{ji}d_i^2.
\]
Using (16),
\[
\|\mathcal H_E(s^J)\|_2^2
\le\frac35\sum_{i\in J}d_i^2
\sum_j E_j^3(k_{ji}+k_{j+1,i}).
\tag{20}
\]
The inner deterministic weights sum to at most \(8\), and the weight at \(j=i\) is \(2\).

Now \(\mathbb E\Delta_i^2=2\), \(\mathbb EE_j^3=6\), and, for \(x>0\),
\[
\mathbb E[E^{-2}\mathbf1_{\{E>x\}}]
=\int_x^\infty t^{-2}e^{-t}\,dt\le\frac1x.
\]
Independence of distinct spacings makes (20), with \(J=\{i:E_i>M/n\}\), at most
\[
\frac65 n\left(2+48\frac nM\right)
\]
in expectation. Division by \(n^2\) proves (19). \(\square\)

Together, (18)–(19) show that intervals with ordinary-size spacings do not create a separate order-\(n\) risk term. After the cutoff \(M\) tends to infinity, all leading energy comes from gaps with \(nE_i\) bounded.

**Lemma 4 (the response to one collapsed gap).** The limiting response is constructed in the bi-infinite exponential environment used by Lemma 7: two independent \(\operatorname{Exp}(1)\) half-lines meeting at a single collapsed gap. The finite-\(n\) circle appears only as the prelimit, after the localisation of Lemma 5. Put a zero-length gap between vertices \(0\) and \(1\), while keeping all other lengths positive. The limiting source vector \(v^{(0)}\) has
\[
v_0^{(0)}=v_1^{(0)}=1.
\tag{21}
\]
On either side, its successive outward slopes are
\[
1,-w_1,w_2,-w_3,\ldots,
\tag{22}
\]
where \(w\) solves (1). This solution satisfies
\[
0<w_j\le2^{-j}.
\tag{23}
\]
Its slope-only \(L^2\) energy is exactly \(A\) in (2).

*Proof.* In the limit \(E_0\downarrow0\), the two equations at the gap become
\[
v_0+\frac12v_1=\frac32,\qquad
v_1+\frac12v_0=\frac32,
\]
which prove (21). The remaining equations are homogeneous. Removing alternating signs gives (1).

On a half-line, the equation for the unknown coordinates has the form
\[
w_j=\frac12\left(
\frac{L_j}{L_{j-1}+L_j}w_{j-1}
+\frac{L_{j-1}}{L_{j-1}+L_j}w_{j+1}\right),
\]
with \(w_0=1\). Its map on bounded sequences is a contraction with constant \(1/2\), so it has a unique bounded solution.

Solve first with a finite boundary \(w_{K+1}=0\). Positivity follows either from the positive inverse series for this last equation or from the maximum principle. The sequence \(2^{-j}\) is a supersolution, because
\[
\frac12\left(a2^{-(j-1)}+b2^{-(j+1)}\right)
=2^{-j}(a+b/4)\le2^{-j}
\]
when \(a+b=1\). Thus the half-line map is a \(1/2\)-contraction on \(\ell^\infty(\mathbb N)\) and leaves the set \(\{u\in\ell^\infty:0\le u_j\le 2^{-j}\}\) invariant, so (1) has a unique bounded solution \(w\) with \(0\le w_j\le 2^{-j}\). The same invariance gives \(0\le w_j^{(K)}\le 2^{-j}\) for the finite-boundary solutions (those with \(w_{K+1}^{(K)}=0\)). Comparing \(w\) and \(w^{(K)}\) on \(\{1,\dots,K\}\) yields \(\|w-w^{(K)}\|_{\ell^\infty[1,K]}\le w_{K+1}\le 2^{-K-1}\), hence \(w^{(K)}\to w\) in \(\ell^\infty\). Strict positivity \(w_j>0\) follows by induction from \(w_0=1\) and \(w_j\ge \frac{L_j}{2(L_{j-1}+L_j)}w_{j-1}\) with \(L_k>0\). This proves (23).

Adjacent slopes in (22) have opposite signs. Substitution in (15) gives precisely (2). Finally,
\[
A_\pm
\le\frac2{105}\sum_{k\ge0}4^{-k}(L_k^\pm)^3.
\tag{24}
\]
Taking expectations yields
\[
\mathbb EA\le
2\cdot\frac2{105}\cdot6\sum_{k\ge0}4^{-k}
=\frac{32}{105}.
\]
Also \(A\ge((L_0^-)^3+(L_0^+)^3)/105>0\). \(\square\)

**Lemma 5 (localisation with a quantitative remainder).** Define the finite-range response
\[
v^{(i,K)}=\sum_{r=0}^K(-F)^r b^{(i)}.
\]
Then it is supported within graph distance \(K\) of the source endpoints, and
\[
|v_j^{(i)}-v_j^{(i,K)}|
\le3\,2^{-\max\{K+1,\operatorname{dist}(j,\{i,i+1\})\}}.
\tag{25}
\]

Fix \(0<\varepsilon<M\), and put
\[
I_n=\{i:\varepsilon\le nE_i\le M\},\qquad N_n=|I_n|.
\]
For \(n\ge M\), any \(L,\eta>0\), and \(n\) sufficiently large relative to \(K\),
\[
\begin{split}
&\mathbb P\left(
\frac1n\left\|
\mathcal H_E\left(
\sum_{i\in I_n}d_i(v^{(i)}-v^{(i,K)})
\right)\right\|_2>\eta
\right)\\
&\hspace{1cm}\le
\frac ML+
\frac{4LM}{\varepsilon^2\eta^2}(K+2)4^{-K}.
\end{split}
\tag{26}
\]

*Proof.* The same support argument used for (13), with the Neumann series beginning at \(K+1\), proves (25).

Let \(e^{(i)}=v^{(i)}-v^{(i,K)}\). The sum over vertices of
\[
4^{-\max\{K+1,\operatorname{dist}(j,\{i,i+1\})\}}
\]
is at most \((K+2)4^{-K}\). Applying (16) and (25), and conditioning on \(i\in I_n\), gives
\[
\mathbb E\!\left[
\|\mathcal H_E(e^{(i)})\|_2^2\mid i\in I_n
\right]
\le\frac95(K+2)4^{-K}.
\tag{27}
\]
Indeed, every other length has third moment \(6\), while the conditioned source length is at most \(M/n\le1\).

On \(N_n\le L\), Cauchy–Schwarz in \(L^2\) gives
\[
\frac1{n^2}
\left\|\sum_{i\in I_n}d_i\mathcal H_E(e^{(i)})\right\|_2^2
\le\frac L{\varepsilon^2}
\sum_{i\in I_n}\Delta_i^2\|\mathcal H_E(e^{(i)})\|_2^2.
\]
Since \(\mathbb EN_n\le M\), (27) bounds the expectation of the last sum by
\[
4M(K+2)4^{-K}.
\]
Markov’s inequality, first for \(N_n\) and then for the displayed norm, proves (26). \(\square\)

**Lemma 6 (marked rare gaps).** For fixed \(0<\varepsilon<M\), the collection of rare gaps \(nE_i\in[\varepsilon,M]\), together with any fixed number of neighbouring spacings and the difference \(\Delta_i\), converges to a marked Poisson point process. Its gap-coordinate intensity is \(du\); its neighbouring spacings are independent \(\operatorname{Exp}(1)\) variables; and its difference mark is \(N(0,2)\), independent of those spacings. Marks at distinct limiting points are independent.

*Proof.* This is the rare-event Poisson limit, for which the following direct argument also handles the local marks.

A source occurs with probability
\[
p_n=e^{-\varepsilon/n}-e^{-M/n}\le M/n.
\]
Fix a window radius \(D\) and a bounded nonnegative test function \(\varphi\) of the source coordinate and its marks. Expand
\[
\mathbb E\prod_i
\left[1-\mathbf1_{\{i\in I_n\}}
\left(1-e^{-\varphi_i}\right)\right].
\tag{28}
\]
The absolute value of its order-\(m\) term is at most \(M^m/m!\).

Among ordered distinct \(m\)-tuples of source indices, declare two windows to overlap when the cyclic distance \(|i_r-i_s|\le 2D+1\). For \(n>2D+1\), nonoverlapping windows then have disjoint spacing index sets and disjoint vertex pairs \(\{i,i+1\}\) defining the marks \(\Delta_i=Y_{i+1}-Y_i\), so those marks are independent. Even with this slightly larger overlap graph, the number of overlapping \(m\)-tuples is at most \(\binom{m}{2}(4D+3)n^{m-1}=O_{m,D}(n^{m-1})\). The probability that all their central gaps are rare is at most \((M/n)^m\), so their contribution vanishes.

For nonoverlapping windows in this sense, the spacings and labels used by different windows are independent. In one window,
\[
n\,\mathbb P(nE_i\in du)=e^{-u/n}\,du\longrightarrow du.
\]
All neighbouring spacings retain their exponential law, while \(\Delta_i\sim N(0,2)\). Dominated convergence applies to each fixed \(m\), and the bound \(M^m/m!\) permits passage through the series (28). The result is the Poisson Laplace functional
\[
\exp\left[
-\int_\varepsilon^M
\mathbb E\bigl(1-e^{-\varphi(u,\mathrm{marks})}\bigr)\,du
\right].
\]
This proves the claim. \(\square\)

**Lemma 7 (convergence of the cubic energy).** Let \(\{U_\ell\}\) be a rate-one Poisson point process on \((0,\infty)\). Attach independent marks
\[
A_\ell\stackrel d=A,\qquad D_\ell\sim N(0,2),
\]
independently of the process. Then
\[
\boxed{
\frac{\|g_n\|_2^2}{n^2}
\Longrightarrow
\sum_\ell\frac{A_\ell D_\ell^2}{U_\ell^2}.
}
\tag{29}
\]

*Proof.* First restrict sources to \(\varepsilon\le nE_i\le M\), and replace every response by its finite-range response from Lemma 5.

For fixed \(K\), two retained sources are declared to have overlapping response supports when their vertex supports are at cyclic distance at most \(1\) (in particular, when they are adjacent), because the interval energy \(Q\) couples the neighbouring slopes \(s_j\) and \(s_{j+1}\). The probability of any such overlap among retained sources is still \(O_K(M^2/n)\). Outside this event, their energies add exactly. Their individual energies, after division by \(n^2\), are
\[
\frac{\Delta_i^2}{(nE_i)^2}
\|\mathcal H_E(v^{(i,K)})\|_2^2.
\tag{30}
\]
Every quantity in (30) depends on a fixed finite window. Conditional on \(nE_i=u\), the central gap tends to zero. All coefficients in the finite Neumann response are continuous in that limit whenever the neighbouring lengths are positive. Lemma 6 gives this convergence for bounded test functions of the marks. To pass to the unbounded, \(n\)-dependent functional (30), fix \(n>\max(M,2D+1)\) and a compact mark set \(C_{\delta,R}=[\delta,R]^{2D}\times[-R,R]\). On \([\varepsilon,M]\times C_{\delta,R}\), the convergence of (30) to its collapsed-gap counterpart is uniform, and \(\mathbb E N_n\le M\) therefore bounds the uniform-approximation error. The complementary mark tail is controlled by an \(n\)-independent integrable majorant: on \(I_n\), for \(n\ge M\), the quantity (30) is at most \(W_i:=\frac{3}{10\varepsilon^2}\Delta_i^2\bigl(1+\sum_{j\in[i-D,i+D]\setminus\{i\}}E_j^3\bigr)\), whose law does not depend on \(n\), so \(\sup_n M\,\mathbb E[W_0\mathbf 1_{\{\mathrm{marks}_0\notin C_{\delta,R}\}}]\to0\) as \(\delta\downarrow0\) and \(R\uparrow\infty\). Equivalently, a union bound gives \(\mathbb P(\exists i\in I_n:\mathrm{marks}_i\notin C_{\delta,R})\le \mathbb E N_n\cdot\mathbb P(\mathrm{marks}\notin C_{\delta,R})\le M\cdot\mathbb P(\mathrm{marks}\notin C_{\delta,R})\), uniformly in \(n\); the mark law is absolutely continuous, so a box \(C_{\delta,R}\) may be chosen with no limiting points on its boundary, and the same tightness of \(N_n\) closes the tail. (The expansion (28) also applies verbatim to the unbounded, \(n\)-dependent integrand \(\varphi_n=tF_n\ge0\), since \(1-e^{-\varphi}\in[0,1]\).) Hence the finite-range energies converge to the corresponding finite-range marked Poisson sum.

Let \(K\to\infty\). Lemma 5 makes the original and finite-range source fields arbitrarily close in probability in \(L^2/n\): first choose \(L\) large in (26), then \(K\) large. In the limiting exponential environment, the same Neumann bounds and (24) show that the individual response energies converge to \(A\). Thus the restricted limit is
\[
\Lambda_{\varepsilon,M}
=\sum_{\ell:\,\varepsilon\le U_\ell\le M}
\frac{A_\ell D_\ell^2}{U_\ell^2}.
\tag{31}
\]

It remains to remove the two cutoffs. At the lower cutoff,
\[
\mathbb P(\min_i nE_i<\varepsilon)
=1-e^{-\varepsilon}\le\varepsilon,
\tag{32}
\]
and the limiting Poisson process has a point below \(\varepsilon\) with the same probability.

At the upper cutoff, Lemma 3 makes the discarded field small in \(L^2/n\), uniformly as \(M\to\infty\). The value-only field vanishes by (18). In the limit,
\[
\mathbb E\sum_{U_\ell>M}
\frac{A_\ell D_\ell^2}{U_\ell^2}
=\frac{2\mathbb EA}{M}
\le\frac{64}{105M}.
\tag{33}
\]
The full series is almost surely finite: there are finitely many points below \(1\), their minimum is positive almost surely, and the tail has finite expectation by (33).

These estimates prove convergence of the nonnegative norms to \(\sqrt\Lambda\), by applying bounded Lipschitz test functions and successively removing the three approximation errors. Squaring proves (29). \(\square\)

Since \(S_n/n\to1\) in probability, (9) and (29) give the desired risk convergence.

This proof also specifies how the moderately small gaps enter. They form the tail of the Poisson sum (29). They do not produce an additional deterministic bulk term, and the limit is not just the contribution of the single closest pair.

**Lemma 8 (identification of the law).** The random variable in (29) has Laplace transform
\[
\exp(-2a\sqrt s).
\]

*Proof.* The Poisson Laplace functional gives
\[
-\log\mathbb Ee^{-s\Lambda}
=\int_0^\infty
\mathbb E\left[1-\exp\left(-\frac{sAD^2}{u^2}\right)\right]du.
\]
For \(b\ge0\), substitution followed by integration by parts gives
\[
\int_0^\infty(1-e^{-b/u^2})\,du=\sqrt{\pi b}.
\]
Therefore
\[
-\log\mathbb Ee^{-s\Lambda}
=\sqrt{\pi s}\,\mathbb E\sqrt A\,\mathbb E|D|.
\]
Because \(D\sim N(0,2)\), \(\mathbb E|D|=2/\sqrt\pi\), proving the formula.

This is the positive stable law of index \(1/2\), also called the Lévy law. Its explicit representation follows from the Gaussian integral
\[
\mathbb E\exp\left(-\frac{2sa^2}{Z^2}\right)=e^{-2a\sqrt s}.
\]
For completeness, this integral can be checked using
\[
\int_0^\infty e^{-x^2-b^2/x^2}\,dx
=\frac{\sqrt\pi}{2}e^{-2b};
\]
differentiate the integral in \(b\), substitute \(x=b/t\) in the derivative, and use its value at \(b=0\).

Its distribution function is consequently
\[
\mathbb P(\Lambda\le x)
=2\left[1-\Phi\left(\frac{\sqrt2a}{\sqrt x}\right)\right]
=\operatorname{erfc}\left(\frac a{\sqrt x}\right),
\quad x>0.
\tag{34}
\]
It is continuous and strictly increasing. Quantile convergence follows by bracketing each limiting quantile between two continuity points. \(\square\)

In particular,
\[
\mathbb P(\Lambda>x)\sim\frac{2a}{\sqrt{\pi x}},
\]
so its mean and variance are infinite.

**Lemma 9 (transfer to the Matérn and other stated kernels).** Suppose a periodic interpolant minimises
\[
\int_0^{2\pi}
\bigl(f''(x)^2+\beta f'(x)^2+\gamma f(x)^2\bigr)\,dx,
\qquad \beta,\gamma\ge0
\tag{35}
\]
with fixed coefficients. Its risk divided by the cubic risk tends to one in probability. The same statement holds when the final term is \(\gamma\|P_0f\|_2^2\), where \(P_0\) is projection onto constants.

*Proof.* In exponential coordinates, minimisation of (35) is equivalent to minimisation of
\[
\|g''\|_2^2+b_n\|g'\|_2^2+c_n\|g\|_2^2,
\tag{36}
\]
where
\[
b_n=\beta(2\pi/S_n)^2,\qquad
c_n=\gamma(2\pi/S_n)^4.
\]

Let \(g_0\) be the cubic interpolant, \(g_1\) the minimiser of (36), and \(v=g_1-g_0\). The cubic-spline variational identity is
\[
\langle g_0'',v''\rangle=0.
\tag{37}
\]
To justify it directly, integrate by parts twice on each interval: \(g_0''''=0\), the terms containing \(v\) vanish at knots, and the terms containing \(v'\) cancel because \(g_0''\) is continuous and periodic. This also proves the cubic minimisation property.

Let
\[
H_{\max}=\max_i E_i,\qquad H_{\min}=\min_i E_i.
\]
For every \(v\) vanishing at the knots,
\[
\|v'\|_2\le \frac{H_{\max}}{\pi}\|v''\|_2,
\qquad
\|v\|_2\le \frac{H_{\max}^2}{\pi^2}\|v''\|_2.
\tag{38}
\]
Indeed, the interval Dirichlet Poincaré inequality gives
\(\|v\|_2\le H_{\max}\|v'\|_2/\pi\); combine this with
\(\|v'\|_2^2=-\langle v,v''\rangle\).
The Dirichlet inequality itself follows by expansion in interval sine functions.

Stationarity of (36), tested against \(v\), and (37) give
\[
\|v''\|_2
\le
b_n\frac{H_{\max}}{\pi}\|g_0'\|_2
+c_n\frac{H_{\max}^2}{\pi^2}\|g_0\|_2.
\tag{39}
\]

For a polynomial \(p\) of degree at most three on an interval of length \(h\),
\[
\|p'\|_2\le\frac{\sqrt{240}}h\|p\|_2.
\tag{40}
\]
One explicit proof expands in shifted orthonormal Legendre polynomials: the squared derivative norms of degrees \(0,1,2,3\) are \(0,12,60,168\), and the operator norm squared is bounded by their sum. Applying (40) interval by interval yields
\[
\|g_0'\|_2\le \frac{\sqrt{240}}{H_{\min}}\|g_0\|_2.
\]
Thus
\[
\boxed{
\frac{\|g_1-g_0\|_2}{\|g_0\|_2}
\le
\frac{\sqrt{240}\,b_nH_{\max}^3}{\pi^3H_{\min}}
+\frac{c_nH_{\max}^4}{\pi^4}.
}
\tag{41}
\]

For exponential spacings,
\[
S_n/n\to1,\qquad
H_{\max}=O_p(\log n),\qquad H_{\min}^{-1}=O_p(n).
\]
The second assertion follows from
\(\mathbb P(H_{\max}>t)\le ne^{-t}\); the third follows exactly from
\(\mathbb P(nH_{\min}>t)=e^{-t}\).
The right side of (41) is therefore
\[
O_p(\log^3 n/n)=o_p(1).
\]
The triangle inequality proves convergence of the risk ratio to one. Replacing the mass term by its constant-mode projection changes none of the bounds, since \(P_0\) is an orthogonal contraction. \(\square\)

For the periodised Matérn kernel, direct Fourier transformation gives
\[
\int_{\mathbb R}(1+\kappa|x|)e^{-\kappa|x|}
e^{-i\omega x}\,dx
=\frac{4\kappa^3}{(\kappa^2+\omega^2)^2}.
\]
This follows by differentiating the elementary transform of \(e^{-\kappa|x|}\). Its periodic RKHS norm is therefore, up to a positive factor,
\[
\int(f''^2+2\kappa^2f'^2+\kappa^4f^2).
\]
The minimum-norm interpolation property follows by orthogonally projecting onto the span of the evaluation representers. Hence Lemma 9 applies with
\(\beta=2\kappa^2,\gamma=\kappa^4\).

The weights \((1+k^4)^{-1}\) give \(\int(f''^2+f^2)\). Nonzero weights proportional to \(k^{-4}\), with a positive constant-mode weight, give \(\int f''^2\) plus a constant-mode penalty. This finishes the proof of Theorem 1.

---

**A certified numerical recipe for the constant.**

The calculation requires independent exponential sequences and small tridiagonal recurrences, not an \(n\)-point interpolation system.

For one side, generate \(L_0,\ldots,L_K\), set \(r_{K+1}=0\), and recurse backwards:
\[
r_j=
\frac{L_j}
{2(L_{j-1}+L_j)-L_{j-1}r_{j+1}},
\qquad j=K,\ldots,1.
\tag{42}
\]
Set
\[
w_0^{(K)}=1,\qquad
w_j^{(K)}=\prod_{\ell=1}^j r_\ell,\qquad
w_{K+1}^{(K)}=0.
\]
Compute
\[
A_\pm^{(K)}
=\sum_{k=0}^K
\frac{L_k^3}{210}
\left(
2(w_k^{(K)})^2
+3w_k^{(K)}w_{k+1}^{(K)}
+2(w_{k+1}^{(K)})^2
\right).
\tag{43}
\]
Use independent sequences for the two sides and put \(A^{(K)}=A_-^{(K)}+A_+^{(K)}\).

The following explicit bound certifies the truncation:
\[
0\le \mathbb E(\sqrt A-\sqrt{A^{(K)}})
\le \sqrt{K+2}\,2^{-K}.
\tag{44}
\]

To verify it, the half-line maximum principle gives
\[
0\le w_j-w_j^{(K)}
\le 2^{-2K-2+j},\qquad 0\le j\le K+1.
\tag{45}
\]
The right side is a supersolution for the difference equation and dominates its two boundary values. For
\[
Q_+(u,v)=\frac{2u^2+3uv+2v^2}{210},
\]
its derivatives on \(0\le u\le2^{-k}\), \(0\le v\le2^{-k-1}\) are bounded by \(2^{-k}/30\). Combining (45), \(\mathbb EL_k^3=6\), and the geometric tail in (24) gives
\[
0\le\mathbb E(A-A^{(K)})\le(K+2)4^{-K}.
\]
The inequality \(\sqrt x-\sqrt y\le\sqrt{x-y}\) proves (44).

For \(m\) independent samples, let
\[
\widehat a_{K,m}=\frac1m\sum_{\ell=1}^m\sqrt{A_\ell^{(K)}}.
\]
Since \(\operatorname{Var}(\sqrt{A^{(K)}})\le32/105\), Chebyshev’s inequality gives, with probability at least \(1-\delta\),
\[
\boxed{
|\widehat a_{K,m}-a|
\le
\sqrt{K+2}\,2^{-K}
+\sqrt{\frac{32}{105m\delta}}.
}
\tag{46}
\]
Transform the resulting interval for \(a\) through the quantile formula in Theorem 1. This gives arbitrarily accurate, explicitly certified numerical intervals.

There are also fully analytic bounds. From the first interval on each side,
\[
a\ge a_0:=
\frac{15\sqrt\pi}{8\sqrt{105}}
\left(\frac12+\frac{\operatorname{arsinh}\sqrt3}{4\sqrt3}\right),
\qquad
a\le\sqrt{\frac{32}{105}}.
\tag{47}
\]
For the lower bound, write two independent exponentials as \(TU,T(1-U)\), where \(T\) has Gamma shape \(2\), \(U\) is uniform, and they are independent. Then integrate
\(\sqrt{U^3+(1-U)^3}\) explicitly.

Consequently,
\[
\boxed{
\frac{2a_0^2}{[\Phi^{-1}(3/4)]^2}
\le\lambda\le
\frac{64}{105[\Phi^{-1}(3/4)]^2}.
}
\tag{48}
\]
These bounds are approximately \(0.22\le\lambda\le1.34\), obtained analytically rather than by simulation. They are conservative and compatible with the empirical medians recorded in the status note above. A narrower numerical prediction requires evaluating (3); I do not assign an unevaluated expectation a fabricated numerical value.

The population median converges, but individual design risks remain dispersed according to the nondegenerate law (34). The argument supplies no finite-\(n\) median error bound that certifies settling by \(n=800\); variability of the reported empirical medians additionally depends on the number of sampled designs.

---

**Proof of Theorem 2 and the remaining two-dimensional gap.**

For radii smaller than the injectivity radius, the relative displacement of two independent uniform points has radial density
\[
\frac{2\pi r}{V}\,dr.
\tag{49}
\]

First consider unordered pairs with \(nd_{ij}\) in a bounded set. Their mean measure converges to
\[
\frac{n(n-1)}2\frac{2\pi(t/n)}V\frac{dt}{n}
\longrightarrow\frac{\pi}{V}t\,dt.
\]

The factorial-moment argument for Poisson convergence is particularly simple here. For a fixed collection of pair constraints, let its graph have \(v\) vertices and \(c\) connected components. A spanning forest shows that imposing distances \(O(1/n)\) has probability
\[
O(n^{-2(v-c)}).
\]
There are \(O(n^v)\) choices of vertices, so the total is
\[
O(n^{2c-v}).
\]
Disjoint pairs have \(v=2c\) and give the Poisson factorial moments. Any component with at least three vertices has \(v>2c\), and its contribution vanishes. The same argument gives independent Gaussian difference marks for distinct limiting pairs. This proves (8).

For the logarithmic sum, define
\[
g_n(x,x')
=\frac{\mathbf1\{n^{-1}\le d(x,x')\le\rho_n\}}
{n^2d(x,x')^2},
\qquad
\ell_n=\log(n\rho_n)
=\frac12\log n-\log\log n.
\]
Equation (49) gives
\[
m_n:=\mathbb E g_n(X_1,X_2)
=\frac{2\pi}{Vn^2}\ell_n.
\]
Since \(\mathbb E(y_1-y_2)^2=2\),
\[
\mathbb EW_n
=n(n-1)m_n
=\frac{2\pi}{V}\left(1-\frac1n\right)\ell_n.
\tag{50}
\]

We next bound the variance. Disjoint edges are independent. For edges sharing one vertex, translation invariance makes their geometric weights have product expectation \(m_n^2\), while
\[
\operatorname{Cov}\bigl((y_1-y_2)^2,(y_1-y_3)^2\bigr)=2.
\]
The latter identity follows by expanding and using
\(\mathbb Ey_i^2=1,\mathbb Ey_i^4=3\).
Also \(\mathbb E(y_1-y_2)^4=12\). Hence
\[
\operatorname{Var}(W_n)
\le
\binom n2\,12\,\mathbb Eg_n(X_1,X_2)^2
+12\binom n3m_n^2.
\]
Using (49) once more,
\[
\boxed{
\operatorname{Var}(W_n)
\le\frac{6\pi}{V}
+\frac{8\pi^2}{V^2}\frac{\ell_n^2}{n}.
}
\tag{51}
\]
Equations (50)–(51) prove (7).

Finally, call a retained pair bad if some third point lies within \(2\rho_n\) of either endpoint. Conditional on the pair, a union bound gives
\[
\mathbb P(\text{pair bad}\mid X_i,X_j)
\le\frac{8\pi n\rho_n^2}{V}
=\frac{8\pi}{V(\log n)^2}.
\]
The labels are independent of this event, so, if \(W_n^{\rm bad}\) denotes the bad-pair contribution,
\[
\mathbb EW_n^{\rm bad}
\le\frac{8\pi}{V(\log n)^2}\mathbb EW_n.
\tag{52}
\]
Thus \(W_n^{\rm bad}/\log n\to0\) in \(L^1\), proving the isolated-pair assertion. In fact its unnormalised expectation tends to zero. The radius-\(\rho_n\) balls around selected endpoints of distinct retained isolated pairs are disjoint.

This establishes the logarithmic accumulation of marked geometric pair singularities and controls clusters for that proxy. It does not establish that the interpolant assigns the proposed energy to each pair.

There is a substantive difference from the one-dimensional proof. In one dimension, the slope system has a uniform inverse decay bound, and the exact Hermite formula turns that response into local \(L^2\) energy. Neither ingredient has been supplied for the two-dimensional interpolant.

Moreover, the two-dimensional Matérn kernel here has RKHS order
\[
\nu+d/2=5/2,
\]
rather than \(2\). Its Fourier weights are proportional to
\((\kappa^2+|k|^2)^{-5/2}\); this follows from the Gaussian-mixture Fourier calculation for the Matérn kernel. Consequently, an \(H^2\) thin-plate argument would require a separate transfer theorem. Agreement of a local \(C^1\) jet alone does not provide that transfer.

**Unclosed step:** a uniform, summable two-sided comparison between the interpolant’s \(L^2\) energy and the marked pair contributions, localised at the typical spatial scale \(n^{-1/2}\), remains unproved.

The coefficient \(1/(4\pi)\) in Theorem 2 is therefore a geometric-proxy coefficient, not a claimed risk coefficient.

D1 LIMIT: **PROVED** for the periodic cubic, the fixed-\(\kappa\) periodised Matérn, the kernel with Fourier weights \((1+k^4)^{-1}\), and the precisely specified periodic thin-plate normalisation above.

D1 SHARP CONSTANT: **SIMULATABLE FUNCTIONAL**:
\[
\lambda=\frac{2(\mathbb E\sqrt A)^2}{[\Phi^{-1}(3/4)]^2},
\]
with \(A\) defined by (1)–(2) and certified simulation error given by (46).

D2 LOG LAW: **INCONCLUSIVE**.

D2 CONSTANT: **NOT-OBTAINED** for the interpolant’s risk.

MOST PROMISING COMPLETEABLE THEOREM: The one-dimensional distributional theorem is completed above: the normalised risk has a universal positive \(1/2\)-stable limit, all fixed quantiles converge, and the sole scalar parameter is determined by two independent exponential half-line spline responses. Its numerical evaluation requires only the finite recurrence (42), with an explicit truncation and sampling certificate. For two dimensions, the logarithmic marked-pair accumulation is already rigorous; completing the risk theorem requires a quantitative local response estimate for the minimum-norm interpolant, together with an upper bound controlling interactions between those responses.
