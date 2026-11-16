You are a hostile but fair ICML/COLT appendix referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY Appendix A (evaluation of the aliasing integral at α=2 and boundedness of E(α)) and Appendix B (the proof of the one-dimensional median law cn ≤ Median(R_n) ≤ Cn for periodised Matérn ν=3/2 and periodic cubics).

Check every step. For A: the cotangent identities, the integral E(2)=2/3, and the boundedness / E(α)→1 arguments. For B: the isolation event, the jet lower bound, the inverse inequality, the upper-bound slope system, and whether a merely positive-probability event is enough for a median and for quantiles in [δ,1−δ]. Quote any failing step.

Write ≤ 1500 words. Start with a 5-line executive summary. End with exactly:

APP A (ALIASING): PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
APP B (MEDIAN LAW): same scale
MINIMAL FIXES: list only.

----- APPENDIX A+B STARTS -----
\section{Evaluation of the aliasing integral at $\alpha=2$}
\label{app:aliasing}
The Fourier symbol $|k|^{-2}$ on the circle has periodised kernel a quadratic spline, equivalently a constant multiple of the periodic Bernoulli polynomial $B_2$. The standard expansions
\[
S_2(t)=\frac{\pi^2}{\sin^2(\pi t)},
\qquad
S_4(t)=\frac{\pi^4}{3}\frac{2+\cos(2\pi t)}{\sin^4(\pi t)}
\]
give
\[
\frac{S_4(t)}{S_2(t)^2}
= \frac{2+\cos(2\pi t)}{3}
= 1-\frac23\sin^2(\pi t).
\]
Integrating over $[0,1]$ uses $\int_0^1\sin^2(\pi t)\,dt=1/2$, hence $E(2)=1-(2/3)\cdot(1/2)=2/3$. The two expansions were checked against the Hurwitz zeta at $40$ decimal digits, with maximum absolute error less than $2\cdot 10^{-33}$, and the ratio identity to $4\cdot 10^{-41}$. Boundedness of $E(\alpha)$ for $\alpha>1$ is immediate from positivity and the comparison $S_{2\alpha}(t)\le S_\alpha(t)\cdot \sup_t S_\alpha(t)$, together with $S_\alpha(t)\ge 1$ and $S_\alpha(t)\sim |t|^{-\alpha}$ near $0$, which makes the integrand integrable. The limit $E(\alpha)\to 1$ as $\alpha\to\infty$ follows because, for each fixed $t\in(0,1)$, the $m=0$ and $m=-1$ terms dominate in a way that $S_{2\alpha}(t)/S_\alpha(t)^2\to 1$; an integrable majorant permits dominated convergence.



% ---- Appendix B ----
This is a single, self-contained proof of the d=1 median excess-risk law \[
cn\le\mathrm{Median}(R_n)\le Cn
\] for ridgeless interpolants of i.i.d. Gaussian noise at i.i.d. uniform points on the circle, for the periodised Mat\'ern kernel of order \(\nu=3/2\) and for the periodic \(H^2\) / cubic-spline kernels. Constants are recorded as exact radicals or rationals; a machine check of the arithmetic identities is recorded in \S7.

The cubic-spline case is written first and in full. The Mat\'ern lower bound is reduced to the same jet-and-inverse-inequality argument by a small-gap continuity argument on subintervals of length \(L\). The Mat\'ern upper bound is treated directly, with coefficient bounds that hold for every gap in \((0,2\pi]\).

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{0. Setup and statement}\label{setup-and-statement}

Let \(\mathbb{T}=\mathbb{R}/2\pi\mathbb{Z}\). Let \(X_1,\dots,X_n\) be i.i.d. uniform on \(\mathbb{T}\) with \(n\ge 3\), and let \(y_1,\dots,y_n\) be i.i.d. \(\mathcal{N}(0,1)\), independent of the \(X\)'s. Almost surely the points are distinct. Let \(K\) be one of the following translation-invariant kernels on \(\mathbb{T}\):

\begin{itemize}
\item
  \textbf{(A)} the \(2\pi\)-periodised Mat\'ern kernel of order \(\nu=3/2\) at a fixed \(\kappa>0\), \[
  K_A(x)=\sum_{m\in\mathbb{Z}}K_0(x+2\pi m),\qquad K_0(x)=(1+\kappa|x|)e^{-\kappa|x|}.
  \]
\item
  \textbf{(B)} the periodic Sobolev kernel \[
  K_B(x)=c_0+c_1\sum_{k\in\mathbb{Z}\setminus\{0\}}|k|^{-4}e^{ikx},
  \] with \(c_1>0\) and one of the three standard conventions for the constant mode: \textbf{(B1)} \(c_0>0\); \textbf{(B2)} \(c_0=0\), interpolation in the mean-zero subspace; \textbf{(B3)} constants unpenalized (the periodic cubic spline).
\end{itemize}

Let \(f\) be the unique minimal-norm interpolant of \((X_i,y_i)\) in the corresponding RKHS (or semi-RKHS, in case (B3)), and write \[
R_n=\frac1{2\pi}\int_{\mathbb{T}}f(\theta)^2\,d\theta.
\] This is the uniform-average noise-only excess risk.

\textbf{Theorem 1.} There exist constants \(0<c\le C<\infty\), depending on the kernel (and on \(\kappa\) in Case (A), and on \(c_0/c_1\) in Case (B1)) but not on \(n\), and an integer \(N_0\), such that for all \(n\ge N_0\), \[
cn\le\mathrm{Median}(R_n)\le Cn.
\] The same two-sided bound holds for any fixed quantile \(q\in[\delta,1-\delta]\subset(0,1)\), after the isolation and Markov thresholds are re-budgeted as in \S6, with constants \(c(\delta)\), \(C(\delta)\) and a finite \(N_0(\delta,\kappa)\) that depend on the quantile window (and on the kernel) but not on \(n\).

An explicit admissible value in the cubic case (B3) is \(c=1/\bigl(2.048\cdot 10^9\cdot 240(4+\sqrt{15})\bigr)\approx 2.58\cdot 10^{-13}\) for the lower bound (Lemma 7) and \(C=3196\) for the upper bound already at every \(n\ge 32\) (Lemma 10). These constants are far from sharp: on the frozen exact-arithmetic designs in the frozen exact-arithmetic designs, the empirical median of \(R_n/n\) at \(\nu=3/2\) is between \(0.35\) and \(0.69\) for \(n\in\{50,100,200,400,800\}\).

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{1. Variational structure}\label{variational-structure}

Cyclically order the nodes as \(x_1,\dots,x_n\) on \(\mathbb{T}\), with gaps \(h_i=(x_{i+1}-x_i)\bmod 2\pi>0\) (indices modulo \(n\)) and labels \(y_i\) at \(x_i\). The sorting permutation depends only on the \(X\)'s, so conditionally on the design the labels remain i.i.d. \(\mathcal{N}(0,1)\). Write \(I_i=(x_i,x_{i+1})\), \(\Delta_i=(y_{i+1}-y_i)/h_i\), and \(s_i=f'(x_i)\), \(q_i=f''(x_i)\) when these exist.

