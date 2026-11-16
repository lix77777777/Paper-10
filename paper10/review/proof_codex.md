The two-sided median law can be proved for both kernels. The key observation is that **\(C^2\) matching and the local differential equation already force the overshoot**. This gives a lower bound for the full interpolant without a four-point approximation.

For kernel (B), the constant Fourier coefficient needs specifying. The proof below covers any fixed nonnegative coefficient, including zero, and also the usual cubic-spline convention of leaving constants unpenalized.

**Theorem.** For either kernel in the question,
\[
R_n=\Theta_{\mathbb P}(n).
\]
Precisely, for every \(\varepsilon>0\), there are \(0<c_\varepsilon<C_\varepsilon<\infty\) such that, for all sufficiently large \(n\),
\[
\mathbb P(c_\varepsilon n\le R_n\le C_\varepsilon n)\ge1-\varepsilon.
\]
Consequently, every median satisfies the requested two-sided bound.

**Proof route.** Establish a local lower bound using endpoint derivatives; apply it to the shortest spacing. For the upper bound, express interpolation through nodal slopes. Their tridiagonal system has a geometrically decaying inverse after diagonal normalization. Exponential spacings then give a uniform \(t^{-1/2}\) tail estimate, sufficient for a median bound. Finally, handle the constant Fourier mode by an explicit rank-one correction.

Write \(T=2\pi\), and use unnormalized \(L^2\) norms until dividing by \(T\). Constants below are independent of \(n\) and the spacings. I use Parseval’s identity and the Hilbert-space projection and Riesz representation theorems as standard facts.

1. **Variational and local structure.**

For (A),
\[
\widehat K(k)=\frac{4\kappa^3}{T(\kappa^2+k^2)^2}.
\]
Indeed, the Fourier transform of \(e^{-\kappa|x|}\) is \(2\kappa/(\kappa^2+k^2)\); applying \(1-\kappa\partial_\kappa\) gives the displayed numerator. Periodization divides these transform values by \(T\).

