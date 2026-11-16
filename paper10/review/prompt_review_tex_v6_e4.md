You are a hostile but fair ICML/COLT appendix referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers.

Review TWO pieces of TeX from a post-upgrade ICML 2027 draft:

(A) The closed-form identity E(4)=(56+3√3)/70 (Proposition 3.4 in the compiled paper). A previous wording typo ("two applications" of the recurrence produce S_4) has already been corrected to "one application". Check the algebra as written in the TeX. The recurrence is S_{s+2}=S_s''/(s(s+1)) starting from S_2=π^2/sin^2(π t).

(B) The TeX transcription of the d=2 proof (appendix file proof_d2.tex). Part I is the logarithmic lower bound (already a theorem). Part II is the matching upper bound, transcribed from a frozen markdown file PROOF_D2_UPPER_v6.md that received a clean dual confirmation (Opus max and Codex xhigh both PROVED / YES / CLEAN on the markdown). Your job is to check the TeX AS WRITTEN: faithfulness of the argument, any transcription errors (dropped factors, wrong exponents, undefined symbols, inconsistent inequalities, broken displays), and any mathematical gap that would make the compiled appendix incorrect even if the markdown was accepted. Do not pass an error just because "the markdown was confirmed".

The main-text theorem being supported (switch `\dTwotheoremtrue` ON) is the two-sided law
  c_κ log n ≤ Median(R_n) ≤ C_κ log n
for the periodised Matérn ν=3/2 interpolant of i.i.d. noise at i.i.d. uniform points on the 2-torus. The theorem statement from the main text is included first for reference.

Quote any failing or inconsistent step. Write ≤ 1800 words. Start with a 5-line executive summary. End with exactly:

PROP E4 (TEX): PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
D2 PART I TEX: same scale
D2 PART II TEX (v6 transcription): same scale
TRANSCRIPTION ERRORS: none / list
NOTATION: CLEAN / RESIDUAL COLLISIONS
OVERALL APPENDIX D+E4: YES / NO
MINIMAL FIXES: list only.

----- MAIN-TEXT THEOREM / PROP STATEMENTS -----

% --- d=2 section of main text ---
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


% --- Proposition E(4) statement ---
The evaluation of $E(2)$ is given in \cref{app:aliasing}. The same second-derivative recurrence also yields the closed form in \cref{prop:Efour}.

\begin{proposition}[A closed form at $\alpha=4$]
\label{prop:Efour}
With $E(\alpha)$ as in \cref{thm:aliasing},
\[
E(4)=\frac{56+3\sqrt{3}}{70}=\frac45+\frac{3\sqrt{3}}{70}.
\]
\end{proposition}

----- PROOF OF PROPOSITION E(4) (APPENDIX A) -----

\textbf{Proof of \cref{prop:Efour}.}
The second-derivative recurrence $S_{s+2}(t)=S_s''(t)/(s(s+1))$ follows from $\partial_a\zeta(s,a)=-s\,\zeta(s+1,a)$. Starting from $S_2(t)=\pi^2/\sin^2(\pi t)$ on $(0,1)$, one application gives the formula for $S_4$ already used above, and two further applications give
\[
S_8(t)=\pi^8\frac{p\bigl(\cos(2\pi t)\bigr)}{\sin^8(\pi t)},
\qquad
p(c)=\frac{136}{315}+\frac{33}{70}c+\frac{2}{21}c^2+\frac{1}{630}c^3.
\]
(The polynomial is the expansion of $S_8\sin^8(\pi t)/\pi^8$ in $c=\cos(2\pi t)$.) Therefore, on $(0,1)$,
\[
\frac{S_8(t)}{S_4(t)^2}
=\frac{9\,p\bigl(\cos(2\pi t)\bigr)}{\bigl(2+\cos(2\pi t)\bigr)^2}.
\]
The integrand extends continuously to the endpoints, with value $1$. Thus
\[
E(4)=\frac9\pi\int_0^\pi\frac{p(\cos\theta)}{(2+\cos\theta)^2}\,d\theta.
\]
Set $u=2+\cos\theta$ and expand $p(u-2)=Au^3+Bu^2+Cu+D$, which yields
\[
A=\frac1{630},\qquad
B=\frac3{35},\qquad
C=\frac{23}{210},\qquad
D=-\frac17,
\]
and
\[
\frac{p(\cos\theta)}{(2+\cos\theta)^2}
=Au+B+\frac{C}{u}+\frac{D}{u^2}.
\]
The standard integrals (for $a=2>1$)
\[
\int_0^\pi(2+\cos\theta)\,d\theta=2\pi,\qquad
\int_0^\pi 1\,d\theta=\pi,\qquad
\int_0^\pi\frac{d\theta}{2+\cos\theta}=\frac\pi{\sqrt3},\qquad
\int_0^\pi\frac{d\theta}{(2+\cos\theta)^2}=\frac{2\pi}{3\sqrt3}
\]
then give
\[
E(4)=9\Bigl(2A+B+\frac{C}{\sqrt3}+\frac{2D}{3\sqrt3}\Bigr)
=\frac45+\frac{3\sqrt3}{70}
=\frac{56+3\sqrt3}{70}.
\]
This completes the proof.




----- APPENDIX: proof_d2.tex (PARTS I AND II) -----
\textbf{Theorem.} Fix \(\kappa>0\). Let \(X_1,\dots,X_n\) be i.i.d.
uniform on \(\mathbb T^2=(\mathbb R/2\pi\mathbb Z)^2\), and let
\(y_1,\dots,y_n\) be i.i.d. \(\mathcal N(0,1)\), independent of the
\(X\)'s. Almost surely the points are distinct. Let \(f_n\) be the
ridgeless interpolant of \((X_i,y_i)\) for the periodised Mat\'ern kernel
with Fourier weights proportional to \((\kappa^2+|k|^2)^{-5/2}\), and
write \(R_n:=(2\pi)^{-2}\int_{\mathbb T^2}f_n^2\ge 0\). There exist
constants \(0<c_\kappa\le C_\kappa<\infty\) and an integer \(N_0\ge 2\),
depending only on \(\kappa\), such that for every \(n\ge N_0\), \[
\boxed{\,c_\kappa\log n\le\operatorname{Median}(R_n)\le C_\kappa\log n.}
\] The upper bound in fact holds for every \(n\ge 2\), with a possibly
larger constant.

The kernel may equivalently be written as the periodisation \[
K_\kappa(x)=\sum_{m\in\mathbb Z^2}(1+\kappa|x+2\pi m|)e^{-\kappa|x+2\pi m|}.
\] Its Euclidean Fourier transform is
\(6\pi\kappa^3(\kappa^2+|\xi|^2)^{-5/2}\), so the RKHS is a multiple of
\(H^{5/2}(\mathbb T^2)\). The argument works directly in this space; a
pure \(H^2\) thin-plate comparison is not used.

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}

\subsection{Part I. The lower bound}\label{part-i.-the-lower-bound}

Throughout this part, constants \(c,C,c_0,C_0,\dots>0\) depend at most
on \(\kappa\). Write \(d(\,\cdot\,,\,\cdot\,)\) for torus distance, and
for a measurable \(\Omega\subset\mathbb T^2\) define the intrinsic
Gagliardo--Slobodeckij seminorm \[
[D^2 u]_{H^{1/2}(\Omega)}^2
:=\sum_{|\alpha|=2}
\iint_{\Omega\times\Omega}
\frac{|D^\alpha u(x)-D^\alpha u(y)|^2}{d(x,y)^3}\,dx\,dy.
\]

\textbf{Lemma L1 (norm equivalence, disjoint superadditivity, and
separated subadditivity).} 1. \emph{Norm equivalence.} There exist
\(0<c_*\le C_*<\infty\), depending only on \(\kappa\), such that for all
\(u\in H^{5/2}(\mathbb T^2)\), \[
   c_*\bigl(\|u\|_{L^2(\mathbb T^2)}^2+[D^2 u]_{H^{1/2}(\mathbb T^2)}^2\bigr)
   \le \|u\|_{\mathcal H_\kappa}^2
   \le C_*\bigl(\|u\|_{L^2(\mathbb T^2)}^2+[D^2 u]_{H^{1/2}(\mathbb T^2)}^2\bigr).
   \] 2. \emph{Superadditivity.} For any pairwise disjoint open balls
