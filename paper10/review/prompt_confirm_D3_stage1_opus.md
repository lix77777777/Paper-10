You are a hostile but fair COLT/ICML referee. Do NOT browse the web. Do NOT use tools. Do not invent citations or numbers. Review ONLY the self-contained Stage 1 lemma below, which claims a 10-point P_2(R^3)-unisolvent array in the unit cube with a uniform Lebesgue constant under small perturbations.

This is a confirmation pass, not a construction. Judge the text as it stands. The author of this lemma is a different model; do not accept a proof merely because a construction existed, and do not patch gaps silently. Do not treat a numerical check as a substitute for the algebra. A computational probe mentioned in surrounding notes is not part of this text and must not be used as a certificate.

Check every step. Priorities:
(1) Unisolvence of the displayed 10-point array for P_2(R^3): the barycentric Lagrange basis L_{v_i}=λ_i(2λ_i-1), L_{m_{ij}}=4λ_i λ_j, the evaluation identities, and the independent elimination argument.
(2) The formulae for λ_i, the geometry (minimum separation 1/4, half-separation 1/8, ρ_⋆=1/128, disjointness and containment of the balls, including the closed-ball claim).
(3) The unperturbed Lebesgue constant: the ranges of the barycentric coordinates on [0,1]^3, the bound max|λ(2λ-1)|, the midpoint terms, the total 127, and the equality claim at (1,1,1).
(4) The perturbation argument: the exact quadratic expansions, the bounds |4a_i-1|≤3, ∑_{i<j}(a_i|d_j|+a_j|d_i|)≤S, ∑_{i<j}|d_i d_j|≤S^2/2, the row-sum estimate 7S+2∑d_i^2+2S^2 ≤ 28√3 t+128 t^2, the comparison √3<7/4 and t≤1/128 giving ||M-I||_∞<25/64, the Neumann bound ||M^{-1}||_∞≤64/39, and the Lebesgue bound 127·64/39≤254.
(5) That the lemma does not claim a d=3 median law.

Quote any failing step. Write ≤ 1000 words. Start with a 5-line executive summary. End with exactly:

UNISOLVENCE: PROVED / PROVED-WITH-MINOR-GAPS / SKETCH-ONLY / INCORRECT
RHO_STAR / LEBESGUE: same scale
ARITHMETIC: CLEAN / ERROR
OVERALL: would you accept this as a complete short lemma in an ICML/COLT appendix? Answer YES or NO. If not, list only the remaining minimal changes. A verdict of PROVED-WITH-MINOR-GAPS or "not as written" is a NO.