\textbf{Lemma 1 (characterisation).} 1. The Fourier transform \(\widehat{K}_0(\xi)=\int_{-\infty}^{\infty}K_0(x)e^{-i\xi x}\,dx\) equals \(4\kappa^3/(\kappa^2+\xi^2)^2\). Poisson summation gives \(K_A(x)=\sum_{k\in\mathbb{Z}}a_ke^{ikx}\) with \(a_k=2\kappa^3/\bigl(\pi(\kappa^2+k^2)^2\bigr)\). For the Fourier convention \(\hat g_k=(1/(2\pi))\int_0^{2\pi}g(x)e^{-ikx}\,dx\), the RKHS norm is \[
   \|g\|_{\mathcal{H}_{K_A}}^2=\frac1{4\kappa^3}\int_0^{2\pi}\bigl(|g''|^2+2\kappa^2|g'|^2+\kappa^4|g|^2\bigr)\,dx.
   \] The unique min-norm interpolant \(f_A\) lies in \(C^2(\mathbb{T})\) and satisfies \((\kappa^2-D^2)^2 f_A=0\) classically on each open interval \(I_i\). The restriction of \(f_A\) to the closure of any subinterval of \(I_i\) extends smoothly to the endpoints (the fundamental solutions \(e^{\pm\kappa x},\,xe^{\pm\kappa x}\) are entire). 2. In Case (B), \(K_B\) is positive definite on distinct nodes for every \(c_0\ge 0\). The interpolant minimises \[
   J_\alpha(g)=\int_0^{2\pi}|g''|^2\,dx+\alpha\Bigl(\int_0^{2\pi}g\,dx\Bigr)^2
   \] over interpolants in \(H^2(\mathbb{T})\), where \(\alpha=c_1/(2\pi c_0)\in(0,\infty)\) in (B1), \(\alpha=\infty\) (mean-zero constraint) in (B2), and \(\alpha=0\) in (B3). In Case (B3), \(f_0\) is the unique periodic \(C^2\) cubic spline: \(f_0^{(4)}=0\) on each \(I_i\). In Cases (B1) and (B2) the interpolant is a \(C^2\) periodic spline of degree at most four.

\emph{Proof of Lemma 1.} The evaluation of \(\widehat{K}_0\) is classical (two integrations by parts of \((1+\kappa x)e^{-\kappa x}\cos(\xi x)\) on \([0,\infty)\), doubled by evenness). It was also checked by quadrature against the closed form to relative error \(<10^{-15}\) at \(\xi\in\{0,1/2,1,3,7\}\) (the frozen exact-arithmetic designs). Poisson summation with this Fourier convention produces the stated \(a_k\). Parseval with \(\int_0^{2\pi}|g|^2=2\pi\sum|\hat g_k|^2\) and \(1/a_k=\pi(\kappa^2+k^2)^2/(2\kappa^3)\) yields the displayed energy, because \(\int(|g''|^2+2\kappa^2|g'|^2+\kappa^4|g|^2)=2\pi\sum(\kappa^2+k^2)^2|\hat g_k|^2\).

The interpolant minimises the RKHS (or \(J_\alpha\)) norm among interpolants, hence is orthogonal to \(\{\phi\in H^2(\mathbb{T}):\phi(x_i)=0\ \forall i\}\) (with a mean-zero restriction in (B2)). Testing against compactly supported test functions in each \(I_i\) gives the ODE in Cases (A) and (B3). In Case (B1), the Euler--Lagrange equation of \(J_\alpha\) is \(f_\alpha^{(4)}=-\alpha\int_0^{2\pi}f_\alpha\) on each \(I_i\) (a constant), so the interpolant is still a piecewise polynomial of degree at most four. In Case (B2), admissible variations are globally mean-zero, so the same test produces \(f_\infty^{(4)}=\lambda\) with a single global Lagrange multiplier (hence still a piecewise polynomial of degree at most four). Integrating by parts against a general vanishing-at-nodes variation (taken mean-zero on each interval in (B2), which is permissible) leaves the jumps of \(f''\) at the nodes, which must vanish, together with, in (B1), the term \(\alpha(\int f_\alpha)(\int\phi)\) which cancels the constant fourth derivative against the mean of \(\phi\). Thus \(f\in C^2(\mathbb{T})\). Existence and uniqueness of the (B3) minimizer follow from invertibility of the slope system in Lemma 8 (or, equivalently, from positive-definiteness of the energy on the complement of the constants). In Case (B), vanishing energy implies \(\sum_i d_i e^{ik x_i}=0\) for all \(k\neq 0\) (and for \(k=0\) if \(c_0>0\)); a finitely supported discrete measure on \(\mathbb{T}\) whose Fourier coefficients vanish for \(k=1,\dots,n\) (or for all \(k\neq 0\)) is zero when the nodes are distinct. \(\square\)

\textbf{Lemma 2 (constant-mode reduction).} Let \(f_0\) be the (B3) cubic spline, \(m_0=\int_0^{2\pi}f_0\), and let \(\psi\) minimise \(\int|\psi''|^2\) over functions in \(H^2(\mathbb{T})\) that vanish at the nodes and satisfy \(\int_0^{2\pi}\psi=1\) (not a normalised-mean convention), with \(C_\psi=\int|\psi''|^2\). Let \(h_{\max}=\max_i h_i\). Then \(f_\alpha=f_0-\frac{\alpha m_0}{C_\psi+\alpha}\psi\) in (B1), and \(f_\infty=f_0-m_0\psi\) in (B2). Moreover, \[
\|f_\alpha-f_0\|_{L^2(\mathbb{T})}\le\frac{\alpha}{\sqrt{30}\,\pi}\,h_{\max}^4\|f_0\|_{L^2(\mathbb{T})},
\] and in (B2) one has \(\|\psi\|_{L^2}^2\le (720/\pi^4)\,h_{\max}^4/\sum_i h_i^5\).

\emph{Proof.} Since \(f_0\) minimises \(\int|g''|^2\) over \(f_0+H_0\) with \(H_0=\{h\in H^2:h(x_i)=0\}\), one has \(\int f_0''h''=0\) for all \(h\in H_0\). The existence of \(\psi\) follows from coercivity of \(\int|h''|^2\) on \(\{h\in H_0:\int h=1\}\), which is a consequence of the sine-Poincar\'e bound below. Hence \(J_\alpha(f_0+h)=\int|f_0''|^2+\int|h''|^2+\alpha(m_0+\int h)^2\), and the minimizer is of the form \(t\psi\) with \(t\) minimising \(t^2 C_\psi+\alpha(m_0+t)^2\), which is the stated formula. For \(h\in H_0\), the sine expansion of each restriction \(h|_{I_i}\) (boundary terms vanish) yields \(\|h\|_{L^2(I_i)}^2\le h_i^4\pi^{-4}\|h''\|_{L^2(I_i)}^2\). Integrating by parts against \(p_i(x)=\frac12(x-x_i)(x_{i+1}-x)\) and applying Cauchy--Schwarz produces \[
\Bigl|\int_0^{2\pi}h\Bigr|\le\sum_i\frac{h_i^{5/2}}{2\sqrt{30}}\|h''\|_{L^2(I_i)}\le\frac1{2\sqrt{30}}\Bigl(\sum_i h_i^5\Bigr)^{1/2}\|h''\|_{L^2(\mathbb{T})},
\] hence \(C_\psi\ge 120/\sum h_i^5\ge 120/(2\pi h_{\max}^4)\). Combining this with \(\|\psi\|_2^2\le h_{\max}^4\pi^{-4}C_\psi\), with \(m_0^2\le 2\pi\|f_0\|_2^2\), and with \(\alpha^2 C_\psi/(C_\psi+\alpha)^2\le\alpha^2/C_\psi\) gives the squared (B1) bound \(\|f_\alpha-f_0\|_2^2\le(\alpha^2/(30\pi^2))h_{\max}^8\|f_0\|_2^2\). The (B2) bound on \(\|\psi\|_2\) follows from the same Poincar\'e inequality together with the admissible bubble test function \(h(x)=\frac{30}{\sum_j h_j^5}(x-x_i)^2(x_{i+1}-x)^2\) on each \(I_i\), which has \(\int_{I_i}(x-x_i)^2(x_{i+1}-x)^2=h_i^5/30\) and yields \(C_\psi\le 720/\sum h_i^5\). \(\square\)

On the event \(\mathcal{E}_{\mathrm{up}}\) of Lemma 3 below (whose complement has probability at most \(1/8+1009/n\)), \(h_{\max}=O((\log n)/n)\), so the (B1) difference is \(O(n^{-4}(\log n)^4)\|f_0\|_2\), which is negligible compared with a median of order \(n\). Case (B2) is handled in Lemma 11.

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{2. Spacings and the isolation event}\label{spacings-and-the-isolation-event}

\textbf{Lemma 3 (circular spacings and isolation).} Throughout, we work under the exponential coupling: after cyclically ordering the sample points (the labelling starts at a uniformly chosen sample point, not at a fixed angle, so that no wrap-around gap is size-biased), one has \((h_1,\dots,h_n)\stackrel{d}{=}(2\pi/S_n)(E_1,\dots,E_n)\) with \(E_1,\dots,E_n\) i.i.d. standard exponentials and \(S_n=\sum E_i\), and the labels \((y_i)\) are independent of \((E_i)\). Writing \(i^*=\arg\min_i E_i\) (almost surely unique), one has \(i^*\) uniform on \(\{1,\dots,n\}\), \(E_{i^*}\sim\mathrm{Exp}(n)\), and the residuals \(\tilde E_j=E_j-E_{i^*}\) for \(j\neq i^*\) i.i.d. \(\mathrm{Exp}(1)\), all mutually independent.

Consequently, for every \(n\ge 32\), the event \[
\mathcal{E}'=\bigl\{S_n\ge n/2,\ E_{\min}\ge 1/(8n)\bigr\}
\] has \(\mathbb{P}((\mathcal{E}')^c)\le 1/4\). Define also the auxiliary design event \[
\mathcal{E}_{\mathrm{up}}=\bigl\{S_n\in[n/2,2n],\ E_{\min}\ge 1/(8n),\ E_{\max}\le 2\log n,\ \textstyle\sum E_j^5\ge 60n\bigr\}\subset\mathcal{E}'.
\] Chebyshev and union bounds give \(\mathbb{P}(\mathcal{E}_{\mathrm{up}}^c)\le 1/8+1009/n\) (in particular \(\le 1/4\) for all large \(n\)). Moreover, for all sufficiently large \(n\), the isolation event \begin{align*}
\mathcal{E}_{\mathrm{low}}
&=\mathcal{E}_{\mathrm{up}}\cap\bigl\{E_{i^*}\le 4/n,\ E_{i^*\pm 1}\ge 0.01,\\
&\qquad \max_j|y_j|\le 2\sqrt{\log n},\ |y_{i^*+1}-y_{i^*}|\ge 1/2\bigr\}
\end{align*} has \(\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 0.58\) for all \(n\ge 158000\). For the lower bound it is enough to use the pruned event \[
\mathcal{E}_{\mathrm{low}}^{0}=\bigl\{S_n\in[n/2,2n],\ E_{i^*}\le 4/n,\ E_{i^*\pm 1}\ge 0.01,\ |y_{i^*+1}-y_{i^*}|\ge 1/2\bigr\},
\] which does not involve \(E_{\min}\), \(E_{\max}\), \(\sum E_j^5\), or \(\max|y_j|\). The two-sided Chebyshev bound \(\mathbb{P}(|S_n-n|>n/2)\le 4/n\) already accounts for the upper constraint \(S_n\le 2n\), so one still has \(\mathbb{P}((\mathcal{E}_{\mathrm{low}}^{0})^c)\le e^{-4}+2(1-e^{-0.01})+\mathrm{erf}(1/4)+4/n\le 0.3146+4/n\), hence \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^{0})\ge 0.68\) already for every \(n\ge 1600\). After a cyclic relabelling so that \(i^*=1\), one has on \(\mathcal{E}_{\mathrm{low}}^{0}\) \[
h_1=h_{\min}\le\frac{16\pi}{n^2},\qquad h_n,h_2\ge\frac{\pi}{100n},\qquad |\Delta_1|\ge\frac{n^2}{32\pi}.
\] On the richer event \(\mathcal{E}_{\mathrm{low}}\) one has in addition \(\max_j|y_j|\le 2\sqrt{\log n}\) and \(h_{\max}\le 8\pi\log n/n\). In particular, for all \(n\ge 1600\) one has \(h_1\le L:=\pi/(100n)\le h_2\wedge h_n\). For any fixed \(\kappa>0\), one has \(\kappa(h_2\vee h_n\vee h_{\max})\to 0\) uniformly on \(\mathcal{E}_{\mathrm{low}}\).

\emph{Proof.} The spacing representation is the standard identification of the uniform law on the simplex with normalised exponentials (the Jacobian of \((U,S)\mapsto E\) is \((S_n/2\pi)^{n-1}\)). The structure of the minimum is the exponential race: on \(\{E_k<\min_{j\neq k}E_j\}\), the change of variables \(t_j=t_k+s_j\) factors the density as \(n^{-1}\cdot(n e^{-n t_k})\prod_{j\neq k}e^{-s_j}\).

Chebyshev gives \(\mathbb{P}(|S_n-n|>n/2)\le 4/n\). The minimum of \(n\) standard exponentials is \(\mathrm{Exp}(n)\), so \(\mathbb{P}(E_{\min}<1/(8n))=1-e^{-1/8}\le 1/8\). For \(n\ge 32\) one has \(4/n+1/8\le 1/4\), which is the bound on \(\mathbb{P}((\mathcal{E}')^c)\). The remaining design tails are \(\mathbb{P}(E_{\max}>2\log n)\le n e^{-2\log n}=1/n\) and \(\mathbb{P}(\sum E_j^5<60n)\le (10!-120^2)/(3600n)=1004/n\), so \(\mathbb{P}(\mathcal{E}_{\mathrm{up}}^c)\le 1/8+1009/n\). Also \(\mathbb{P}(E_{i^*}>4/n)=e^{-4}<0.02\), and \(\mathbb{P}(E_{i^*\pm 1}<0.01)\le 2(1-e^{-0.01})\le 0.02\) by the residual representation (the two neighbours are distinct for \(n\ge 3\)). Independently of the design, \(y_{i^*+1}-y_{i^*}\sim\mathcal{N}(0,2)\) and \(\mathbb{P}(|\Delta y|<1/2)\le 1/(2\sqrt{\pi})<0.30\) (the density is at most \(1/(2\sqrt{\pi})\); the exact value is \(\mathrm{erf}(1/4)\approx 0.276\)). Also \(\mathbb{P}(\max_j|y_j|>2\sqrt{\log n})\le 2n\,e^{-2\log n}=2/n\).

A crude union bound on the isolation constraints would give only \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^c)\le 0.465+O(1/n)\), which is already \(<1/2\) for large \(n\) but does not yield the advertised \(0.58\). To recover \(0.58\), use independence of the design and the labels: writing \(\mathcal{D}\) for the design part of \(\mathcal{E}_{\mathrm{low}}\) (including \(\mathcal{E}_{\mathrm{up}}\) and the constraints on \(E_{i^*},E_{i^*\pm 1}\)), one has \(\mathbb{P}(\mathcal{D}^c)\le 1/8+0.02+0.02+1009/n=0.165+1009/n\), and \[
\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge\mathbb{P}(\mathcal{D})\,\mathbb{P}\bigl(|\Delta y|\ge 1/2\bigr)-\frac{2}{n}\ge\bigl(0.835-\tfrac{1009}{n}\bigr)\cdot 0.70-\frac{2}{n}=0.5845-\frac{O(1)}{n}.
\] Thus \(\mathbb{P}(\mathcal{E}_{\mathrm{low}})\ge 0.58\) as soon as \(708.3/n\le 0.0045\), i.e.~for all \(n\ge 158000\). For the pruned event, a union bound gives \(\mathbb{P}((\mathcal{E}_{\mathrm{low}}^{0})^c)\le 4/n+e^{-4}+2(1-e^{-0.01})+\mathrm{erf}(1/4)\le 0.3146+4/n\), so \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^{0})\ge 0.68\) at every \(n\ge 1600\). (We keep the richer event \(\mathcal{E}_{\mathrm{low}}\) for the Remark of \S3, whose \(2\times 2\) reduction uses \(\max|y_j|\).)

The gap bounds on \(\mathcal{E}_{\mathrm{low}}^{0}\) are immediate from \(h_i=2\pi E_i/S_n\). Comparing \(16\pi/n^2\) with \(\pi/(100n)\) gives \(h_{\min}\le h_{\mathrm{adj}}\) for \(n\ge 1600\). Finally \(h_{\max}\le 8\pi\log n/n\) on \(\mathcal{E}_{\mathrm{up}}\), so \(\kappa h_{\max}\to 0\). \(\square\)

(The exact median of \(h_{\min}\) is \((2\pi/n)\bigl(1-2^{-1/(n-1)}\bigr)\), which is asymptotic to \(2\pi\log 2/n^2\). This was checked against a Monte Carlo of the experimental generator at \(n=50\), relative error \(1.1\%\). We use only the cruder isolation bounds above.)

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{\texorpdfstring{3. A deterministic \(L^2\) lower bound from \(C^2\) matching}{3. A deterministic L\^{}2 lower bound from C\^{}2 matching}}
\textbf{Lemma 4 (jet identity).} Let \(f\) be a polynomial of degree at most four on an interval \([a,b]\) of length \(h\), and write \(s_a=f'(a)\), \(s_b=f'(b)\), \(q_a=f''(a)\), \(q_b=f''(b)\). Then \[
f(b)-f(a)=\frac h2(s_a+s_b)-\frac{h^2}{12}(q_b-q_a).
\] The same identity holds, with coefficients \(A(\kappa h)\) and \(B(\kappa h)\) in place of \(1/2\) and \(-1/12\), for every solution of \((\kappa^2-D^2)^2 f=0\) on \([a,b]\) and every \(\kappa h>0\). Writing \(t=\kappa h\), the coefficients are given explicitly by \[
A(t)=\frac{2(\cosh t-1)}{t(\sinh t+t)},\qquad
B(t)=\frac{t-\sinh t}{t^2(\sinh t+t)},
\] with removable singularities at \(t=0\) and with \(A(0)=1/2\), \(B(0)=-1/12\). Moreover \(A(t)\in(0,1/2]\) and \(B(t)\in[-1/12,0)\) for every \(t>0\). (The same formulae may equivalently be written in the variable \(z=\kappa h/2=t/2\).)

\emph{Proof.} For polynomials it is enough to check the five monomials \(1,x,x^2,x^3,x^4\), which is immediate (and was checked numerically to absolute error \(3\cdot 10^{-18}\) at \(h=0.37\)). For the Mat\'ern space, centre the interval as \([-a,a]\) with \(a=h/2\) and split into even and odd parts. Only the odd part contributes to either side of the identity. The odd solution of the ODE with endpoint data \(u_-=(f(a)-f(-a))/2\) and \(v_+=(f'(a)+f'(-a))/2\) is recorded in Lemma 12, and a direct evaluation gives \(f''_{\mathrm{odd}}(a)=2q(z)v_+-\alpha(z)u_-\). Since \(q_b-q_a=2f''_{\mathrm{odd}}(a)\) and \(s_a+s_b=2v_+\), rearranging produces \(f(b)-f(a)=(2q/\alpha)(s_a+s_b)-(1/\alpha)(q_b-q_a)\). Comparing with \(Ah(s_a+s_b)+Bh^2(q_b-q_a)\) gives \(A=2q/(\alpha h)\) and \(B=-1/(\alpha h^2)\). Substituting the formulae of Lemma 12 for \(q\) and \(\alpha\) and writing \(t=\kappa h=2z\) yields the displayed \(A(t)\) and \(B(t)\). (The denominators \(\sinh t+t\) and \(\sinh(2z)-2z\) are positive for all \(t>0\).) The limits \(A(0)=1/2\) and \(B(0)=-1/12\) follow by Taylor expansion (or by L'H\^opital). For the bounds, write \(\psi(t)=t\sinh t+t^2-4\cosh t+4\); then \(A\le 1/2\) is equivalent to \(\psi\ge 0\). One has \(\psi(0)=\psi'(0)=\psi''(0)=\psi'''(0)=0\) and \(\psi^{(4)}(t)=t\sinh t\ge 0\), so \(\psi\ge 0\) with equality only at \(0\). Likewise, \(B\ge-1/12\) is equivalent to \(\xi(t)=t^2(\sinh t+t)-12(\sinh t-t)\ge 0\); the power series of \(\sinh t\) gives \(\xi(t)=\sum_{k\ge 2}\frac{(2k)(2k+1)-12}{(2k+1)!}\,t^{2k+1}\). The coefficient \((2k)(2k+1)-12=4k^2+2k-12\) is positive for every \(k\ge 2\), so \(\xi>0\) for \(t>0\). \(\square\)