\(B_1,\dots,B_M\subset\mathbb T^2\),
\(\sum_{m=1}^M [D^2 u]_{H^{1/2}(B_m)}^2\le [D^2 u]_{H^{1/2}(\mathbb T^2)}^2\).
3. \emph{Subadditivity for separated supports.} If
\(u=\sum_{m=1}^M u_m\) with \(u_m\in C_c^\infty\bigl(B(z_m,r_m)\bigr)\),
\(r_m\le\pi/4\), and the dilated balls \(B_m:=B(z_m,2r_m)\) are pairwise
disjoint, then
\(\|u\|_{L^2(\mathbb T^2)}^2=\sum_m\|u_m\|_{L^2(\mathbb T^2)}^2\) and \[
   [D^2 u]_{H^{1/2}(\mathbb T^2)}^2
   \le 73\sum_{m=1}^M [D^2 u_m]_{H^{1/2}(B_m)}^2.
   \]

\emph{Proof.} (1) By translation invariance on \(\mathbb T^2\), \[
[D^2 u]_{H^{1/2}(\mathbb T^2)}^2
=(2\pi)^2\sum_{k\in\mathbb Z^2}\Bigl(\sum_{|\alpha|=2}k^{2\alpha}\Bigr)|\hat u_k|^2
\int_{[-\pi,\pi)^2}\frac{4\sin^2(k\cdot z/2)}{|z|^3}\,dz.
\] For \(k\neq 0\), the substitution \(w=|k|z\) shows that the integral
lies between two positive multiples of \(|k|\), and
\(\tfrac12|k|^4\le\sum_{|\alpha|=2}k^{2\alpha}\le|k|^4\). Equivalence
with \(\sum_k(\kappa^2+|k|^2)^{5/2}|\hat u_k|^2\), hence with the RKHS
norm, follows. (2) The products \(B_m\times B_m\) are pairwise disjoint
subsets of \(\mathbb T^2\times\mathbb T^2\), and the integrand is
nonnegative. (3) Partition \(\mathbb T^2\) into \(B_1,\dots,B_M\) and
\(B_0:=\mathbb T^2\setminus\bigcup_m B_m\) (where \(u_0\equiv 0\)).
Since
\(\operatorname{supp}(D^\alpha u_m)\subset B(z_m,r_m)\subset B_m\),
splitting the domain of integration and using \(|A-B|^2\le 2A^2+2B^2\)
gives \[
[D^\alpha u]_{H^{1/2}(\mathbb T^2)}^2
\le\sum_m[D^\alpha u_m]_{H^{1/2}(B_m)}^2
+4\sum_m\int_{B(z_m,r_m)}|D^\alpha u_m(x)|^2
\Bigl(\int_{\mathbb T^2\setminus B_m}d(x,y)^{-3}\,dy\Bigr)dx.
\] For \(x\in B(z_m,r_m)\) and \(y\notin B(z_m,2r_m)\), one has
\(d(x,y)\ge r_m\), so the inner integral is at most
\(\int_{|w|\ge r_m}|w|^{-3}\,dw=2\pi/r_m\). On the annulus
\(A_m=B(z_m,2r_m)\setminus B(z_m,r_m)\) (area \(3\pi r_m^2\)),
\(D^\alpha u_m=0\) and \(d(x,y)\le 3r_m\), whence \[
[D^\alpha u_m]_{H^{1/2}(B_m)}^2
\ge\int_{B(z_m,r_m)}|D^\alpha u_m(x)|^2\Bigl(\int_{A_m}(3r_m)^{-3}\,dy\Bigr)dx
=\frac{\pi}{9r_m}\|D^\alpha u_m\|_{L^2(B(z_m,r_m))}^2.
\] Thus the off-diagonal term is at most \(4\cdot(2\pi/r_m)=8\pi/r_m\)
times \(\|D^\alpha u_m\|_2^2\), which is \(72\) times the local seminorm
because \(8\pi/r_m=72\cdot(\pi/(9r_m))\). Adding the diagonal term
produces the constant \(73\). \(\square\)

\textbf{Competitor construction.} Assume \(n\ge 64\) and set
\(\ell:=n^{-1/2}\le\pi/4\). Let \(h_{ab}:=d(X_a,X_b)\). Call an
unordered pair \(\{a,b\}\) \emph{5-isolated} if \(h_{ab}\le\ell/5\) and
every \(c\notin\{a,b\}\) satisfies
\(\min\bigl(d(X_c,X_a),d(X_c,X_b)\bigr)\ge 5h_{ab}\). For each
5-isolated pair, let \(m_{ab}\) be the geodesic midpoint of
\((X_a,X_b)\), let \(e_{ab}=(X_b-X_a)/h_{ab}\) in local flat coordinates
about \(m_{ab}\), and \[
R_{ab}:=\min\Bigl(\ell,\ \min_{c\notin\{a,b\}}\min\bigl(d(X_c,X_a),d(X_c,X_b)\bigr)\Bigr)\in[5h_{ab},\ell].
\] For every index \(i\) not belonging to any 5-isolated pair, let
\(r_i^{(1)}\) be the distance from \(X_i\) to its nearest neighbour,
\(r_i^{(2)}\) the distance to its second-nearest neighbour, and
\(R_i:=\min(r_i^{(1)},\ell)\). If \(i\) is not in a 5-isolated pair and
\(r_i^{(1)}\le\ell/5\), writing \(b\) for the nearest neighbour, failure
of 5-isolation supplies some \(c\notin\{i,b\}\) with
\(\min\bigl(d(X_c,X_i),d(X_c,X_b)\bigr)<5h_{ib}\), hence
\(d(X_c,X_i)<6h_{ib}\), i.e.~\(r_i^{(2)}<6r_i^{(1)}\).

Fix \(\phi\in C_c^\infty(B(0,1))\) with \(\phi\equiv 1\) on \(B(0,3/5)\)
and \(0\le\phi\le 1\). For each 5-isolated pair, with
\(r_{ab}:=\tfrac16 R_{ab}\), set \[
g_{\{a,b\}}(x)
:=\Bigl(\frac{y_a+y_b}{2}+\frac{y_b-y_a}{h_{ab}}(x-m_{ab})\cdot e_{ab}\Bigr)\phi\Bigl(\frac{x-m_{ab}}{r_{ab}}\Bigr).
\] For each remaining singleton \(i\), with \(r_i:=\tfrac16 R_i\), set
\(g_i(x):=y_i\,\phi\bigl((x-X_i)/r_i\bigr)\).

\textbf{Lemma L2 (competitor energy bound).} Let
\(g:=\sum_{\{a,b\}\ \mathrm{5-isol.}}g_{\{a,b\}}+\sum_{i\ \mathrm{sing.}}g_i\).
Then \(g(X_j)=y_j\) for all \(j\), the dilated balls \(B(\cdot,2r)\) are
pairwise disjoint, and, for \(\delta=\tfrac12\) and
\(h_{\min}:=\min_{i<j}d(X_i,X_j)\), \[
\mathbb P\bigl(h_{\min}<\delta/n\bigr)\le\frac{\delta^2}{8\pi}<0.01,
\qquad
\mathbb E\bigl[\|f_n\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge\delta/n\}}\bigr]
\le\mathbb E\bigl[\|g\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge\delta/n\}}\bigr]
\le C_{\mathrm{comp}}n^{5/2}\log n.
\] Moreover, writing \(\psi_i\) for the
minimal-\(\|\cdot\|_{\mathcal H_\kappa}\) Lagrange function at \(X_i\),
\[
\|\psi_i\|_{\mathcal H_\kappa}^2
\le C
\begin{cases}
R_{ib}^{-3}+h_{ib}^{-2}R_{ib}^{-1}\le\tfrac{26}{25}h_{ib}^{-2}R_{ib}^{-1}
& \text{if }\{i,b\}\text{ is 5-isolated},\\
R_i^{-3} & \text{otherwise.}
\end{cases}
\]