----- LEMMA START -----
**Executive summary**
1. **Array.** $\xi_\theta=v_0+\tfrac14\theta$, where $v_0=(\tfrac14,\tfrac14,\tfrac14)$ and $\theta\in N:=\{\theta\in\mathbb Z_{\ge0}^3:\theta_1+\theta_2+\theta_3\le 2\}$. These are the 4 vertices and 6 edge midpoints of the tetrahedron $T=\mathrm{conv}\{v_0,\,v_0+\tfrac12e_1,\,v_0+\tfrac12e_2,\,v_0+\tfrac12e_3\}\subset Q_0=[\tfrac14,\tfrac34]^3$.
2. **Unisolvence.** In barycentric coordinates $\lambda_0,\dots,\lambda_3$ of $T$, each of the ten quadratics $\lambda_i(2\lambda_i-1)$, $4\lambda_i\lambda_j$ equals 1 at its own node and 0 at the other nine. So evaluation $P_2\to\mathbb R^{10}$ is onto, hence bijective. An elimination argument checks this independently.
3. **Geometry.** The minimum separation is $\tfrac14$ and the half-separation is $\tfrac18$. We take $\rho_\star=\tfrac1{128}$.
4. **Stability.** For perturbed nodes, the matrix $M_{\ell k}=L_k(\xi'_\ell)$ satisfies $\|M-I\|_\infty<\tfrac{25}{64}$, by an exact quadratic expansion of the $L_k$. A Neumann series then inverts $M$.
5. **Lebesgue constant.** The unperturbed Lebesgue constant on $[0,1]^3$ is exactly $127$. Every admissible perturbation has Lebesgue constant at most $\Lambda=254$.

---

**Notation.** $P_2=P_2(\mathbb R^3)$ has $\dim P_2=10$, with monomial basis $\phi_1,\dots,\phi_{10}=1,x,y,z,x^2,y^2,z^2,xy,xz,yz$. We write $|\cdot|$ for the Euclidean norm, $|h|_1=\sum_i|h_i|$, $B(a,r)$ for the open ball and $Q=[0,1]^3$. For $A\in\mathbb R^{10\times10}$, $\|A\|_\infty=\max_\ell\sum_k|A_{\ell k}|$ is the operator norm on $(\mathbb R^{10},\ell^\infty)$; it is submultiplicative. For a unisolvent array $\zeta$ with Lagrange basis $(L^\zeta_\ell)$, let $I_\zeta f=\sum_\ell f_\ell L^\zeta_\ell$ and
$$\Lambda(\zeta):=\sup_{x\in Q}\sum_\ell|L^\zeta_\ell(x)|=\|I_\zeta\|_{\ell^\infty\to L^\infty(Q)}.$$
For the lower bound in this equality, fix $x$ and take $f_\ell=\mathrm{sgn}\,L^\zeta_\ell(x)$.

**Array.** In the order of $\theta=(0,0,0),(1,0,0),(2,0,0),(0,1,0),(1,1,0),(0,2,0),(0,0,1),(1,0,1),(0,1,1),(0,0,2)$:
$$\xi_1,\dots,\xi_{10}=(\tfrac14,\tfrac14,\tfrac14),(\tfrac12,\tfrac14,\tfrac14),(\tfrac34,\tfrac14,\tfrac14),(\tfrac14,\tfrac12,\tfrac14),(\tfrac12,\tfrac12,\tfrac14),(\tfrac14,\tfrac34,\tfrac14),(\tfrac14,\tfrac14,\tfrac12),(\tfrac12,\tfrac14,\tfrac12),(\tfrac14,\tfrac12,\tfrac12),(\tfrac14,\tfrac14,\tfrac34).$$
All ten points lie in $Q_0=[\tfrac14,\tfrac34]^3\subset(0,1)^3$.

---

### Lemma

Let $\xi_1,\dots,\xi_{10}$ be as above, $\rho_\star=\tfrac1{128}$ and $\Lambda=254$.

**(i)** The array is $P_2$-unisolvent: $V=(\phi_j(\xi_\ell))_{\ell,j}$ is invertible.

**(ii)** $\min_{\ell\neq m}|\xi_\ell-\xi_m|=\tfrac14$, so the half-separation is $\tfrac18>\rho_\star$. The balls $B(\xi_\ell,\rho_\star)$ are pairwise disjoint and contained in $[\tfrac14-\rho_\star,\tfrac34+\rho_\star]^3\subset(0,1)^3$.

**(iii)** Suppose $|\xi'_\ell-\xi_\ell|\le\rho_\star$ for all $\ell$; this includes $\xi'_\ell\in B(\xi_\ell,\rho_\star)$. Then $\xi'$ is $P_2$-unisolvent and $\Lambda(\xi')\le\Lambda$, i.e. $\sup_Q|I_{\xi'}f|\le\Lambda\|f\|_\infty$ for all $f\in\mathbb R^{10}$. Consequently, for every norm $\|\cdot\|_*$ on $P_2$ there is a constant $C_*$, depending only on $\|\cdot\|_*$, with $\|I_{\xi'}f\|_*\le C_*\Lambda\|f\|_\infty$ uniformly over all such $\xi'$.

---

### Proof

**Step 1 (barycentric coordinates).** Let $v_i=v_0+\tfrac12e_i$ for $i=1,2,3$, and define the affine functions
$$\lambda_i(x)=2x_i-\tfrac12\ \ (i=1,2,3),\qquad \lambda_0=1-\lambda_1-\lambda_2-\lambda_3=\tfrac52-2(x_1+x_2+x_3).$$
Substitution gives $\lambda_i(v_j)=\delta_{ij}$ for $0\le i,j\le 3$. The nodes correspond to $\theta$ as follows:
- $\theta=0$ gives $v_0$;
- $\theta=2e_i$ gives $v_i$;
- $\theta=e_i$ gives $m_{0i}:=\tfrac12(v_0+v_i)$;
- $\theta=e_i+e_j$ ($1\le i<j\le3$) gives $m_{ij}:=\tfrac12(v_i+v_j)$.

Because $\lambda$ is affine, $\lambda(v_i)=e_i$ and $\lambda(m_{ij})=\tfrac12(e_i+e_j)$ in $\mathbb R^4$, indexed $0,\dots,3$. Hence at every node, each $\lambda_i\in\{0,\tfrac12,1\}$, each $\lambda_i\ge0$, and $\sum_i\lambda_i=1$.