\textbf{Lemma 5 (endpoint inverse inequalities).} Let \(V_d\) be the space of real polynomials of degree at most \(d\) on an interval of length \(L\), equipped with the \(L^2\) norm. There exist constants \(C_1^{(d)},C_2^{(d)}<\infty\) such that for every \(f\in V_d\), \[
|f'(0)|\le C_1^{(d)} L^{-3/2}\|f\|_{L^2},\qquad |f''(0)|\le C_2^{(d)} L^{-5/2}\|f\|_{L^2},
\] the endpoint being either end of the interval. Explicitly, \[
C_1^{(3)}=20\sqrt{3},\qquad C_2^{(3)}=72\sqrt{5},\qquad C_1^{(4)}=40\sqrt{3},\qquad C_2^{(4)}=252\sqrt{5}.
\] The same scaling holds with some finite \(C_1(z),C_2(z)\) for the four-dimensional space of solutions of \((\kappa^2-D^2)^2 f=0\) on an interval of length \(L\), where \(z=\kappa L/2\). These constants converge to the cubic values as \(z\to 0\). Moreover they remain uniformly bounded for all \(z\in[0,1]\), because the non-collapsing basis below is jointly continuous on the compact rectangle \([0,1]\times[-1,1]\), remains a basis, and has a Gram matrix that is continuous and positive definite on \([0,1]\).