\emph{Proof.} Disjointness of the dilated balls \(B(\cdot,R/3)\) holds
deterministically. 1. Two singletons \(i\neq j\):
\(d(X_i,X_j)\ge\max(R_i,R_j)>\tfrac13(R_i+R_j)\). 2. Two distinct
5-isolated pairs \(\{a,b\}\neq\{c,d\}\) are vertex-disjoint (if they
shared a vertex, then \(h_{ab}\ge 5h_{cd}\) and \(h_{cd}\ge 5h_{ab}\),
which is impossible); hence
\(d(m_{ab},m_{cd})\ge\max(R_{ab},R_{cd})-(h_{ab}+h_{cd})/2\ge\tfrac45\max(R_{ab},R_{cd})>\tfrac13(R_{ab}+R_{cd})\).
3. A singleton \(i\) and a 5-isolated pair \(\{a,b\}\):
\(d(X_i,X_a)\ge\max(R_i,R_{ab})\), so
\(d(X_i,m_{ab})\ge\max(R_i,R_{ab})-\tfrac1{10}R_{ab}\ge\tfrac9{10}\max(R_i,R_{ab})>\tfrac13(R_i+R_{ab})\).

Since \(d(X_a,m_{ab})=h_{ab}/2\le R_{ab}/10=\tfrac35 r_{ab}\) and
\(\phi\equiv 1\) on \(B(0,3/5)\), the corresponding piece equals the
prescribed value at \(X_a\) and \(X_b\). Every other piece vanishes at
those points because the dilated balls are pairwise disjoint and each
cutoff is supported in its own ball of radius \(r\). Thus \(g(X_j)=y_j\)
for all \(j\). Scaling to \(B(0,1)\) (using
\([D^2(u(\cdot/r))]_{H^{1/2}}^2=r^{-3}[D^2 u]_{H^{1/2}}^2\) and
\(r\le\ell\le 1\)) gives \[
\|g_i\|_{L^2}^2+[D^2 g_i]_{H^{1/2}(B(X_i,2r_i))}^2\le C y_i^2 R_i^{-3},
\] \[
\|g_{\{a,b\}}\|_{L^2}^2+[D^2 g_{\{a,b\}}]_{H^{1/2}(B(m_{ab},2r_{ab}))}^2
\le C\Bigl(\frac{y_a^2+y_b^2}{R_{ab}^3}+\frac{(y_b-y_a)^2}{h_{ab}^2 R_{ab}}\Bigr)
\le C'\frac{y_a^2+y_b^2+(y_b-y_a)^2}{h_{ab}^2 R_{ab}},
\] where the last step uses \(R_{ab}\ge 5h_{ab}\). Setting
\(y_j=\delta_{ij}\) gives the stated bounds on
\(\|\psi_i\|_{\mathcal H_\kappa}^2\).

For the global expectation on \(\{h_{\min}\ge\delta/n\}\): since \(f_n\)
is the minimum-norm interpolant of the same data,
\(\|f_n\|_{\mathcal H_\kappa}^2\le\|g\|_{\mathcal H_\kappa}^2\). Lemma
L1 then yields
\(\|g\|_{\mathcal H_\kappa}^2\le C_\kappa\bigl(\|g\|_{L^2}^2+73\sum_{\mathrm{terms}}[D^2 g_{\mathrm{term}}]_{H^{1/2}}^2\bigr)\).
Taking the Gaussian expectation in the labels first: - Singletons with
\(R_i=\ell\), i.e.~\(r_i^{(1)}\ge\ell\), contribute at most
\(C n\ell^{-3}=C n^{5/2}\). - Singletons with \(\ell/5<r_i^{(1)}<\ell\)
have \(R_i=r_i^{(1)}>\ell/5\), hence \(R_i^{-3}\le 125\ell^{-3}\). There
are at most \(n\) such points, so they contribute at most
\(C n\cdot 125\ell^{-3}=O(n^{5/2})\) in expectation. - Singletons with
\(r_i^{(1)}\le\ell/5\) (hence \(r_i^{(2)}<6r_i^{(1)}\)) are bounded by
summing, over ordered triples \((i,b,c)\) of distinct indices, the
indicator \(\{d(X_b,X_i)\le\ell/5,\ d(X_c,X_i)<6d(X_b,X_i)\}\) times
\(d(X_b,X_i)^{-3}\). The expectation of this sum is at most \[
  n^3\int_0^{\ell/5}r^{-3}\frac{2\pi r\,dr}{4\pi^2}\frac{\pi(6r)^2}{4\pi^2}
  =\frac{9n^3}{2\pi^2}\cdot\frac{\ell}{5}=O(n^{5/2}).
  \] - 5-isolated pairs are bounded by summing over unordered pairs with
\(h_{ab}\in[\delta/n,\ell/5]\). Conditioning on \(X_a,X_b\) with
\(h=h_{ab}\), write \(D\) for the distance from the pair to the nearest
third sample point (the nearest-neighbour distance to either endpoint)
and extend the formula \(R=\min(\ell,D)\) to every pair. The union of
two radius-\(r\) disks has perimeter at most \(4\pi r\), hence area
derivative at most \(4\pi r\), so the density of \(D\) is at most
\(nr/\pi\). Consequently, without an exponential survival factor,
\(\mathbb E[R^{-1}\mathbf 1_{\{R\ge 5h\}}\mid X_a,X_b]\le \ell^{-1}+(n/\pi)\int_{5h}^{\ell}\,dr=O(\sqrt n)\).
Dropping any remaining isolation restrictions only enlarges the
expectation. Integrating over \(h\in[\delta/n,\ell/5]\) gives \[
  \binom n2\int_{\delta/n}^{\ell/5}\frac{O(\sqrt n)}{h^2}\frac{2\pi h\,dh}{4\pi^2}
  \le C n^{5/2}\int_{\delta/n}^{\ell/5}\frac{dh}{h}
  \le C'n^{5/2}\log n.
  \] Finally,
\(\mathbb P(h_{\min}<\delta/n)\le\binom n2\cdot\pi(\delta/n)^2/(4\pi^2)\le\delta^2/(8\pi)<0.01\)
for \(\delta=1/2\). \(\square\)

\textbf{Lemma L3 (local Gagliardo--Nirenberg inequality on a ball).}
There is a universal constant \(C_{\mathrm{GN}}<\infty\) such that for
any \(R\in(0,\pi/4)\), any \(f\in H^{5/2}(B(z_0,R))\), and any two
points \(X_a,X_b\in B(z_0,R/2)\) with \(h=d(X_a,X_b)>0\) and
\(\Delta y=f(X_b)-f(X_a)\), \[
\frac{|\Delta y|}{h}
\le C_{\mathrm{GN}}\|f\|_{L^2(B(z_0,R))}^{1/5}
\Bigl(R^{-5/2}\|f\|_{L^2(B(z_0,R))}+[D^2 f]_{H^{1/2}(B(z_0,R))}\Bigr)^{4/5}.
\]

\emph{Proof.} Rescale \(\tilde f(z):=f(z_0+Rz)\) on \(B(0,1)\). Let
\(E:H^{5/2}(B(0,1))\to H^{5/2}(\mathbb R^2)\) be a Stein /
higher-order-reflection extension, bounded on the intrinsic Sobolev
space \(H^{5/2}(B(0,1))\). The full \(H^{5/2}\) norm on the disk is
equivalent to
\(\|\tilde f\|_{L^2(B(0,1))}+[D^2\tilde f]_{H^{1/2}(B(0,1))}\): if the
Gagliardo seminorm of \(D^2\tilde f\) vanishes then \(D^2\tilde f\) is
constant, hence \(\tilde f\) is quadratic, and a compactness / quotient
argument on the orthogonal complement of the quadratics gives the
estimate. Thus
\(\|E\tilde f\|_{L^2(\mathbb R^2)}\le C_E\|\tilde f\|_{L^2(B(0,1))}\)
and
\(\|E\tilde f\|_{\dot H^{5/2}(\mathbb R^2)}\le C_E\bigl(\|\tilde f\|_{L^2(B(0,1))}+[D^2\tilde f]_{H^{1/2}(B(0,1))}\bigr)\).
For any \(g\in H^{5/2}(\mathbb R^2)\) and \(\Lambda_0>0\),
Cauchy--Schwarz in Fourier space gives \[
\|\nabla g\|_{L^\infty(\mathbb R^2)}
\le\frac1{(2\pi)^2}\int_{\mathbb R^2}|\xi||\hat g(\xi)|\,d\xi
\le\bigl(\|g\|_{L^2}^2\Lambda_0^5+\|g\|_{\dot H^{5/2}}^2\bigr)^{1/2}
\Bigl(\frac1{(2\pi)^2}\int_{\mathbb R^2}\frac{|\xi|^2}{\Lambda_0^5+|\xi|^5}\,d\xi\Bigr)^{1/2}.
\] The radial integral equals \(C_1\Lambda_0^{-1}\). Choosing
\(\Lambda_0=(\|g\|_{\dot H^{5/2}}/\|g\|_{L^2})^{2/5}\) yields
\(\|\nabla g\|_{L^\infty}\le C_2\|g\|_{L^2}^{1/5}\|g\|_{\dot H^{5/2}}^{4/5}\).
By the mean value theorem on the segment
\([X_a,X_b]\subset B(z_0,R/2)\), \[
R\frac{|\Delta y|}{h}\le\|\nabla\tilde f\|_{L^\infty(B(0,1/2))}\le\|\nabla(E\tilde f)\|_{L^\infty(\mathbb R^2)}.
\] Substituting
\(\|\tilde f\|_{L^2(B(0,1))}=R^{-1}\|f\|_{L^2(B(z_0,R))}\) and
\([D^2\tilde f]_{H^{1/2}(B(0,1))}=R^{3/2}[D^2 f]_{H^{1/2}(B(z_0,R))}\)
cancels the exterior powers of \(R\) and yields the claim. \(\square\)