**Step 2 (unisolvence, (i)).** Define ten elements of $P_2$:
$$L_{v_i}=\lambda_i(2\lambda_i-1)\ \ (0\le i\le3),\qquad L_{m_{ij}}=4\lambda_i\lambda_j\ \ (0\le i<j\le3).$$
- $L_{v_i}(v_i)=1$. At every other node $\lambda_i\in\{0,\tfrac12\}$, so $L_{v_i}=0$ there.
- $L_{m_{ij}}(m_{ij})=4\cdot\tfrac12\cdot\tfrac12=1$. At every other node, $\lambda_i$ or $\lambda_j$ is zero: at a vertex $v_k$ only $\lambda_k\ne0$, and a midpoint $m_{kl}\ne m_{ij}$ has $\{i,j\}\not\subset\{k,l\}$.

Indexing by nodes, this gives $L_k(\xi_\ell)=\delta_{k\ell}$. Let $E:P_2\to\mathbb R^{10}$, $Ep=(p(\xi_\ell))_\ell$. Since $E(\sum_k f_kL_k)=f$, $E$ is onto. As $\dim P_2=10$, $E$ is bijective. The matrix of $E$ in the monomial basis is $V$, so $\det V\neq0$. In addition, $(L_k)$ is a basis of $P_2$ and $I_\xi f=\sum_k f_kL_k$.

*Independent check (elimination).* Pull back by the affine bijection $u\mapsto v_0+u/4$, which preserves $P_2$. Let $p\in P_2$ vanish on $N$.
1. $p(s,0,0)$ has degree at most 2 and roots $0,1,2$, so it is identically zero.
2. Let $q(u_1,u_2):=p(u_1,u_2,0)$. The monomials of $q$ free of $u_2$ sum to $q(u_1,0)=0$, so $q=u_2q_1$ with $q_1\in P_1(\mathbb R^2)$.
3. $q_1$ vanishes at the affinely independent points $(0,1),(1,1),(0,2)$, where $u_2\ne0$. So $q_1\equiv0$ and $q\equiv0$.
4. By the same monomial argument, $p=u_3r$ with $r\in P_1(\mathbb R^3)$. Then $r$ vanishes at the affinely independent points $(0,0,1),(1,0,1),(0,1,1),(0,0,2)$, so $r\equiv0$ and $p\equiv0$.

**Step 3 (separation, (ii)).** Distinct points of $\mathbb Z^3$ are at distance at least 1, with equality for $\theta=0,e_1\in N$. So $\min_{\ell\ne m}|\xi_\ell-\xi_m|=\tfrac14$ and the half-separation is $\tfrac18>\tfrac1{128}=\rho_\star$.
- *Disjointness.* If $y\in B(\xi_\ell,\rho_\star)\cap B(\xi_m,\rho_\star)$, then $|\xi_\ell-\xi_m|<2\rho_\star=\tfrac1{64}<\tfrac14$, so $\ell=m$.
- *Containment.* Since $\xi_\ell\in Q_0$, we have $B(\xi_\ell,\rho_\star)\subset(\tfrac14-\rho_\star,\tfrac34+\rho_\star)^3\subset(0,1)^3$.

In particular, the ten points of any perturbed array are distinct.

**Step 4 (unperturbed Lebesgue constant).** For $x\in Q$, $\lambda_i(x)\in[-\tfrac12,\tfrac32]$ for $i\ge1$ and $\lambda_0(x)\in[-\tfrac72,\tfrac52]$. The convex function $g(t)=2t^2-t$ has its minimum $-\tfrac18$ at $t=\tfrac14$. So $\max|g|$ is attained at an endpoint: it equals $g(\tfrac32)=3$ on $[-\tfrac12,\tfrac32]$ and $g(-\tfrac72)=28$ on $[-\tfrac72,\tfrac52]$. Therefore
$$\Lambda_0:=\Lambda(\xi)\le 3\cdot3+28+3\cdot4\cdot(\tfrac32)^2+3\cdot4\cdot\tfrac72\cdot\tfrac32=9+28+27+63=127.$$
Equality holds at $x=(1,1,1)$, where $\lambda=(-\tfrac72,\tfrac32,\tfrac32,\tfrac32)$.

**Step 5 (perturbation, (iii)).** Let $|\xi'_\ell-\xi_\ell|\le\rho_\star$ for all $\ell$, and set $M_{\ell k}=L_k(\xi'_\ell)$.

