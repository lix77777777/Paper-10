You are constructing Stage 3 of a possible d=3 upper bound: a complete median law, not a referee report of a finished paper.

Setting. On the flat torus T^3=(R/2πZ)^3, let X_1,…,X_n be i.i.d. uniform, and let y_1,…,y_n be i.i.d. N(0,1), independent of the X's. Almost surely the points are distinct. Let f_n be the ridgeless interpolant of (X_i,y_i) for the periodised Matérn kernel of order ν=3/2, with Fourier weights proportional to (κ^2+|k|^2)^{-3}. The RKHS is a multiple of H^3(T^3). Write E(u) for the squared RKHS energy of the frozen Stage 2 writeup (equivalent to ||u||_{H^3}^2), and
  R_n := (2π)^{-3} ∫_{T^3} f_n^2.
Let L=n^{-1/3} be the typical mesh. The goal is to prove: there exists C_κ<∞, depending only on κ, such that for all sufficiently large n (state an explicit n_0 if convenient, or all n≥n_0),
  Median(R_n) ≤ C_κ.
That is a tempered (bounded) median law. Do not claim a sharp constant, and do not claim the law for other ν or other dimensions.

Confirmed inputs, which you may cite without reproving:
- Stage 1 is confirmation-passed: the 10-point P_2-unisolvent array in the unit cube with ρ_⋆=1/128 and uniform Lebesgue constant Λ=254 (unperturbed constant exactly 127). The frozen text is reproduced below.
- Stage 2 is confirmation-passed: a local H^3 squared-cutoff identity and the bound
    E(ηu) ≤ C_κ (r/ρ)^2 ||D^3 u||_{L^2(Σ)}^2 ≤ C_κ (r/ρ)^2 E(u),
  for a smooth radial cutoff η that vanishes on B(z,ρ) and equals 1 outside B(z,2ρ), under the Stage 2 hypotheses (F) fill on the shell Σ={ρ/2 ≤ |x-z| ≤ 5ρ/2} with r ≤ ρ_⋆ ρ/4, (V) zeros of u on X\B(z,ρ/2), and (O) orthogonality E(u,v)=0 whenever v|_X=0. The power is q=2, not the q=1 of the d=2 argument. The frozen text is reproduced below, including the zeros estimate (Lemma 4) and the energy representation (Lemma 1). Use these statements as written; do not silently weaken (F) or change ρ_⋆.

A helpful pattern, not a theorem to be copied, is the confirmed d=2 argument (PROOF_D2_UPPER_v6.md), which you should adapt rather than transcribe:
- A random local fill parameter M with exponential tails, after excluding at most three sample points. In d=2 one had r_k ≍ L√(k+M) with L=n^{-1/2}. In d=3 the natural fill is r_k ≍ L(k+M)^{1/3} with L=n^{-1/3}. Prove the analogue of v6 (5)–(7), including the union bound over a grid of mesh comparable to L and the volume of a 3-ball.
- A localisation lemma for the Lagrange function ψ_i, analogue of v6 (8). The Poincaré-with-zeros scaling on a cube of side h in d=3, s=3, is ||v||_{L^2}^2 ≤ C h^6 |v|_{Ḣ^3}^2. Combined with the Stage 2 cutoff bound of power q=2, this should give
    ||ψ_i||_2^2 ≤ C_κ L^6 M^p E(ψ_i)
  for some fixed finite p (track p explicitly). You must treat the inner ball, the dyadic shells where Stage 2 applies, and the large-radius region (ρ comparable to the torus diameter D_T=π√3). Do not leave the core B(z,ρ_K) or the far field as a citation of v6.