\emph{Proof.} By scaling it is enough to take \(L=1\). On the monomial basis, the Gram matrix is the Hilbert matrix \(G_{ij}=1/(i+j+1)\), which is positive definite. The claimed constants are the exact operator norms of the jet maps: if \(G^{-1}\) is the inverse Hilbert matrix, then \(\bigl(C_1^{(3)}\bigr)^2=(G_4^{-1})_{11}=1200\) and \(\bigl(C_2^{(3)}\bigr)^2=4(G_4^{-1})_{22}=4\cdot 6480\), and likewise \(\bigl(C_1^{(4)}\bigr)^2=(G_5^{-1})_{11}=4800\), \(\bigl(C_2^{(4)}\bigr)^2=4(G_5^{-1})_{22}=4\cdot 79380\). These rational entries were computed by exact Gauss--Jordan elimination over \(\mathbb{Q}\).

For the Mat\'ern space, the naive fundamental system \(\{e^{\pm\kappa x},\,xe^{\pm\kappa x}\}\) is linearly independent for each \(\kappa>0\), but collapses to \(\mathrm{span}\{1,x\}\) as \(\kappa\to 0\), so it cannot be used to pass to the limit. Instead, on the reference interval \(u\in[-1,1]\) with \(z=\kappa L/2\) and \(x=(L/2)u\), use the rescaled basis \[
\Phi_0=\cosh(zu),\qquad
\Phi_1=\frac{\sinh(zu)}{z},\qquad
\Phi_2=\frac{u\sinh(zu)}{z},\qquad
\Phi_3=\frac{3\bigl(zu\cosh(zu)-\sinh(zu)\bigr)}{z^3}
\] (for \(z>0\)), with the evident limiting values \(\{1,u,u^2,u^3\}\) at \(z=0\). These four functions are real-analytic in \((z,u)\) on \([0,\infty)\times[-1,1]\) (the apparent poles are removable). For \(z>0\) they are a triangular, invertible linear image of \(\{e^{\pm zu},\,u e^{\pm zu}\}\), whose Wronskian is nonzero; at \(z=0\) they are the monomials. The associated Gram matrix \(G(z)\) is therefore continuous and positive definite on the compact interval \([0,1]\), and the jet maps, being continuous, are bounded there. (Alternatively: the unique solutions of the initial-value problem \(F_k^{(j)}(0)=k!\,\delta_{jk}\) for \(j,k\in\{0,1,2,3\}\) depend analytically on \(\kappa\) and converge to the monomials \(x^k\).) \(\square\)

(Numerically, on a Gauss--Legendre discretisation, the dimensionless constants \(C_1(z)\) and \(C_2(z)\) (i.e.~the prefactors in front of \(L^{-3/2}\) and \(L^{-5/2}\)) at \(z=0.02\) already match the cubic values to three digits, and on the whole interval \(z\in(0,1]\) they inflate by a factor of at most \(1.10\) and \(1.26\) respectively. The argument of Lemma 7 uses the uniform bound on the compact interval \(z=\kappa L/2\in[0,1]\), which is a deterministic condition on \(n\) and \(\kappa\).)

\textbf{Lemma 6 (deterministic lower bound).} Let \(f\in C^2(\mathbb{T})\) and let \(a,b\) be consecutive nodes of gap \(h\), whose two adjacent gaps are each at least \(L\ge h\). Assume that the restriction of \(f\) to the close interval obeys the jet identity of Lemma 4, with coefficients \(A,B\) (equal to \(1/2\) and \(-1/12\) in the polynomial case). Assume moreover that on a closed subinterval of length exactly \(L\), abutting \(a\) in the left adjacent gap and abutting \(b\) in the right adjacent gap, the restriction of \(f\) lies in a space (polynomials of degree at most four, or the four-dimensional ODE space of Lemma 5) for which Lemma 5 holds with constants \(C_1,C_2\). Then, writing \(C'=\sqrt{2}\bigl(|A|C_1+|B|C_2\bigr)\), \[
\int_{\mathbb{T}}f^2\,dx\ge\frac{|f(b)-f(a)|^2 L^3}{(C')^2 h^2}.
\] In particular, in Case (B3) one may take \(A=1/2\), \(B=-1/12\), \(C_1=20\sqrt{3}\), \(C_2=72\sqrt{5}\), hence \(C'=\sqrt{2}\,(10\sqrt{3}+6\sqrt{5})\) and \((C')^2=240(4+\sqrt{15})\). In Cases (B1) and (B2) one may use the degree-\(\le 4\) constants, so \(C'=\sqrt{2}\,(20\sqrt{3}+21\sqrt{5})\). In Case (A), the same bound holds with some finite \(C'(\kappa)\) as soon as \(\kappa L/2\le 1\) (so that the inverse constants on the length-\(L\) subintervals are bounded); the coefficients satisfy \(|A(\kappa h)|\le 1/2\) and \(|B(\kappa h)|\le 1/12\) for every \(\kappa h>0\), by Lemma 4. For \(n\ge 3\) the two adjacent intervals have disjoint interiors.

\emph{Proof.} Lemma 4 on the close interval, together with \(C^2\) matching, expresses \(f(b)-f(a)\) in terms of the one-sided jets of \(f\) at \(a\) and at \(b\), which agree with the jets of the adjacent restrictions, and therefore with the jets of their length-\(L\) subrestrictions abutting \(a\) and \(b\). Lemma 5 on each such subinterval (whose \(L^2\) norm is at most that of the full adjacent interval, hence at most \(\|f\|_{L^2(\mathbb{T})}\)) yields \[
|s_a|+|s_b|\le C_1 L^{-3/2}\bigl(\|f\|_{L^2(\mathrm{left\ sub})}+\|f\|_{L^2(\mathrm{right\ sub})}\bigr)
\le C_1\sqrt{2}\,L^{-3/2}\|f\|_{L^2(\mathbb{T})},
\] and likewise \(|q_a|+|q_b|\le C_2\sqrt{2}\,L^{-5/2}\|f\|_2\). Substituting into Lemma 4 and using \(h\le L\) gives \[
|f(b)-f(a)|\le\sqrt{2}\,h L^{-3/2}\|f\|_2\Bigl(|A|C_1+|B|C_2\frac hL\Bigr)\le C' h L^{-3/2}\|f\|_2.
\] Rearrangement is the claim. Working on a subinterval of length exactly \(L\) makes the Mat\'ern inverse constants depend only on \(\kappa L\), not on the (possibly much larger) adjacent gap. \(\square\)

\textbf{Remark (alternative cubic bound).} For Case (B3) there is a second, fully explicit lower bound that does not use inverse inequalities. The standard Hermite representation of a cubic on \(I_i\) splits as \(A_i+B_i\), with \(B_i(x_i+th_i)=h_i s_i\, t(1-t)^2-h_i s_{i+1}t^2(1-t)\). The elementary integrals \(\int_0^1 t^2(1-t)^4\,dt=\int_0^1 t^4(1-t)^2\,dt=1/105\) and \(\int_0^1 t^3(1-t)^3\,dt=1/140\) (Beta values, exact as rationals) give \[
\int_0^1 B_i^2=h_i^2\Bigl(\frac{s_i^2}{105}-\frac{s_i s_{i+1}}{70}+\frac{s_{i+1}^2}{105}\Bigr)
=h_i^2\Bigl(\frac1{105}\Bigl(s_{i+1}-\frac34 s_i\Bigr)^2+\frac1{240}s_i^2\Bigr)
\ge\frac{h_i^2}{240}s_i^2,
\] for every real \(s_{i+1}\). Combined with \(\frac12 B^2-A^2\le(A+B)^2\) and \(\int_0^1 A_i^2\le y_i^2+y_{i+1}^2\), this is \[
\int_{I_i}f_0^2\ge\frac1{480}h_i^3 s_i^2-h_i(y_i^2+y_{i+1}^2).
\] On \(\mathcal{E}_{\mathrm{low}}\), the \(2\times 2\) block of the cubic slope system of Lemma 8 below forces \(s_2=\Delta_1(1+o(1))\), hence \(|s_2|\ge n^2/(40\pi)\) for large \(n\). (The off-diagonal perturbation is \(O(1/n)\) because \(\lambda_1\le h_1/h_n\le 1600/n\) and \(1-\lambda_2\le h_1/h_2\le 1600/n\), while the coupling terms are \(F_{1,n}|s_n|\le\frac12\lambda_1\|s\|_\infty\) and \(\|s\|_\infty\le 3\max_k|\Delta_k|\le 12\sqrt{\log n}/h_1\), so that the factors of \(h_1\) cancel and the coupling is \(O(n\sqrt{\log n})=o(|\Delta_1|)\).) Applying the \(1/480\) bound on the adjacent interval \(I_2\) produces \[
R_n(f_0)\ge\frac n{1.536\cdot 10^{12}}-o(1)=\bigl(6.5104\overline{6}\cdot 10^{-13}\bigr)n-o(1),
\] which is of the same order as the constant in Lemma 7. We use Lemma 6 as the main line because it covers Cases (A) and (B) uniformly.

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{4. The probabilistic lower bound}\label{the-probabilistic-lower-bound}

\textbf{Lemma 7 (lower bound).} On \(\mathcal{E}_{\mathrm{low}}^{0}\), for all \(n\ge 1600\) in Cases (B1)--(B3) and for all \(n\ge\max\bigl(1600,\lceil\kappa\pi/200\rceil\bigr)\) in Case (A), \[
R_n\ge c\,n
\] in every case of the theorem, where in Case (B3) \[
c=\frac1{2.048\cdot 10^9\cdot 240(4+\sqrt{15})}\approx 2.584\cdot 10^{-13}.
\] In Cases (B1) and (B2) the same argument, applied to \(f_\alpha\) or \(f_\infty\) directly with the degree-\(\le 4\) constants of Lemma 5, gives a (smaller) positive multiple of \(n\). In Case (A) it gives a positive multiple depending only on \(\kappa\). Since \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^{0})\ge 0.68>1/2\) for every \(n\ge 1600\), one has \(\mathrm{Median}(R_n)\ge cn\) already at \(n\ge 1600\) in Case (B3), and at \(n\ge\max(1600,\lceil\kappa\pi/200\rceil)\) in Case (A).