Thus interpolation minimizes, up to a positive factor,
\[
\mathcal E_\kappa(f)=\int_T\bigl(f''{}^2+2\kappa^2f'{}^2+\kappa^4f^2\bigr).
\]
On every gap,
\[
(D^2-\kappa^2)^2f=0.
\]

For (B), the energy is
\[
\int_T f''{}^2+\alpha\left(\int_T f\right)^2,\qquad \alpha>0,
\]
when the constant coefficient is positive; a zero coefficient imposes \(\int_Tf=0\). Consequently \(f''''\) is constant on each gap, so each piece is a polynomial of degree at most four. With unpenalized constants, the pieces are cubic.

All these interpolants are \(C^2\). One verification uses their representation as linear combinations of kernel translates: orthogonal projection onto the span of evaluation representers preserves interpolation and decreases norm. The kernels have absolutely summable second-derivative Fourier coefficients. For the unpenalized cubic spline, integration by parts in the variational equations gives the same matching condition.

2. **A deterministic local lower bound.**

Suppose consecutive nodes \(a,b\) have gap \(h\), and the adjoining gaps each have length at least \(L\), where \(h\le L\). For (A), require \(L\le L_*\), with \(L_*>0\) fixed sufficiently small. Then
\[
\boxed{\quad
\|f\|_2^2\ge c_0\,|f(b)-f(a)|^2\,\frac{L^3}{h^2}.
\quad}                                                    \tag{1}
\]
This holds regardless of all other labels.

Let \(s_a,s_b\) be the endpoint first derivatives and \(q_a,q_b\) the second derivatives. For every polynomial of degree at most four,
\[
f(b)-f(a)
=\frac h2(s_a+s_b)-\frac{h^2}{12}(q_b-q_a).                 \tag{2}
\]
Checking the five monomials proves the identity.

For the Matérn solution space there is an analogous exact identity
\[
f(b)-f(a)=hA(\kappa h)(s_a+s_b)
             +h^2B(\kappa h)(q_b-q_a),                    \tag{3}
\]
with \(A,B\) bounded near zero. Here is a finite-dimensional justification. Rescale the gap to \([-1/2,1/2]\). Only the odd part contributes to any functional in (3). The two odd solutions of
\((D^2-z^2)^2F=0\) admit bases converging to \(u,u^3\) as \(z\to0\), as follows directly from their power series. On that limiting basis, the map
\[
F\longmapsto\bigl(F'(-1/2)+F'(1/2),\,F''(1/2)-F''(-1/2)\bigr)
\]
has matrix
\[
\begin{pmatrix}2&3/2\\0&6\end{pmatrix}.
\]
Its determinant is \(12\); continuity proves invertibility and bounded coefficients for small \(z\).

On either adjoining segment of length \(L\), endpoint inverse inequalities give
\[
|f'|\le C L^{-3/2}\|f\|_{L^2(\mathrm{segment})},
\qquad
|f''|\le C L^{-5/2}\|f\|_{L^2(\mathrm{segment})}.             \tag{4}
\]
For polynomials these follow by rescaling and positive definiteness of the finite-dimensional \(L^2\) Gram matrix. The same proof works for the Matérn space: a rescaled basis converges to \(1,u,u^2,u^3\), so its Gram matrix stays uniformly positive definite.

Substitute (4) into (2) or (3), using \(C^2\) matching and \(h\le L\). This yields
\[
|f(b)-f(a)|\le C hL^{-3/2}\|f\|_2,
\]
which proves (1), with \(c_0=C^{-2}>0\).

3. **Spacings and the probabilistic lower bound.**

Start the cyclic ordering at the distinguished point \(X_1\). Then
\[
(h_1,\ldots,h_n)\stackrel d=
\frac{T}{S}(E_1,\ldots,E_n),\qquad
S=\sum_iE_i,
\]
where the \(E_i\) are independent exponential variables of mean one. To verify this, rotate \(X_1\) to zero: the other \(n-1\) points remain independent uniform points, whose ordered density is constant. Their gap vector is therefore uniform on the simplex. Normalizing independent exponentials gives that same density, by the change of variables \(E_i=Sp_i\).

Let \(I\) index the smallest exponential. Then
\[
\mathbb P(E_I>A/n)=e^{-A}.
\]
Conditional on \(I\) and \(E_I=m\), the other variables minus \(m\) are independent mean-one exponentials. This follows by factoring their joint density into \(e^{-nm}\) times the residual exponential densities. Hence
\[
\mathbb P(E_{I-1}<a\ \text{or}\ E_{I+1}<a)\le2a.
\]
Also, Chebyshev gives
\[
\mathbb P(S\notin[n/2,2n])\le4/n.
\]

The labels remain independent standard Gaussians after cyclic ordering. For the selected pair,
\(\Delta=y_{I+1}-y_I\sim N(0,2)\), independently of the spacings, and its density gives
\[
\mathbb P(|\Delta|<d)\le d/\sqrt\pi.
\]

Outside an event of probability at most
\[
e^{-A}+2a+d/\sqrt\pi+4/n,
\]
we therefore have
\[
h_I\le\frac{2TA}{n^2},
\qquad
h_{I-1},h_{I+1}\ge L:=\frac{Ta}{2n},
\qquad |\Delta|\ge d.
\]
For sufficiently large \(n\), \(h_I\le L\le L_*\). Applying (1),
\[
R_n\ge
\frac{c_0d^2}{T}\frac{(Ta/(2n))^3}{(2TA/n^2)^2}
=\frac{c_0d^2a^3}{32A^2}\,n.                              \tag{5}
\]
Choosing \(A\) large and then \(a,d\) small makes the failure probability arbitrarily small.

4. **A deterministic upper bound through nodal slopes.**

First consider (A) or the ordinary periodic cubic spline \(s\), minimizing \(\int f''{}^2\). Put
\[
a_j=|y_j|+|y_{j+1}|,
\]
and let \(d(i,j)\) denote cyclic graph distance. There are fixed \(C<\infty\), \(0<\rho<1\), and \(h_*>0\) such that, when \(\max h_i\le h_*\),
\[
\boxed{\quad
\|f\|_2^2\le
C\sum_j\frac{a_j^2}{h_j^2}
       \sum_i\rho^{d(i,j)}h_i^3.
\quad}                                                    \tag{6}
\]
For cubic splines no mesh-size restriction is needed.

Here are the details. With endpoint values fixed, use nodal slopes \(s_i\) as variables. For cubic interpolation the slope stiffness matrix has
\[
A_{ii}=4(h_{i-1}^{-1}+h_i^{-1}),\qquad
A_{i,i+1}=2h_i^{-1},
\]
and its right-hand side is bounded in absolute value by
\[
C\left(a_{i-1}/h_{i-1}^2+a_i/h_i^2\right).
\]

These estimates persist for Matérn interpolation on small intervals. After rescaling an interval, its minimum energy is \(h^{-3}Q_z(v)\), where \(z=\kappa h\) and \(v\) consists of endpoint values and scaled slopes. The cubic competitor proves
\[
0\le Q_z(v)-Q_0(v)\le Cz^2|v|^2,\qquad 0\le z\le1.
\]
The lower inequality follows by dropping the nonnegative lower-order energy terms. Thus every matrix coefficient differs from its cubic counterpart by \(O(z^2)\).

After diagonal normalization, the off-diagonal absolute row sums are consequently at most some fixed \(\rho<1\). The Neumann series, together with nearest-neighbor connectivity, yields
\[
|s_i|^2\le C\sum_j\rho^{d(i,j)}\,a_j^2/h_j^2.              \tag{7}
\]
Indeed, the inverse entry at distance \(r\) is bounded by
\(\sum_{m\ge r}\rho^m\); weighted Cauchy–Schwarz then gives (7).

Finally, on each interval,
\[
\int_{X_i}^{X_{i+1}}f^2
\le Ch_i\bigl(a_i^2+h_i^2(s_i^2+s_{i+1}^2)\bigr).
\]
For cubics this is finite-dimensional norm equivalence. For Matérn pieces it follows from the preceding energy bound and the elementary inequality controlling a function’s \(L^2\) norm by its endpoint values and second derivative. Summing and applying (7) proves (6).

5. **The upper median bound from a heavy-tail estimate.**

Substitute \(h_i=TE_i/S\) into (6):
\[
R_n\le\frac CS\sum_j Z_j,\qquad
Z_j=\frac{a_j^2}{E_j^2}H_j,\qquad
H_j=\sum_i\rho^{d(i,j)}E_i^3.                             \tag{8}
\]
Uniformly in \(j,n,t>0\),
\[
\mathbb P(Z_j>t)\le C t^{-1/2}.                           \tag{9}
\]
To prove this, write \(H_j=E_j^3+H_j^-\). The variable \(H_j^-\) is independent of \(E_j\), and
\[
\mathbb EH_j^-\le6\sum_i\rho^{d(i,j)}\le C.
\]
Here \(\mathbb EE^3=6\) follows by integration by parts. Conditional on \(a_j,H_j^-\), use
\[
\mathbb P(E_j<u)=1-e^{-u}\le u
\]
to bound the tail of \(a_j^2H_j^-/E_j^2\). Its coefficient is bounded by
\(\mathbb Ea_j\,\sqrt{\mathbb EH_j^-}\). The remaining term \(a_j^2E_j\) satisfies the same tail bound by Markov applied to its square root. This proves (9).

No independence among the \(Z_j\) is required. Truncate at \(b=Mn^2\), use a union bound for terms exceeding \(b\), and Markov for the truncated sum:
\[
\mathbb P\left(\sum_jZ_j>Mn^2\right)
\le \frac C{\sqrt M}
+\frac nb\int_0^b Ct^{-1/2}\,dt
\le\frac{C'}{\sqrt M}.                                   \tag{10}
\]
Furthermore, \(S\ge n/2\) with probability tending to one, and
\[
\mathbb P(\max h_i>h_*)
\le 4/n+n e^{-h_*n/(2T)}\longrightarrow0.
\]
Equations (8)–(10) prove the desired upper bound for (A) and ordinary cubic splines.

6. **Completing (B), including the zero constant coefficient.**

Let \(s\) be the ordinary cubic interpolant and
\[
V=\{v\in H^2_{\rm per}:v(X_i)=0\}.
\]
Define \(w\in V\) by
\[
\int w''v''=\int v\qquad(v\in V).
\]
This is well-defined: on each gap, zero endpoint values imply
\(\|v\|_2\le h_i^2\|v''\|_2\), by integration by parts and the elementary endpoint Poincaré inequality.

Orthogonality of \(s\) to \(V\) shows that the actual interpolant is
\[
f=s-tw,
\]
where
\[
t=\frac{\alpha\int s}{1+\alpha\int w}
\quad\text{or}\quad
t=\frac{\int s}{\int w}
\]
for a penalized or constrained mean, respectively. Thus
\[
\|f\|_2\le
\left(1+\sqrt T\,\frac{\|w\|_2}{\int w}\right)\|s\|_2.      \tag{11}
\]

We now bound this factor, including its mesh dependence. On interval \(i\), set
\[
b_i(x)=x^2(h_i-x)^2/24.
\]
Since \(w''''=1\), write \(w=b+H(r)\), with \(H(r)\) piecewise cubic, zero nodal values, and slopes \(r_i\). The clamped bubbles \(b_i\) are energy-orthogonal to every cubic piece. Therefore
\[
\int w=\int w''{}^2
\ge\sum_i\int b_i
=\frac1{720}\sum_i h_i^5.                                \tag{12}
\]
The slope system has the preceding cubic stiffness matrix and right-hand side
\((h_i^2-h_{i-1}^2)/12\). The same inverse estimate gives
\[
r_i^2\le C\sum_j\rho^{d(i,j)}h_j^6.
\]
Consequently,
\[
\|w\|_2^2\le C\sum_i h_i^9.                               \tag{13}
\]
For the cross terms, use
\(h_i^3h_j^6\le(h_i^9+2h_j^9)/3\) and sum the geometric weights.

By (12)–(13),
\[
\frac{\|w\|_2^2}{(\int w)^2}
\le C\frac ST\frac{\sum_iE_i^9}{(\sum_iE_i^5)^2},
\]
which is bounded in probability. Indeed, integration by parts gives
\(\mathbb EE^m=m!\), and Chebyshev gives convergence of the three empirical averages involved. Combining (11) with the already proved bound for \(s\) completes the upper bound for every stated constant-mode convention.

Together with (5), this proves the theorem.

**Remaining gaps:** none. The constants are existence constants obtained from explicitly identified Gram matrices, energy inequalities, and geometric-series bounds; no numerical values for them are asserted.

A small correction to the heuristic: \(2/3\) is the configuration-independent **conditional expected risk** of piecewise-linear interpolation, not its realized risk.

LOWER BOUND: PROVED. UPPER (median) BOUND: PROVED.