- Competitor / bump / dipole energy estimates, analogue of v6 (27): a height-one H^3 bump of radius t≤1 has energy O(t^{-3}); isolated close-pair dipoles have energy O(h^{-2} t^{-1}) once t≥2h. Prove these from H^3 scaling, not by citation.
- A minimum-separation event G={min_{i≠j} d(X_i,X_j) ≥ δ n^{-2/3}} with P(G^c)≤1/8 for a fixed small δ, and Class I / II / III expectations. In d=3 the Class III pair measure contributes ∫ dh rather than ∫ dh/h; the powers should cancel to O(1). Recompute every power with L=n^{-1/3}, L^6=n^{-2}, the dipole factor n^{1/3} from E[t_{ib}^{-1}], and q=2 if it appears in the Class sums. Do not recycle the d=2 logarithm.
- Passage to the median: Markov on E[1_G ∑ ||ψ_i||_2^2] together with P(G^c)≤1/8, and the identity relating R_n to the Lagrange functions (f_n=∑ y_i ψ_i; take expectations carefully, including the factor (2π)^{-3}).

Constraints:
- Write a self-contained proof of the median bound. Use only estimates proved in your writeup or in the frozen Stage 1–2 texts below.
- Constants may depend on κ and on fixed cutoffs, not on n or the configuration. Prefer an explicit p in L^6 M^p; existence of a finite p is enough.
- At most 3500 words.
- Do not invent numerical simulation values or citations.
- Do not claim a sharp constant, a law for other ν, or a result in d≠3.
- If a step cannot be proved from the confirmed inputs, say GAP and isolate it; do not paper over it.
- End with the labels (each one line):
  FILL: PROVED or GAP
  LOCALISATION: PROVED or GAP, and the power p if proved
  COMPETITORS: PROVED or GAP
  MEDIAN: PROVED or GAP
  MINIMAL GAPS: none, or a precise list

----- FROZEN STAGE 1 (confirmed; cite, do not rewrite) -----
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


----- FROZEN STAGE 2 (confirmed; cite, do not rewrite) -----
# d=3, Stage 2: H³(T³) squared-cutoff identity and cutoff-energy bound

**Status.** This is a construction, not a referee verdict, and it gives no median bound. Per the 13:07 KST update, Stage 1 (`y5x/FROZEN_D3_STAGE1.md`) is a confirmed input: nodes $\xi_1,\dots,\xi_{10}\in[\frac14,\frac34]^3$, $\rho_\star=\frac1{128}$, $\Lambda=254$. Only the array and its part (iii) are used.

**Conventions.**
- $\mathbb T^3=(\mathbb R/2\pi\mathbb Z)^3$ and $\hat u_k=(2\pi)^{-3}\int u\,e^{-ik\cdot x}dx$. All functions are real.
- For $I=(i_1,\dots,i_m)\in\{1,2,3\}^m$: $\partial_I=\partial_{i_1}\cdots\partial_{i_m}$ and $D^mu=(\partial_Iu)_I$.
- Pointwise, $|D^mu|^2=\sum_I(\partial_Iu)^2$ and $D^mu\cdot D^mv=\sum_I\partial_Iu\,\partial_Iv$. $\|D^mu\|_{L^2(\Omega)}$ means $\|\,|D^mu|\,\|_{L^2(\Omega)}$.
- $c_m=\binom3m\kappa^{6-2m}$ and $Q_1=[0,1]^3$.

## 1. Energy (analogue of v6 (1))

$$E(u,v):=(2\pi)^3\sum_{k\in\mathbb Z^3}(\kappa^2+|k|^2)^3\,\hat u_k\overline{\hat v_k},\qquad E(u):=E(u,u).$$

**Lemma 1.**
(a) For $u,v\in H^3(\mathbb T^3)$, $E(u,v)=\sum_{m=0}^3c_m\int_{\mathbb T^3}D^mu\cdot D^mv\,dx$. In particular $\|D^3u\|^2_{L^2(\mathbb T^3)}\le E(u)$.
(b) $H^3(\mathbb T^3)\subset C(\mathbb T^3)$. For the periodised Matérn-3/2 kernel $K(x,y)=c_0\sum_k(\kappa^2+|k|^2)^{-3}e^{ik\cdot(x-y)}$ with $c_0>0$, we have $E(K(\cdot,y),v)=(2\pi)^3c_0\,v(y)$. Hence $E=(2\pi)^3c_0\langle\cdot,\cdot\rangle_{\mathcal H_K}$.
(c) Let $X\subset\mathbb T^3$ be finite and $u\in\operatorname{span}\{K(\cdot,x):x\in X\}$; this includes every cardinal function $\psi_i$. Then $E(u,v)=0$ for every $v\in H^3$ with $v|_X=0$.

