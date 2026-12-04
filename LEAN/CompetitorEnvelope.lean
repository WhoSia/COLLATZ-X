import VariableClock

/-! E95: arithmetic for the finite competitor envelope and common-prefix
separation. The global optimal-chain decomposition is a paper proof. -/
namespace CollatzX.CompetitorEnvelope
open CollatzX.VariableClock

theorem sourceEnvelope (p q p' q' n m y b b' : ℤ)
    (hq : 0 < q) (hq' : 0 < q') (hy : 0 ≤ y) (hb' : 0 ≤ b')
    (he : p*y=q*n+b) (he' : p'*y=q'*m+b')
    (hcomp : p'*q ≤ p*q') : q*m ≤ q*n+b := by
  have h1 := mul_le_mul_of_nonneg_right hcomp hy
  have h2 : q*(q'*m+b') ≤ q'*(q*n+b) := by
    calc
      q*(q'*m+b') = (p'*q)*y := by rw [← he']; ring
      _ ≤ (p*q')*y := h1
      _ = q'*(q*n+b) := by rw [← he]; ring
  have h3 := mul_nonneg (le_of_lt hq) hb'
  have h4 : q'*(q*m) ≤ q'*(q*n+b) := by nlinarith only [h2,h3]
  exact (mul_le_mul_left hq').mp h4

/-- A larger source can win only by a strict slope improvement that
still places its affine upper envelope above the original source. -/
theorem largerSourceGap (p q p' q' n m y b b' : ℤ)
    (hq : 0 < q) (hq' : 0 < q') (hnm : n < m)
    (hb' : 0 ≤ b') (he' : p'*y=q'*m+b') :
    q*q'*n < q*p'*y := by
  have h1 := mul_lt_mul_of_pos_left hnm (mul_pos hq hq')
  have h2 := mul_nonneg (le_of_lt hq) hb'
  calc
    q*q'*n < q*q'*m := h1
    _ ≤ q*(q'*m+b') := by nlinarith only [h2]
    _ = q*p'*y := by rw [← he']; ring

theorem cancelThreeTwo (a : ℕ) (z : ℤ)
    (h : (2 : ℤ)^a ∣ 3*z) : (2 : ℤ)^a ∣ z := by
  induction a generalizing z with
  | zero => simp
  | succ a ih =>
    obtain ⟨k,hk⟩ := h
    rw [pow_succ] at hk
    have h2 : 3*z=2*((2 : ℤ)^a*k) := by
      calc
        3*z = (2 : ℤ)^a*2*k := hk
        _ = 2*((2 : ℤ)^a*k) := by ring
    have hz : z%2=0 := by omega
    let w := z/2
    have hw : z=2*w := by dsimp [w]; omega
    have hh : (2 : ℤ)^a ∣ 3*w := by
      refine ⟨k,?_⟩
      rw [hw] at h2
      linarith only [h2]
    obtain ⟨l,hl⟩ := ih w hh
    refine ⟨l,?_⟩
    rw [hw,hl,pow_succ]
    ring

theorem cancelThreePowerTwo (a r : ℕ) (z : ℤ)
    (h : (2 : ℤ)^a ∣ 3^r*z) : (2 : ℤ)^a ∣ z := by
  induction r with
  | zero => simpa using h
  | succ r ih =>
    have hh : (2 : ℤ)^a ∣ 3*(3^r*z) := by
      have he : (3 : ℤ)^(r+1)*z=3*(3^r*z) := by rw [pow_succ]; ring
      rw [← he]
      exact h
    exact ih (cancelThreeTwo a _ hh)

/-- Two actual paths with the same valuation word and odd endpoints
have starting values in a common exact power-of-two residue class. -/
theorem commonWordResidue (as : List ℕ) (x x' y y' : ℤ)
    (h : ValChain 1 as x y) (h' : ValChain 1 as x' y')
    (hy : y%2=1) (hy' : y'%2=1) :
    (2 : ℤ)^(as.sum+1) ∣ x'-x := by
  have he := valEval 1 x y as h
  have he' := valEval 1 x' y' as h'
  have hdiff : (3 : ℤ)^as.length*(x'-x) =
      (2 : ℤ)^as.sum*(y'-y) := by linarith only [he,he']
  have hodd : y'-y=2*((y'-y)/2) := by omega
  have hd : (2 : ℤ)^(as.sum+1) ∣ (3 : ℤ)^as.length*(x'-x) := by
    refine ⟨(y'-y)/2,?_⟩
    calc
      (3 : ℤ)^as.length*(x'-x) = (2 : ℤ)^as.sum*(y'-y) := hdiff
      _ = (2 : ℤ)^as.sum*(2*((y'-y)/2)) := congrArg (fun z : ℤ => (2 : ℤ)^as.sum*z) hodd
      _ = (2 : ℤ)^(as.sum+1)*((y'-y)/2) := by rw [pow_succ]; ring
  exact cancelThreePowerTwo (as.sum+1) as.length (x'-x) hd

#print axioms sourceEnvelope
#print axioms largerSourceGap
#print axioms cancelThreePowerTwo
#print axioms commonWordResidue
end CollatzX.CompetitorEnvelope
