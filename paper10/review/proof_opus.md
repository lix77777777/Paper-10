^{1/2}, so r := s²/(4E) ≤ π/4.
2. For |x − ξ| ≤ r we have |f'(x) − s| ≤ (rE)^{1/2} = |s|/2. So on J = [ξ − r, ξ + r], f is strictly monotone with |f'| ≥ |s|/2. Hence for each t > 0, the set {x ∈ J : |f(x)| ≤ t} is an interval of length at most 4t/|s|.
3. By the layer-cake formula, ∫_J f² = ∫₀^∞ 2t·|{|f| > t} ∩ J| dt ≥ ∫₀^{r|s|/2} 2t(2r − 4t/|s|) dt = s²r³/6 = s⁸/(384E³). ∎

Here r = s²/(4E) is the persistence length. With s ≍ 1/h and E ≍ s²/L, r is of order L and the bound is of order L³/h². Any extra mass elsewhere only helps, so "radiation" over the circle does not matter for the lower bound.

**L3 (spline slopes decay geometrically on any mesh).** For n ≥ 3 distinct nodes there is a unique C² periodic cubic interpolant s. Its slopes m_i = s'(x_i) satisfy

|m_i| ≤ Σ_k 2^{1−d(i,k)} |φ_k|, where φ_k = (3/2)(α_k σ_{k−1} + (1−α_k) σ_k) and α_k = g_k/(g_{k−1}+g_k).

Consequently m_i² ≤ (27/2) Σ_k 2^{1−d(i,k)} (σ_{k−1}² + σ_k²).

*Proof.* Equate the one-sided second derivatives from F3 at x_k:

m_{k−1}/g_{k−1} + 2(1/g_{k−1} + 1/g_k) m_k + m_{k+1}/g_k = 3(σ_{k−1}/g_{k−1} + σ_k/g_k).

Divide by 2(1/g_{k−1} + 1/g_k). This gives (I+N)m = φ, where N ≥ 0 has entries only between cyclic neighbours and every row sum equals ½.
- Expand (I+N)⁻¹ as a Neumann series. (N^p)_{ik} = 0 for p < d(i,k), and (N^p)_{ik} ≤ 2^{−p} always. So |(I+N)⁻¹_{ik}| ≤ 2^{1−d(i,k)}.
- Apply Cauchy–Schwarz using Σ_k 2^{1−d(i,k)} ≤ 6.
- By Jensen, φ_k² ≤ (9/4)(σ_{k−1}² + σ_k²). ∎

*Pitfall.* In moment variables M_k = s''(x_k), the forcing is 3(σ_k − σ_{k−1})/(g_{k−1}+g_k). This becomes huge at three nearly coincident nodes, and propagating it with the crude 2^{−d} bound produces spurious log factors. Slope variables avoid this because each φ_k is a convex combination of the adjacent secant slopes.

## 2. Reduction to the spline

**P1.** Let r = f − s, so r vanishes at every node. Then:
- (a) ∫r''² ≤ Λ'(∫s'² + ∫s²), with Λ'_A = max(2κ², κ⁴) and Λ'_B = c_B/c₀.
- (b) ∫r² ≤ (g_max/π)⁴ ∫r''².
- (c) ∫f''² ≤ ∫g''² + Λ'(∫s'² + ∫s²) for every H² interpolant g.