*Proof.*
(a) We have $\widehat{\partial_Iu}_k=i^mk^I\hat u_k$, where $k^I=k_{i_1}\cdots k_{i_m}$. Parseval gives $\int\partial_Iu\,\partial_Iv=(2\pi)^3\sum_k(k^I)^2\hat u_k\overline{\hat v_k}$. Also $\sum_I(k^I)^2=|k|^{2m}$ and $(\kappa^2+|k|^2)^3=\sum_mc_m|k|^{2m}$.
(b) By Cauchy–Schwarz, $\sum_k|\hat v_k|\le\big((2\pi)^{-3}E(v)\big)^{1/2}\big(\sum_k(\kappa^2+|k|^2)^{-3}\big)^{1/2}<\infty$. The coefficients of $K(\cdot,y)$ are $c_0(\kappa^2+|k|^2)^{-3}e^{-ik\cdot y}$. So $E(K(\cdot,y),v)=(2\pi)^3c_0\sum_ke^{-ik\cdot y}\overline{\hat v_k}=(2\pi)^3c_0v(y)$.
(c) This follows from (b) by linearity. $\square$

## 2. Squared-cutoff identity (analogue of v6 (14)–(15))

Let $\eta\in C^\infty(\mathbb T^3)$, $[m]=\{1,\dots,m\}$, and let $I_P$ be the subsequence of $I$ in positions $P\subseteq[m]$. Define
$$(R_mu)_I=\sum_{\emptyset\ne P\subseteq[m]}\partial_{I_P}\eta\;\partial_{I_{[m]\setminus P}}u,\qquad
(T_mu)_I=\sum_{P\subseteq[m]}\ \sum_{\emptyset\ne K\subsetneq P}\partial_{I_K}\eta\;\partial_{I_{P\setminus K}}\eta\;\partial_{I_{[m]\setminus P}}u .$$
Only sets with $|P|\ge2$ contribute to $T_m$. Also $R_0=T_0=T_1=0$ and $R_1u=u\nabla\eta$.

**Lemma 2 (identity).** For $u\in H^3(\mathbb T^3)$ and each $m\le3$, almost everywhere:
$$|D^m(\eta u)|^2-D^mu\cdot D^m(\eta^2u)=|R_mu|^2-D^mu\cdot T_mu. \tag{2.1}$$
Hence
$$E(\eta u)=E(u,\eta^2u)+Q_\eta(u),\qquad Q_\eta(u):=\sum_{m=1}^3c_m\int_{\mathbb T^3}\big(|R_mu|^2-D^mu\cdot T_mu\big)\,dx. \tag{2.2}$$
Every term of $R_mu$ and $T_mu$ contains a derivative of $\eta$ of order at least 1. So the integrand vanishes off $\operatorname{supp}\nabla\eta$.

*Proof.*
1. By Leibniz, $\partial_I(\eta u)=\eta\,\partial_Iu+(R_mu)_I$.
2. For $P\ne\emptyset$, $\partial_{I_P}(\eta^2)=\sum_{K\subseteq P}\partial_{I_K}\eta\,\partial_{I_{P\setminus K}}\eta=2\eta\,\partial_{I_P}\eta+\sum_{\emptyset\ne K\subsetneq P}(\cdots)$. Therefore $\partial_I(\eta^2u)=\eta^2\partial_Iu+2\eta(R_mu)_I+(T_mu)_I$.
3. Expanding, the terms $\eta^2(\partial_Iu)^2$ and $2\eta\,\partial_Iu\,(R_mu)_I$ cancel. This leaves $(R_mu)_I^2-\partial_Iu\,(T_mu)_I$.
4. Sum over $I$, weight by $c_m$, integrate, and apply Lemma 1(a). $\square$

