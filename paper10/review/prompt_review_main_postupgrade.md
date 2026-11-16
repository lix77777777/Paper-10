You are a hostile but fair ICML 2027 referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the main text of the draft (source below; the appendix is not included in this call and will be refereed separately). The compiled main body occupies 8 pages plus figures, within the 8-page ICML limit excluding references and appendices.

This is a POST-UPGRADE review. Two changes relative to the last main-text pass:
(1) The switch `\dTwotheoremtrue` is ON. The matching d=2 upper bound is now recorded as a theorem (Theorem 5.1, a two-sided logarithmic median law). A frozen markdown proof (PROOF_D2_UPPER_v6.md) received a clean dual confirmation (Opus max and Codex xhigh both PROVED / YES / CLEAN). You are reviewing the MAIN-TEXT CLAIMS, not re-proving the appendix. Check that the main text does not overclaim, that theorem/conjecture language is consistent now that the switch is on, that leftover "conjecture" wording is gone, and that the phase-diagram caption matches the theorem status.
(2) A new Proposition (a closed form E(4)=(56+3√3)/70) has been added. Its algebraic proof is in the appendix (to be refereed separately). Check only that the main-text statement is consistent and not oversold. A previous manuscript typo ("two applications" produce S_4; the correct count is one) has already been corrected.

The paper claims:
(1) For any distinct 1D design, the piecewise-linear interpolant has expected L^2 risk exactly (2/3)σ^2. At finite range, periodised Matérn ν=1/2 has a strictly smaller exact mean, given by an explicit hyperbolic formula, and approaches 2/3 as gaps shrink.
(2) On equispaced grids, the aliasing integral E(α) equals 2/3 at α=2, lies in (0,1) for every α>1, and tends to 1 as α→∞, so the eigenframework prediction α−1 is qualitatively wrong on grids. This is said to answer Mallinar et al. 2022 footnote 19 on one-dimensional grids, with c=2/3 not 1. Additionally, E(4)=(56+3√3)/70 = 4/5 + 3√3/70 is stated as a closed form.
(3) For periodised Matérn ν=3/2 and periodic cubic splines at i.i.d. uniform points, cn ≤ Median(R_n) ≤ Cn (proof deferred to the appendix).
(4) The distributional limit R_n/n ⇒ Λ=2a^2/Z^2, a positive 1/2-stable law, with truncation-certified Monte Carlo â=0.299914 and predicted median 0.39543 (empirical intervals, not a formal sampling certificate), and Monte Carlo at n=3200 and 6400 (8000 seeds in total at each n) whose bootstrap CIs contain 0.39543.
(5) In d=2, a two-sided logarithmic median law is now stated as a theorem (proof in the appendix). The official exact-risk cleanup in d=2, ν=3/2 remains inconclusive under a pre-registered residual gate; that inconclusiveness must still be disclosed.

Check every number against internal consistency only (do not invent replacements). Check that 2/3 is not oversold, that the d=2 upper bound is now correctly sold as a theorem without residual conjecture wording or broken references, that the phase-diagram cells match the tables, and that citations are used for claims they actually support. Quote any false or overclaimed sentence.

Write ≤ 1500 words. Start with a 5-line executive summary. End with exactly:

MAIN CLAIMS: ACCEPT / ACCEPT-WITH-NITS / REVISE / REJECT-AS-WRITTEN
2/3 LAW: same scale
LEVY LIMIT STATEMENT: same scale
D2 STATUS: same scale (is the theorem language honest given the appendix is deferred?)
E4 STATEMENT: same scale
NUMBERS: any number that is internally inconsistent or unsourced
MINIMAL FIXES: list only.

----- MAIN TEXT STARTS -----
%%%%%%%% ICML 2027 draft: close-pair overfitting %%%%%%%%%%%%%%%%
\documentclass{article}
\usepackage[T1]{fontenc}

\usepackage{microtype}
\usepackage{graphicx}
\usepackage{subcaption}
\usepackage{booktabs}
\usepackage{hyperref}
\usepackage[preprint]{icml2027}

\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{mathtools}
\usepackage{amsthm}

\usepackage[capitalize,noabbrev]{cleveref}

\theoremstyle{plain}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[theorem]{Definition}
\newtheorem{assumption}[theorem]{Assumption}
\theoremstyle{remark}
\newtheorem{remark}[theorem]{Remark}
\theoremstyle{plain}
\newtheorem{conjecture}[theorem]{Conjecture}

% d=2 status: set true only if BOTH Part II confirmations pass.
\newif\ifdTwotheorem
\dTwotheoremtrue

\newcommand{\Rn}{R_n}
\newcommand{\T}{\mathbb{T}}
\newcommand{\E}{\mathbb{E}}
\renewcommand{\P}{\mathbb{P}}
\newcommand{\Median}{\operatorname{Median}}

\icmltitlerunning{Close-Pair Overfitting}

\begin{document}

