# A closed form for the aliasing integral \(E(4)\)

**Status (2026-11-16, Korea time).** This is a short derived identity for the equispaced aliasing integral already defined in the Paper 10 notes. The algebraic steps were machine-checked with `sympy` and a 40-decimal `mpmath` quadrature of the simplified integrand (difference exactly \(0.0\) at 40 digits). Codex xhigh (`review/confirm_lemma_e4_codex.md`, exit 0, 11:20 KST) judged the algebra correct and the identity **PROVED-WITH-MINOR-GAPS** / Overall **NO**, solely because the manuscript said “two applications” produce \(S_4\); the correct count is one application from \(S_2\) to \(S_4\), then two further applications to \(S_8\). That wording is corrected here. The closed form itself was not in doubt. It is a side lemma, not an input to the \(d=2\) upper bound.

Recall
\[
S_\beta(t)=\zeta(\beta,t)+\zeta(\beta,1-t),\qquad
E(\alpha)=\int_0^1\frac{S_{2\alpha}(t)}{S_\alpha(t)^2}\,dt.
\]
It is already a theorem that \(E(2)=2/3\). The claim here is
\[
E(4)=\frac{56+3\sqrt{3}}{70}=\frac45+\frac{3\sqrt{3}}{70}.
\]

**Proof.** The second-derivative recurrence
\[
S_{s+2}(t)=\frac{1}{s(s+1)}\frac{d^2}{dt^2}S_s(t)
\]
follows from \(\partial_a\zeta(s,a)=-s\,\zeta(s+1,a)\). Starting from the standard identity \(S_2(t)=\pi^2/\sin^2(\pi t)\) (valid for \(t\in(0,1)\)), one application gives the known formula
\[
S_4(t)=\frac{\pi^4}{3}\frac{2+\cos(2\pi t)}{\sin^4(\pi t)},
\]
and two further applications give
\[
S_8(t)=\pi^8\frac{p\bigl(\cos(2\pi t)\bigr)}{\sin^8(\pi t)},
\]
where
\[
p(c)=\frac{136}{315}+\frac{33}{70}c+\frac{2}{21}c^2+\frac{1}{630}c^3.
\]
(The polynomial was obtained by expanding \(S_8\sin^8(\pi t)/\pi^8\) and rewriting in \(c=\cos(2\pi t)\); the difference from the displayed \(p\) simplifies identically to zero.) Therefore, on \((0,1)\),
\[
\frac{S_8(t)}{S_4(t)^2}
=\frac{9\,p\bigl(\cos(2\pi t)\bigr)}{\bigl(2+\cos(2\pi t)\bigr)^2}.
\]
The integrand extends continuously to the endpoints (the value is \(1\)). Thus
\[
E(4)=\frac9\pi\int_0^\pi\frac{p(\cos\theta)}{(2+\cos\theta)^2}\,d\theta.
\]
Set \(u=2+\cos\theta\) and expand \(p(u-2)=Au^3+Bu^2+Cu+D\), which yields
\[
A=\frac1{630},\qquad
B=\frac3{35},\qquad
C=\frac{23}{210},\qquad
D=-\frac17,
\]
and
\[
\frac{p(\cos\theta)}{(2+\cos\theta)^2}
=Au+B+\frac{C}u+\frac{D}{u^2}.
\]
The standard integrals (for \(a=2>1\))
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
=\frac{56+3\sqrt3}{70},
\]
as claimed. \(\square\)

**Numerical check (this stretch, `mpmath` dps=40).** A direct quadrature of the simplified trigonometric integrand equals the closed form with difference \(0.0\). A raw Hurwitz-zeta quadrature of \(S_8/S_4^2\) with cutoffs \(10^{-14}\) at the endpoints agreed only to about \(2\times10^{-14}\), which is a cutoff artefact and is not used as the certificate.

The same recurrence produces a trigonometric integrand for every even integer \(\alpha=2m\). Closed forms for \(E(6)\) and \(E(8)\) are not derived here. High-precision values recorded this stretch: \(E(3)=0.8199926591542526709280816\), \(E(6)=0.9179687107985430120170851\), \(E(8)=0.9382334190570756665900494\), \(E(16)=0.9688495072283485928642471\).
