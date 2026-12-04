import Mathlib

/-! E93: arithmetic of the first inverse threshold and forward low records.
This file checks the scalar bridge, not the infinite orbit packing estimate. -/
namespace CollatzX.RecordFrontier

theorem recordIff (P Q R S : ℤ) (hP : 0<P) (hQ : 0<Q) :
    (P*R)*Q ≤ P*(Q*S) ↔ R≤S := by
  have h1 : (P*R)*Q = (P*Q)*R := by ring
  have h2 : P*(Q*S) = (P*Q)*S := by ring
  rw [h1, h2]
  exact mul_le_mul_left (mul_pos hP hQ)

theorem wordRecordIff (u v : List ℕ) :
    (3 : ℤ)^(u++v).length * (2 : ℤ)^u.sum ≤
      (3 : ℤ)^u.length * (2 : ℤ)^(u++v).sum ↔
    (3 : ℤ)^v.length ≤ (2 : ℤ)^v.sum := by
  simp only [List.length_append, List.sum_append, pow_add]
  exact recordIff _ _ _ _ (by positivity) (by positivity)

theorem earlierGrowth (P Q R S : ℤ) (hR : 0<R) (hQ : 0<Q)
    (hrec : R≤S) (hfull : Q*S<P*R) : Q<P := by
  by_contra! hn
  have h1 := mul_le_mul_of_nonneg_right hn (le_of_lt hR)
  have h2 := mul_le_mul_of_nonneg_left hrec (le_of_lt hQ)
  linarith only [h1, h2, hfull]

theorem positivePrefix (u v : List ℕ)
    (hrec : (3 : ℤ)^v.length ≤ (2 : ℤ)^v.sum)
    (hfull : (2 : ℤ)^(u++v).sum < (3 : ℤ)^(u++v).length) :
    (2 : ℤ)^u.sum < (3 : ℤ)^u.length := by
  simp only [List.length_append, List.sum_append, pow_add] at hfull
  exact earlierGrowth _ _ _ _ (by positivity) (by positivity) hrec hfull

/-- The final step of a first strict inverse contraction must have power <3. -/
theorem lastPowerSmall (P Q T : ℤ) (hQ : 0<Q)
    (hprev : Q≤P) (hfinal : T*P<3*Q) : T<3 := by
  by_contra! hn
  have hP : 0<P := lt_of_lt_of_le hQ hprev
  have h1 := mul_le_mul_of_nonneg_right hn (le_of_lt hP)
  have h2 := mul_le_mul_of_nonneg_left hprev (show 0≤(3 : ℤ) by norm_num)
  linarith only [h1, h2, hfinal]

theorem lastExponentOne (w : List ℕ) (a : ℕ) (ha : 0<a)
    (hprev : (3 : ℤ)^w.length ≤ (2 : ℤ)^w.sum)
    (hfinal : (2 : ℤ)^(w++[a]).sum < (3 : ℤ)^(w++[a]).length) :
    a=1 := by
  have hfinal' : (2 : ℤ)^a * 2^w.sum < 3*3^w.length := by
    simp only [List.sum_append, List.sum_cons, List.sum_nil, add_zero,
      List.length_append, List.length_cons, List.length_nil, zero_add, pow_add,
      pow_one] at hfinal
    nlinarith only [hfinal]
  have hsmall := lastPowerSmall _ _ _ (by positivity) hprev hfinal'
  by_contra hn
  have h2 : 2≤a := by omega
  have he : a=2+(a-2) := by omega
  have hp : (2 : ℤ)^a = 4*2^(a-2) := by
    calc
      (2 : ℤ)^a = 2^(2+(a-2)) := congrArg (fun k : ℕ => (2 : ℤ)^k) he
      _ = 4*2^(a-2) := by rw [pow_add]; norm_num
  have hz : 0 < (2 : ℤ)^(a-2) := by positivity
  omega

/-- If a forward affine factor is >1, its positive offset gives actual growth. -/
theorem realGrowth (P Q x y B : ℤ) (hP : 0<P) (hx : 0<x)
    (hs : P<Q) (hB : 0≤B) (he : P*y=Q*x+B) : x<y := by
  by_contra! hn
  have h1 := mul_le_mul_of_nonneg_left hn (le_of_lt hP)
  have h2 := mul_lt_mul_of_pos_right hs hx
  linarith only [h1, h2, hB, he]

#print axioms recordIff
#print axioms wordRecordIff
#print axioms positivePrefix
#print axioms lastExponentOne
#print axioms realGrowth

end CollatzX.RecordFrontier