*Row-sum bound.* Fix $\ell$. Put $h=\xi'_\ell-\xi_\ell$, $t=|h|\le\tfrac1{128}$, $a_i=\lambda_i(\xi_\ell)$ and $d_i=\lambda_i(\xi'_\ell)-a_i=\nabla\lambda_i\cdot h$. Since $\nabla\lambda_i=2e_i$ for $i\ge1$ and $\nabla\lambda_0=-2(1,1,1)$,
$$S:=\sum_{i=0}^3|d_i|\le4|h|_1\le4\sqrt3\,t,\qquad \sum_i d_i^2=4|h|^2+4(h_1+h_2+h_3)^2\le16t^2.$$
Each $L_k$ is quadratic in $\lambda$, so the following expansions are exact:
$$L_{v_i}(\xi'_\ell)-L_{v_i}(\xi_\ell)=(4a_i-1)d_i+2d_i^2,\qquad L_{m_{ij}}(\xi'_\ell)-L_{m_{ij}}(\xi_\ell)=4(a_id_j+a_jd_i+d_id_j).$$
From Step 1:
- $|4a_i-1|\le3$;
- since $a_i\ge0$ and $\sum_i a_i=1$, $\sum_{i<j}(a_i|d_j|+a_j|d_i|)=\sum_{i\ne j}a_i|d_j|\le S$;
- $\sum_{i<j}|d_id_j|\le S^2/2$.

Using $L_k(\xi_\ell)=\delta_{k\ell}$, $\sqrt3<\tfrac74$ and $t\le\tfrac1{128}$:
$$\sum_k|M_{\ell k}-\delta_{\ell k}|\le 3S+2\sum_i d_i^2+4S+2S^2\le 28\sqrt3\,t+128t^2<\tfrac{49}{128}+\tfrac1{128}=\tfrac{25}{64}.$$
So $\|M-I\|_\infty<\tfrac{25}{64}$. By the Neumann series, $M$ is invertible with $\|M^{-1}\|_\infty\le(1-\tfrac{25}{64})^{-1}=\tfrac{64}{39}<2$.

*Unisolvence.* Suppose $p\in P_2$ vanishes on $\xi'$. Write $p=\sum_kc_kL_k$ using the basis from Step 2. Then $0=p(\xi'_\ell)=(Mc)_\ell$ for every $\ell$, so $c=0$ and $p=0$.

*Lebesgue bound.* Define $L'_\ell:=\sum_k(M^{-1})_{k\ell}L_k$. Then $L'_\ell(\xi'_m)=(MM^{-1})_{m\ell}=\delta_{m\ell}$, so $I_{\xi'}f=\sum_\ell f_\ell L'_\ell=\sum_k(M^{-1}f)_kL_k$. For $x\in Q$, Step 4 gives
$$|I_{\xi'}f(x)|\le\Big(\sum_k|L_k(x)|\Big)\|M^{-1}f\|_\infty\le127\cdot\tfrac{64}{39}\,\|f\|_\infty\le254\,\|f\|_\infty.$$
Hence $\Lambda(\xi')\le254=\Lambda$.

*Other norms.* $\sup_Q|\cdot|$ is a norm on $P_2$, because a polynomial vanishing on a set with interior is zero. All norms on the 10-dimensional space $P_2$ are equivalent, which gives $C_*$. For example, the monomial coefficients $V(\xi')^{-1}f$ are bounded by $C\Lambda\|f\|_\infty$ with $C$ absolute. $\blacksquare$

---

UNISOLVENCE: PROVED

ARRAY: ξ_θ = (1/4,1/4,1/4) + θ/4 for θ ∈ {(0,0,0),(1,0,0),(2,0,0),(0,1,0),(1,1,0),(0,2,0),(0,0,1),(1,0,1),(0,1,1),(0,0,2)}, i.e. the vertices and edge midpoints of T = conv{(1/4,1/4,1/4),(3/4,1/4,1/4),(1/4,3/4,1/4),(1/4,1/4,3/4)} ⊂ Q_0 = [1/4,3/4]^3; minimum separation 1/4, half-separation 1/8.

RHO_STAR: ρ_⋆ = 1/128 (strictly less than 1/8; the argument also covers the closed balls).

LEBESGUE: uniform, Λ = 254 on [0,1]^3 for all perturbations in the balls (unperturbed constant exactly 127; sharper bound 127·64/39 < 209).

MINIMAL GAPS: none in the logic; ρ_⋆ and Λ are deliberately not optimised.