\emph{Proof.} Work on the pruned event \(\mathcal{E}_{\mathrm{low}}^{0}\) of Lemma 3, with the same labelling, and apply Lemma 6 to the close pair \((x_1,x_2)\) with \(h=h_1\le 16\pi/n^2\) and \(L=\pi/(100n)\). For \(n\ge 1600\) one has \(h\le L\). In Case (B3) the restriction of \(f_0\) to each adjacent interval is cubic, so Lemma 6 applies with the cubic \(C'\), already at every \(n\ge 1600\). In Cases (B1) and (B2) the interpolant itself is a \(C^2\) spline of degree at most four, so Lemma 6 applies to \(f_\alpha\) or \(f_\infty\) directly (no transfer through Lemma 2 is required for the lower bound). In Case (A), the restriction of \(f_A\) to each length-\(L\) subinterval abutting the close pair solves the ODE. The inverse constants of Lemma 5 are bounded on \(z=\kappa L/2\in[0,1]\), i.e.~as soon as \(n\ge \max\bigl(1600,\lceil\kappa\pi/200\rceil\bigr)\), and the coefficients \(A,B\) of Lemma 4 satisfy \(|A|\le 1/2\) and \(|B|\le 1/12\) for every \(\kappa h>0\). Lemma 6 and \(|\Delta y|\ge 1/2\) therefore give, since \(h\le 16\pi/n^2\), \[
R_n=\frac1{2\pi}\int f^2
\ge\frac{(1/4)\,L^3}{2\pi(C')^2 h^2}
\ge\frac1{4\cdot 2\pi(C')^2}\cdot\frac{(\pi/(100n))^3}{(16\pi/n^2)^2}.
\] The quotient of lengths is at least \(L^3/h^2\ge\pi n/(2.56\cdot 10^8)\), and \[
\frac{L^3}{2\pi(C')^2 h^2}\ge\frac n{5.12\cdot 10^8\,(C')^2},
\] so the prefactor \(1/4\) produces the admissible constant \(c=1/\bigl(2.048\cdot 10^9(C')^2\bigr)\). For cubics, \((C')^2=240(4+\sqrt{15})\) as in Lemma 6. \(\square\)

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{5. The slope system and the upper bound}\label{the-slope-system-and-the-upper-bound}

\textbf{Lemma 8 (cubic slope system).} In Case (B3), the nodal slopes satisfy the cyclic tridiagonal system \((I+F)s=w\), where \(F_{i,i-1}=\lambda_i/2\), \(F_{i,i+1}=(1-\lambda_i)/2\), \(\lambda_i=h_i/(h_{i-1}+h_i)\), and \[
w_i=\frac32\bigl(\lambda_i\Delta_{i-1}+(1-\lambda_i)\Delta_i\bigr).
\] The off-diagonal row sums of \(F\) equal \(1/2\) exactly, \(F\ge 0\), and \(\|F\|_\infty=1/2\). Consequently \((I+F)^{-1}=\sum_{r\ge 0}(-F)^r\) converges in the operator-norm \(\|\cdot\|_\infty\), \(\|s\|_\infty\le 2\|w\|_\infty\), and writing \(d(i,j)\) for cyclic distance and \(K_{i,j}=\sum_{r\ge 0}(F^r)_{i,j}\), \[
K_{i,j}\le 2^{1-d(i,j)},\qquad \sum_j K_{i,j}\le 2,\qquad
s_i^2\le 4\sum_j 2^{-d(i,j)}w_j^2.
\]

\emph{Proof.} The unique cubic on \(I_i\) with endpoint values \((y_i,y_{i+1})\) and slopes \((s_i,s_{i+1})\) is the standard Hermite cubic, and a direct differentiation gives \[
f_0''(x_i^+)=\frac1{h_i}\bigl[-4(s_i-\Delta_i)-2(s_{i+1}-\Delta_i)\bigr],\qquad
f_0''(x_{i+1}^-)=\frac1{h_i}\bigl[2(s_i-\Delta_i)+4(s_{i+1}-\Delta_i)\bigr].
\] Equating \(f_0''(x_i^-)=f_0''(x_i^+)\) produces the un-normalised identity \[
h_i s_{i-1}+2(h_{i-1}+h_i)s_i+h_{i-1}s_{i+1}=3\bigl(h_i\Delta_{i-1}+h_{i-1}\Delta_i\bigr).
\] Dividing by \(2(h_{i-1}+h_i)\) (equivalently, dividing the \(f''\) form above by \(2(h_{i-1}^{-1}+h_i^{-1})\)) yields the stated system. The Neumann majorant is valid because \(\|F\|_\infty=1/2<1\), \(F\) connects only nearest neighbours so \((F^r)_{i,j}=0\) for \(r<d(i,j)\), and \((F^r)_{i,j}\le 2^{-r}\) thereafter. The Cauchy--Schwarz bound on \(s_i^2\) is then \(\bigl(\sum K_{ij}\bigr)\bigl(\sum K_{ij}w_j^2\bigr)\le 2\sum 2^{1-d}w_j^2=4\sum 2^{-d}w_j^2\). \(\square\)

\textbf{Lemma 9 (cubic interval upper bound).} On each \(I_i\), \[
\int_{I_i}f_0^2\le 2h_i(y_i^2+y_{i+1}^2)+\frac4{105}h_i^3(s_i^2+s_{i+1}^2).
\]

\emph{Proof.} Splitting the Hermite cubic as in the Remark of \S3, one has \(\int A_i^2\le y_i^2+y_{i+1}^2\), \(\int B_i^2\le(2/105)h_i^2(s_i^2+s_{i+1}^2)\), and \((A+B)^2\le 2A^2+2B^2\). \(\square\)

\textbf{Lemma 10 (upper bound, Case (B3)).} For every \(n\ge 32\), \(\mathrm{Median}(R_n(f_0))\le 3196\,n\).

\emph{Proof.} By Lemma 9, \[
R_n(f_0)\le\frac1{2\pi}\Bigl(2\sum_i h_i(y_i^2+y_{i+1}^2)+\frac4{105}\sum_i(h_{i-1}^3+h_i^3)s_i^2\Bigr).
\] The first sum has conditional expectation \(4\) given the design. For the second, Lemma 8 gives \(\mathbb{E}[s_i^2\mid X]\le 4\sum_j 2^{-d(i,j)}\mathbb{E}[w_j^2\mid X]\). Since \(\lambda_j\in(0,1)\) and \(t\mapsto t^2\) is convex, \(\bigl(\lambda\Delta_{j-1}+(1-\lambda)\Delta_j\bigr)^2\le\lambda\Delta_{j-1}^2+(1-\lambda)\Delta_j^2\le\Delta_{j-1}^2+\Delta_j^2\). Also \(\mathbb{E}[\Delta_k^2\mid X]=2/h_k^2\), and adjacent increments are negatively correlated, so \[
\mathbb{E}[w_j^2\mid X]\le\frac94\cdot\mathbb{E}\bigl[\Delta_{j-1}^2+\Delta_j^2\mid X\bigr]=\frac92\bigl(h_{j-1}^{-2}+h_j^{-2}\bigr).
\] Pairing \(2^{-d(i,j)}\) with the four combinations \(a\in\{i-1,i\}\) and \(b\in\{j-1,j\}\) costs a factor of at most \(6\): one has \(2^{-d(i,j)}=2^{-d(a,b)}\) when \((a,b)=(i,j)\) or \((i-1,j-1)\), and \(2^{-d(i,j)}\le 2\cdot 2^{-d(a,b)}\) when a single index is shifted (cyclic distance changes by at most \(1\)). Thus \[
\mathbb{E}[R_n(f_0)\mid X]\le 4+\frac1{2\pi}\cdot\frac4{105}\cdot 18\cdot 6\sum_{a,b}2^{-d(a,b)}\frac{h_a^3}{h_b^2}=4+\frac{72}{35\pi}\sum_{a,b}2^{-d(a,b)}\frac{h_a^3}{h_b^2}.
\] On \(\mathcal{E}'\), the diagonal terms sum to \(\sum_a h_a=2\pi\). For \(a\neq b\), positivity and \(S_n\ge n/2\) on \(\mathcal{E}'\) give \[
\mathbf{1}_{\mathcal{E}'}\frac{h_a^3}{h_b^2}
=\mathbf{1}_{\mathcal{E}'}\frac{2\pi E_a^3}{S_n E_b^2}
\le\frac{4\pi}{n}\,\mathbf{1}_{\{E_b\ge 1/(8n)\}}\frac{E_a^3}{E_b^2}.
\] (The remaining constraints in \(\mathbf{1}_{\mathcal{E}'}\) are dropped before independence of \(E_a\) and \(E_b\) is used.) Taking expectations and using independence of \(E_a\) and \(E_b\) together with \(\mathbb{E}[E_a^3]=6\) and \(\int_{1/(8n)}^\infty t^{-2}\,dt=8n\) (since \(e^{-t}\le 1\)) yields \(\mathbb{E}[\mathbf{1}_{\mathcal{E}'} h_a^3/h_b^2]\le 192\pi\). Also \(\sum_{a\neq b}2^{-d(a,b)}\le 2n\). Therefore \[
\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n(f_0)]
\le 4+\frac{72}{35\pi}\bigl(2\pi+384\pi n\bigr)
=\frac{284}{35}+\frac{27648}{35}\,n
\le 799n
\] for all \(n\ge 32\) (the exact leading coefficient is \(27648/35=789.942\ldots\), and \(\frac{284}{35}+\frac{27648}{35}n\le 799n\) already holds for every \(n\ge 1\)). Markov's inequality and \(\mathbb{P}((\mathcal{E}')^c)\le 1/4\) give \[
\mathbb{P}\bigl(R_n(f_0)>3196n\bigr)
\le\frac14+\frac{\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n(f_0)]}{3196n}\le\frac12.
\] Thus \(\mathrm{Median}(R_n(f_0))\le 3196n\). \(\square\)

\textbf{Lemma 11 (Cases (B1) and (B2)).} For all large \(n\), \(\mathrm{Median}(R_n)\le C n\) in Cases (B1) and (B2), with a constant depending on the convention but not on \(n\).

\emph{Proof.} On the event \(\mathcal{E}_{\mathrm{up}}\subset\mathcal{E}'\) of Lemma 3, one has \(h_{\max}\le 8\pi\log n/n\) and \(\sum h_i^5=(2\pi)^5(\sum E_j^5)/S_n^5\ge (2\pi)^5(60n)/(2n)^5\), so Lemma 2 gives \(R_n(f_\alpha)=(1+o(1))R_n(f_0)\) deterministically on \(\mathcal{E}_{\mathrm{up}}\), and \(\|\psi\|_2=O((\log n)^2)\). The complementary probability of \(\mathcal{E}_{\mathrm{up}}\) beyond that of \(\mathcal{E}'\) is at most \(1009/n\) (the \(E_{\max}\) and \(\sum E_j^5\) tails, together with the already-charged half of Chebyshev for \(S_n>2n\)). Raising the Markov threshold repairs the budget: \(\mathbb{P}(R_n(f_0)>6392n)\le 1/4+\mathbb{E}[\mathbf{1}_{\mathcal{E}'}R_n]/(6392n)\le 1/4+799n/(6392n)=3/8\), and adding a complementary probability \(O(1/n)\) still leaves a bound strictly less than \(1/2\) for large \(n\). Hence \(\mathrm{Median}(R_n(f_\alpha))\le 6392n\,(1+o(1))\).

For (B2), integrate the Hermite cubic of Lemma 8 on each interval: \[
m_0=\sum_{i=1}^n\frac{h_{i-1}+h_i}{2}\,y_i+\frac1{12}\sum_{i=1}^n(h_i^2-h_{i-1}^2)s_i=:A_1+A_2.
\] The first sum satisfies \(\mathbb{E}[A_1^2\mid X]=\sum_i\bigl((h_{i-1}+h_i)/2\bigr)^2\le\sum_i h_i^2\le(2\pi)^2\). For the second, \(s_i=\sum_j(I+F)^{-1}_{ij}w_j\) and \(|s_i|\le\sum_j K_{ij}|w_j|\), so \(A_2=\frac1{12}\sum_j c_j w_j\) with \[
|c_j|\le\sum_i|h_i^2-h_{i-1}^2|K_{ij}\le\sum_i(h_i^2+h_{i-1}^2)K_{ij}.
\] Writing \(T_j=\sum_i 2^{-d(i,j)}h_i^2\) and using \(K_{ij}\le 2^{1-d(i,j)}\) together with \(d(i-1,j)\ge d(i,j)-1\), one has \(\sum_i h_i^2 K_{ij}\le 2T_j\) and \(\sum_i h_{i-1}^2 K_{ij}\le 4T_j\), hence \(|c_j|\le 6T_j\). Substituting \(w_j=\frac32\bigl(\lambda_j\Delta_{j-1}+(1-\lambda_j)\Delta_j\bigr)\) writes \(A_2=\sum_k\beta_k(y_{k+1}-y_k)\) with \[
|\beta_k|\le\frac1{12}\cdot\frac32\cdot\frac{|c_k|+|c_{k+1}|}{h_k}\le\frac{3}{4}\frac{T_k+T_{k+1}}{h_k}\le\frac94\frac{T_k}{h_k},
\] where \(T_{k+1}\le 2T_k\) because \(d(i,k+1)\ge d(i,k)-1\). Since the labels are i.i.d. \(\mathcal{N}(0,1)\), \[
\mathbb{E}[A_2^2\mid X]\le 4\sum_k\beta_k^2\le\frac{81}{4}\sum_k\frac{T_k^2}{h_k^2}.
\] Cauchy--Schwarz and \(\sum_i 2^{-d(i,k)}\le 3\) give \(T_k^2\le 3\sum_i 2^{-d(i,k)}h_i^4\). For the off-diagonal terms, drop \(\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}\) down to \(\mathbf{1}_{\{S_n\ge n/2,\,E_k\ge 1/(8n)\}}\) and use independence of \(E_i,E_k\) for \(i\neq k\): \[
\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}\frac{h_i^4}{h_k^2}=\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}\frac{4\pi^2 E_i^4}{S_n^2 E_k^2}\le\frac{16\pi^2}{n^2}\,\mathbf{1}_{\{E_k\ge 1/(8n)\}}\frac{E_i^4}{E_k^2},
\] so \(\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}h_i^4/h_k^2]\le(16\pi^2/n^2)\cdot 24\cdot 8n=3072\pi^2/n\). Combined with \(\sum_{i\neq k}2^{-d(i,k)}\le 2n\), this yields \(\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}A_2^2]\le M_2\) for an absolute finite constant \(M_2\) (using \(\sum_i h_i^2\le 4\pi^2\) for the diagonal terms, one may take the absolute bound \(M_2\le(81/4)\cdot 3\cdot 6144\pi^2+4\pi^2\)). Thus \(\mathbb{E}[\mathbf{1}_{\mathcal{E}_{\mathrm{up}}}m_0^2]\le M_0^2:=8\pi^2+2M_2<\infty\). Intersecting \(\mathcal{E}_{\mathrm{up}}\) with \(\{|m_0|\le 10M_0\}\) costs at most \(0.01\) in probability by Markov, and on that intersection the (B2) bound of Lemma 2 gives \(\|\psi\|_2=O((\log n)^2)\), so \(R_n(f_\infty)\le 2R_n(f_0)+O((\log n)^4)\). Raising the Markov threshold as above produces a median of order \(n\). \(\square\)