\emph{Proof of the lower bound.} Let \(m_n:=2\lfloor\sqrt n/2\rfloor\)
and partition \(\mathbb T^2\) into \(m_n^2\) squares of side
\(s_n=2\pi/m_n\asymp n^{-1/2}\). Retain the checkerboard subgrid of
\(K_n=(m_n/2)^2\) squares \(Q_\alpha\) with even row and column indices.
For each \(\alpha\), let \(z_\alpha\) be the centre of \(Q_\alpha\), let
\(Q_\alpha^{\mathrm{in}}\) be the concentric square of side \(s_n/2\),
and set \(B_\alpha:=B(z_\alpha,R)\) with \(R:=\tfrac34 s_n\). Distinct
checkerboard centres are separated by at least \(2s_n>2R\), so the balls
\(\{B_\alpha\}\) are pairwise disjoint, and
\(Q_\alpha^{\mathrm{in}}\subset B(z_\alpha,s_n/(2\sqrt 2))\subset B(z_\alpha,R/2)\)
because \(1/(2\sqrt 2)<3/8\).

The area of \(B_\alpha\) is \(\pi R^2=\pi(9/16)s_n^2\). The
corresponding area fraction on the torus (which has area \(4\pi^2\)) is
therefore \[
p_\alpha:=\frac{|B_\alpha|}{4\pi^2}=\frac{9s_n^2}{64\pi}\asymp\frac1n.
\] In particular \(p_\alpha\sim 9\pi/(16n)\), so
\((1-p_\alpha)^{n-2}\to e^{-9\pi/16}>0\).

Define the event \(A_\alpha\) that \(Q_\alpha^{\mathrm{in}}\) contains a
pair \((X_{a_\alpha},X_{b_\alpha})\) with
\(h_\alpha:=d(X_{a_\alpha},X_{b_\alpha})\in[1/n,s_n/8]\) while
\(B_\alpha\) contains no other sample points, and set \[
W_\alpha:=\frac{(y_{b_\alpha}-y_{a_\alpha})^2}{(n h_\alpha)^2}\mathbf 1_{A_\alpha},
\qquad
S:=\sum_{\alpha=1}^{K_n}W_\alpha.
\] Conditioned on the design, the marks
\(\Delta y_\alpha=y_{b_\alpha}-y_{a_\alpha}\) on active cells are
independent \(N(0,2)\). Integrating over \(X_{a_\alpha}\) in the
concentric inner square of side \(s_n/4\) (so that
\(B(X_{a_\alpha},s_n/8)\subset Q_\alpha^{\mathrm{in}}\)) and over
\(X_{b_\alpha}\) in the annulus \(h\in[1/n,s_n/8]\), \[
\mathbb E[W_\alpha]
\ge\binom n2(1-p_\alpha)^{n-2}\cdot\frac{s_n^2/16}{4\pi^2}
\int_{1/n}^{s_n/8}\frac{2}{n^2 h^2}\frac{2\pi h\,dh}{4\pi^2}
\ge\frac{c_0}{n}\log n,
\] hence \(\mathbb E[S]\ge c_1\log n\). The implied constant is uniform
for all large \(n\): \((1-p_\alpha)^{n-2}\to e^{-9\pi/16}>0\),
\(K_n=(m_n/2)^2\ge 9n/64\), and
\(\log(ns_n/8)\ge\tfrac12\log n-\log(4/\pi)\). For the second moment,
\(\mathbb E[W_\alpha^2]\le\binom n2\cdot 12\cdot(s_n^2/(4\cdot 4\pi^2))\int_{1/n}^{s_n/8}(2\pi h\,dh)/(4\pi^2 n^4 h^4)=O(1/n)\),
using that in this upper bound \(X_{a_\alpha}\) may range over the full
inner square of area \(s_n^2/4\), so
\(\sum_\alpha\mathbb E[W_\alpha^2]=O(1)\). For \(\alpha\neq\beta\), the
balls are disjoint and \(1-p_\alpha-p_\beta\le(1-p_\alpha)(1-p_\beta)\),
whence \[
\frac{\binom{n}{2,2,n-4}(1-p_\alpha-p_\beta)^{n-4}}{\binom n2^2(1-p_\alpha)^{n-2}(1-p_\beta)^{n-2}}
\le\frac1{(1-p_\alpha)^2(1-p_\beta)^2}=1+O(1/n),
\] so
\(\operatorname{Cov}(W_\alpha,W_\beta)\le O(1/n)\,\mathbb E[W_\alpha]\mathbb E[W_\beta]\).
Thus
\(\operatorname{Var}(S)\le O(1)+O(1/n)(\mathbb E[S])^2=o((\mathbb E[S])^2)\).
Chebyshev's inequality yields
\(\mathbb P(S\ge\tfrac12 c_1\log n)\to 1\).

Combine Lemma L2, via Markov's inequality on
\(\|f_n\|_{\mathcal H_\kappa}^2\mathbf 1_{\{h_{\min}\ge 1/(2n)\}}\),
with the event \(S\ge\tfrac12 c_1\log n\): for a sufficiently large
constant \(C_{\mathrm{hi}}\), the intersection \[
\Omega_n:=\bigl\{S\ge\tfrac{c_1}{2}\log n\bigr\}
\cap\bigl\{\|f_n\|_{\mathcal H_\kappa}^2\le C_{\mathrm{hi}}n^{5/2}\log n\bigr\}
\] satisfies \(\mathbb P(\Omega_n)>1/2\) for all large \(n\).
Concretely, the choice \(C_{\mathrm{hi}}=10\,C_{\mathrm{comp}}\) makes
the Markov failure probability at most \(0.01+1/10=0.11\); the Chebyshev
tail on \(S\) is \(o(1)\). Probability strictly larger than \(1/2\) is
all that the median comparison requires. On \(\Omega_n\), let
\(\mathcal A\) be the set of active cells and split
\(\mathcal A=\mathcal A_{\mathrm{good}}\cup\mathcal A_{\mathrm{bad}}\),
where \(\alpha\in\mathcal A_{\mathrm{good}}\) if and only if
\(\|f_n\|_{L^2(B_\alpha)}^2>\varepsilon W_\alpha\), with
\(\varepsilon>0\) small, to be chosen. Write
\(A=\|f_n\|_{L^2(B_\alpha)}\), \(T=[D^2 f_n]_{H^{1/2}(B_\alpha)}\), and
\(q=|\Delta y_\alpha|/h_\alpha\). Concavity
\((a+b)^{4/5}\le a^{4/5}+b^{4/5}\) in Lemma L3 gives \[
q\le C_{\mathrm{GN}}R^{-2}A+C_{\mathrm{GN}}A^{1/5}T^{4/5}.
\] On a bad cell, \(A\le\sqrt\varepsilon\,q/n\), so the first term is at
most \(C_{\mathrm{GN}}\varepsilon^{1/2}q/(nR^2)\). Because
\(nR^2=(9\pi^2/4)\,n/m_n^2\ge 9\pi^2/4\), the single \(n\)-independent
threshold \(\varepsilon<(2C_{\mathrm{GN}})^{-2}(9\pi^2/4)^2\) absorbs
that term and yields \[
q^{5/2}\le(2C_{\mathrm{GN}})^{5/2}A^{1/2}T^2,
\] hence
\([D^2 f_n]_{H^{1/2}(B_\alpha)}^2\ge(c_2/\varepsilon^{1/4})n^{5/2}W_\alpha\).
(Choose \(C_{\mathrm{hi}}\) first, then \(\varepsilon\); there is no
circularity.) Summing over bad cells and applying Lemma L1(1)--(2), \[
\frac{c_2}{\varepsilon^{1/4}}n^{5/2}\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}W_\alpha
\le\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}[D^2 f_n]_{H^{1/2}(B_\alpha)}^2
\le[D^2 f_n]_{H^{1/2}(\mathbb T^2)}^2
\le c_*^{-1}C_{\mathrm{hi}}n^{5/2}\log n.
\] Choosing \(\varepsilon>0\) small enough that
\(c_2^{-1}c_*^{-1}C_{\mathrm{hi}}\varepsilon^{1/4}\le c_1/4\) forces
\(\sum_{\alpha\in\mathcal A_{\mathrm{bad}}}W_\alpha\le(c_1/4)\log n\),
hence
\(\sum_{\alpha\in\mathcal A_{\mathrm{good}}}W_\alpha\ge(c_1/4)\log n\).
By disjointness of the balls, \[
R_n
\ge\frac1{(2\pi)^2}\sum_{\alpha\in\mathcal A_{\mathrm{good}}}\|f_n\|_{L^2(B_\alpha)}^2
\ge\frac{\varepsilon c_1}{16\pi^2}\log n
\] on \(\Omega_n\), so
\(\operatorname{Median}(R_n)\ge(\varepsilon c_1/(16\pi^2))\log n\).
\(\square\)