*Remark.* Let $A=(\kappa^2-\Delta)^3$. From $\eta A\eta=\frac12(\eta^2A+A\eta^2)-\frac12[\eta,[\eta,A]]$ we get $Q_\eta(u)=-\frac12\langle[\eta,[\eta,A]]u,u\rangle$. For $m=1$, (2.1) is the IMS formula $|\nabla\eta|^2u^2$. The double commutator plays the role of v6's $\Xi_t$. Here it is a fourth-order differential operator with coefficients supported in $\operatorname{supp}\nabla\eta$, so its Schwartz kernel lives on the diagonal. Consequently there is no noncore (off-diagonal) term and no kernel-decay estimate is needed.

## 3. Cutoff coefficient bounds (analogue of v6 (2))

Fix $\chi\in C^\infty([0,\infty))$ with $\chi=0$ on $[0,1]$ and $\chi=1$ on $[2,\infty)$. For $z\in\mathbb T^3$ and $0<\rho\le1$, set $\eta(x)=\chi(|x-z|/\rho)$, using the torus distance.
- On $B(z,\pi)$ the torus distance to $z$ equals the Euclidean distance in the chart $z+(-\pi,\pi)^3$.
- $\eta\equiv1$ off $B(z,2\rho)$, and $2\rho<\pi$, so $\eta\in C^\infty(\mathbb T^3)$. Also $\eta=0$ on $\bar B(z,\rho)$, and $D^j\eta$ ($j\ge1$) vanishes off $N:=\{\rho\le|x-z|\le2\rho\}$.

**Lemma 3.**
(a) $|D^j\eta|\le a_j\rho^{-j}$ for $j=1,2,3$. Here $a_j:=\sup_{\mathbb R^3}|D^j\eta_1|<\infty$ with $\eta_1(x)=\chi(|x|)$; for example $a_1=\|\chi'\|_\infty$.
(b) Pointwise, with $\beta_2=2a_1^2$ and $\beta_3=6a_1a_2$:
$$|R_mu|\le\sum_{a=1}^m\tbinom ma\,a_a\rho^{-a}|D^{m-a}u|,\qquad |T_mu|\le\sum_{b=2}^m\tbinom mb\,\beta_b\rho^{-b}|D^{m-b}u|.$$

*Proof.*
(a) In the chart, $\eta(x)=\eta_1((x-z)/\rho)$. The function $\eta_1$ is smooth, being $\equiv0$ on $B(0,1)$, and $D^j\eta_1$ is supported in the compact shell $1\le|x|\le2$.
(b) Fix position sets. After reordering slots, the array $I\mapsto\partial_{I_P}\eta\,\partial_{I_{[m]\setminus P}}u$ is $D^{|P|}\eta\otimes D^{m-|P|}u$, whose Frobenius norm is the product of the two norms. There are $\binom ma$ sets with $|P|=a$. For $T_m$ there are $\binom mb\binom bk$ pairs $(P,K)$ with $|P|=b$ and $|K|=k$, and $\sum_{k=1}^{b-1}\binom bk a_ka_{b-k}=\beta_b$. The triangle inequality and (a) finish the proof. $\square$

## 4. Zeros estimate from Stage 1 (analogue of v6 (3))

**Lemma 4.** There is an absolute constant $C_Z\ge1$ with the following property. Let $Q=a+hQ_1$ with $h>0$, and let $u\in H^3(Q)$ vanish at points $x_1,\dots,x_{10}$ with $|x_\ell-(a+h\xi_\ell)|\le\rho_\star h$. Then
$$\|D^ju\|_{L^2(Q)}\le C_Z\,h^{3-j}\,\|D^3u\|_{L^2(Q)},\qquad j=0,1,2.$$