\twocolumn[
  \icmltitle{Close-Pair Overfitting: A Two-Thirds Law and a L\'evy Limit\\
    for One-Dimensional Interpolants}

  \begin{icmlauthorlist}
    \icmlauthor{Xiang Li}{corr}
  \end{icmlauthorlist}

  \icmlaffiliation{corr}{Correspondence: \texttt{kkwanan77@gmail.com}}
  \icmlcorrespondingauthor{Xiang Li}{kkwanan77@gmail.com}

  \icmlkeywords{kernel interpolation, ridgeless regression, tempered overfitting, close pairs, L\'evy law}

  \vskip 0.3in
]

\printAffiliationsAndNotice{}

\begin{abstract}
We study the $L^2$ risk of ridgeless interpolants of i.i.d.\ noise in fixed dimension, with an emphasis on one-dimensional designs. For any distinct point set, the piecewise-linear interpolant---equivalently, the periodic $\dot H^1$ interpolant with unpenalised constants, and the small-gap limit of one-dimensional Laplace interpolation---has expected risk exactly $(2/3)\sigma^2$. On equispaced grids the same constant is recovered from the aliasing integral of the power-law symbol $|k|^{-\alpha}$ at $\alpha=2$; for every $\alpha>1$ that integral stays in $(0,1)$ and tends to $1$ as $\alpha\to\infty$, while the widely used eigenframework prediction $\alpha-1$ diverges. For one-dimensional Laplace interpolation, including at random points whose largest gap shrinks, the expected risk tends to $(2/3)\sigma^2$. Together these statements answer, in dimension one, a question left open by \citet{mallinar2022}. For $C^2$ interpolants (periodised Mat\'ern $\nu=3/2$ and periodic cubic splines) at i.i.d.\ uniform points, the median risk grows linearly in $n$. The mechanism is geometric: a closest pair of gap $\Theta_{\mathbb P}(1/n^2)$ produces a slope of size $\Theta_{\mathbb P}(n^2)$ that $C^2$ matching exports onto a typical neighbouring interval. We identify the distributional limit $R_n/n\Rightarrow\Lambda=2a^2/Z^2$ with $Z\sim\mathcal N(0,1)$, a positive $1/2$-stable law whose predicted median $0.39543$ agrees with high-seed Monte Carlo. In two dimensions we prove a logarithmic lower bound on the median Mat\'ern $\nu=3/2$ risk\ifdTwotheorem\ and a matching upper bound.\else, and state a matching upper bound as a conjecture.\fi
\end{abstract}

\section{Introduction}
\label{sec:intro}

Interpolating noisy data need not be catastrophic. Following the taxonomy of \citet{mallinar2022}, an interpolant is \emph{benign} if the excess risk vanishes, \emph{tempered} if it stays of the same order as the noise variance, and \emph{catastrophic} if it diverges. In fixed dimension, ridgeless kernel interpolation is typically inconsistent~\citep{rakhlin2019,buchholz2022,beaglehole2022,haas2023}. What has been less clear is the \emph{size} of that inconsistency: whether the excess risk remains bounded, and, if not, how it grows with $n$.

A concrete question already appears in \citet{mallinar2022}. Under a Gaussian-equivalent / spectral formula, power-law spectra $\lambda_i\sim i^{-\alpha}$ give limiting mean squared error $\alpha\sigma^2$, hence excess $(\alpha-1)\sigma^2$. Laplace kernels on a $d$-dimensional manifold have $\alpha=(d+1)/d$, so this eigenframework predicts excess of order $1/d$. Footnote~19 of that paper records, verbatim, that ``it is unclear from this experiment whether excess {MSE} approaches $1/d$ exactly as $n\to\infty$ or instead converges to roughly $c/d$ for some constant $c<1$.'' In one dimension they also note that a Laplace kernel ``approaches piecewise linear interpolation as $n\to\infty$~\citep{belkin2018}, which is easily shown to exhibit tempered overfitting.'' They do not evaluate the constant.

The first contribution of this paper is that evaluation, and a companion observation about the eigenframework itself. For every $n\ge 2$ and every distinct one-dimensional point set, the piecewise-linear interpolant has expected $L^2$ risk exactly $(2/3)\sigma^2$ (\cref{thm:twothirds}). The identity uses only second moments. On equispaced grids, the exact noise-risk formula of \citet[Lemma~14(c)]{beaglehole2022} specialises, for the symbol $|k|^{-\alpha}$, to an aliasing integral $E(\alpha)$ that equals $2/3$ at $\alpha=2$, lies in $(0,1)$ for every $\alpha>1$, and tends to $1$ as $\alpha\to\infty$ (\cref{thm:aliasing}). The eigenframework number $\alpha-1$ diverges. The discrepancy is qualitative, not a constant factor. On one-dimensional grids the constant in footnote~19 is $c=2/3$, not $1$. We do not claim that $2/3$ is conceptually new---it is the elementary evaluation of a fact already called easy---nor that the same constant answers the footnote in $d\ge 2$ or for random designs at symbols other than $\alpha=2$.

The second contribution is a phase change for slightly smoother interpolants. For the periodised Mat\'ern kernel of order $\nu=3/2$ and for periodic cubics, both of which are $C^2$, a closest pair no longer produces a local tent of bounded $L^2$ mass. On the circle, $n$ uniform points have minimum spacing $\Theta_{\mathbb P}(1/n^2)$. A $C^2$ match of a slope of size $\Theta_{\mathbb P}(n^2)$ onto a neighbouring interval of typical length $\Theta_{\mathbb P}(1/n)$ yields $L^2$ mass of order $n$. We prove that the median risk of periodised Mat\'ern-$\nu=3/2$ and periodic cubic-spline interpolants satisfies $cn\le\Median(R_n)\le Cn$ (\cref{thm:median}). The mean may be infinite; the theorem is a median (and quantile) statement. The explicit cubic constants $c\approx 2.58\cdot 10^{-13}$ and $C=3196$ are far from sharp.

The third contribution identifies the limit as
\begin{equation}
\label{eq:levy}
R_n/n\ \Rightarrow\ \Lambda\ =\ 2a^2/Z^2,
\qquad Z\sim\mathcal N(0,1),
\end{equation}
where $a=\E\sqrt{A}$ is an explicit half-line cubic functional. This is a positive $1/2$-stable (L\'evy) law, hence of infinite mean, with Laplace transform $\E e^{-s\Lambda}=\exp(-2a\sqrt{s})$. A truncation-certified Monte Carlo of the recurrence for $a$ produces $\hat a=0.299914$ and predicted median $\hat\lambda=0.39543$. High-seed periodic-cubic simulations at $n$ up to $6400$ agree with this median and with the predicted quantiles (\cref{thm:levy}, \cref{sec:experiments}).

In two dimensions the same close-pair mechanism suggests a logarithmic median law for Mat\'ern $\nu=3/2$. We prove the lower bound $\Median(R_n)\ge c_\kappa\log n$
\ifdTwotheorem
and a matching upper bound, so that $c_\kappa\log n\le\Median(R_n)\le C_\kappa\log n$ (\cref{thm:d2}).
\else
(\cref{thm:d2lower}). A matching upper bound is stated as \cref{conj:d2}; a written candidate argument is in the appendix, but is not recorded as a theorem.
\fi
Frozen exact-risk numerics in $d=2$ are officially inconclusive under a residual gate that itself downward-biases large-$n$ medians, and are reported as such.

\subsection{Contributions}
\label{sec:contributions}
The main results are as follows.
\begin{itemize}
\item \emph{A two-thirds law, and a gap in the eigenframework.} For every distinct one-dimensional design, the piecewise-linear interpolant has expected risk exactly $(2/3)\sigma^2$ (\cref{thm:twothirds}). The same constant is the small-gap limit of periodised Mat\'ern $\nu=1/2$ interpolation; at finite range the conditional mean is given by an explicit hyperbolic formula and is strictly smaller (\cref{prop:laplace}). On equispaced grids the aliasing integral $E(\alpha)$ of the symbol $|k|^{-\alpha}$ equals $2/3$ at $\alpha=2$, lies in $(0,1)$ for every $\alpha>1$, and tends to $1$ as $\alpha\to\infty$, while the eigenframework prediction $\alpha-1$ diverges (\cref{thm:aliasing}).
\item \emph{A linear median law for $C^2$ interpolants.} For periodised Mat\'ern $\nu=3/2$ and periodic cubic interpolants of noise at i.i.d.\ uniform points, $cn\le\Median(R_n)\le Cn$ (\cref{thm:median}). The mean need not be finite; the statement is for medians and for all quantiles bounded away from $0$ and $1$.
\item \emph{A L\'evy limit.} The normalised risk converges in distribution to an explicit positive $1/2$-stable law $\Lambda=2a^2/Z^2$, with a single scalar $a$ determined by two independent exponential half-line cubic responses (\cref{thm:levy}). A truncation-certified evaluation of $a$ predicts the median $0.39543$, in agreement with high-seed Monte Carlo (\cref{fig:mc}).
\item \emph{A logarithmic lower bound in two dimensions.} For periodised Mat\'ern $\nu=3/2$ on $\T^2$,
\ifdTwotheorem
$c_\kappa\log n\le\Median(R_n)\le C_\kappa\log n$ (\cref{thm:d2}).
\else
$\Median(R_n)\ge c_\kappa\log n$ (\cref{thm:d2lower}), and a matching upper bound is stated as \cref{conj:d2}.
\fi
\end{itemize}
A numerical diagram in $d=1,2,3$ and $\nu\in\{1/2,3/2,5/2\}$ is reported in \cref{sec:experiments}; several cells are proved, others are frozen numerics, and some are inconclusive or unresolved. We do not claim a theorem in $d\ge 3$.

\subsection{The close-pair mechanism}
\label{sec:mechanism}
The one-dimensional $C^1$ results are driven by a single geometric fact. On the circle, $n$ i.i.d.\ uniform points have a closest pair of gap $h_{\min}=\Theta_{\mathbb P}(1/n^2)$, while a typical neighbouring interval has length $\Theta_{\mathbb P}(1/n)$. Matching values $\Theta_{\mathbb P}(1)$ across the close pair forces a slope of size $\Theta_{\mathbb P}(n^2)$. Because the interpolant is $C^1$, that slope is the derivative at the endpoint of the neighbouring interval. If a definite fraction of the slope persists over a length $L=\Theta(1/n)$, the $L^2$ mass on that interval is of order $s^2 L^3\asymp n^4\cdot n^{-3}=n$. \Cref{fig:mechanism} is a schematic of this export; the proof converts it into a median lower bound by restricting to an isolation event of probability at least $0.68$ (already for every $n\ge 1600$ in the cubic case, which is more than $1/2$), and into an upper bound by a slope system together with a Markov estimate that excludes an atypically small minimum gap.

\begin{figure}[t]
\centering
\includegraphics[width=\columnwidth]{figures/mechanism.pdf}
\caption{Schematic of the one-dimensional $C^1$ mechanism. A closest pair of gap $\Theta_{\mathbb P}(1/n^2)$ forces a slope of size $\Theta_{\mathbb P}(n^2)$. $C^1$ matching exports that slope onto a neighbouring interval of typical length $\Theta_{\mathbb P}(1/n)$, producing $L^2$ mass of order $n$.}
\label{fig:mechanism}
\end{figure}

In two dimensions the same comparison of scales is milder: typical spacing is $n^{-1/2}$ and the closest pair is of order $n^{-1}$, so a heuristic scale count for a single isolated response is milder than in $d=1$; a logarithmic $L^2$ mass is consistent with summing isolated pairs across scales\ifdTwotheorem, and a matching upper bound is proved in \cref{thm:d2}.\else; a matching upper bound remains a conjecture (\cref{conj:d2}).\fi{} In $d\ge 3$ the closest pair is not small enough, relative to the typical mesh, to force a diverging median for the smoothness we test; this is a numerical observation, not a theorem (\cref{fig:phase}).

\subsection{Related work}
\label{sec:related}
\citet{mallinar2022} introduced the benign / tempered / catastrophic taxonomy and the eigenframework prediction $\alpha\sigma^2$ for power-law kernels. Our \cref{thm:twothirds} is the constant in their ``easily shown'' one-dimensional Laplace-to-piecewise-linear remark. Footnote~19 of that paper concerns Laplace interpolation and asks whether the excess tends to $1/d$ or to $c/d$ for some $c<1$. In dimension one, \cref{prop:laplace} already gives a mean strictly below $2/3$ that tends to $2/3$ for every design whose largest gap shrinks, including uniform random points; \cref{thm:aliasing} evaluates the same constant on equispaced grids and shows that, for other power-law symbols, the grid risk stays in $(0,1)$ rather than tracking $\alpha-1$. We do not sell $2/3$ as a conceptual breakthrough, and we do not claim that the same constant answers the footnote in $d\ge 2$.

\citet{beaglehole2022} proved inconsistency of ridgeless interpolation for a broad class of translation-invariant kernels on grids, even with adaptive bandwidth, and gave the exact grid noise-risk formula that we use in \cref{thm:aliasing}. They observed that a small-bandwidth Laplace interpolant resembles piecewise-linear interpolation, and left open whether interpolation is a bounded inconsistency. They did not compute $2/3$, did not contrast $E(\alpha)$ with $\alpha-1$, and did not analyse random close pairs.

Inconsistency of Laplace interpolation in fixed dimension, including for data-dependent bandwidth, is due to \citet{rakhlin2019}, and was extended to Sobolev kernels in a smoothness window $d/2<s<3d/4$ by \citet{buchholz2022}. \citet{haas2023} generalised inconsistency results and showed that designed spiky-smooth kernels can overfit benignly in fixed dimension; the phenomenon here is inconsistency of \emph{standard} kernels, not a positive result for spikes. \citet{barzilai2024} gave unified upper bounds and a self-regularisation mechanism, described as nearly tempered overfitting in fixed dimension; they do not derive $2/3$ or a close-pair median law. \citet{cheng2024} proved tempered and catastrophic regimes under a sub-Gaussian / Gaussian-equivalent design, which is the regime of the eigenframework, not of close pairs. \citet{tomasini2022} showed that spectral-bias predictions for Laplace kernel ridge regression can fail for low-dimensional data in the ridgeless limit.

Piecewise-linear interpolation as kernel interpolation in $W^1_2(0,1)$ is studied by \citet{karvonen2026}, who obtain approximation rates for smooth targets via Green kernels. That work is not about interpolating noise and does not evaluate a $2/3$ noise risk. The piecewise-linear / simplicial interpolant of \citet{belkin2018} is the object Mallinar et al.\ cite; we did not find a $2/3$ constant there. \citet{joshi2024} analysed minimum-norm univariate ReLU networks and found $L^1$-tempered but $L^2$-catastrophic overfitting from tight spacing, a $W^{2,1}$-like phenomenon rather than an $H^1$ RKHS identity.

\paragraph{Organisation.}
\Cref{sec:setup} fixes notation. \Cref{sec:twothirds} proves the two-thirds law and evaluates the aliasing integral. \Cref{sec:levy} gives the median law and the L\'evy limit. \Cref{sec:d2} treats two dimensions. \Cref{sec:experiments} reports Monte Carlo, a dimension-smoothness diagram, and the frozen $d=2$ exact-risk cleanup.

\section{Setup}
\label{sec:setup}

Let $\T=\mathbb{R}/2\pi\mathbb{Z}$. Unless otherwise stated, $X_1,\dots,X_n$ are i.i.d.\ uniform on $\T$ (or on $\T^2$ in \cref{sec:d2}), and $y_1,\dots,y_n$ are i.i.d.\ $\mathcal N(0,\sigma^2)$, independent of the $X$'s; almost surely the points are distinct. A \emph{ridgeless interpolant} $f$ is the minimal-norm interpolant of $(X_i,y_i)$ in a fixed RKHS $\mathcal H$ of functions on the torus (or the periodic cubic spline, which is the minimiser of $\int (f'')^2$ subject to interpolation). The risk is the normalised $L^2$ mass
\begin{equation}
\label{eq:risk}
R_n\ :=\ \frac1{2\pi}\int_{\T} f(x)^2\,dx
\qquad\bigl(\text{in $d=2$: }(2\pi)^{-2}\textstyle\int_{\T^2}f^2\bigr).
\end{equation}
With this normalisation, the piecewise-linear identity below is $(2/3)\sigma^2$ rather than a multiple of the circumference. Throughout, $\Median(R_n)$ denotes a median of the (unconditional) law of $R_n$. We write $\sigma^2=1$ in the $C^1$ statements; the general case follows by scaling.

We use three one-dimensional kernels. The periodised Mat\'ern kernel of order $\nu=1/2$ (Laplace) is piecewise hyperbolic sine and, for fixed range $\kappa$, approaches the piecewise-linear interpolant as gaps shrink. The periodised Mat\'ern kernel of order $\nu=3/2$,
\begin{equation}
K(x)\ =\ \sum_{m\in\mathbb{Z}}(1+\kappa|x+2\pi m|)e^{-\kappa|x+2\pi m|},
\end{equation}
has Fourier weights proportional to $(\kappa^2+k^2)^{-2}$ and produces $C^2$ interpolants. The periodic Sobolev kernel with weights $|k|^{-4}$ (constants unpenalised) is the periodic cubic spline.

On equispaced grids we also consider general symbols $|k|^{-\alpha}$ with $\alpha>1$, following the exact grid formula of \citet{beaglehole2022}.

\section{A two-thirds law and the aliasing integral}
\label{sec:twothirds}

\begin{theorem}[A $2/3$ law for any one-dimensional design]
\label{thm:twothirds}
Let $n\ge 2$ and let $x_1,\dots,x_n$ be any distinct points on $\T$, labelled cyclically. Let $f$ be the periodic piecewise-linear interpolant of values $y_i$ at $x_i$, and assume $\E y_i=0$, $\E y_i^2=\sigma^2$, and $\E[y_i y_j]=0$ for $i\neq j$. Then
\begin{equation}
\E\Bigl[\tfrac1{2\pi}\int_{\T} f(x)^2\,dx\Bigr]\ =\ \tfrac23\sigma^2.
\end{equation}
The same identity holds on an interval, for a piecewise-linear spline that meets the data at the endpoints, with $\tfrac1{2\pi}\int_{\T}$ replaced by integration over the interval divided by its length.
\end{theorem}

\begin{proof}
On the interval $I_i$ of length $L_i$ between $x_i$ and $x_{i+1}$, write $x=x_i+u L_i$ with $u\in[0,1]$, so $f=(1-u)y_i+u y_{i+1}$. Then
\[
\int_0^1\bigl((1-u)y_i+u y_{i+1}\bigr)^2\,du
=\frac{y_i^2+y_{i+1}^2+y_i y_{i+1}}{3}.
\]
Taking expectations leaves $(2/3)\sigma^2$. Multiplying by $L_i$ and summing over $i$ uses $\sum L_i=2\pi$ and the normalisation \eqref{eq:risk}. The non-periodic case is identical, with $\sum L_i$ equal to the length of the interval.
\end{proof}

The identity does not use Gaussianity. It is the minimum-seminorm interpolant for the periodic $\dot H^1$ / $|k|^{-2}$ energy, with constants unpenalised. For the exponential / Mat\'ern-$\nu=1/2$ interpolant at fixed range $\kappa>0$, one has $f''=\kappa^2 f$ away from the nodes, hence a piecewise-sinh interpolant that is locally linear up to $O(L_i^2)$ as gaps shrink, and the risk tends to $2/3$. This is the mechanism attributed by \citet{mallinar2022} to \citet{belkin2018}. The finite-range mean is in fact strictly smaller, by an exact formula.

\begin{proposition}[Finite-range Laplace risk]
\label{prop:laplace}
Let $f$ be the periodised Mat\'ern interpolant of order $\nu=1/2$ and range $\kappa>0$, on any distinct points of $\T$ with gaps $L_i>0$, and assume the second-moment hypotheses of \cref{thm:twothirds}. Then
\begin{equation}
\label{eq:laplace}
\E\bigl[R_n\mid (L_i)\bigr]
\ =\ \frac{\sigma^2}{2\pi}\sum_i L_i\, r(\kappa L_i),
\qquad
r(t)\ =\ \frac{\sinh(2t)-2t}{2t\sinh^2(t)}\quad(t>0),
\end{equation}
with $r(0^+)=2/3$. Moreover $r(t)<2/3$ for every $t>0$, so the expected risk is strictly less than $(2/3)\sigma^2$, and tends to $(2/3)\sigma^2$ as $\max_i L_i\to 0$.
\end{proposition}

\begin{proof}
The Euler--Lagrange equation $f''=\kappa^2 f$ on each interval, with the two endpoint values, yields $f(x)=\bigl(\sinh(\kappa(L-x))y_0+\sinh(\kappa x)y_1\bigr)/\sinh(\kappa L)$ on an interval of length $L$. Taking $\E(y_0^2)=\E(y_1^2)=\sigma^2$ and $\E(y_0 y_1)=0$ and integrating gives the displayed density $r(\kappa L)$. The numerator $3\sinh(2t)-6t-4t\sinh^2(t)$ of $r(t)-2/3$ has Taylor series starting at order $t^5$ with all coefficients negative, hence $r(t)<2/3$. The small-gap limit is $r(t)=2/3-(4/45)t^2+O(t^4)$.
\end{proof}

A spacing-control exact-risk experiment at $\kappa=3$ (eight seeds) is consistent with this picture: the median of $R_n$ is $0.662$ at $n=800$, just below $2/3$, and $0.543$ at $n=50$, where typical spacing is not yet small compared with $1/\kappa$. A single-seed Monte Carlo check at $n=1000$, $\kappa=3$, gave the value $0.713$ (versus an eigenframework prediction of $1$); that is one realisation, not a mean sitting above $2/3$.

\begin{theorem}[Aliasing integral and the eigenframework gap]
\label{thm:aliasing}
For a translation-invariant kernel on the circle and $n$ equispaced points, the expected noise-only risk is given by \citet[Lemma~14(c)]{beaglehole2022}. For the symbol $G[k]=|k|^{-\alpha}$ at $k\neq 0$, with the constant mode unpenalised ($G[0]=+\infty$), and $\alpha>1$, the large-$n$ expected risk is $\sigma^2 E(\alpha)$, where $E(\alpha)$ is the aliasing integral
\begin{equation}
\label{eq:Ealpha}
E(\alpha)\ =\ \int_0^1 \frac{S_{2\alpha}(t)}{S_\alpha(t)^2}\,dt,
\qquad
S_\beta(t)\ =\ \zeta(\beta,t)+\zeta(\beta,1-t),
\end{equation}
where $\zeta(\beta,t)$ is the Hurwitz zeta function. At $\alpha=2$, the classical cotangents give $S_4(t)/S_2(t)^2=1-(2/3)\sin^2(\pi t)$, hence $E(2)=2/3$, in agreement with \cref{thm:twothirds}. For every $\alpha>1$, $E(\alpha)\in(0,1)$ and $E(\alpha)\to 1$ as $\alpha\to\infty$, while the eigenframework prediction $\alpha-1$ diverges.
\end{theorem}

The evaluation of $E(2)$ is given in \cref{app:aliasing}. The same second-derivative recurrence also yields the closed form in \cref{prop:Efour}.

\begin{proposition}[A closed form at $\alpha=4$]
\label{prop:Efour}
With $E(\alpha)$ as in \cref{thm:aliasing},
\[
E(4)=\frac{56+3\sqrt{3}}{70}=\frac45+\frac{3\sqrt{3}}{70}.
\]
\end{proposition}
The proof is given in \cref{app:aliasing}.



\begin{table}[h]
\caption{The aliasing integral $E(\alpha)$ at selected exponents, computed with the Hurwitz zeta at $40$ decimal digits and tanh-sinh quadrature. At $\alpha=2$ one recovers $2/3$ exactly; at $\alpha=4$ the value is $(56+3\sqrt{3})/70$ (\cref{prop:Efour}). As $\alpha\to\infty$, $E(\alpha)\to 1$, the $L^2$ risk of trigonometric interpolation of white noise in this normalisation. The classical cotangent expansions of $S_2$ and $S_4$ agree with the Hurwitz zeta to absolute error less than $2\cdot 10^{-33}$, and the ratio identity to $4\cdot 10^{-41}$.}
\label{tab:Ealpha}
\vskip 0.1in
\centering
\resizebox{\columnwidth}{!}{%
\begin{tabular}{lccccccc}
\toprule
$\alpha$ & $1.25$ & $1.5$ & $2$ & $3$ & $4$ & $8$ & $16$ \\
\midrule
$E(\alpha)$ & $0.267910$ & $0.458423$ & $2/3$ & $0.819993$ & $0.874231$ & $0.938233$ & $0.968850$ \\
\bottomrule
\end{tabular}}
\end{table}

Positivity of the Hurwitz terms gives $S_{2\alpha}\le S_\alpha^2$, hence $E(\alpha)\in(0,1]$. For $\alpha=1.5$ the integral is $0.458423$. A four-seed Monte Carlo of the realised $L^2$ risk for the symbol $|k|^{-1.5}$ (`b2/y5/eq15.py`, seeds $7000$--$7003$, $2^{16}$ test points) gave means $0.474$ at $n=500$ and $0.463$ at $n=2000$ on equispaced grids, and $0.368$ and $0.381$ at the same $n$ for uniform random points. These are not exact expectations, and the $O(10^{-2})$ gap from $E(1.5)$ is consistent with sampling error on four draws; they are recorded only to show that, for $\alpha\neq 2$, the configuration matters, as \cref{thm:twothirds} already suggests, because only the piecewise-linear case makes every interval contribute the same density $(2/3)\sigma^2$. As $\alpha\to\infty$, $E(\alpha)\to 1$ because the interpolant behaves like a projection onto $n$ modes of a white series on the circle.

The eigenframework is a random-design prediction, so a mismatch on grids is not, by itself, unexpected. Even so, on grids the discrepancy does not have a single sign: $E(1.25)=0.267910$ lies slightly above $\alpha-1=0.25$, while for $\alpha\ge 2$ the prediction $\alpha-1$ is unbounded and the true grid risk remains in $(0,1]$. A sharper contrast is \cref{thm:median}: on random one-dimensional designs at the smoothness $\alpha=4$, the eigenframework predicts a constant $3$, against a $\Theta(n)$ median. At $\alpha=2$ the exact factor on any design, in the small-gap limit, is $2/3$ (\cref{thm:twothirds,prop:laplace}). This is the one-dimensional answer to footnote~19 of \citet{mallinar2022}, with $c=2/3$ rather than $1$. It does not, by itself, answer the footnote in $d\ge 2$.

\section{A linear median law and a L\'evy limit}
\label{sec:levy}

\begin{theorem}[Median law for $C^1$ interpolants]
\label{thm:median}
Let $f$ be either the periodised Mat\'ern interpolant of order $\nu=3/2$ at a fixed range $\kappa>0$, or the periodic cubic spline (or the periodic Sobolev interpolant with weights $|k|^{-4}$ and either a positive or a vanishing constant-mode penalty). There exist constants $0<c\le C<\infty$, depending on the kernel (and on $\kappa$ in the Mat\'ern case) but not on $n$, and an integer $N_0$, such that for all $n\ge N_0$,
\begin{equation}
cn\ \le\ \Median(R_n)\ \le\ Cn.
\end{equation}
In the cubic case an admissible pair is $c=1/\bigl(2.048\cdot 10^9\cdot 240(4+\sqrt{15})\bigr)\approx 2.58\cdot 10^{-13}$ and $C=3196$, the latter already for every $n\ge 32$. The same estimates yield bounds for every quantile $q\in[\delta,1-\delta]\subset(0,1)$, with constants depending on $\delta$.
\end{theorem}

The proof is in \cref{app:median}. The lower bound is geometric. On an isolation event of probability at least $0.68$ (for every $n\ge 1600$ in the cubic case), the closest pair has gap $h_{\min}\le C/n^2$ and is separated from the third-nearest point by a definite factor. Both interpolants are $C^2$: the periodised Mat\'ern kernel of order $\nu=3/2$ is $C^2$, and so is the periodic cubic spline. Matching a slope of size $\Theta(1/h_{\min})$ across a neighbouring interval of typical length $\Theta(1/n)$ produces an $L^2$ mass of order $n$. Inverse inequalities convert a jet lower bound into a risk lower bound. The upper bound uses a slope system (or a Mat\'ern coefficient bound valid for every gap in $(0,2\pi]$) and a Markov estimate on an event that excludes an atypically small minimum gap. The mean of $R_n$ is not claimed to be finite; a close-pair tail $\P(R_n/n>t)\asymp t^{-1/2}$ is consistent with an infinite mean, and is later identified exactly in \cref{thm:levy}.

The cubic constants are far from sharp. On frozen exact-arithmetic periodised Mat\'ern $\nu=3/2$ designs at $\kappa=3$ (24 seeds at $n\le 400$, 16 seeds at $n=800$), the empirical median of $R_n/n$ lies between $0.35$ and $0.69$ for $n\in\{50,100,200,400,800\}$, twelve orders of magnitude above the proved cubic $c$. The comparison is only order-of-magnitude: those medians are Mat\'ern, while $c$ is a cubic constant.

\begin{theorem}[A one-dimensional L\'evy limit]
\label{thm:levy}
For the periodic cubic interpolant, the periodised Mat\'ern interpolant of order $\nu=3/2$ at every fixed $\kappa>0$, and the kernel with Fourier weights $(1+k^4)^{-1}$,
\begin{equation}
\frac{R_n}{n}\ \Rightarrow\ \Lambda,\qquad
\Lambda\ \stackrel{d}{=}\ \frac{2a^2}{Z^2},\qquad Z\sim\mathcal N(0,1),
\end{equation}
where the scalar $a=\E\sqrt{A}$ is defined as follows. Let $(L_k^-)_{k\ge 0}$ and $(L_k^+)_{k\ge 0}$ be two independent sequences of i.i.d.\ $\mathrm{Exp}(1)$ spacings. On either half-line, let $w_0=1$ and let $(w_j)_{j\ge 1}$ be the unique bounded solution of $2(L_{j-1}+L_j)w_j=L_j w_{j-1}+L_{j-1}w_{j+1}$. Set
\[
A_\pm
=\sum_{k=0}^\infty
\frac{(L_k^\pm)^3}{210}\bigl(2(w_k^\pm)^2+3w_k^\pm w_{k+1}^\pm+2(w_{k+1}^\pm)^2\bigr),
\qquad
A=A_-+A_+,
\qquad
a=\E\sqrt{A}.
\]
Equivalently, $\Lambda$ is the positive $1/2$-stable (L\'evy) law with Laplace transform $\E e^{-s\Lambda}=\exp(-2a\sqrt{s})$. The median of $\Lambda$ is $\lambda=2a^2/[\Phi^{-1}(3/4)]^2$. Fully analytic envelopes are available: the contribution of the first interval on each half-line yields the lower bound $a\ge a_0:=\frac{15\sqrt{\pi}}{8\sqrt{105}}\bigl(\tfrac12+\operatorname{arsinh}\sqrt{3}/(4\sqrt{3})\bigr)$, while the $1/2$-contraction together with Jensen's inequality yields $a\le\sqrt{32/105}$. Hence $\frac{2a_0^2}{[\Phi^{-1}(3/4)]^2}\le\lambda\le\frac{64}{105[\Phi^{-1}(3/4)]^2}$. Outward-rounded decimals are $0.2238\le a\le 0.5521$ and $0.220\le\lambda\le 1.340$.
\end{theorem}

A truncation-certified Monte Carlo of the recurrence for $a$ (window $K=40$, $m=200000$ i.i.d.\ copies, seed $20261116$; truncation bias at most $5.9\cdot 10^{-12}$, from the finite-window remainder in the appendix) gives $\hat a=0.299914$ and predicted median $\hat\lambda=0.39543$. The intervals $0.29876$--$0.30107$ and $0.3924$--$0.3985$ are empirical $95\%$ Monte Carlo intervals for this finite sample; they do not include a formal sampling-error certificate. The identification is proved for the periodic cubic, the periodised Mat\'ern kernel of order $\nu=3/2$, and the weights $|k|^{-4}$; we do not claim it for every one-dimensional kernel.

The proof is in \cref{app:levy}. The argument uses a spacing representation of the periodic cubic (circular spacings are Dirichlet), a $1/2$-contraction of the half-line cubic response, passage to a marked Poisson point process of rescaled close pairs, and a L\'evy identification of the quadratic functional of the Gaussian labels. A transfer argument extends the cubic limit to the periodised Mat\'ern $\nu=3/2$ kernel and to the $(1+k^4)^{-1}$ weights. The numerical value of $a$ is not part of the proof; it is a truncation-certified evaluation of an explicit functional. \Cref{fig:mc} compares the predicted law with a high-seed periodic-cubic Monte Carlo, discussed further in \cref{sec:experiments}. A related $L^2$ catastrophe from tight spacing was obtained by \citet{joshi2024} for minimum-norm univariate ReLU networks; here the close-pair mechanism is made exact for cubic and Mat\'ern interpolants, including a distributional limit.

\begin{figure*}[t]
\centering
\includegraphics[width=0.95\textwidth]{figures/mc_levy.pdf}
\caption{The one-dimensional L\'evy limit versus periodic-cubic Monte Carlo. Left: empirical medians of $R_n/n$ with bootstrap $95\%$ intervals, and the predicted median $\hat\lambda=0.39543$ (the grey band is the empirical $95\%$ interval $0.3924$--$0.3985$ for $\hat\lambda$ itself). Right: predicted L\'evy quantiles versus combined Monte Carlo at $n=3200$ and $n=6400$ ($8000$ seeds in total at each $n$).}
\label{fig:mc}
\end{figure*}

\section{Two dimensions}
\label{sec:d2}

The same close-pair geometry in $d=2$ produces a milder divergence. Typical spacing is $n^{-1/2}$, while the closest pair is of order $n^{-1}$ on the torus; an $H^{5/2}$ interpolant that matches a large slope across an isolated pair has a heuristic scale that is consistent with a logarithmic $L^2$ mass, once contributions are summed across scales; this is motivation for the lower bound below, not a proof of a matching upper bound.

\ifdTwotheorem
\begin{theorem}[A logarithmic median law in two dimensions]
\label{thm:d2}
Fix $\kappa>0$. Let $X_1,\dots,X_n$ be i.i.d.\ uniform on $\T^2$, and let $y_i$ be i.i.d.\ $\mathcal N(0,1)$, independent of the $X$'s. Let $f_n$ be the ridgeless interpolant for the periodised Mat\'ern kernel with Fourier weights proportional to $(\kappa^2+|k|^2)^{-5/2}$, and write $R_n=(2\pi)^{-2}\int_{\T^2}f_n^2$. There exist constants $0<c_\kappa\le C_\kappa<\infty$ and an integer $N_0\ge 2$, depending only on $\kappa$, such that for every $n\ge N_0$,
\begin{equation}
c_\kappa\log n\ \le\ \Median(R_n)\ \le\ C_\kappa\log n.
\end{equation}
The upper bound holds for every $n\ge 2$, with a possibly larger constant.
\end{theorem}
The proof is in \cref{app:d2}. The lower bound constructs a competitor from $5$-isolated close pairs and leftover singletons, using Gagliardo--Nirenberg / Gagliardo--Slobodeckij superadditivity on disjoint balls and a Stein extension. The upper bound uses a squared-cutoff energy identity to control the interpolant uniformly.
\else
\begin{theorem}[A logarithmic lower bound in two dimensions]
\label{thm:d2lower}
Fix $\kappa>0$. Let $X_1,\dots,X_n$ be i.i.d.\ uniform on $\T^2$, and let $y_i$ be i.i.d.\ $\mathcal N(0,1)$, independent of the $X$'s. Let $f_n$ be the ridgeless interpolant for the periodised Mat\'ern kernel with Fourier weights proportional to $(\kappa^2+|k|^2)^{-5/2}$, and write $R_n=(2\pi)^{-2}\int_{\T^2}f_n^2$. There exist a constant $c_\kappa>0$ and an integer $N_0$, depending only on $\kappa$, such that for every $n\ge N_0$,
\begin{equation}
\Median(R_n)\ \ge\ c_\kappa\log n.
\end{equation}
\end{theorem}

\begin{conjecture}[Matching upper bound]
\label{conj:d2}
In the setting of \cref{thm:d2lower}, there exist $C_\kappa<\infty$ and $N_0$ such that $\Median(R_n)\le C_\kappa\log n$ for all $n\ge N_0$. Together with \cref{thm:d2lower}, this would give $c_\kappa\log n\le\Median(R_n)\le C_\kappa\log n$.
\end{conjecture}

The proof of \cref{thm:d2lower} is in \cref{app:d2}. It constructs a competitor from $5$-isolated close pairs and leftover singletons, using Gagliardo--Slobodeckij superadditivity on disjoint balls and a Stein extension. A written candidate for a matching upper bound, based on a squared-cutoff energy identity, is included in the same appendix; we do not record it as a theorem.
\fi

A pre-registered exact-risk cleanup in $d=2$ for $\nu=3/2$ is officially inconclusive, and is reported in \cref{sec:experiments} without being sold as confirmation of a rate.

\section{Numerical evidence}
\label{sec:experiments}

\paragraph{The L\'evy formula in $d=1$.}
A high-seed Monte Carlo of the exact periodic-cubic risk $R_n^{\mathrm{cub}}=\frac1{2\pi}\int f^2$ is compared with the predicted law of \cref{thm:levy} in \cref{tab:mc} and \cref{fig:mc}. At $n=3200$ and $n=6400$, eight thousand seeds in total at each $n$, both bootstrap $95\%$ intervals for the median of $R_n/n$ contain the predicted median $0.39543$ (itself known only up to the Monte Carlo interval $0.3924$--$0.3985$ for $\hat\lambda$). At $n=6400$, the empirical $q_{25}$ is $0.1346$ versus the predicted $0.1359$, and $\P(R_n/n>1)=0.327$ versus the predicted $0.3285$. Finite-$n$ medians of this heavy-tailed law still wander by a few hundredths; the intervals are consistent with the formula, and are not a proof of it.

\begin{table}[h]
\caption{High-seed periodic-cubic Monte Carlo of $R_n/n$, versus the predicted L\'evy law with median $0.39543$, $q_{10}=0.0665$, $q_{25}=0.1359$, $q_{75}=1.772$, and $\P(\Lambda>1)=0.3285$. Intervals are bootstrap $95\%$ intervals for the median. The $n=3200$ and $n=6400$ rows have $8000$ seeds in total, obtained by combining two independent streams ($2000+6000$ at $n=3200$, $1500+6500$ at $n=6400$). A recomputation of the stored samples reproduced them with absolute difference $0$. Empirical $q_{75}$ at these two rows is $1.792$ and $1.755$.}
\label{tab:mc}
\vskip 0.1in
\centering
\resizebox{\columnwidth}{!}{%
\begin{tabular}{rccccccc}
\toprule
$n$ & seeds & median & $95\%$ CI & $q_{10}$ & $q_{25}$ & $q_{75}$ & $\P(>1)$ \\
\midrule
$400$ & $2000$ & $0.4326$ & $(0.3784,0.4690)$ & $0.0742$ & $0.1530$ & $2.093$ & $0.344$ \\
$800$ & $2000$ & $0.3851$ & $(0.3493,0.4290)$ & $0.0720$ & $0.1396$ & $1.800$ & $0.318$ \\
$1600$ & $1500$ & $0.3636$ & $(0.3147,0.4149)$ & $0.0704$ & $0.1401$ & $1.810$ & $0.329$ \\
$3200$ & $8000$ & $0.4041$ & $(0.3848,0.4247)$ & $0.0681$ & $0.1392$ & $1.792$ & $0.330$ \\
$6400$ & $8000$ & $0.3877$ & $(0.3699,0.4106)$ & $0.0670$ & $0.1346$ & $1.755$ & $0.327$ \\
\bottomrule
\end{tabular}}
\end{table}

On frozen exact-arithmetic designs at $\kappa=3$ (periodised Mat\'ern, exact quadratic form $c^\top Mc$ for the $L^2$ risk, $256$-bit arithmetic), the OLS slope of $\log(\mathrm{median})$ versus $\log n$ at $\nu=3/2$ over $n=100,\dots,800$ is $0.944$ (24 seeds at $n\le 400$, 16 seeds at $n=800$); the pooled Spearman correlation of risk with $1/h_{\min}^2$ is $0.583$; and $\max/\mathrm{median}>10$ at $n\ge 400$, all inside a pre-registered confirmation window. The ratio of periodic cubic-spline risk to Mat\'ern risk has per-$n$ medians $1.091$, $1.028$, $1.006$, $1.002$, $1.0005$ at $n=50,100,200,400,800$, consistent with the transfer in \cref{thm:levy}. A control at $\nu=1/2$ (eight seeds) has median $0.662$ at $n=800$, just below $2/3$ as \cref{prop:laplace} requires of the mean, but $0.543$ at $n=50$, outside a pre-registered window $[0.6,0.75]$ at the smallest $n$; this is disclosed.

\paragraph{A smoothness-boundary probe in $d=1$.}
A pre-registered $128$-bit experiment at $\nu=0.9$, $\kappa=3$, eight seeds, gave medians $2.097753$, $2.715340$, $3.054197$ at $n=50,100,200$, and official OLS slope $0.270974$ (standard error $0.0585$) of log-median versus $\log n$. The pre-registered cuts were $\ge 0.35$ for a linearly growing (order-of-$n$) regime and $\le 0.15$ for a tempered regime. The verdict is inconclusive. Descriptive $\nu=0.75$ medians $0.993539$, $1.163010$, $1.479490$ at $n=25,50,100$ cannot distinguish a logarithm from a small power. We do not claim a smoothness-boundary theorem.

\paragraph{Two-dimensional exact risk.}
An original Monte Carlo run in $d=2$, $\nu=3/2$, $\kappa=3$, with $32{,}000$ test points, had OLS slope of the median versus $\ln n$ equal to $0.565$ over $n=250,\dots,8000$ (seeds $8,8,8,8,4,3$ at those $n$), and $\mathrm{median}(8000)-\mathrm{median}(1000)=1.295$, supporting a logarithmic hypothesis under a frozen protocol, with the usual caveats of float64 conditioning and undersampled spikes. A subsequent exact $c^\top Mc$ cleanup at the same $\kappa$, after gates that compare $256$-bit, Fourier, and $128$-bit arithmetic (relative errors $3\cdot 10^{-13}$ and $6\cdot 10^{-14}$ on two probes), is officially inconclusive: on runs with residual $<10^{-10}$, the valid counts are $16/16$, $16/16$, $16/16$, $14/16$, $3/8$, $0/4$ at $n=250,500,1000,2000,4000,8000$, the valid medians are $1.591630$, $1.924533$, $2.364694$, $2.342756$, $2.107574$ at $n=250,\dots,4000$, the slope versus $\ln n$ over $250,\dots,4000$ is $0.209$ (standard error $0.118$, $r^2=0.51$), and $\mathrm{median}(4000)-\mathrm{median}(1000)=-0.257$. All four $n=8000$ seeds are unresolved under the residual gate, which drops high-spike designs and therefore downward-biases the valid-only large-$n$ median. The slope over $n=250,\dots,1000$ only is $0.558$, close to the Monte Carlo slope $0.565$, so a logarithmic law is not refuted, but it is not confirmed as a rate. A $\nu=1/2$ control increases slowly (medians $0.331792$ at $n=500$ and $0.414877$ at $n=8000$, four valid seeds each, two-point slope versus $\ln n$ equal to $0.029967$).

\paragraph{A dimension-smoothness diagram.}
\Cref{fig:phase} summarises the landscape. Every number below is taken from the recorded experiments in \cref{sec:experiments} and in the $d=3$ table. In $d=1$, $\nu=1/2$ is tempered by \cref{thm:twothirds,prop:laplace}; $\nu=3/2$ is linear by \cref{thm:median,thm:levy}; and at $\nu=5/2$ a pre-registered exact-risk experiment with twelve seeds gave medians $503$, $1696$, $6142$, $7347$ at $n=50,100,200,400$, with a descriptive log-log slope $1.35$ (not a theorem; a slope computed on this short window is steeper than $1$, so we do not call it ``growth like $n$'' beyond the protocol label in the source report). In $d=2$, the $\nu=1/2$ exact-risk control increases slowly, the $\nu=3/2$ \ifdTwotheorem two-sided law is \cref{thm:d2}, while the exact-risk rate remains inconclusive\else lower bound is \cref{thm:d2lower} while the matching upper bound and the exact-risk rate remain, respectively, a conjecture and inconclusive\fi{} under the pre-registered residual gate, and $\nu=5/2$ is unresolved because that residual gate fails at $n=2000$ and $n=4000$. In $d=3$, at $n=4000$ ($k=2$ seeds, all valid), the ratios of measured median to the eigenframework prediction are $0.890$ at $\nu=1/2$ and $0.969$ at $\nu=3/2$, both strictly inside a pre-registered window $[0.85,1.15]$; the $\nu=1/2$ ratio drifts $0.984\to 0.919\to 0.890$ toward the lower edge as $n$ grows. At $\nu=5/2$ the same ratio (mean and median coincide at $k=2$) is $1.279$, a pre-registered constant-factor miss, not a qualitative failure. \Cref{tab:d3} records the $d=3$ cells; the $d=3$ numerical cells are consistent with the eigenframework at $\nu=1/2$ and $\nu=3/2$ on at most four seeds, with medians that still rise with $n$. We do not claim a theorem in $d\ge 3$.

\begin{figure*}[t]
\centering
\includegraphics[width=0.95\textwidth]{figures/phase.pdf}
\caption{Noise-only risk of periodised Mat\'ern interpolants at random points on the torus, $\kappa=3$. Green cells are tempered (proved in $d=1$, $\nu=1/2$; numerical otherwise, and in $d=3$ only consistent with the eigenframework on few seeds). The red $d=1$, $\nu=3/2$ cell is a proved linear median law; the red $d=1$, $\nu=5/2$ cell is exact-risk numerics whose descriptive log-log slope on $n\in[50,400]$ is $1.35$. The amber $d=2$, $\nu=3/2$ cell is \ifdTwotheorem a proved two-sided logarithmic median law (\cref{thm:d2});\else a proved logarithmic lower bound with a conjectured upper bound;\fi{} the exact-risk cleanup of that cell is inconclusive under a pre-registered residual gate. Purple cells are unresolved or a constant-factor miss of the eigenframework. Sources: \cref{thm:twothirds,prop:laplace,thm:median,thm:levy,\ifdTwotheorem thm:d2\else thm:d2lower\fi} and \cref{sec:experiments,tab:d3}.}
\label{fig:phase}
\end{figure*}

\begin{table}[h]
\caption{Dimension $3$, periodised Mat\'ern, $\kappa=3$, random points on $\T^3$, Monte Carlo risk from $8000$ test points, versus the frozen eigenframework prediction. $R_{\mathrm{med}}$ is the ratio of the measured median to the prediction. At $n=4000$ one has $k=2$ seeds, so the mean and median coincide.}
\label{tab:d3}
\vskip 0.1in
\centering
\resizebox{\columnwidth}{!}{%
\begin{tabular}{lcccccc}
\toprule
$\nu$ & $n$ & $k$ & mean & median & pred & $R_{\mathrm{med}}$ \\
\midrule
$1/2$ & $1000$ & $4$ & $0.1711$ & $0.1702$ & $0.173$ & $0.984$ \\
$1/2$ & $2000$ & $4$ & $0.1980$ & $0.1995$ & $0.217$ & $0.919$ \\
$1/2$ & $4000$ & $2$ & $0.2261$ & $0.2261$ & $0.254$ & $0.890$ \\
$3/2$ & $1000$ & $4$ & $0.6780$ & $0.6713$ & $0.671$ & $1.000$ \\
$3/2$ & $2000$ & $4$ & $0.7695$ & $0.7734$ & $0.774$ & $0.999$ \\
$3/2$ & $4000$ & $2$ & $0.8223$ & $0.8223$ & $0.849$ & $0.969$ \\
$5/2$ & $1000$ & $4$ & $1.559$ & $1.562$ & $1.196$ & $1.306$ \\
$5/2$ & $2000$ & $4$ & $1.837$ & $1.852$ & $1.346$ & $1.376$ \\
$5/2$ & $4000$ & $2$ & $1.860$ & $1.860$ & $1.454$ & $1.279$ \\
\bottomrule
\end{tabular}}
\end{table}

\section{Conclusion}
\label{sec:conc}

In one dimension, the expected noise risk of the piecewise-linear interpolant is exactly $(2/3)\sigma^2$ for every design, and on grids the eigenframework prediction $\alpha-1$ does not track the aliasing integral $E(\alpha)\in(0,1]$. At finite range, Laplace interpolation has expected risk strictly below $2/3$, and approaches $2/3$ as gaps shrink. For periodised Mat\'ern $\nu=3/2$ and periodic cubic interpolants of noise at random points, the median risk grows linearly, and the normalised risk converges to an explicit L\'evy law. In two dimensions a logarithmic lower bound is proved\ifdTwotheorem\ and matched from above.\else; a matching upper bound remains a conjecture.\fi{}
Several questions are left open. The smoothness boundary between tempered and linearly growing medians in $d=1$, for $\nu\in(1/2,1)$, is not settled by the present numerics. Whether the $d=2$ upper bound holds, a sharp constant if a two-sided logarithm is proved, and the law in $d\ge 3$, are not claimed. The $2/3$ evaluation does not by itself answer footnote~19 of \citet{mallinar2022} in $d\ge 2$. The numerical diagram of \cref{fig:phase} is consistent with a tempered median in $d\ge 3$ at the smoothness we tested, but that is not a theorem.

\section*{AI Use Statement}
Generative AI models were used substantively in this work, in three ways. Derivation: the proofs were derived with large language models, working under the author's direction. Verification: each proof was then checked with a second, different model, and the author read and checked the proofs. Writing: the manuscript was drafted and polished with these models. The author chose the problem, set the research direction, and decided which results to include, and takes full responsibility for the correctness, originality, and integrity of the content.

\section*{Impact Statement}
This paper presents work whose goal is to advance the field of Machine Learning. There are many potential societal consequences of our work, none of which we feel must be specifically highlighted here.

\bibliography{references}
\bibliographystyle{icml2027}

\clearpage

----- MAIN TEXT ENDS -----