\begin{center}\rule{0.5\linewidth}{0.5pt}\end{center}


\subsection{Part II. An \(H^{5/2}\) energy identity and the matching upper bound}
\label{app:d2-upper}

The notation in this part is as follows. The risk is \(R_n\). The operator \(A=\kappa^2-\Delta\) is the shifted Laplacian (\(\Delta\) is used only in this operator sense). The energy is \(\mathcal E\), the associated bilinear form is \(\mathcal B\), and the kernel weight is \(W_\kappa\). Energy factors are written \(\mathcal E(u)^{1/2}\) and \(\mathcal E(u)\); there is no bare symbol \(H\) for either quantity. Sobolev spaces remain \(H^s\). The diameter of \(\mathbb T^2\) is \(D_{\mathbb T}=\pi\sqrt2\), distinct from the derivatives \(D^m\). Dyadic radii are \(\rho_k=2^k L\) and dyadic annuli are \(\mathcal A_j\); there is no bare-radius shorthand \(\rho=\rho_k\). The unisolvence radius in the proof of (3) is \(\rho_\star\). The grid fill constant in (5) is \(a_{\mathrm{fill}}\); the covering constant in (3) is \(a_{\mathrm{cov}}\), chosen so that \(a_{\mathrm{cov}}>1/\rho_\star\). The enlargement constant in (7) is \(b_\star\); the letters \(b\) and \(b'\) are reserved for the nearest- and second-nearest-neighbour indices, and \(c\) is reserved for generic positive constants (and for \(c_0\), \(c_\kappa\)). Isolation radii are \(t_i\) and \(t_{ib}\). The distance from \(X_i\) to the nearest sample other than \(X_b\) is \(s_{ib}\); when \(b\) is the nearest neighbour of \(X_i\), one has \(s_{ib}=d_i\). Cutoff commutators are \(\Xi_t\), Lagrange functions are \(\psi_i\), the image \(Au\) is written \(w=Au\), and \(p_t\) is the torus heat kernel. In the proof of (3), \(\ell_Q:=a_{\mathrm{cov}}h\) is the side length of a covering square \(Q\), \(x_Q\) is its lower-left corner, and \(\tilde v(x):=v(x_Q+\ell_Q x)\) is defined on \([0,1]^2\) before the unit-square estimates. The integer nodes of the unisolvent array are \(\theta_\ell\).

Equation numbers (1)--(35) are internal to this part. The argument uses a squared cutoff identity (15); it does not use an absolute-value cutoff of the form \(\int W_\kappa(x-y)|\eta(x)^2-\eta(y)^2|\,dy\).

\textbf{Proof of the upper bound.} All spatial norms in this part use unnormalised Lebesgue measure; the factor \((2\pi)^{-2}\) is absorbed into constants. The conclusion of this part is \(\operatorname{Median}(R_n)\le C_\kappa\log n\) for every \(n\ge 2\). Write
\[
A=\kappa^2-\Delta,\qquad
\mathcal E(u)=\|A^{5/4}u\|_2^2,
\qquad
\mathcal B(v,w)=\langle v,A^{1/2}w\rangle.
\]
Thus
\[
\mathcal E(u)=\mathcal B(Au,Au).
\]
The given RKHS norm is a constant multiple of \(\mathcal E^{1/2}\), so its minimum-norm interpolants are exactly the minimisers of \(\mathcal E\).

Let \(d\) denote torus distance and \(D_{\mathbb T}=\pi\sqrt2\) its diameter. Constants below may depend on \(\kappa\) and on fixed cutoffs, but not on \(n\) or the point configuration.

We first establish the analytic and geometric estimates used in the proof.

\textbf{The fractional energy and a local zeros estimate.} The heat-kernel representation gives
\[
\mathcal B(v,w)
=\kappa\int vw+
\frac12\iint W_\kappa(x-y)(v(x)-v(y))(w(x)-w(y))\,dx\,dy,
\tag{1}
\]
where
\[
W_\kappa(z)=\frac1{2\sqrt\pi}
\int_0^\infty e^{-\kappa^2t}p_t(z)t^{-3/2}\,dt
\]
and \(p_t\) is the torus heat kernel. In particular, \(W_\kappa\ge0\), and
\[
|\partial^\alpha W_\kappa(z)|
\le C_\kappa d(z,0)^{-3-|\alpha|},
\qquad |\alpha|\le2,\quad z\ne0.
\tag{2}
\]
These bounds follow by differentiating the periodised Gaussian heat kernel and integrating in \(t\). Formula (1) follows from
\[
\sqrt{\kappa^2+\lambda}-\kappa
=\frac1{2\sqrt\pi}\int_0^\infty
e^{-\kappa^2t}(1-e^{-\lambda t})t^{-3/2}\,dt.
\]
Also, \(\mathcal B(v,v)^{1/2}\) is equivalent to \(\|v\|_{H^{1/2}}\).

For an open set \(U\subset\mathbb T^2\), define the Gagliardo-type seminorm by
\[
[D^2v]_{H^{1/2}(U)}^2
:=\sum_{|\alpha|=2}
\iint_{U\times U}
\frac{|\partial^\alpha v(x)-\partial^\alpha v(y)|^2}{d(x,y)^3}\,dx\,dy,
\]
using the torus distance \(d\). On any subset of an injectivity-radius chart whose pairwise displacements realise the torus distance (in particular, on all sufficiently small squares used in the proof of (3)), this agrees with the Euclidean Gagliardo seminorm. Two points in a large chart may have a shorter periodic displacement, so the identification is not claimed for arbitrary chart subsets.

We use the following local sampling inequality. There are fixed constants \(c_0,C,h_0>0\) with this property: if \(v\in H^{5/2}\) vanishes on a set that is \(h\)-dense in a \(c_0h\)-neighbourhood of a region \(V\), and \(h<h_0\), then
\[
\|D^m v\|_{L^2(V)}^2
\le C h^{5-2m}[D^2v]_{H^{1/2}(V_{c_0h})}^2,
\qquad m=0,1,2.
\tag{3}
\]

\emph{Proof of (3).} The unisolvent array and the radius \(\rho_\star\) are fixed first, on the unit square, independently of the cover. Take a \(P_2\)-unisolvent array \(\xi_1,\dots,\xi_6\) in the central half \([1/4,3/4]^2\) of the unit square, given explicitly by the translate-dilate \(\xi_\ell=\bigl(\tfrac14,\tfrac14\bigr)+\tfrac14 \theta_\ell\) of the integer nodes \(\theta_\ell\in\bigl\{(0,0),\ (1,0),\ (2,0),\ (0,1),\ (1,1),\ (0,2)\bigr\}\). The minimum separation of these six nodes is \(1/4\), so half that separation is \(1/8\). By continuity of the Vandermonde determinant there is \(\rho_\star>0\) such that any \(\xi'_\ell\in B(\xi_\ell,\rho_\star)\) remains unisolvent with Lebesgue constant at most a fixed \(\Lambda\). Shrink this \(\rho_\star\) if needed so that it is also strictly smaller than \(1/8\), so the open balls \(B(\xi_\ell,\rho_\star)\) are pairwise disjoint and the selected zeros will be distinct.

Then choose \(a_{\mathrm{cov}}>1/\rho_\star\). Since \(\rho_\star<1/8\), this already yields \(a_{\mathrm{cov}}>8>4\), which is more than enough for the central-half placement to keep the selected zeros inside the unit square. Set \(c_0:=2a_{\mathrm{cov}}\), then choose \(h_0\) small enough that each square of side \(a_{\mathrm{cov}}h\) with \(h<h_0\) lies in a Euclidean chart of injectivity-radius size whose pairwise displacements realise torus distance (only a local chart per square is required, not one chart for all of \(V\)). Cover \(V\) by axis-parallel squares \(Q\) of side \(a_{\mathrm{cov}}h\), with bounded overlap, and work on \(Q\) itself (no enlargement). The containment actually used is \(Q\subset V_{c_0h}\), which holds with this \(c_0\) because the diagonal of \(Q\) is at most \(\sqrt2\,a_{\mathrm{cov}}h\le c_0h\).

Let \(\ell_Q:=a_{\mathrm{cov}}h\) be the side length of \(Q\), let \(x_Q\) be the lower-left corner of \(Q\), and define the rescaled function \(\tilde v(x):=v(x_Q+\ell_Q x)\) on the unit square \([0,1]^2\). All Sobolev and Gagliardo estimates below are applied to \(\tilde v\) on the unit square. On the unit square, the fractional Poincaré inequality for the Gagliardo seminorm of \(D^2\tilde v\), followed by ordinary Poincaré inequalities up to order two, produces a quadratic polynomial \(P\) such that \(\|\tilde v-P\|_{H^{5/2}}\) is bounded by \([D^2\tilde v]_{H^{1/2}}\) with a scale-free constant; Sobolev embedding \(H^{5/2}\hookrightarrow C^{1}\) likewise bounds \(\|\tilde v-P\|_{L^\infty}\). Density of the zero set of \(v\) in the \(c_0h\)-neighbourhood of \(V\), together with \(1/a_{\mathrm{cov}}<\rho_\star\), supplies a zero of \(\tilde v\) in each open ball \(B(\xi_\ell,\rho_\star)\). These zeros lie in \([1/8,7/8]^2\subset(0,1)^2\) and are distinct. Thus \(\|P\|_{L^\infty([0,1]^2)}\) is bounded by the values of \(\tilde v-P\) at those zeros, where \(\tilde v=0\). Finite-dimensional norm equivalence on \(\mathcal P_2\), the uniform Lebesgue constant \(\Lambda\), and the triangle inequality then give
\[
\|D^m\tilde v\|_{L^2([0,1]^2)}\le C[D^2\tilde v]_{H^{1/2}([0,1]^2)},
\qquad m=0,1,2.
\]
Scaling back, \([D^2\tilde v]^2=\ell_Q^3[D^2v]^2\) and \(\|D^m\tilde v\|^2=\ell_Q^{2m-2}\|D^mv\|^2\) give precisely \(\|D^mv\|_{L^2(Q)}^2\le C h^{5-2m}[D^2v]_{H^{1/2}(Q)}^2\). Summing over the cover, using bounded overlap of the double integrals, proves (3). The argument does not require a minimal separation of the original zero set. The remaining constants are then chosen in the acyclic order \(\rho_\star\to a_{\mathrm{cov}}\to(c_0,h_0)\to\varepsilon\to b_\star\to K_0\).

The global \(H^{5/2}\) norm is equivalent to \(\mathcal E^{1/2}\), and
\[
[D^2v]_{H^{1/2}(U)}^2\le C_\kappa\mathcal E(v).
\tag{4}
\]
The comparison uses the pointwise lower bound \(W_\kappa(z)\ge c\,d(z,0)^{-3}\) on \(d(z,0)\le D_{\mathbb T}\), which follows from the heat-kernel representation \(p_t\ge(4\pi t)^{-1}e^{-d(z,0)^2/4t}\) or from a Fourier comparison.

\textbf{A random local fill parameter.} Put
\[
L=n^{-1/2},\qquad \rho_k=2^kL,\quad k\ge0.
\]
Suppose \(z\) is fixed and \(Z\) consists of \(N\ge n/2\) independent uniform points. There is an integer-valued \(M=M(z,Z)\ge1\) such that, simultaneously for every \(k\ge0\),
\[
\sup_{x\in B(z,8\rho_k)}d(x,Z)
\le a_{\mathrm{fill}}L\sqrt{k+M},
\tag{5}
\]
where \(a_{\mathrm{fill}}\) is a fixed constant, and
\[
\mathbb P(M>m)\le C e^{-cm}.
\tag{6}
\]
Consequently every fixed moment of \(M\) is bounded uniformly in \(n,z,N\).

To prove this, take a torus grid of mesh comparable to \(L\). At most \(C4^k\) grid points lie within distance \(L\) of \(B(z,8\rho_k)\). If the fill distance there exceeds
\[
h=a_{\mathrm{fill}}L\sqrt{k+m},
\]
then, for \(a_{\mathrm{fill}}\) sufficiently large, one of those grid points has an empty ball of radius \(h/2\). Unless \(h\) already exceeds the torus diameter \(D_{\mathbb T}\), that ball has area at least \(ch^2\); hence its probability of being empty is at most
\[
e^{-cNh^2}\le e^{-c a_{\mathrm{fill}}^2(k+m)}.
\]
A union bound over the grid and then over \(k\) proves (6) when \(a_{\mathrm{fill}}\) is chosen sufficiently large. Define \(M\) as the least integer for which (5) holds.

The same moment bounds hold conditionally on any excluded sample points: the retained points remain independent and uniform. We will use this after excluding at most three indices, with \(n\ge6\).

Fix a constant \(b_\star\ge a_{\mathrm{fill}}\). (Enlarging \(b_\star\) enlarges the neighbourhoods of the annuli \(\mathcal A_k\), so it is not by taking \(b_\star\) large that those neighbourhoods are forced inside the region where (5) supplies zeros; that containment is (9), obtained by choosing \(K_0\) after \(b_\star\), \(c_0\), and \(\varepsilon\).) Write
\[
r_k=b_\star L\sqrt{k+M}.
\tag{7}
\]
The letter \(a_{\mathrm{fill}}\) is the grid constant in (5); it is not the covering constant \(a_{\mathrm{cov}}\) in the proof of (3). The later competitor radius \(t_i=\min(L,d_i/2)\) in (27) is likewise not the dyadic radius \(\rho_k\).

\textbf{Localization lemma.} Let \(u=\psi_i\) be the Lagrange function at \(z=X_i\). Let \(Z\) be any subset of the other interpolation points satisfying (5). Then
\[
\boxed{\quad
\|u\|_2^2\le C_\kappa L^5M^3\mathcal E(u).
\quad}
\tag{8}
\]

We prove this completely, including the core interaction and the exterior Hessian estimate.

Define the dyadic annulus and its sampling neighbourhood by
\[
\mathcal A_j=\{\rho_j\le d(x,z)<2\rho_j\},
\qquad
U_j=\{\rho_j/2<d(x,z)<3\rho_j\}.
\]
Choose
\[
K=\left\lceil2\log_2(2+M)\right\rceil+K_0,
\]
where the fixed \(K_0\) is sufficiently large that
\[
r_j\le\varepsilon \rho_j\qquad(j\ge K-1)
\tag{9}
\]
for a fixed \(\varepsilon\in\bigl(0,\min(h_0/D_{\mathbb T},1/(2c_0))\bigr)\). This forces \(r_j<h_0\) and \((\mathcal A_j)_{c_0 r_j}\subset U_j\) whenever \(\rho_j<D_{\mathbb T}\). Notice that
\[
K\le C\log(2+M),\qquad K+M\le CM.
\tag{10}
\]

From (3)--(5), whenever \(j\ge K-1\) and \(\rho_j<D_{\mathbb T}\),
\[
\|D^m u\|_{L^2(B(z,3\rho_j))}
\le C r_j^{5/2-m}\mathcal E(u)^{1/2},\qquad m=0,1,2.
\tag{11}
\]
In particular, using \(r_j\le\varepsilon D_{\mathbb T}\),
\[
\|Au\|_{L^2(\mathcal A_j)}\le C r_j^{1/2}\mathcal E(u)^{1/2}.
\tag{12}
\]
The local version of (3) also gives
\[
\|u\|_{L^2(\mathcal A_j)}^2
\le C r_j^5[D^2u]_{H^{1/2}(U_j)}^2,
\qquad
\text{with \(U_j\) as above.}
\tag{13}
\]
All sampling neighbourhoods fit inside the regions where (5) supplies the required zeros.

Fix \(k\ge K\) with \(\rho_k\le D_{\mathbb T}/8\), and write \(r_k\) for the corresponding fill (7). Choose a smooth cutoff
\[
\eta=0\ \text{on }B(z,\rho_k),\qquad
\eta=1\ \text{outside }B(z,2\rho_k),
\]
with
\[
|D^m\eta|\le C_m\rho_k^{-m}.
\]
These are ordinary radial cutoffs inside the injectivity radius, and one may take \(0\le\eta\le1\).

For \(t=1,2\), put
\[
\Xi_t=2\nabla(\eta^t)\cdot\nabla u+\Delta(\eta^t)u.
\]
Thus
\[
A(\eta^tu)=\eta^tAu-\Xi_t.
\]
Their supports lie in the transition annulus. By (11), (9), and direct differentiation,
\[
\|\Xi_t\|_2\le C\frac{r_k^{3/2}}{\rho_k}\mathcal E(u)^{1/2},
\qquad
\|\Xi_t\|_{H^1}\le C\frac{r_k^{1/2}}{\rho_k}\mathcal E(u)^{1/2}.
\]
Interpolation therefore yields
\[
\|\Xi_t\|_{\mathcal B}
:=\mathcal B(\Xi_t,\Xi_t)^{1/2}
\le C\frac{r_k}{\rho_k}\mathcal E(u)^{1/2},\qquad t=1,2.
\tag{14}
\]

Since \(\eta^2u\) vanishes at every interpolation point, minimality gives
\[
0=\langle u,\eta^2u\rangle_{\mathcal E}
=\mathcal B(Au,\eta^2Au-\Xi_2).
\]
Write \(w=Au\). The scalar identity
\[
(s-t)(\mu^2 s-\nu^2 t)
=(\mu s-\nu t)^2-st(\mu-\nu)^2
\]
and (1) imply the exact formula
\[
\|\eta w\|_{\mathcal B}^2
=\mathcal B(w,\Xi_2)
+\frac12\iint W_\kappa(x-y)w(x)w(y)
             (\eta(x)-\eta(y))^2\,dx\,dy.
\tag{15}
\]
It can first be applied with the diagonal deleted and then passed to the limit. The squared cutoff difference makes the error absolutely integrable. By (14),
\[
|\mathcal B(w,\Xi_2)|\le C\frac{r_k}{\rho_k}\mathcal E(u).
\tag{16}
\]

We now bound the double integral in (15).

Choose \(\zeta\) with
\[
\zeta=1\ \text{on }B(z,\rho_k/2),\qquad
\operatorname{supp}\zeta\subset B(z,3\rho_k/4),
\qquad |D^m\zeta|\le C_m\rho_k^{-m},
\qquad 0\le\zeta\le1.
\]
On its support, \(\eta=0\). Splitting
\[
1=(1-\zeta(x))(1-\zeta(y))
+\zeta(x)+\zeta(y)-\zeta(x)\zeta(y)
\]
separates the double integral into a noncore term and two equal core terms; the last displayed product contributes zero.

For the noncore term, define
\[
q_\eta(x)=\int W_\kappa(x-y)(\eta(x)-\eta(y))^2\,dy.
\]
The Lipschitz bound on \(\eta\), together with (2), gives
\[
q_\eta(x)\le \frac{C}{\rho_k}.
\tag{17}
\]
Indeed, the near-diagonal radial integral is bounded by
\[
C\int_0^{\rho_k} t^{-3}\frac{t^2}{\rho_k^2}\,t\,dt,
\]
and the complementary integral is bounded by \(C/\rho_k\). If \(d(x,z)\ge4\rho_k\), then \(\eta(x)=1\), so only \(y\in B(z,2\rho_k)\) contributes, giving the sharper bound
\[
q_\eta(x)\le C\frac{\rho_k^2}{d(x,z)^3}.
\tag{18}
\]
Using \(|w(x)w(y)|\le(w(x)^2+w(y)^2)/2\), symmetry, and (12), the noncore contribution is bounded by
\[
\begin{aligned}
C\int_{d(x,z)>\rho_k/2}w(x)^2q_\eta(x)\,dx
&\le C\mathcal E(u)\left(
\frac{1}{\rho_k}\sum_{j=k-1}^{k+1}r_j
+\sum_{j\ge k+2}\frac{\rho_k^2r_j}{\rho_j^3}
\right)\\
&\le C\frac{r_k}{\rho_k}\mathcal E(u).
\end{aligned}
\tag{19}
\]
Empty annuli are omitted. The last sum converges geometrically, since \(r_j/r_k\) grows at most like \(\sqrt{1+j-k}\).

For a core term, the integrand has the form
\[
\eta(x)^2w(x)
\int W_\kappa(x-y)\zeta(y)Au(y)\,dy,
\qquad d(x,z)\ge \rho_k.
\]
Integration by parts in \(y\) gives
\[
\int W_\kappa(x-y)\zeta(y)Au(y)\,dy
=
\int u(y)A_y\!\left(W_\kappa(x-y)\zeta(y)\right)\,dy.
\tag{20}
\]
There is no boundary term, and the kernel is smooth on this separated region. If \(x\in \mathcal A_j\), \(j\ge k\), then \(d(x,y)\ge c\rho_j\) on \(\operatorname{supp}\zeta\). Thus (2) gives
\[
\left|A_y\!\left(W_\kappa(x-y)\zeta(y)\right)\right|
\le C \rho_k^{-2}\rho_j^{-3}.
\tag{21}
\]
This single bound includes the derivatives of both \(W_\kappa\) and \(\zeta\).

By (11), (12), and the area bounds for balls and annuli,
\[
\|u\|_{L^1(B(z,3\rho_k/4))}\le C\rho_k r_k^{5/2}\mathcal E(u)^{1/2},
\qquad
\|w\|_{L^1(\mathcal A_j)}\le C\rho_j r_j^{1/2}\mathcal E(u)^{1/2}.
\]
Consequently the absolute core contribution is at most
\[
\begin{aligned}
C\mathcal E(u)\sum_{j\ge k}
\rho_k^{-2}\rho_j^{-3}\,
(\rho_k r_k^{5/2})(\rho_j r_j^{1/2})
&\le C\mathcal E(u)\frac{r_k^3}{\rho_k^3}.
\end{aligned}
\tag{22}
\]

Combining (15)--(22) and \(r_k/\rho_k\le\varepsilon\) proves
\[
\|\eta Au\|_{\mathcal B}^2
\le C\frac{r_k}{\rho_k}\mathcal E(u).
\tag{23}
\]

The passage to exterior second derivatives is now direct. Using the same \(\eta\), rather than introducing another cutoff,
\[
A(\eta u)=\eta Au-\Xi_1.
\]
Equations (14) and (23) yield
\[
\boxed{\quad
\mathcal E(\eta u)
\le C\frac{r_k}{\rho_k}\mathcal E(u).
\quad}
\tag{24}
\]
In particular, because \(\eta u=u\) outside \(B(z,2\rho_k)\), (4) gives the required exterior \(D^2u\) control. No additional multiplication estimate for a merely restricted \(Au\) norm is needed.

It remains to sum the spatial regions. The local zeros estimate is applied in two cases, giving
\[
\|u\|_{L^2(B(z,\rho_{K+3}))}^2
\le C r_{K+3}^5\mathcal E(u)
\le CL^5M^{5/2}\mathcal E(u).
\tag{25}
\]
If \(r_{K+3}\ge h_0\), the first inequality follows from the global norm bound: \(\|u\|_2^2\le C\mathcal E(u)\le C h_0^{-5}r_{K+3}^5\mathcal E(u)\). If \(r_{K+3}<h_0\), (3) applies directly, even when \(B(z,\rho_{K+3})=\mathbb T^2\); the restriction \(\rho_j<D_{\mathbb T}\) in (11) was used only to secure \(r_j<h_0\).

For a nonempty \(\mathcal A_j\), \(j\ge K+3\), apply (24) at \(k=j-3\). Its radius satisfies \(\rho_k<D_{\mathbb T}/8\), and its cutoff equals one throughout \(U_j\). Equations (13), (4), and (24) give
\[
\begin{aligned}
\|u\|_{L^2(\mathcal A_j)}^2
&\le Cr_j^5\mathcal E(\eta_{j-3}u)\\
&\le Cr_j^5\frac{r_{j-3}}{\rho_{j-3}}\mathcal E(u)\\
&\le CL^5\frac{(j+M)^3}{2^j}\mathcal E(u).
\end{aligned}
\tag{26}
\]
Since \(M\ge1\),
\[
\sum_{j\ge0}2^{-j}(j+M)^3\le CM^3.
\]
Together with (25), this proves (8).

\textbf{Energy competitors.} We next record the elementary comparison estimates needed to use (8).

Let \(h_i\) and \(d_i\) be the distances from \(X_i\) to its nearest and second-nearest other points. For \(n\ge6\), on the almost-sure event that the points are distinct, divide the indices into three classes:
\[
\begin{array}{ll}
\mathrm{I}:& h_i\ge L/8,\\
\mathrm{II}:& h_i<L/8,\quad d_i<4h_i,\\
\mathrm{III}:& h_i<L/8,\quad d_i\ge4h_i.
\end{array}
\]
Then
\[
\mathcal E(\psi_i)\le
\begin{cases}
CL^{-3},&i\in\mathrm{I},\\
Ch_i^{-3},&i\in\mathrm{II},\\
Ch_i^{-2}t_i^{-1},&i\in\mathrm{III},
\end{cases}
\qquad
t_i=\min(L,d_i/2).
\tag{27}
\]

For the first two estimates, use a smooth bump equal to one at \(X_i\), supported respectively in a ball of radius \(L/16\) or \(h_i/2\). A bump of radius \(t\le1\) has energy at most \(Ct^{-3}\), by \(H^{5/2}\) scaling in dimension two.

For the third estimate, let \(b\) be the nearest neighbour and use local Euclidean coordinates centred at \(X_i\), with \(X_b=h_ie\). The function
\[
g(x)=\chi(x/t_i)\left(1-\frac{e\cdot x}{h_i}\right),
\]
where \(\chi\) is supported in the unit ball and \(\chi(0)=1\), has the required interpolation values. Its support excludes points other than \(X_i\) and possibly \(X_b\); the affine factor enforces the value zero at \(X_b\). Also \(t_i\ge2h_i\). Scaling gives
\[
\mathcal E(g)
\le Ct_i^{-3}\left(1+\frac{t_i^2}{h_i^2}\right)
\le Ch_i^{-2}t_i^{-1}.
\]
Minimality proves (27). These scaling estimates also follow directly from the local fractional seminorm and the lower-order Sobolev terms.

\textbf{Expected trace on a minimum-separation event.} Let
\[
G=\left\{\min_{i\ne j}d(X_i,X_j)\ge\delta/n\right\},
\]
where \(\delta>0\) is a sufficiently small fixed constant. The union bound and the area of a small torus ball imply
\[
\mathbb P(G^c)\le C\delta^2\le\frac18.
\tag{28}
\]

For any excluded index set containing \(i\), let \(M_{i,J}\) denote the fill parameter centred at \(X_i\), using the retained indices \(J\). Its conditional moments are bounded whenever at most three indices have been excluded.

For class \(\mathrm I\), apply (8) using all points except \(i\), and then (27). Dropping the class restriction,
\[
\mathbb E\sum_{i\in\mathrm I}\|\psi_i\|_2^2
\le CL^5L^{-3}n
= C.
\tag{29}
\]

For class \(\mathrm{II}\), let \(b,b'\) be the nearest and second-nearest indices, and apply (8) using all points except \(i,b,b'\). Sum over all ordered triples, dropping the nearest-neighbour restrictions. Conditional moments of \(M_{i,J}^3\) are bounded given \(X_i,X_b,X_{b'}\). The radial density of \(h=d(X_i,X_b)\) is bounded by \(Ch\,dh\) on the relevant range, and
\(\mathbb P(d(X_i,X_{b'})<4h\mid X_i,X_b)\le Ch^2\). Hence
\[
\begin{aligned}
\mathbb E\sum_{i\in\mathrm{II}}\|\psi_i\|_2^2
&\le CL^5n^3\int_0^{L/8}h^{-3}\,h\,h^2\,dh\\
&\le Cn^3L^6=C.
\end{aligned}
\tag{30}
\]

For class \(\mathrm{III}\), fix an ordered pair \(i,b\), and set
\[
s_{ib}=\min_{j\ne i,b}d(X_i,X_j),
\qquad
t_{ib}=\min(L,s_{ib}/2).
\]
Thus \(s_{ib}\) is the distance from \(X_i\) to the nearest sample other than \(X_b\). When \(b\) is the nearest neighbour of \(X_i\), one has \(s_{ib}=d_i\).
Use the background excluding \(i,b\). Conditional on \(X_i,X_b\),
\[
\mathbb E[M_{i,J}^9\mid X_i,X_b]\le C.
\tag{31}
\]
For \(0<t<L\), a union bound gives
\[
\mathbb P(t_{ib}<t\mid X_i,X_b)\le Cnt^2.
\]
Thus, with the exponent \(3/2\),
\[
\begin{aligned}
\mathbb E[t_{ib}^{-3/2}\mid X_i,X_b]
&=L^{-3/2}+\frac32\int_0^L
t^{-5/2}\mathbb P(t_{ib}<t\mid X_i,X_b)\,dt\\
&\le L^{-3/2}+CnL^{1/2}
\le Cn^{3/4}.
\end{aligned}
\tag{32}
\]
Hölder, with exponents \(3\) and \(3/2\), now gives
\[
\mathbb E[M_{i,J}^3t_{ib}^{-1}\mid X_i,X_b]
\le Cn^{1/2}.
\tag{33}
\]
No independence between \(M_{i,J}\) and \(t_{ib}\) is asserted or needed.

On \(G\), the nearest-neighbour distance is at least \(\delta/n\). Applying (8) and (27), expanding over ordered pairs, and then dropping the remaining isolation restrictions, we obtain
\[
\begin{aligned}
\mathbb E\left[
\mathbf1_G\sum_{i\in\mathrm{III}}\|\psi_i\|_2^2
\right]
&\le CL^5n^2n^{1/2}
\int_{\delta/n}^{L/8}\frac{dh}{h}\\
&\le C_\kappa\log n.
\end{aligned}
\tag{34}
\]
The integral is taken as zero when its interval is empty. The powers of \(n\) cancel because \(L^5=n^{-5/2}\).

Finally,
\[
f=\sum_i y_i\psi_i,\qquad
\mathbb E_y[R_n\mid X]
=(2\pi)^{-2}\sum_i\|\psi_i\|_2^2.
\]
Equations (29), (30), and (34) therefore prove
\[
\mathbb E[R_n\mathbf1_G]\le C_\kappa\log n.
\tag{35}
\]
Markov's inequality and (28) imply
\[
\mathbb P(R_n>4C_\kappa\log n)
\le\frac18+\frac14<\frac12.
\]
This proves the median bound for \(n\ge6\). For each of the finitely many cases \(2\le n<6\), the interpolation matrix is invertible almost surely and \(R_n<\infty\) almost surely, so enlarging \(C_\kappa\) proves the stated theorem for all \(n\ge2\). \(\square\)

----- END -----