*Proof.*
1. *Scaling.* Under $y\mapsto a+hy$ both sides scale like $h^{3/2-j}$, so take $a=0$ and $h=1$. Put $\xi'_\ell:=x_\ell$; then $|\xi'_\ell-\xi_\ell|\le\rho_\star$.
2. *Polynomial part.* Choose $p\in P_2$ with $\int_{Q_1}\partial^\alpha(u-p)=0$ for all $|\alpha|\le2$: fix the quadratic coefficients, then the linear ones, then the constant. Put $w=u-p$, so $D^3w=D^3u$.
3. *Poincaré.* Apply Poincaré–Wirtinger on $Q_1$ to the mean-zero components of $D^2w$, $Dw$ and $w$. The constant is $1/\pi$, from the Neumann cosine expansion. This gives $\|D^jw\|\le\pi^{j-3}\|D^3u\|$, hence $\|w\|_{H^2(Q_1)}:=\big(\sum_{j\le2}\|D^jw\|^2\big)^{1/2}\le\|D^3u\|_{L^2(Q_1)}$.
4. *Sobolev.* The embedding $H^2(Q_1)\hookrightarrow C(\bar Q_1)$ in $\mathbb R^3$ gives $\sup|w|\le C_S\|w\|_{H^2}$.
5. *Interpolation.* Since $u(\xi'_\ell)=0$, we have $p(\xi'_\ell)=-w(\xi'_\ell)$ and $p=I_{\xi'}\big(p(\xi'_\ell)\big)_\ell$. Stage 1 (iii), applied to the norm $\|\cdot\|_{H^2(Q_1)}$ on $P_2$ with its constant $C_*$, gives $\|p\|_{H^2}\le C_*\Lambda\max_\ell|w(\xi'_\ell)|\le C_*\Lambda C_S\|w\|_{H^2}$.
6. *Conclusion.* $\|D^ju\|\le\|u\|_{H^2}\le(1+C_*\Lambda C_S)\|D^3u\|$. Take $C_Z=1+C_*\Lambda C_S$. $\square$

## 5. Fill hypothesis and cutoff energy (analogue of v6 (16)–(24))

Let $X\subset\mathbb T^3$ be finite, $z\in\mathbb T^3$, $0<\rho\le1$ and $r>0$. Set $h:=r/\rho_\star$ and $\Sigma:=\{\rho/2\le|x-z|\le5\rho/2\}$, and take $\eta$ as in §3.

- **(F) Fill.** $X\cap\bar B(y,r)\ne\emptyset$ for every $y\in\Sigma$, and $r\le\rho_\star\rho/4$ (equivalently $h\le\rho/4$).
- **(V) Zeros.** $u\in H^3(\mathbb T^3)$ and $u=0$ on $X\setminus B(z,\rho/2)$.
- **(O) Orthogonality.** $E(u,v)=0$ for every $v\in H^3(\mathbb T^3)$ with $v|_X=0$.

If $z=X_i$, the cardinal function $\psi_i$ satisfies (V), and it satisfies (O) by Lemma 1(c).

**Theorem.** Define
- $B_3=(3a_1+3a_2+a_3)^2+6a_1^2+6a_1a_2$,
- $B_2=(2a_1+a_2)^2+2a_1^2$,
- $B_1=a_1^2$,
- $B=B_3+3B_2+3B_1$, and
$$C_\kappa:=\rho_\star^{-2}\,C_Z^2\,B\,(1+\kappa^2/16)^2 .$$

Assume (F) and (V). Then:
(a) $|E(\eta u)-E(u,\eta^2u)|\le C_\kappa\,(r/\rho)^2\,\|D^3u\|^2_{L^2(\Sigma)}$.
(b) If (O) also holds, then $E(\eta u)\le C_\kappa(r/\rho)^2\|D^3u\|^2_{L^2(\Sigma)}\le C_\kappa(r/\rho)^2E(u)$.

*Proof.*

*Step 1 (cubes).* Work in the chart with $z=0$.
- Let $\mathcal Q$ be the set of cubes $Q_m=h(m+Q_1)$, $m\in\mathbb Z^3$, that meet $N$, and let $U=\bigcup\mathcal Q$.
- Each cube has $\operatorname{diam}Q_m=\sqrt3h\le\sqrt3\rho/4<\rho/2$.
- Hence $N\subset U\subset\Sigma\subset\bar B(0,5\rho/2)\subset(-\pi,\pi)^3$, using $5/2<\pi$.
- So the cubes embed in $\mathbb T^3$ with disjoint interiors.

*Step 2 (ten zeros per cube).*
- Fix $Q_m\in\mathcal Q$ and $\ell$. Then $y=h(m+\xi_\ell)\in Q_m\subset\Sigma$.
- By (F) there is $x_\ell\in X$ with $|x_\ell-y|\le r=\rho_\star h$.
- Since $\xi_\ell\in[\frac14,\frac34]^3$ and $\rho_\star<\frac14$, the point $x_\ell$ lies in $Q_m$.
- Therefore $|x_\ell|\ge\rho-\sqrt3h>\rho/2$, and $u(x_\ell)=0$ by (V).
- Apply Lemma 4 on each $Q_m$ and sum over $\mathcal Q$. With $S:=\|D^3u\|_{L^2(U)}$, and using $C_Z\ge1$ for $j=3$:
$$\|D^ju\|_{L^2(N)}\le C_Z\,h^{3-j}S,\qquad j=0,1,2,3. \tag{5.1}$$

*Step 3 (core estimate).* Put $t=h/\rho\le\frac14$. All norms below are in $L^2(N)$, which carries the integrand of $Q_\eta$. Lemma 3(b), Minkowski's inequality and (5.1) give:
$$\|R_3u\|\le C_Z(3a_1+3a_2+a_3)\,tS,\qquad \|T_3u\|\le C_Z(6a_1^2+6a_1a_2)\,t^2S,$$
$$\|R_2u\|\le C_Z(2a_1+a_2)\,htS,\qquad \|T_2u\|\le 2a_1^2C_Z\,ht^2S,\qquad \|D^2u\|\le C_ZhS,\qquad \|R_1u\|\le a_1C_Z\,h^2tS.$$
Apply Cauchy–Schwarz to each term of (2.2):
$$|Q_\eta(u)|\le C_Z^2t^2S^2\big(B_3+3\kappa^2h^2B_2+3\kappa^4h^4B_1\big)\le C_Z^2B\,(1+\kappa^2h^2)^2\,t^2S^2 .$$
Here $t=\rho_\star^{-1}r/\rho$, $h\le\frac14$ and $U\subset\Sigma$. Together with (2.2), this proves (a).

*Step 4.* We have $\eta=0$ on $\bar B(z,\rho)$ and $u=0$ on $X\setminus\bar B(z,\rho)$. So $\eta^2u\in H^3(\mathbb T^3)$ vanishes on $X$, and $E(u,\eta^2u)=0$ by (O). Then (a) and Lemma 1(a) give (b). $\square$

## 6. Remarks

1. **Power $q=2$.** The task records $q=1$ for v6; here $q=2$. In (2.1) the cross term $2\eta\,D^mu\cdot R_mu$ cancels exactly. Every surviving term then carries at least two derivatives of $\eta$, each costing $\rho^{-1}$ and each matched by a factor $h$ from Lemma 4. Since $r/\rho\le1$, the $q=1$ form also holds.
2. **Shape of the fill hypothesis.** The fill radius enters only through $h=r/\rho_\star$. With the alternative Stage 1 constants ($\rho_\star=1/1920$, $\Lambda=1280$), the same proof needs $r\le\rho/7680$, and $C_\kappa$ is recomputed with those values.
3. **Constants.** They depend on $\kappa$, on $\chi$ (through $a_j$), and on absolute constants ($\Lambda$, $C_*$, $C_S$). They do not depend on $n$, $X$, $z$, $\rho$ or $r$. The bound uses only the top-order seminorm on the shell $\Sigma$, which may help a multiscale summation.
4. **External inputs.** Two textbook facts on the unit cube are quoted rather than reproved: Poincaré–Wirtinger, and $H^2\hookrightarrow C$. Stage 1 is used only through the array and part (iii).
5. **Not done here (Stage 3).** A high-probability verification of (F) at the dyadic scales, the treatment of the inner region $B(z,2\rho)$, and any median assembly.

IDENTITY: PROVED
KERNEL_BOUNDS: PROVED (local form: coefficient bounds of Lemma 3; commutator kernel is diagonal, so no decay estimate needed)
CUTOFF_ENERGY: PROVED, q = 2
MINIMAL GAPS: none within Stage 2 (two textbook unit-cube facts quoted; (F) is a hypothesis to be supplied in Stage 3)