*Proof.*
- f minimises Φ_A(u) = ∫(u''² + 2κ²u'² + κ⁴u²) in case (A), and Φ_B(u) = ∫u''² + λū² with λ = 2πc_B/c₀ in case (B).
- By F4, Φ(f) = ∫s''² + ∫r''² + (nonnegative lower-order terms in f) ≤ Φ(s). Drop the nonnegative terms and use |s̄|² ≤ (2π)⁻¹∫s². This gives (a).
- For (c), argue the same way and add ∫s''² ≤ ∫g''², which is F4 applied with r = g − s.
- For (b): on each I_i, r vanishes at both ends and r' has mean zero. Two Wirtinger inequalities give ∫_{I_i} r² ≤ (g_i/π)⁴ ∫_{I_i} r''². ∎

## 3. Upper bound

**(D) Deterministic bound.** Define c_{kl} = Σ_{a∈{k,k+1}} (2^{1−d(l,a)} + 2^{1−d(l+1,a)}). Then c_{kk} = 6 and Σ_l c_{kl} ≤ 24, and:
- ∫s² ≤ 4π max y² + 6 Σ_k δ_k² g_k + (9/10) D_n, where D_n := Σ_k δ_k² Σ_{l≠k} c_{kl} g_l³/g_k²;
- ∫s'² ≤ 91 Σ_k δ_k² (1/g_k + Σ_{l≠k} c_{kl} g_l/g_k²).

*Proof.* Apply F3 on each I_i, using a² + b² ≤ 2m_i² + 2m_{i+1}² + 4σ_i². Then apply L3 and reindex: Σ_i (g_{i−1}³ + g_i³) m_i² ≤ (27/2) Σ_k σ_k² Σ_l c_{kl} g_l³. The bound on ∫s'² is the same computation with g in place of g³. ∎

D_n is the rigorous form of your Σ L³/h² diagnostic: for each gap, a geometrically weighted local cube of neighbouring gaps, divided by that gap squared.

**Theorem 2 (upper bound).** For ε ∈ (0, ½), P(R_n ≤ 1321 n/ε²) ≥ 1 − 2ε − o(1). Taking ε = 0.24 gives Median(R_n) ≤ 2.3·10⁴ n for n ≥ n₀(K).

*Proof.*
1. On {S ≥ n/2}, g_l³/g_k² = (2π/S) E_l³/E_k² ≤ (4π/n) E_l³/E_k². So D_n ≤ (4π/n) Σ_k V_k, where V_k = δ_k² U_k/E_k² and U_k = Σ_{l≠k} c_{kl} E_l³. U_k is independent of E_k, and E U_k ≤ 6·24 = 144.
2. Tail of V_k: P(V_k > z) ≤ E|δ|·E[U_k^{1/2}]·z^{−½} ≤ (2/√π)·12·z^{−½} = (24/√π) z^{−½}. By L1 with p = ½, Σ_k V_k ≤ 2(24/√π)² n²/ε² = (1152/π) n²/ε² with probability at least 1 − 2ε.
3. Hence (9/10) D_n ≤ (9/10)·4·1152·n/ε² = 4147.2 n/ε². The other terms in the bound on ∫s² are O_P(log n).
4. The same method gives ∫s'² = O_P(n³): the tail-index-½ part is (n/π)·O_P(n²) and the tail-index-1 part is (n/π)·O_P(n log n). With P1(b) and F2, ∫r² = O_P((log n/n)⁴·n³) = o_P(1).
5. R_n = (2π)⁻¹ ∫(s+r)² ≤ π⁻¹(∫s² + ∫r²) ≤ 1320.1 n/ε² + O_P(log n). At ε = 0.24, 1320.1/0.0576 = 22,918 < 2.3·10⁴, and the failure probability is at most 0.48 + o(1). ∎

## 4. Lower bound

**Competitor.** Let g be the C¹ piecewise-cubic Hermite interpolant whose slope at each node is the secant slope of the shorter of the two adjacent intervals. On I_{j*} both end slopes equal σ*, so g is linear there. By F3:

∫g''² ≤ 12 Σ_i g_i⁻¹ [(σ_{i−1}² + σ_i²) 1{g_{i−1} < g_i} + (σ_{i+1}² + σ_i²) 1{g_{i+1} < g_i}].

**P2 (global energy).** For ε ∈ (0, 1/8), P(∫f''² > 7n⁵/ε²) ≤ 4ε + o(1).

*Proof.*
1. By P1(c) and §3, ∫f''² ≤ ∫g''² + O_P(n³). On {S ≤ 2n}, 1/g_i ≤ n/(πE_i), and 1{g_{i−1} < g_i} = 1{E_{i−1} < E_i}.
2. Cross terms: σ_{i−1}²/g_i ≤ (n/π)³ V'_i with V'_i = δ_{i−1}²/(E_{i−1}² E_i). Its tail is P(V'_i > z) ≤ E|δ|·E[E^{−½}]·z^{−½} = 2z^{−½}. By L1, each of the two cross sums is at most 8n²/ε² with probability at least 1 − 2ε. The total cross contribution is at most 12(n/π)³·16n²/ε² = (192/π³) n⁵/ε² ≈ 6.19 n⁵/ε².
3. Diagonal terms: Z_i = δ_i² E_i⁻³ 1{E_{i−1} < E_i}. The indicator gains one power: P(Z_i > z) ≤ ½ E|δ|^{4/3} z^{−2/3}. By L1 with p = 2/3, Σ Z_i = O_P(n^{3/2}), which contributes O_P(n^{9/2}). ∎

This is how the localisation pitfall is avoided. The proof never localises f. It only needs the global energy to be of the same order as the closest-pair energy σ*²/L ≍ n⁵. That holds because a sum with tail index ½ is of the order of its largest term.

**Theorem 1 (lower bound).** Take η = 1/6, c' = 15, ε = 0.07. For n ≥ n₀(K), P(R_n ≥ cn) ≥ 0.54, where c = η⁸ε⁶/(768π·7³·c'⁸) ≈ 3.3·10⁻²⁹. Hence Median(R_n) ≥ cn.

*Proof.*
1. By the mean value theorem, f'(ξ) = σ* for some ξ ∈ I_{j*}. By L2, 2πR_n ≥ σ*⁸/(384E³), where E = ∫f''².
2. Let G = {|δ_{j*}| ≥ η} ∩ {h ≤ c'/n²} ∩ {E ≤ 7n⁵/ε²}. On G, σ*⁸ ≥ η⁸n¹⁶/c'⁸, so R_n ≥ η⁸n/(768π c'⁸ (7/ε²)³) = cn.
3. Probability of G:
   - The N(0,2) density is at most 1/(2√π), so P(|δ_{j*}| < η) ≤ η/√π = 0.094.
   - P(h ≤ c'/n²) → 1 − e^{−15/(2π)} = 0.908.
   - These two events are independent by F2, so they hold together with probability 0.906·0.908 = 0.8226.
   - Subtracting 4ε = 0.28 from P2 gives P(G) ≥ 0.5426 − o(1).
4. Arithmetic: η⁸ = 5.954·10⁻⁷, ε⁶ = 1.176·10⁻⁷, 768π·343 = 8.276·10⁵, c'⁸ = 2.563·10⁹. So c = 7.00·10⁻¹⁴ / 2.121·10¹⁵ = 3.30·10⁻²⁹. ∎

## 5. Corollaries

- **Tightness.** Let η → 0, c' → ∞ and ε → 0 in the same proofs. For every p < 1, P(c_p n ≤ R_n ≤ C_p n) ≥ p for n ≥ n₀(p).
- **E R_n = +∞ for every n ≥ 3 (sketch).**
  - Fix n and let G_t be the event: h ∈ (t/2, t), all other gaps ≥ 1/n, all |y_i| ≤ 1, and |δ_{j*}| ≥ 1. Then P(G_t) ≥ c_n t.
  - On G_t, the bounds of §3–§4 give E ≤ A_n + B_n σ*², which is at most 2B_n σ*² for small t.
  - L2 then gives R_n ≥ c'_n/t².
  - Summing over disjoint dyadic values of t gives Σ_j 2^{−j}·4^j = ∞.
- **Deterministic sandwich.** 2πR_n ≥ max_k σ_k⁸/(384E³), and R_n ≤ π⁻¹[(9/10) D_n + 4π max y² + 6 Σ δ² g + ∫r²].

## 6. Remaining gaps

1. **n₀ is not computed.** Every o(1) comes from a Chebyshev, union or Markov bound with a polynomial rate, so this is bookkeeping only. *Easy.*
2. **The constants are poor:** c ≈ 3·10⁻²⁹ against an observed value of about 0.4. The loss comes from the 8th power in L2 and from using the global energy.
   - Fix: solve the two slope equations at the closest pair, giving m_{j*}, m_{j*+1} = σ*(1 + O(h/L)) + O(h/L)·(neighbouring slopes).
   - Then use the exact Hermite minimum ∫(u − chord)² ≥ g³a²/240 on the adjacent interval, and transfer to f via P1 (∫r² = o_P(1)).
   - This should make c depend only quadratically on η and c'. *Easy–medium.*
3. **Kernel (B) with λ₀ = 0** (pure Green's function on mean-zero H²). Add a mean correction ū·b, where b vanishes at the nodes, has mean 1, is supported on gaps ≥ 1/n, and has ∫b''² = O(n⁴). Here ū = O_P(log n). *Easy.*
4. **A matching lower bound R_n ≳ D_n, and the limit law of R_n/n.** OPEN. The limit should be a functional of the Poisson limit of rescaled close pairs, their neighbouring gaps and their labels. This needs:
   - exact local asymptotics near each close pair;
   - non-cancellation between distant dipoles (via the L3 decay);
   - point-process convergence;
   - truncation via L1.

   *Medium–hard.*
5. **Smoother kernels (ν ≥ 5/2).** L2 extends, but three nearly coincident nodes then force curvature that persists, so the exponent may change. OPEN; do not extrapolate from this proof. *Medium–hard.*
6. **κ = κ_n → ∞.** P1 needs κ·g_max → 0, so growing κ is not covered. *Medium.*

LOWER BOUND: PROVED. UPPER (median) BOUND: PROVED. Both hold for n ≥ n₀(K), with n₀ not computed and the constants explicit but crude.