\textbf{Lemma 12 (Case (A), upper bound).} In Case (A), \(\mathrm{Median}(R_n(f_A))\le C_\kappa n\) for all large \(n\), with a constant depending on \(\kappa\) but not on \(n\).

\emph{Proof.} The argument has three parts: the slope system, an interval \(L^2\) upper bound, and a truncated expectation.

\emph{Step 1 (slope system).} On an interval of length \(h\), centre it at the origin as \([-a,a]\) with \(a=h/2\) and \(z=\kappa a\), and split \(f_A=f_{\mathrm{even}}+f_{\mathrm{odd}}\) with endpoint data \(u_\pm=(y_R\pm y_L)/2\), \(v_\pm=(s_R\pm s_L)/2\). The unique even and odd solutions of \((\kappa^2-D^2)^2 f=0\) are \begin{align*}
f_{\mathrm{even}}(x)&=u_+\frac{\cosh(\kappa x)}{\cosh z}+B\bigl(x\sinh(\kappa x)-a\tanh z\cosh(\kappa x)\bigr),\\
B&=\frac{\cosh z}{\sinh z\cosh z+z}\bigl(v_--\kappa u_+\tanh z\bigr),\\
f_{\mathrm{odd}}(x)&=u_-\frac{\sinh(\kappa x)}{\sinh z}+D\bigl(x\cosh(\kappa x)-a\coth z\sinh(\kappa x)\bigr),\\
D&=\frac{\sinh z}{\sinh z\cosh z-z}\bigl(v_+-\kappa u_-\coth z\bigr).
\end{align*} The denominators \(\sinh z\cosh z\pm z\) are strictly positive for all \(z>0\): both vanish at \(0\), the \(+\) branch has derivative \(2\) at \(0\) and is therefore immediately positive, and the \(-\) branch has vanishing first derivative, second derivative \(4z+O(z^3)\), and is increasing on \((0,\infty)\). Evaluating the second derivatives at the right endpoint yields \(f''_{\mathrm{even}}(a)=2p(z)v_--\beta(z)u_+\) and \(f''_{\mathrm{odd}}(a)=2q(z)v_+-\alpha(z)u_-\), where \[
p(z)=\frac{\kappa\cosh^2 z}{\sinh z\cosh z+z},\qquad
q(z)=\frac{\kappa\sinh^2 z}{\sinh z\cosh z-z},
\] \[
\alpha(z)=\kappa^2\frac{\sinh(2z)+2z}{\sinh(2z)-2z},\qquad
\beta(z)=\kappa^2\frac{\sinh(2z)-2z}{\sinh(2z)+2z}.
\] Matching \(f''(x_i^+)=f''(x_i^-)\) and rearranging produces a cyclic tridiagonal system \((I+F^{(A)})s=w^{(A)}\) with \[
F_{i,i-1}^{(A)}=\frac{q_{i-1}-p_{i-1}}{D_i},\qquad
F_{i,i+1}^{(A)}=\frac{q_i-p_i}{D_i},\qquad
D_i=q_{i-1}+p_{i-1}+q_i+p_i,
\] and \[
w_i^{(A)}=\frac{\alpha_{i-1}u_{-,i-1}+\alpha_i u_{-,i}+\beta_{i-1}u_{+,i-1}-\beta_i u_{+,i}}{D_i}.
\] Writing \(u=\kappa h=2z\), algebraic simplification gives \[
\frac{q-p}{q+p}=\frac{u\cosh u-\sinh u}{\sinh u\cosh u-u},\qquad
q+p=\kappa\frac{2(\sinh u\cosh u-u)}{\sinh^2 u-u^2}.
\] The numerator \(u\cosh u-\sinh u\) is positive for \(u>0\) (its derivative is \(u\sinh u>0\)), and so is the denominator (equal to \(\frac12(\sinh(2u)-2u)\)). The comparison function \(g(u)=(\sinh u\cosh u-u)-2(u\cosh u-\sinh u)\) satisfies \(g(0)=0\) and \(g'(u)=2\sinh u\,(\sinh u-u)>0\) for \(u>0\), so \(0<(q-p)/(q+p)<1/2\) for every \(u>0\). Consequently every off-diagonal row sum of \(F^{(A)}\) is \emph{strictly} less than \(1/2\), and the Neumann majorant of Lemma 8 applies verbatim, uniformly in the gaps.

The coefficient bounds hold for every \(h>0\) and \(\kappa>0\), as follows. First, \((\sinh u\cosh u-u)-(\sinh^2 u-u^2)=\frac12(1-e^{-2u})+u^2-u\), which vanishes with its first derivative at \(0\) and has second derivative \(2(1-e^{-2u})>0\), hence \(q+p>2\kappa\). The series \(\frac u2\sinh(2u)-(\cosh(2u)-1)+u^2=\sum_{m\ge 3}2^{2m-2}(2m-4)u^{2m}/(2m)!>0\) gives \(q+p>4/h\). For the matching upper bound: if \(u\le 1\), then \(\sinh(2u)-2u\le\frac53 u^3\) and \(\sinh^2 u-u^2\ge u^4/3\), so \(q+p\le 5/h\); if \(u\ge 1\), then \[
\frac{q+p}{\kappa}\le\frac{2\coth u}{1-(u/\sinh u)^2}\le\frac{2\coth 1}{1-\sinh^{-2}(1)}<10,
\] because \(u/\sinh u\) is decreasing, so \(q+p\le 10\kappa\). In all, \(\max(4/h,2\kappa)<q+p\le 5/h+10\kappa\). Next, \(\beta(z)<\kappa^2\) is immediate. For \(\alpha\), if \(u\le 1\) then \(\sinh u+u\le 11u/5\) and \(\sinh u-u\ge u^3/6\), so \(\alpha\le 14/h^2\); if \(u\ge 1\) then \((\sinh u+u)/(\sinh u-u)\) is decreasing (because \(u/\sinh u\) is), hence \(\alpha\le\kappa^2(\sinh 1+1)/(\sinh 1-1)<13\kappa^2\). In all, \(\alpha(z)\le 14/h^2+13\kappa^2\).

These bounds give, for each \(k\in\{j-1,j\}\), \[
\frac{\alpha_k|u_{-,k}|}{D_j}\le\frac{\bigl(14/h_k^2+13\kappa^2\bigr)\frac12|y_{k+1}-y_k|}{\max(4/h_k,2\kappa)}\le C\Bigl(\frac1{h_k}+\kappa\Bigr)\bigl(|y_k|+|y_{k+1}|\bigr),
\] and \(\beta_k|u_{+,k}|/D_j\le(\kappa/8)|y_k+y_{k+1}|\). Therefore \(\mathbb{E}[(w_j^{(A)})^2\mid X]\le C'(h_{j-1}^{-2}+h_j^{-2}+\kappa^2)\) for a universal constant \(C'\), uniformly in the gaps.

\emph{Step 2 (interval \(L^2\) upper bound).} Let \(m_i=\min(h_i/2,1/\kappa)\). We claim that there is a universal \(C_0<\infty\) such that on every \(I_i\), \[
\int_{I_i}f_A^2\le C_0\Bigl[m_i(y_i^2+y_{i+1}^2)+m_i^3(s_i^2+s_{i+1}^2)\Bigr].
\] Write \(z=\kappa h_i/2\) and work on \([-a,a]\). The even/odd decomposition of Step 1 writes \(f_A=u_+\psi_1+v_-\psi_2+u_-\psi_3+v_+\psi_4\), with even and odd parts orthogonal in \(L^2(-a,a)\), and with \(v_-^2+v_+^2=\frac12(s_i^2+s_{i+1}^2)\) and \(u_+^2+u_-^2=\frac12(y_i^2+y_{i+1}^2)\). Thus it is enough to bound \(\|\psi_1\|_2^2,\|\psi_3\|_2^2\le C m_i\) and \(\|\psi_2\|_2^2,\|\psi_4\|_2^2\le C m_i^3\).

If \(z\in(0,1]\), then \(m_i=a=h_i/2\). The two-endpoint map \((f(-a),f(a),f'(-a),f'(a))\) is invertible on the ODE space for every \(z>0\), because the denominators of Step 1 never vanish, and it is invertible at \(z=0\) by the cubic Hermite theorem. The non-collapsing basis of Lemma 5 is jointly continuous on \([0,1]\times[-1,1]\) and remains a basis, so the Gram matrix is continuous and positive definite on the compact interval \([0,1]\). Reconstruction from the endpoint jets is therefore uniformly bounded by compactness of \(z\in[0,1]\) (we do not track the resulting \(C_0\)), and scaling produces the claim with \(m_i=a\).

If \(z\ge 1\), then \(m_i=1/\kappa\). The identity \(\sinh z\cosh z\pm z=\frac14(e^{2z}-e^{-2z})\pm z\) and the elementary lower bound \(1-e^{-4z}-4ze^{-2z}>0.4\) for \(z\ge 1\) give \(\sinh z\cosh z\pm z\ge e^{2z}/10\). The even numerator identity \[
x\sinh(\kappa x)-a\tanh z\cosh(\kappa x)=\frac1{2\cosh z}\Bigl[(x-a)\sinh(\kappa x+z)+(x+a)\sinh(\kappa x-z)\Bigr]
\] (and its odd counterpart) therefore yields, for \(x\in[0,a]\), \[
|\psi_2(x)|,\,|\psi_4(x)|\le 5(a-x)e^{-\kappa(a-x)}+10a e^{-z}e^{-\kappa x}.
\] Squaring and integrating, \(\int_0^a t^2 e^{-2\kappa t}\,dt\le 2/(2\kappa)^3=1/(4\kappa^3)\) and \(\int_0^a e^{-2\kappa x}\,dx\le 1/(2\kappa)\), together with \(a e^{-z}=(z/\kappa)e^{-z}\) and the boundedness of \(z e^{-z}\) on \([1,\infty)\), produce \(\|\psi_2\|_2^2,\|\psi_4\|_2^2\le C/\kappa^3=C m_i^3\). The value modes satisfy \(\cosh(\kappa x)/\cosh z\le 2e^{-\kappa(a-|x|)}\) and \(\sinh(\kappa x)/\sinh z\le 3e^{-\kappa(a-|x|)}\) for \(z\ge 1\), whose squared \(L^2\) norms are \(O(1/\kappa)\), while \(\kappa\tanh z\) and \(\kappa\coth z\) are at most \(2\kappa\); thus \(\|\psi_1\|_2^2,\|\psi_3\|_2^2\le C/\kappa=C m_i\). Combining even and odd parts with \(2u^2\|\psi_1\|_2^2+2v^2\|\psi_2\|_2^2\) (and likewise for \(\psi_3,\psi_4\)) is the claim.

\emph{Step 3 (truncated expectation).} Lemma 8's Neumann bound and Step 2 give \[
\mathbb{E}[R_n(f_A)\mid X]\le C\sum_i m_i+C\sum_{i,j}2^{-d(i,j)}m_i^3\bigl(h_{j-1}^{-2}+h_j^{-2}+\kappa^2\bigr).
\] The first sum is at most \(\sum_i h_i/2=\pi\). For the second, each slope \(s_i\) is weighted by \(m_{i-1}^3+m_i^3\), and each \(w_j\) involves \(h_{j-1}^{-2}+h_j^{-2}\); pairing these with \(2^{-d(i,j)}\) costs a factor of at most \(6\), exactly as in Lemma 10. Since \(m_i\le h_i/2\), the terms \(m_i^3/h_b^2\) then repeat the estimate of Lemma 10 up to a universal factor, after the same dropping of \(\mathbf{1}_{\mathcal{E}'}\) and the same independence argument, and contribute \(O(n)\). The \(\kappa^2\) terms contribute \[
\sum_{i,j}2^{-d(i,j)}m_i^3\kappa^2\le 3\sum_i m_i(\kappa m_i)^2\le 3\sum_i m_i\le 3\pi,
\] because \(\kappa m_i\le 1\). This bound is uniform in the gaps and does not require \(h_{\max}\) to be small. Markov's inequality on \(\mathcal{E}'\), exactly as in Lemma 10, yields \(\mathrm{Median}(R_n(f_A))\le C_\kappa n\). \(\square\)

