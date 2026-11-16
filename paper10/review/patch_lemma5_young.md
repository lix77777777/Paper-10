# Patch for Hydrogen Lemma 5 (written 2026-11-16 KST, after the grokx referee)

The grokx referee (review/ref_hydrogen_grokx.md) accepts the cubic (B3) skeleton and the Case A slope expansions, but flags that Lemma 5 drops the cross term 2 u v ⟨ψ1,ψ2⟩ (and likewise for ψ3,ψ4). Even/odd components are orthogonal, but ψ1 is not orthogonal to ψ2. The following Young step closes the lower bound in the form already stated in Lemma 5. It uses only estimates already claimed in that lemma (∫ψ2²,∫ψ4² ≥ m³/48000 and ∫ψ1²,∫ψ3² ≤ C m).

On a single interval, f_even = u_+ ψ1 + v_- ψ2. For any two vectors,
  ||v ψ2||² = ||(uψ1+vψ2) - uψ1||² ≤ 2||uψ1+vψ2||² + 2||uψ1||²,
hence
  ||u_+ ψ1 + v_- ψ2||² ≥ (1/2) v_-² ||ψ2||² − ||u_+ ψ1||².
The same bound holds for f_odd = u_- ψ3 + v_+ ψ4. Adding and using even/odd orthogonality,
  ∫_{I} f_A² ≥ (1/2)(v_-² ||ψ2||² + v_+² ||ψ4||²) − C m (u_+² + u_-²)
              ≥ (m³ / 96000)(v_-² + v_+²) − C m (y_i² + y_{i+1}²)/2.
Since v_-² + v_+² = (s_i² + s_{i+1}²)/2 ≥ s_i²/2, this is
  ∫_{I} f_A² ≥ (m³ / 192000) s_i² − C' m (y_i² + y_{i+1}²),
which is the claimed shape (only the universal constants change). Combined with the referee’s confirmation of the Taylor lower bound on ||ψ2||,||ψ4|| and of the Case A 2×2 expansion s_2=Δ_1(1+o(1)), the Matérn lower bound on E_low then goes through exactly as in Hydrogen §6, with a smaller (still positive) c_κ.

Remaining Case A items flagged by the referee and not patched here: the unexpanded z≥1 bound on |ψ4''|, which the referee called fixable rather than a counter-example; and the (B1)/(B2) upper-median budget, fixed by raising the Markov threshold (e.g. 6392 n) so that P(E^c)+Markov stays ≤1/2. The (B3) cubic upper bound was already accepted (Median ≤ 3196 n for n≥32).
