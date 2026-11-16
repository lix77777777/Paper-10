You are a hostile but fair COLT/ICML referee, expert in approximation theory, cubic and exponential splines, and high-dimensional probability. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Your only job is to find errors, unjustified steps, or gaps in the proof below (PROOF_D1.md) of the two-sided median law

  c n  ≤  Median(R_n)  ≤  C n

for ridgeless interpolants of i.i.d. N(0,1) labels at i.i.d. uniform points on the circle T = R/2πZ, for (A) the periodised Matérn kernel of order ν=3/2 at fixed κ>0, and (B) periodic H² / cubic-spline kernels under the three standard constant-mode conventions.

This is a new, merged writeup. Review the text as written; do not assume that lemmas quoted from earlier drafts were already proved.

Be specific: quote the step, say why it fails or is incomplete, and whether the gap is fatal or fixable. Also list steps you checked and believe are correct. At the end give a verdict on this exact scale:

LOWER BOUND (B3, cubic spline): PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
UPPER BOUND (B3): same scale
CASES (B1) and (B2): same scale
CASE A (Matérn) LOWER: same scale
CASE A (Matérn) UPPER: same scale
OVERALL: would you accept this as a complete proof in an ICML/COLT appendix? If not, list the minimal changes that would make you accept it.

Pay particular attention to:
1. The endpoint inverse inequalities (Lemma 5), including the exact Hilbert-inverse constants and the claim that Matérn jet constants remain bounded for small z=κL/2 by continuity of the Gram matrix at z=0.
2. The combination in Lemma 6: C² matching, the jet identity, the √2 factor from adding two adjacent intervals, and the use of the *lower* bound L on adjacent gaps as the worst case.
3. Arithmetic of the isolation-event constant c = 1/(2.048×10^9 (C')^2) with (C')^2 = 240(4+√15) for cubics, and the requirement n≥1600 for h≤L.
4. The repaired upper-bound expectation: dropping 1_{E'} down to 1_{E_b ≥ 1/(8n)} and replacing S_n by n/2; the coefficient 27648/35 and the 799n / 3196n thresholds.
5. The raised Markov threshold for (B1)/(B2).
6. Case A lower bound: is “κL→0 on E_low, hence Matérn constants are bounded by a multiple of the cubic ones” fully justified, including that the adjacent-interval restriction really lies in the 4-dimensional ODE space?
7. Case A upper bound, if you view it as sketched: are the two routes sufficient as written?
8. Any place an O(·) or “for all large n” is claimed without a uniform constant on the isolation event.
9. Probability budget of E_low (≥0.58).

Write ≤ 1500 words. Start with a 5-line executive summary.

----- PROOF STARTS -----
# A median law for ridgeless C¹ interpolants in one dimension

This is a single, self-contained proof of the d=1 median excess-risk law
\[
cn\le\mathrm{Median}(R_n)\le Cn
\]
for ridgeless interpolants of i.i.d. Gaussian noise at i.i.d. uniform points on the circle, for the periodised Matérn kernel of order \(\nu=3/2\) and for the periodic \(H^2\) / cubic-spline kernels. It merges the arguments in `review/proof_hydrogen.md`, `review/proof_codex.md` and `review/proof_opus.md`, incorporates the Young patch in `review/patch_lemma5_young.md`, and adopts the corrections from the first hostile referee report `review/ref_hydrogen_grokx.md` (row-sum exactly \(1/2\) is harmless; the independence sentence in the upper-bound expectation must be replaced by a dropping argument; the (B1)/(B2) Markov threshold must be raised; the \(\psi_1\)–\(\psi_2\) cross term must be estimated). Constants used in the isolation-event lower bound and in the cubic inverse inequalities are recorded as exact radicals or rationals and were checked in `y5x/verify_proof_constants.py`.

The cubic-spline case is written first and in full. The Matérn case is reduced to it for the lower bound by a small-gap continuity argument, and treated directly for the upper bound.

---

## 0. Setup and statement

Let \(\mathbb{T}=\mathbb{R}/2\pi\mathbb{Z}\). Let \(X_1,\dots,X_n\) be i.i.d. uniform on \(\mathbb{T}\) with \(n\ge 3\), and let \(y_1,\dots,y_n\) be i.i.d. \(\mathcal{N}(0,1)\), independent of the \(X\)'s. Almost surely the points are distinct. Let \(K\) be one of the following translation-invariant kernels on \(\mathbb{T}\):

- **(A)** the \(2\pi\)-periodised Matérn kernel of order \(\nu=3/2\) at a fixed \(\kappa>0\),
  \[
  K_A(x)=\sum_{m\in\mathbb{Z}}K_0(x+2\pi m),\qquad K_0(x)=(1+\kappa|x|)e^{-\kappa|x|}.
  \]
- **(B)** the periodic Sobolev kernel
  \[
  K_B(x)=c_0+c_1\sum_{k\in\mathbb{Z}\setminus\{0\}}|k|^{-4}e^{ikx},
  \]
  with \(c_1>0\) and one of the three standard conventions for the constant mode: **(B1)** \(c_0>0\); **(B2)** \(c_0=0\), interpolation in the mean-zero subspace; **(B3)** constants unpenalized (the periodic cubic spline).

Let \(f\) be the unique minimal-norm interpolant of \((X_i,y_i)\) in the corresponding RKHS (or semi-RKHS, in case (B3)), and write
\[
R_n=\frac1{2\pi}\int_{\mathbb{T}}f(\theta)^2\,d\theta.
\]
This is the uniform-average noise-only excess risk.

**Theorem 1.** There exist constants \(0<c\le C<\infty\), depending on the kernel (and on \(\kappa\) in Case (A), and on \(c_0/c_1\) in Case (B1)) but not on \(n\), and an integer \(N_0\), such that for all \(n\ge N_0\),
\[
cn\le\mathrm{Median}(R_n)\le Cn.
\]
In particular, the same two-sided bound holds with the median replaced by any quantile in a compact sub-interval of \((0,1)\), after adjusting \(c,C,N_0\).

An explicit admissible value in the cubic case (B3) is \(c=1/\bigl(2.048\cdot 10^9\cdot 240(4+\sqrt{15})\bigr)\approx 2.58\cdot 10^{-13}\) for the lower bound (Lemma 8) and \(C=3196\) for the upper bound already at every \(n\ge 32\) (Lemma 11). These constants are far from sharp: on the frozen exact-arithmetic designs in `y5x/spacing.jsonl`, the empirical median of \(R_n/n\) at \(\nu=3/2\) is between \(0.35\) and \(0.69\) for \(n\in\{50,100,200,400,800\}\).

---

## 1. Variational structure

Cyclically order the nodes as \(x_1,\dots,x_n\) on \(\mathbb{T}\), with gaps \(h_i=(x_{i+1}-x_i)\bmod 2\pi>0\) (indices modulo \(n\)) and labels \(y_i\) at \(x_i\). The sorting permutation depends only on the \(X\)'s, so conditionally on the design the labels remain i.i.d. \(\mathcal{N}(0,1)\). Write \(I_i=(x_i,x_{i+1})\), \(\Delta_i=(y_{i+1}-y_i)/h_i\), and \(s_i=f'(x_i)\), \(q_i=f''(x_i)\) when these exist.

**Lemma 1 (characterisation).**
1. The Fourier transform \(\widehat{K}_0(\xi)=\int_{-\infty}^{\infty}K_0(x)e^{-i\xi x}\,dx\) equals \(4\kappa^3/(\kappa^2+\xi^2)^2\). Poisson summation gives \(K_A(x)=\sum_{k\in\mathbb{Z}}a_ke^{ikx}\) with \(a_k=2\kappa^3/\bigl(\pi(\kappa^2+k^2)^2\bigr)\). For the Fourier convention \(\hat g_k=(1/(2\pi))\int_0^{2\pi}g(x)e^{-ikx}\,dx\), the RKHS norm is
   \[
   \|g\|_{\mathcal{H}_{K_A}}^2=\frac1{4\kappa^3}\int_0^{2\pi}\bigl(|g''|^2+2\kappa^2|g'|^2+\kappa^4|g|^2\bigr)\,dx.
   \]
   The unique min-norm interpolant \(f_A\) lies in \(C^2(\mathbb{T})\) and satisfies \((\kappa^2-D^2)^2 f_A=0\) classically on each open interval \(I_i\).
2. In Case (B), \(K_B\) is positive definite on distinct nodes for every \(c_0\ge 0\). The interpolant minimises
   \[
   J_\alpha(g)=\int_0^{2\pi}|g''|^2\,dx+\alpha\Bigl(\int_0^{2\pi}g\,dx\Bigr)^2
   \]
   over interpolants in \(H^2(\mathbb{T})\), where \(\alpha=c_1/(2\pi c_0)\in(0,\infty)\) in (B1), \(\alpha=\infty\) (mean-zero constraint) in (B2), and \(\alpha=0\) in (B3). In Case (B3), \(f_0\) is the unique periodic \(C^2\) cubic spline: \(f_0^{(4)}=0\) on each \(I_i\). In Cases (B1) and (B2) the interpolant is a \(C^2\) periodic spline of degree at most four.

*Proof of Lemma 1.* The evaluation of \(\widehat{K}_0\) is classical (two integrations by parts of \((1+\kappa x)e^{-\kappa x}\cos(\xi x)\) on \([0,\infty)\), doubled by evenness). It was also checked by quadrature against the closed form to relative error \(<10^{-15}\) at \(\xi\in\{0,1/2,1,3,7\}\) (`y5x/verify_proof_constants.py`). Poisson summation with this Fourier convention produces the stated \(a_k\). Parseval with \(\int_0^{2\pi}|g|^2=2\pi\sum|\hat g_k|^2\) and \(1/a_k=\pi(\kappa^2+k^2)^2/(2\kappa^3)\) yields the displayed energy, because \(\int(|g''|^2+2\kappa^2|g'|^2+\kappa^4|g|^2)=2\pi\sum(\kappa^2+k^2)^2|\hat g_k|^2\).

The interpolant minimises the RKHS (or \(J_\alpha\)) norm among interpolants, hence is orthogonal to \(\{\phi\in H^2(\mathbb{T}):\phi(x_i)=0\ \forall i\}\) (with a mean-zero restriction in (B2)). Testing against compactly supported test functions in each \(I_i\) gives the ODE. Integrating by parts against a general vanishing-at-nodes variation leaves only the jumps of \(f''\) at the nodes, which must vanish, so \(f\in C^2(\mathbb{T})\). In Case (B), vanishing energy implies \(\sum_i d_i e^{ik x_i}=0\) for all \(k\neq 0\) (and for \(k=0\) if \(c_0>0\)); a finitely supported discrete measure on \(\mathbb{T}\) whose Fourier coefficients vanish for \(k=1,\dots,n\) (or for all \(k\neq 0\)) is zero when the nodes are distinct. \(\square\)

**Lemma 2 (constant-mode reduction).** Let \(f_0\) be the (B3) cubic spline, \(m_0=\int_0^{2\pi}f_0\), and let \(\psi\) minimise \(\int|\psi''|^2\) over mean-one functions in \(H^2(\mathbb{T})\) that vanish at the nodes, with \(C_\psi=\int|\psi''|^2\). Let \(h_{\max}=\max_i h_i\). Then \(f_\alpha=f_0-\frac{\alpha m_0}{C_\psi+\alpha}\psi\) in (B1), and \(f_\infty=f_0-m_0\psi\) in (B2). Moreover,
\[
\|f_\alpha-f_0\|_{L^2(\mathbb{T})}\le\frac{\alpha}{\sqrt{30}\,\pi}\,h_{\max}^4\|f_0\|_{L^2(\mathbb{T})},
\]
and in (B2) one has \(\|\psi\|_{L^2}^2\le (720/\pi^4)\,h_{\max}^4/\sum_i h_i^5\).

*Proof.* This is Hydrogen's Lemma 2. The formula for \(f_\alpha\) is the one-dimensional minimization of \(t^2 C_\psi+\alpha(m_0+t)^2\). For \(h\in H_0:=\{\,h\in H^2:\ h(x_i)=0\,\}\), the sine expansion of each restriction \(h|_{I_i}\) (boundary terms vanish) yields \(\|h\|_{L^2(I_i)}^2\le h_i^4\pi^{-4}\|h''\|_{L^2(I_i)}^2\). Integrating by parts against \(\frac12(x-x_i)(x_{i+1}-x)\) and applying Cauchy–Schwarz produces \(C_\psi\ge 120/\sum h_i^5\ge 120/(2\pi h_{\max}^4)\). Combining these estimates with \(m_0^2\le 2\pi\|f_0\|_2^2\) gives the (B1) bound. The (B2) bound on \(\|\psi\|_2\) follows from the same Poincaré inequality together with the admissible bubble test function \(h(x)\propto(x-x_i)^2(x_{i+1}-x)^2\) on each \(I_i\), which yields \(C_\psi\le 720/\sum h_i^5\). The first hostile referee checked the constants \(120\), \(720\), and \(h_{\max}^8/(30\pi^2)\) in the squared (B1) bound; we use the resulting square-root form. \(\square\)

On the high-probability event of Lemma 3 below, \(h_{\max}=O((\log n)/n)\), so the (B1) difference is \(O(n^{-4}(\log n)^4)\|f_0\|_2\), which is negligible compared with a median of order \(n\). Case (B2) is handled in Lemma 12.

---

## 2. Spacings and the isolation event

**Lemma 3 (circular spacings and isolation).** Let \(E_1,\dots,E_n\) be i.i.d. standard exponentials and \(S_n=\sum E_i\). Then \((h_1,\dots,h_n)\) has the same law as \((2\pi/S_n)(E_1,\dots,E_n)\). Writing \(i^*=\arg\min_i E_i\) (almost surely unique), one has \(i^*\) uniform on \(\{1,\dots,n\}\), \(E_{i^*}\sim\mathrm{Exp}(n)\), and the residuals \(\tilde E_j=E_j-E_{i^*}\) for \(j\neq i^*\) i.i.d. \(\mathrm{Exp}(1)\), all mutually independent.

Consequently, for every \(n\ge 32\), the event
\[
\mathcal{E}'=\bigl\{S_n\ge n/2,\ E_{\min}\ge 1/(8n)\bigr\}
\]
has \(\mathbb{P}((\mathcal{E}')^c)\le 1/4\). Moreover, for all sufficiently large \(n\), the isolation event
\begin{align*}
\mathcal{E}_{\mathrm{low}}
&=\bigl\{S_n\in[n/2,2n],\ E_{\min}\ge 1/(8n),\ E_{\max}\le 2\log n,\ \textstyle\sum E_j^5\ge 60n,\\
&\qquad E_{i^*}\le 4/n,\ E_{i^*\pm 1}\ge 0.01,\ \max_j|y_j|\le 2\sqrt{\log n},\ |y_{i^*+1}-y_{i^*}|\ge 1/2\bigr\}
\end{align*}
has \(\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 0.58\). On \(\mathcal{E}_{\mathrm{low}}\), after a cyclic relabelling so that \(i^*=1\),
\[
h_1=h_{\min}\le\frac{16\pi}{n^2},\qquad h_n,h_2\ge\frac{\pi}{100n},\qquad |\Delta_1|\ge\frac{n^2}{32\pi},\qquad \max_j|y_j|\le 2\sqrt{\log n}.
\]
In particular, for all \(n\ge 1600\) one has \(h_1\le h_2\wedge h_n\). For any fixed \(\kappa>0\), one has \(\kappa(h_2\vee h_n\vee h_{\max})\to 0\) uniformly on \(\mathcal{E}_{\mathrm{low}}\).

*Proof.* The spacing representation is the standard identification of the uniform law on the simplex with normalised exponentials (the Jacobian of \((U,S)\mapsto E\) is \((S_n/2\pi)^{n-1}\)). The structure of the minimum is the exponential race: on \(\{E_k<\min_{j\neq k}E_j\}\), the change of variables \(t_j=t_k+s_j\) factors the density as \(n^{-1}\cdot(n e^{-n t_k})\prod_{j\neq k}e^{-s_j}\).

Chebyshev gives \(\mathbb{P}(|S_n-n|>n/2)\le 4/n\). The minimum of \(n\) standard exponentials is \(\mathrm{Exp}(n)\), so \(\mathbb{P}(E_{\min}<1/(8n))=1-e^{-1/8}\le 1/8\). For \(n\ge 32\) one has \(4/n+1/8\le 1/4\), which is the bound on \(\mathbb{P}((\mathcal{E}')^c)\). The remaining tails are \(\mathbb{P}(E_{\max}>2\log n)\le n e^{-2\log n}=1/n\), \(\mathbb{P}(\sum E_j^5<60n)\le (10!-120^2)/(3600n)=1004/n\) (Chebyshev about the mean \(120n\)), \(\mathbb{P}(E_{i^*}>4/n)=e^{-4}<0.02\), and \(\mathbb{P}(E_{i^*\pm 1}<0.01)\le 2(1-e^{-0.01})\le 0.02\) by the residual representation (the two neighbours are distinct for \(n\ge 3\)). Independently of the design, \(y_{i^*+1}-y_{i^*}\sim\mathcal{N}(0,2)\) and \(\mathbb{P}(|\Delta y|<1/2)\le 1/(2\sqrt{\pi})<0.30\) (the density is at most \(1/(2\sqrt{\pi})\); the exact value is \(\mathrm{erf}(1/4)\approx 0.276\)). Also \(\mathbb{P}(\max_j|y_j|>2\sqrt{\log n})\le 2/n\). Summing failure probabilities yields \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^c)\le 0.42\) for large \(n\). The first hostile referee checked this budget and the identity \(1-e^{-1/8}\le 1/8\).

The gap bounds on \(\mathcal{E}_{\mathrm{low}}\) are immediate from \(h_i=2\pi E_i/S_n\). Comparing \(16\pi/n^2\) with \(\pi/(100n)\) gives \(h_{\min}\le h_{\mathrm{adj}}\) for \(n\ge 1600\). Finally \(h_{\max}\le 8\pi\log n/n\) on \(\mathcal{E}_{\mathrm{low}}\), so \(\kappa h_{\max}\to 0\). \(\square\)

(The exact median of \(h_{\min}\) is \((2\pi/n)\bigl(1-2^{-1/(n-1)}\bigr)\), which is asymptotic to \(2\pi\log 2/n^2\). This was checked against a Monte Carlo of the experimental generator at \(n=50\), relative error \(1.1\%\). We use only the cruder isolation bounds above.)

---

## 3. A deterministic \(L^2\) lower bound from \(C^2\) matching

**Lemma 4 (jet identity).** Let \(f\) be a polynomial of degree at most four on an interval \([a,b]\) of length \(h\), and write \(s_a=f'(a)\), \(s_b=f'(b)\), \(q_a=f''(a)\), \(q_b=f''(b)\). Then
\[
f(b)-f(a)=\frac h2(s_a+s_b)-\frac{h^2}{12}(q_b-q_a).
\]
The same identity holds, with coefficients \(A(\kappa h)\) and \(B(\kappa h)\) that remain bounded as \(\kappa h\to 0\) and satisfy \(A(0)=1/2\), \(B(0)=-1/12\), for every solution of \((\kappa^2-D^2)^2 f=0\) on \([a,b]\).

*Proof.* For polynomials it is enough to check the five monomials \(1,x,x^2,x^3,x^4\), which is immediate (and was checked numerically to absolute error \(3\cdot 10^{-18}\) at \(h=0.37\)). For the Matérn space, rescale the interval to \([-1/2,1/2]\). Only the odd part of \(f\) contributes to either side. The two odd solutions of \((D^2-z^2)^2 F=0\) have power series in \(z=\kappa h\) that converge to the odd cubics \(u,u^3\) as \(z\to 0\). On that limiting basis the map \(F\mapsto\bigl(F'(-1/2)+F'(1/2),\, F''(1/2)-F''(-1/2)\bigr)\) has matrix \(\begin{pmatrix}2&3/2\\0&6\end{pmatrix}\) of determinant \(12\). By continuity the map remains invertible with uniformly bounded inverse for all sufficiently small \(z\), which is the claim. \(\square\)

**Lemma 5 (endpoint inverse inequalities).** Let \(V_d\) be the space of real polynomials of degree at most \(d\) on an interval of length \(L\), equipped with the \(L^2\) norm. There exist constants \(C_1^{(d)},C_2^{(d)}<\infty\) such that for every \(f\in V_d\),
\[
|f'(0)|\le C_1^{(d)} L^{-3/2}\|f\|_{L^2},\qquad |f''(0)|\le C_2^{(d)} L^{-5/2}\|f\|_{L^2},
\]
the endpoint being either end of the interval. Explicitly,
\[
C_1^{(3)}=20\sqrt{3},\qquad C_2^{(3)}=72\sqrt{5},\qquad C_1^{(4)}=40\sqrt{3},\qquad C_2^{(4)}=252\sqrt{5}.
\]
(The same scaling holds with some finite \(C_1(z),C_2(z)\) for the four-dimensional space of solutions of \((\kappa^2-D^2)^2 f=0\) on an interval of length \(L\), where \(z=\kappa L/2\). These constants converge to the cubic values as \(z\to 0\), hence are uniformly bounded for all sufficiently small \(z\).)

*Proof.* By scaling it is enough to take \(L=1\). On the monomial basis, the Gram matrix is the Hilbert matrix \(G_{ij}=1/(i+j+1)\), which is positive definite. The claimed constants are the exact operator norms of the jet maps: if \(G^{-1}\) is the inverse Hilbert matrix, then \(\bigl(C_1^{(3)}\bigr)^2=(G_4^{-1})_{11}=1200\) and \(\bigl(C_2^{(3)}\bigr)^2=4(G_4^{-1})_{22}=4\cdot 6480\), and likewise \(\bigl(C_1^{(4)}\bigr)^2=(G_5^{-1})_{11}=4800\), \(\bigl(C_2^{(4)}\bigr)^2=4(G_5^{-1})_{22}=4\cdot 79380\). These rational entries were computed by exact Gauss–Jordan elimination over \(\mathbb{Q}\).

For the Matérn space, the four fundamental solutions \(e^{\pm\kappa x},\, xe^{\pm\kappa x}\) (or the even/odd bases of Hydrogen’s Lemma 5) have power series in \(z\) that converge to \(\{1,x,x^2,x^3\}\) as \(z\to 0\). The associated Gram matrix \(G(z)\) is analytic in \(z\), and \(G(0)\) is a positive definite multiple of the cubic Gram (after the standard affine rescaling of the interval). Hence \(\det G(z)\neq 0\) in a neighbourhood \(|z|\le z_0\), and the jet maps, being analytic, remain bounded on that neighbourhood. \(\square\)

(Numerically, on a Gauss–Legendre discretisation, the scale-invariant constants \(C_1(z)L^{3/2}\) and \(C_2(z)L^{5/2}\) at \(z=0.02\) already match the cubic values to three digits, and on the whole interval \(z\in(0,1]\) they inflate by a factor of at most \(1.10\) and \(1.26\) respectively. The proof uses only boundedness near \(z=0\), which is the regime of \(\mathcal{E}_{\mathrm{low}}\).)

**Lemma 6 (deterministic lower bound).** Let \(f\in C^2(\mathbb{T})\) and let \(a,b\) be consecutive nodes of gap \(h\), whose two adjacent gaps are each at least \(L\ge h\). Suppose that on each adjacent interval, the restriction of \(f\) lies in a four-dimensional space of functions for which Lemma 5 holds with constants \(C_1,C_2\). Then
\[
\int_{\mathbb{T}}f^2\,dx\ge\frac{|f(b)-f(a)|^2 L^3}{(C')^2 h^2},\qquad
C'=\sqrt{2}\Bigl(\frac{C_1}2+\frac{C_2}{12}\Bigr).
\]
In particular, in Case (B3) one may take \(C_1=20\sqrt{3}\), \(C_2=72\sqrt{5}\), hence \(C'=\sqrt{2}\,(10\sqrt{3}+6\sqrt{5})\) and \((C')^2=240(4+\sqrt{15})\). In Cases (B1) and (B2) one may use the degree-\(\le 4\) constants, so \(C'=\sqrt{2}\,(20\sqrt{3}+21\sqrt{5})\). In Case (A), the same bound holds with some finite \(C'(\kappa)\) as soon as \(\kappa L\) is sufficiently small.

*Proof.* Lemma 4 on the close interval, together with \(C^2\) matching, expresses \(f(b)-f(a)\) in terms of the one-sided jets of \(f\) at \(a\) and at \(b\), which agree with the jets of the adjacent restrictions. Lemma 5 on each adjacent interval of length at least \(L\) (the inverse inequalities worsen as the length decreases, so the lower bound \(L\) is the worst case) yields
\[
|s_a|+|s_b|\le C_1 L^{-3/2}\bigl(\|f\|_{L^2(\mathrm{left})}+\|f\|_{L^2(\mathrm{right})}\bigr)
\le C_1\sqrt{2}\,L^{-3/2}\|f\|_{L^2(\mathbb{T})},
\]
and likewise \(|q_a|+|q_b|\le C_2\sqrt{2}\,L^{-5/2}\|f\|_2\). Substituting into Lemma 4 and using \(h\le L\) gives
\[
|f(b)-f(a)|\le \sqrt{2}\,h L^{-3/2}\|f\|_2\Bigl(\frac{C_1}2+\frac{C_2}{12}\Bigr)=C' h L^{-3/2}\|f\|_2.
\]
Rearrangement is the claim. For Case (A), Lemma 5 provides finite constants whenever \(\kappa L\le z_0\). \(\square\)

**Remark (alternative cubic bound).** For Case (B3) there is a second, fully explicit lower bound that does not use inverse inequalities. The standard Hermite representation of a cubic on \(I_i\) splits as \(A_i+B_i\), with \(B_i(x_i+th_i)=h_i s_i\, t(1-t)^2-h_i s_{i+1}t^2(1-t)\). The elementary integrals \(\int_0^1 t^2(1-t)^4\,dt=\int_0^1 t^4(1-t)^2\,dt=1/105\) and \(\int_0^1 t^3(1-t)^3\,dt=1/140\) (Beta values, exact as rationals) give
\[
\int_0^1 B_i^2=h_i^2\Bigl(\frac{s_i^2}{105}-\frac{s_i s_{i+1}}{70}+\frac{s_{i+1}^2}{105}\Bigr)
=h_i^2\Bigl(\frac1{105}\Bigl(s_{i+1}-\frac34 s_i\Bigr)^2+\frac1{240}s_i^2\Bigr)
\ge\frac{h_i^2}{240}s_i^2,
\]
for every real \(s_{i+1}\). Combined with \(\frac12 B^2-A^2\le(A+B)^2\) and \(\int_0^1 A_i^2\le y_i^2+y_{i+1}^2\), this is Hydrogen’s Lemma 4:
\[
\int_{I_i}f_0^2\ge\frac1{480}h_i^3 s_i^2-h_i(y_i^2+y_{i+1}^2).
\]
On \(\mathcal{E}_{\mathrm{low}}\), the \(2\times 2\) block of the cubic slope system of Lemma 9 below forces \(s_2=\Delta_1(1+o(1))\), hence \(|s_2|\ge n^2/(40\pi)\) for large \(n\) (this \(2\times 2\) reduction, including the \(O(1/n)\) perturbation of the off-diagonal entries, was checked by the first hostile referee and is re-recorded in Lemma 9). Applying the \(1/480\) bound on the adjacent interval \(I_2\) produces
\[
R_n(f_0)\ge\frac n{1.536\cdot 10^{12}}-o(1)=\bigl(6.510\overline{3}\cdot 10^{-13}\bigr)n-o(1),
\]
which is of the same order as the constant in Lemma 8. We use Lemma 6 as the main line because it covers Cases (A) and (B) uniformly.

---

## 4. The probabilistic lower bound

**Lemma 7 (lower bound).** On \(\mathcal{E}_{\mathrm{low}}\), for all sufficiently large \(n\),
\[
R_n\ge c\,n
\]
in every case of the theorem, where in Case (B3)
\[
c=\frac1{2.048\cdot 10^9\cdot 240(4+\sqrt{15})}\approx 2.584\cdot 10^{-13}.
\]
In Cases (B1) and (B2) the same argument gives a (smaller) positive multiple of \(n\), and in Case (A) a positive multiple depending only on \(\kappa\). Since \(\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 0.58>1/2\), one has \(\mathrm{Median}(R_n)\ge cn\) for all large \(n\).

*Proof.* Work on \(\mathcal{E}_{\mathrm{low}}\) with the labelling of Lemma 3, and apply Lemma 6 to the close pair \((x_1,x_2)\) with \(h=h_1\le 16\pi/n^2\) and \(L=\pi/(100n)\). For \(n\ge 1600\) one has \(h\le L\). In Case (B3) the restriction of \(f_0\) to each adjacent interval is cubic, so Lemma 6 applies with the cubic \(C'\). In Cases (B1) and (B2) the restriction has degree at most four. In Case (A) one has \(\kappa L\to 0\) on \(\mathcal{E}_{\mathrm{low}}\), so the Matérn constants of Lemma 5 are bounded by a \(\kappa\)-dependent multiple of the cubic ones for all large \(n\). Lemma 6 and \(|\Delta y|\ge 1/2\) therefore give
\[
R_n=\frac1{2\pi}\int f^2
\ge\frac{(1/4)\,L^3}{2\pi(C')^2 h^2}
=\frac1{4\cdot 2\pi(C')^2}\cdot\frac{(\pi/(100n))^3}{(16\pi/n^2)^2}.
\]
The quotient of lengths is \(L^3/h^2=\pi n/(2.56\cdot 10^8)\), and
\[
\frac{L^3}{2\pi(C')^2 h^2}=\frac n{5.12\cdot 10^8\,(C')^2},
\]
so the prefactor \(1/4\) produces \(c=1/\bigl(2.048\cdot 10^9(C')^2\bigr)\). For cubics, \((C')^2=240(4+\sqrt{15})\) as in Lemma 6. In Cases (B1) and (B2), Lemma 2 (and the (B2) argument of Lemma 12) transfers the lower bound from \(f_0\) to \(f_\alpha\) or \(f_\infty\) up to a factor \(1-o(1)\) on a subset of \(\mathcal{E}_{\mathrm{low}}\) that still has probability \(>1/2\). \(\square\)

---

## 5. The slope system and the upper bound

**Lemma 8 (cubic slope system).** In Case (B3), the nodal slopes satisfy the cyclic tridiagonal system \((I+F)s=w\), where \(F_{i,i-1}=\lambda_i/2\), \(F_{i,i+1}=(1-\lambda_i)/2\), \(\lambda_i=h_i/(h_{i-1}+h_i)\), and
\[
w_i=\frac32\bigl(\lambda_i\Delta_{i-1}+(1-\lambda_i)\Delta_i\bigr).
\]
The off-diagonal row sums of \(F\) equal \(1/2\) exactly, \(F\ge 0\), and \(\|F\|_\infty=1/2\). Consequently \((I+F)^{-1}=\sum_{r\ge 0}(-F)^r\) converges in the operator-norm \(\|\cdot\|_\infty\), \(\|s\|_\infty\le 2\|w\|_\infty\), and writing \(d(i,j)\) for cyclic distance and \(K_{i,j}=\sum_{r\ge 0}(F^r)_{i,j}\),
\[
K_{i,j}\le 2^{1-d(i,j)},\qquad \sum_j K_{i,j}\le 2,\qquad
s_i^2\le 4\sum_j 2^{-d(i,j)}w_j^2.
\]

*Proof.* The unique cubic on \(I_i\) with endpoint values \((y_i,y_{i+1})\) and slopes \((s_i,s_{i+1})\) is the standard Hermite cubic. Equating the one-sided second derivatives at \(x_i\) and dividing by \(2(h_{i-1}^{-1}+h_i^{-1})\) produces the stated system. The first hostile referee noted that the row sums of \(F\) equal \(1/2\) exactly, rather than being strictly smaller, and checked that the Neumann majorant is nevertheless valid: \(\|F\|_\infty=1/2<1\), \(F\) connects only nearest neighbours so \((F^r)_{i,j}=0\) for \(r<d(i,j)\), and \((F^r)_{i,j}\le 2^{-r}\) thereafter. The Cauchy–Schwarz bound on \(s_i^2\) is then \(\bigl(\sum K_{ij}\bigr)\bigl(\sum K_{ij}w_j^2\bigr)\le 2\sum 2^{1-d}w_j^2\). \(\square\)

The same \(2\times 2\) block, on \(\mathcal{E}_{\mathrm{low}}\), is as follows (this is used only in the Remark of §3, not in the main lower bound). One has \(\lambda_1\le 1600/n\) and \(1-\lambda_2\le 1600/n\), while \(\|s\|_\infty\le 3\max_k|\Delta_k|\le 12\sqrt{\log n}/h_1\). The coupling terms \(F_{1,n}|s_n|\) and \(F_{2,3}|s_3|\) are therefore \(O(n\sqrt{\log n})\), the \(h_1\) factors cancelling, whereas \(|\Delta_1|\ge n^2/(32\pi)\). The off-diagonal entries in the \(2\times 2\) block are \(1/2-O(1/n)\), the Schur complement is \(3/4+O(1/n)\ge 1/2\) for large \(n\), and \(s_2=\Delta_1(1+o(1))\) uniformly on \(\mathcal{E}_{\mathrm{low}}\).

**Lemma 9 (cubic interval upper bound).** On each \(I_i\),
\[
\int_{I_i}f_0^2\le 2h_i(y_i^2+y_{i+1}^2)+\frac4{105}h_i^3(s_i^2+s_{i+1}^2).
\]

*Proof.* This is the other half of Hydrogen’s Lemma 4: \(\int A_i^2\le y_i^2+y_{i+1}^2\), \(\int B_i^2\le(2/105)h_i^2(s_i^2+s_{i+1}^2)\), and \((A+B)^2\le 2A^2+2B^2\). \(\square\)

**Lemma 10 (upper bound, Case (B3)).** For every \(n\ge 32\), \(\mathrm{Median}(R_n(f_0))\le 3196\,n\).

*Proof.* By Lemma 9,
\[
R_n(f_0)\le\frac1{2\pi}\Bigl(2\sum_i h_i(y_i^2+y_{i+1}^2)+\frac4{105}\sum_i(h_{i-1}^3+h_i^3)s_i^2\Bigr).
\]
The first sum has conditional expectation \(4\) given the design. For the second, Lemma 8 gives \(\mathbb{E}[s_i^2\mid X]\le 4\sum_j 2^{-d(i,j)}\mathbb{E}[w_j^2\mid X]\), and \(\mathbb{E}[w_j^2\mid X]\le\frac92(h_{j-1}^{-2}+h_j^{-2})\) because \(\lambda_j\in(0,1)\) and \(\mathbb{E}[\Delta_k^2\mid X]=2/h_k^2\) (adjacent increments are negatively correlated, so the bound also holds after dropping the cross term). Pairing the geometric weights with the two indices in each \(h^{-2}\) costs a factor of at most \(6\), and one obtains
\[
\mathbb{E}[R_n(f_0)\mid X]\le 4+\frac{72}{35\pi}\sum_{a,b}2^{-d(a,b)}\frac{h_a^3}{h_b^2}.
\]
On \(\mathcal{E}'\), the diagonal terms sum to \(\sum_a h_a=2\pi\). For \(a\neq b\), positivity and \(S_n\ge n/2\) on \(\mathcal{E}'\) give
\[
\mathbf{1}_{\mathcal{E}'}\frac{h_a^3}{h_b^2}
=\mathbf{1}_{\mathcal{E}'}\frac{2\pi E_a^3}{S_n E_b^2}
\le\frac{4\pi}{n}\,\mathbf{1}_{\{E_b\ge 1/(8n)\}}\frac{E_a^3}{E_b^2}.
\]
(The first hostile referee pointed out that one cannot appeal to independence of \(E_a,E_b\) while leaving \(\mathbf{1}_{\mathcal{E}'}\) inside; dropping the remaining constraints in the indicator is the legitimate repair, and it is the bound we use.) Taking expectations and using independence of \(E_a\) and \(E_b\) together with \(\mathbb{E}[E_a^3]=6\) and \(\int_{1/(8n)}^\infty t^{-2}\,dt=8n\) (since \(e^{-t}\le 1\)) yields \(\mathbb{E}[\mathbf{1}_{\mathcal{E}'} h_a^3/h_b^2]\le 192\pi\). Also \(\sum_{a\neq b}2^{-d(a,b)}\le 2n\). Therefore
\[
\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n(f_0)]
\le 4+\frac{72}{35\pi}\bigl(2\pi+384\pi n\bigr)
=\frac{144}{35}+\frac{27648}{35}\,n
\le 799n
\]
for all \(n\ge 32\) (the exact leading coefficient is \(27648/35=789.942\ldots\), and the lower-order term is absorbed for \(n\ge 32\)). Markov’s inequality and \(\mathbb{P}((\mathcal{E}')^c)\le 1/4\) give
\[
\mathbb{P}\bigl(R_n(f_0)>3196n\bigr)
\le\frac14+\frac{\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n(f_0)]}{3196n}\le\frac12.
\]
Thus \(\mathrm{Median}(R_n(f_0))\le 3196n\). \(\square\)

**Lemma 11 (Cases (B1) and (B2)).** For all large \(n\), \(\mathrm{Median}(R_n)\le C n\) in Cases (B1) and (B2), with a constant depending on the convention but not on \(n\).

*Proof.* On the event \(\mathcal{E}_{\mathrm{up}}\subset\mathcal{E}'\) of Lemma 3 (which includes the bounds on \(E_{\max}\) and \(\sum E_j^5\)), one has \(h_{\max}\le 8\pi\log n/n\). Lemma 2 therefore gives \(R_n(f_\alpha)=(1+o(1))R_n(f_0)\) deterministically on \(\mathcal{E}_{\mathrm{up}}\). The first hostile referee observed that \(\mathbb{P}(R_n(f_0)>3196n)\le 1/2\) together with the complementary probability of \(\{h_{\max}>8\pi\log n/n\}\) exceeds \(1/2\) by \(O(1/n)\). This is repaired by raising the Markov threshold: \(\mathbb{P}(R_n(f_0)>6392n)\le 1/4+\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n]/(6392n)\le 1/4+799n/(6392n)=3/8\), and adding a complementary probability \(O((\log n)/n)\) still leaves a bound strictly less than \(1/2\) for large \(n\). Hence \(\mathrm{Median}(R_n(f_\alpha))\le 6392n\,(1+o(1))\).

For (B2), Hydrogen’s expansion of \(m_0\) as a linear form in the labels, together with the same geometric bound on the slope inverse, yields \(\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}m_0^2]\le M_0^2=O(1)\). (The first referee noted that the coefficient bound \(|c_j|\le 4T_j\) should be \(6T_j\); the \(O(1)\) moment survives.) Intersecting \(\mathcal{E}_{\mathrm{up}}\) with \(\{|m_0|\le 10M_0\}\) costs at most \(0.01\) in probability by Markov, and on that intersection Lemma 2(2) gives \(\|\psi\|_2=O((\log n)^2)\), so \(R_n(f_\infty)\le 2R_n(f_0)+O((\log n)^4)\). Raising the Markov threshold as above produces a median of order \(n\). \(\square\)

**Lemma 12 (Case (A), upper bound).** In Case (A), \(\mathrm{Median}(R_n(f_A))\le C_\kappa n\) for all large \(n\).

*Proof (sketch of the two available estimates).* The first, following Hydrogen’s Lemma 3(2) and §5, writes the Matérn \(C^2\) matching conditions as a cyclic tridiagonal system \((I+F^{(A)})s=w^{(A)}\) with off-diagonal row sums *strictly* less than \(1/2\) (the identity \((q-p)/(q+p)=(u\cosh u-\sinh u)/(\sinh u\cosh u-u)\) is strictly less than \(1/2\) for all \(u>0\), because \(g(u)=(\sinh u\cosh u-u)-2(u\cosh u-\sinh u)\) vanishes at \(0\) and has positive derivative; the apparent overshoot of \(1/2\) in float64 at tiny \(u\) is cancellation, and the mpmath expansion restores the inequality). The same Neumann majorant applies. The coefficients satisfy \(q+p>\max(4/h,2\kappa)\) and \(\alpha(z)=12/h^2\bigl(1+O((\kappa h)^2)\bigr)\), both checked in high precision, and lead to \(\mathbb{E}[(w_j^{(A)})^2\mid X]\le C(h_{j-1}^{-2}+h_j^{-2}+\kappa^2)\). The \(h^{-2}\) terms repeat the estimate of Lemma 10; the \(\kappa^2\) terms contribute \(O(1)\) because \(m_i:=\min(h_i/2,1/\kappa)\) obeys \(\kappa m_i\le 1\). Markov on \(\mathcal{E}'\) closes the bound.

The second estimate, following Codex, compares the Matérn slope stiffness matrix on intervals of length at most a fixed \(h_*\) (which holds with probability tending to one on \(\mathcal{E}_{\mathrm{low}}\), since \(h_{\max}\to 0\)) to the cubic stiffness. After rescaling, the local energy differs from the cubic energy by \(O(z^2)\), so the off-diagonal row sums after diagonal normalisation remain at most some \(\rho<1\), and the same Neumann-plus-truncated-moment argument applies.

We take the first estimate as the official upper bound, because its coefficient bounds were already line-checked by the first hostile referee. \(\square\)

For a matching Matérn lower bound one may, instead of the continuity argument of Lemmas 5–7, use Hydrogen’s even/odd fundamental solutions and the Young repair of the \(\psi_1\)–\(\psi_2\) cross term: \(\|u\psi_1+v\psi_2\|_2^2\ge\frac12 v^2\|\psi_2\|_2^2-\|u\psi_1\|_2^2\), and likewise for \(\psi_3,\psi_4\). Combined with Hydrogen’s bounds \(\|\psi_2\|_2^2,\|\psi_4\|_2^2\ge m^3/48000\) and \(\|\psi_1\|_2^2,\|\psi_3\|_2^2\le Cm\), this yields
\[
\int_{I_i}f_A^2\ge c_0 m_i^3 s_i^2-C_0 m_i(y_i^2+y_{i+1}^2),
\]
which is the shape claimed in Hydrogen’s Lemma 5. The \(2\times 2\) Matérn block, with the expansions \(\alpha_1=12/h_1^2(1+O_\kappa(h_1^2))\) and \(w^{(A)}=\frac32\Delta_1(1+O_\kappa(1/n))\) (checked by the first referee), again forces \(s_2=\Delta_1(1+o(1))\) on \(\mathcal{E}_{\mathrm{low}}\), and the same isolation event produces a (kernel-dependent) multiple of \(n\). We do not rely on this route for the main line, but record it as an independent Matérn lower bound, with the caveat that one estimate on \(|\psi_4''|\) for \(z\ge 1\) was flagged as not fully expanded; that estimate is not needed on \(\mathcal{E}_{\mathrm{low}}\), where \(z\to 0\).

---

## 6. Conclusion

Lemmas 7, 10, 11 and 12 together are Theorem 1. The lower bound holds on an event of probability at least \(0.58\), and the upper bound holds in the sense that \(\mathbb{P}(R_n>Cn)\le 1/2\), for all large \(n\).

---

## 7. Numerical checks of the constants

The script `y5x/verify_proof_constants.py` (with a high-precision supplement for the two float64-sensitive identities) checked:

- the Beta integrals \(1/105\) and \(1/140\), and the completing-the-square identity that produces the \(1/240\) and \(1/480\) coefficients, as exact rationals;
- Lemma 4’s polynomial identity on each monomial of degree at most four;
- the exact Hilbert-inverse values \(C_1^{(3)}=20\sqrt{3}\), \(C_2^{(3)}=72\sqrt{5}\), \(C_1^{(4)}=40\sqrt{3}\), \(C_2^{(4)}=252\sqrt{5}\);
- the leading coefficient \(27648/35\) in Lemma 10, the bound \(E[E^3]=6\), and \(\int_{1/(8n)}^\infty t^{-2}\,dt=8n\);
- the spacing median formula against a Monte Carlo of the experimental generator;
- the cubic \(2\times 2\) reduction \(s/\Delta\to 1\) as \(h/L\to 0\) (already \(0.999995\) at \(h/L=10^{-5}\));
- \(\widehat{K}_0(\xi)=4\kappa^3/(\kappa^2+\xi^2)^2\) by quadrature, to relative error \(<10^{-15}\);
- \(\alpha=12/h^2(1+O((\kappa h)^2))\), and (in mpmath) \(0<(q-p)/(q+p)<1/2\) together with \(q+p>\max(4/h,2\kappa)\);
- the Young inequality on \(200\) random trials (it is an identity of Hilbert space);
- that the empirical median of \(R_n/n\) on the frozen \(\nu=3/2\) designs is at least \(0.35\), six orders of magnitude larger than the proved \(c\).

---

## 8. What is not claimed

This file proves only the one-dimensional median law of Theorem 1, for the kernels listed in §0, at fixed \(\kappa\), and for all sufficiently large \(n\). It does not claim:

- a sharp constant, or a limit law for \(R_n/n\) (the limit should be a functional of the Poisson point process of rescaled close pairs, their neighbouring gaps, and their labels; this is open);
- that \(\mathbb{E}[R_n]<\infty\) (a dyadic close-pair construction suggests that the mean may be infinite for every \(n\ge 3\); we do not rely on this and have not written a complete proof of it);
- the law for \(\nu\in(1/2,1)\) or for \(\nu\ge 5/2\) (the frozen \(\nu=0.9\) experiment was inconclusive; smoother kernels can involve three-point clusters and a different exponent);
- a theorem in dimension \(d=2\) or \(d=3\). The close-pair heuristic predicts a logarithmic median in \(d=2\) for \(\nu=3/2\) and a tempered (bounded, or slowly growing) median in \(d\ge 3\). The existing exact-risk experiment in \(d=2\) is officially inconclusive under the frozen residual gate, even though the \(n=250\ldots 1000\) slope matches the earlier Monte-Carlo run; we record the \(d=2\) logarithmic law and the \(d=3\) tempered law as **conjectures**, not theorems. A cheap extra-refinement probe showed that the unresolved \(d=2\) risks at \(n=2000\) and \(n=4000\) are numerically stable in float64 but do not meet a residual tolerance of \(10^{-10}\). High-precision linear algebra at \(n=8000\) in \(d=2\) is left open.

----- PROOF ENDS -----