The following paragraph is an independent alternative and is \textbf{not used} in the proof of Theorem 1. For a matching Mat\'ern lower bound one may, instead of the continuity argument of Lemmas 5--7, use the even/odd fundamental solutions of Step 1 and the Young repair of the \(\psi_1\)--\(\psi_2\) cross term: \(\|u\psi_1+v\psi_2\|_2^2\ge\frac12 v^2\|\psi_2\|_2^2-\|u\psi_1\|_2^2\), and likewise for \(\psi_3,\psi_4\). Combined with the lower bounds \(\|\psi_2\|_2^2,\|\psi_4\|_2^2\ge m^3/48000\) (obtained from Taylor expansion at the endpoint on a window of length \(m/20\), once \(|\psi_k''|\le (10/m)(1+\kappa(a-x))\) is available) and the upper bounds \(\|\psi_1\|_2^2,\|\psi_3\|_2^2\le Cm\) of Step 2, this yields \[
\int_{I_i}f_A^2\ge c_0 m_i^3 s_i^2-C_0 m_i(y_i^2+y_{i+1}^2).
\] The \(2\times 2\) Mat\'ern block, with the expansions \(\alpha_1=12/h_1^2(1+O_\kappa(h_1^2))\) and \(w^{(A)}=\frac32\Delta_1(1+O_\kappa(1/n))\) valid on \(\mathcal{E}_{\mathrm{low}}\) (where \(h_1\to 0\) and \(h_{\max}\to 0\)), again forces \(s_2=\Delta_1(1+o(1))\), and the same isolation event produces a kernel-dependent multiple of \(n\). We do not rely on this route for the main line. One estimate on \(|\psi_4''|\) for \(z\ge 1\) is not needed on \(\mathcal{E}_{\mathrm{low}}\), where \(z\to 0\).

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{6. Conclusion}\label{conclusion}

Lemmas 7, 10, 11 and 12 together are Theorem 1. An admissible \(N_0\) is \(1600\) in Case (B3) (lower bound on \(\mathcal{E}_{\mathrm{low}}^{0}\), upper bound already at \(n\ge 32\)), \(N_0=\max\bigl(1600,\lceil\kappa\pi/200\rceil\bigr)\) in Case (A) for the lower bound (plus a \(\kappa\)-dependent but finite \(n\) for the upper bound of Lemma 12, coming only from the Markov threshold), and \(N_0=9000\) in Cases (B1) and (B2), which is large enough that the tails \(1009/n\) and the \(0.01\) truncation of \(m_0\) fit inside the leftover room after the raised Markov bound \(3/8\). The deterministic factors \(1+o(1)\) and \(O((\log n)^4)\) of Lemma 11 are bounded for all \(n\ge 9000\) and may be absorbed into \(C\), which in Case (B1) may depend on \(\alpha=c_1/(2\pi c_0)\). The lower bound holds on an event of probability at least \(0.68\), so every median is at least \(cn\). For the upper bound, the Chebyshev estimate and the dropped-indicator comparison are not sharp, so in fact \(\mathbb{P}(R_n>Cn)<1/2\); equivalently, conditionally on the design, \(R_n\) is a positive-definite quadratic form of a non-degenerate Gaussian vector and therefore has a density on \((0,\infty)\), and the mixture has a unique median. In either reading, the unique (or every) median is at most \(Cn\).

The extension to a fixed quantile \(q\in[\delta,1-\delta]\subset(0,1)\) is not a formal corollary of the median statement, but it follows from the same estimates by re-budgeting, working with the corrected pruned event \(\mathcal{E}_{\mathrm{low}}^{0}\) (which is not constrained by the non-vanishing tail of \(\{E_{\min}\ge 1/(8n)\}\)). For the lower bound, the isolation thresholds \(4/n\), \(0.01\), and \(1/2\), and the Chebyshev level, may be relaxed or tightened so that \(\mathbb{P}(\mathcal{E}_{\mathrm{low}}^{0})\ge 1-\delta/2>1-q\) for all large \(n\), at the cost of changing the implicit constant \(c=c(\delta)\). For the upper bound, the event \(\mathcal{E}'\) (and \(\mathcal{E}_{\mathrm{up}}\)) may be defined with a Chebyshev level and a minimum-gap cutoff \(E_{\min}\ge\eta(\delta)/n\) whose complementary probabilities are each at most a fixed fraction of \(\delta\). Repeating the calculation of Lemma 11 with this cutoff gives \(\int_{\eta/n}^\infty t^{-2}e^{-t}\,dt\le n/\eta\), hence a second moment \(M_0(\eta)^2=O(1+1/\eta)\). The (B2) truncation is then \(\{|m_0|\le M_0(\eta)/\sqrt{\delta/4}\}\), with complementary probability at most \(\delta/4\). The Markov threshold is raised to \(C(\delta)n\), and the failure probabilities are budgeted to sum to at most \(3\delta/4<\delta\), so that \(\mathbb{P}(R_n>C(\delta)n)<\delta\le 1-q\). The resulting \(C(\delta)\) is finite (of order \(\delta^{-2}\) from the \(n/\eta\) factor if \(\eta=\Theta(\delta)\)) and \(N_0=N_0(\delta,\kappa)\) is finite and uniform for \(q\) in any compact sub-interval of \((0,1)\).

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{7. Numerical checks of the constants}\label{numerical-checks-of-the-constants}

The script the frozen exact-arithmetic designs (with a high-precision supplement for the two float64-sensitive identities) checked:

\begin{itemize}
\item
  the Beta integrals \(1/105\) and \(1/140\), and the completing-the-square identity that produces the \(1/240\) and \(1/480\) coefficients, as exact rationals;
\item
  Lemma 4's polynomial identity on each monomial of degree at most four;
\item
  the exact Hilbert-inverse values \(C_1^{(3)}=20\sqrt{3}\), \(C_2^{(3)}=72\sqrt{5}\), \(C_1^{(4)}=40\sqrt{3}\), \(C_2^{(4)}=252\sqrt{5}\);
\item
  the leading coefficient \(27648/35\) in Lemma 10, the corrected additive term \(284/35\), the bound \(E[E^3]=6\), and \(\int_{1/(8n)}^\infty t^{-2}\,dt=8n\); and that \(\frac{284}{35}+\frac{27648}{35}n\le 799n\) for all \(n\ge 1\);
\item
  the isolation product \((1-1/8-0.02-0.02)(0.70)=0.5845\);
\item
  the spacing median formula against a Monte Carlo of the experimental generator;
\item
  the cubic \(2\times 2\) reduction \(s/\Delta\to 1\) as \(h/L\to 0\) (already \(0.999995\) at \(h/L=10^{-5}\));
\item
  \(\widehat{K}_0(\xi)=4\kappa^3/(\kappa^2+\xi^2)^2\) by quadrature, to relative error \(<10^{-15}\);
\item
  in mpmath at 40 decimal digits, and for a range of \((\kappa,h)\): \(0<(q-p)/(q+p)<1/2\), \(g'(u)=2\sinh u\,(\sinh u-u)\), \(\max(4/h,2\kappa)<q+p\le 5/h+10\kappa\), \(\alpha\le 14/h^2+13\kappa^2\), and \(\beta<\kappa^2\);
\item
  the limits of the non-collapsing basis \(\Phi_0,\dots,\Phi_3\) as \(z\to 0\), equal to \(\{1,u,u^2,u^3\}\);
\item
  the Young inequality on \(200\) random trials (it is a general Hilbert-space inequality);
\item
  that the empirical median of \(R_n/n\) on the frozen periodised Mat\'ern \(\nu=3/2\) designs is at least \(0.35\), about twelve orders of magnitude larger than the proved cubic constant \(c\approx 2.58\cdot 10^{-13}\) (the comparison is only order-of-magnitude, since the empirical designs are Mat\'ern rather than (B3)).
\end{itemize}

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{8. What is not claimed}\label{what-is-not-claimed}

This file proves only the one-dimensional median law of Theorem 1, for the kernels listed in \S0, at fixed \(\kappa\), and for all sufficiently large \(n\). It does not claim:

\begin{itemize}
\item
  a sharp constant, or a limit law for \(R_n/n\) (the limit should be a functional of the Poisson point process of rescaled close pairs, their neighbouring gaps, and their labels; this is open);
\item
  that \(\mathbb{E}[R_n]<\infty\) (a dyadic close-pair construction suggests that the mean may be infinite for every \(n\ge 3\); we do not rely on this and have not written a complete proof of it);
\item
  the law for \(\nu\in(1/2,1)\) or for \(\nu\ge 5/2\) (the frozen \(\nu=0.9\) experiment was inconclusive; smoother kernels can involve three-point clusters and a different exponent);
\item
  a theorem in dimension \(d=2\) or \(d=3\). The close-pair heuristic predicts a logarithmic median in \(d=2\) for \(\nu=3/2\) and a tempered (bounded, or slowly growing) median in \(d\ge 3\). The existing exact-risk experiment in \(d=2\) is officially inconclusive under the frozen residual gate, even though the \(n=250\ldots 1000\) slope matches the earlier Monte-Carlo run; we record the \(d=2\) logarithmic law and the \(d=3\) tempered law as \textbf{conjectures}, not theorems. A cheap extra-refinement probe showed that the unresolved \(d=2\) risks at \(n=2000\) and \(n=4000\) are numerically stable in float64 but do not meet a residual tolerance of \(10^{-10}\). High-precision linear algebra at \(n=8000\) in \(d=2\) is left open.
\end{itemize}
