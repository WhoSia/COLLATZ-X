import VariableClock

/-! E95: arithmetic for the finite competitor envelope and common-prefix
separation; E97 collision arithmetic; H-clock arithmetic; and the Hexagon
canonical shortcut endpoint interval. The global chain, packing/counting,
and reciprocal-sum proofs remain paper proofs. -/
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

/-- Arithmetic kernel of E97: cancellation of the odd denominator,
nonzero integer spacing, and a strict mismatch budget. The derivation
of the hypotheses from valuation words is not yet formalized. -/
theorem collisionGap (a r : ℕ) (x z h : ℤ)
    (hne : x ≠ z)
    (hd : (2 : ℤ)^a ∣ 3^r*(x-z))
    (hbound : 3 * |x-z| < h) :
    3*(2 : ℤ)^a < h := by
  obtain ⟨q,hq⟩ := cancelThreePowerTwo a r (x-z) hd
  have hq0 : q ≠ 0 := by
    intro hh
    rw [hh, mul_zero] at hq
    exact hne (sub_eq_zero.mp hq)
  have hp : 0 < (2 : ℤ)^a := by positivity
  have hqa : 1 ≤ |q| := by
    have hs : 0 < |q| := abs_pos.mpr hq0
    omega
  have hge : (2 : ℤ)^a ≤ |x-z| := by
    rw [hq, abs_mul, abs_of_pos hp]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left hqa (le_of_lt hp)
  linarith

/-- The same bound directly in the affine numerator variables. -/
theorem collisionPacking (a r : ℕ) (x z h B C : ℤ)
    (hne : x ≠ z)
    (he : (3 : ℤ)^r*(x-z)=C-B)
    (hd : (2 : ℤ)^a ∣ C-B)
    (hbound : 3 * |C-B| < (3 : ℤ)^r*h) :
    3*(2 : ℤ)^a < h := by
  have hp : 0 < (3 : ℤ)^r := by positivity
  have hd' : (2 : ℤ)^a ∣ (3 : ℤ)^r*(x-z) := by
    rw [he]
    exact hd
  rw [← he, abs_mul, abs_of_pos hp] at hbound
  have hh : (3 : ℤ)^r * (3 * |x-z|) < (3 : ℤ)^r*h := by
    calc
      _ = 3 * ((3 : ℤ)^r * |x-z|) := by ring
      _ < _ := hbound
  exact collisionGap a r x z h hne hd' ((mul_lt_mul_left hp).mp hh)

#print axioms collisionGap
#print axioms collisionPacking

/-- First crossing of an integer clock by steps of size at most three. -/
theorem hClockOvershoot (p c k : ℤ) (hp : p < k)
    (hc : c ≤ p + 3) (hk : k ≤ c) : k ≤ c ∧ c ≤ k + 2 := by
  omega

/-- Affine H-word evaluations with the same carry are unique within
an interval of width strictly less than their dyadic modulus. -/
theorem hClockShellUnique (p q : ℕ) (x x' y y' b : ℤ)
    (h : (2 : ℤ)^p*y = (3 : ℤ)^q*x+b)
    (h' : (2 : ℤ)^p*y' = (3 : ℤ)^q*x'+b)
    (hw : |x'-x| < (2 : ℤ)^p) : x = x' := by
  have hd : (2 : ℤ)^p ∣ (3 : ℤ)^q*(x'-x) := by
    refine ⟨y'-y, ?_⟩
    linarith only [h,h']
  obtain ⟨t,ht⟩ := cancelThreePowerTwo p q (x'-x) hd
  by_contra hne
  have ht0 : t ≠ 0 := by
    intro hz
    rw [hz, mul_zero] at ht
    exact hne (sub_eq_zero.mp ht).symm
  have hp : 0 < (2 : ℤ)^p := by positivity
  have hta : 1 ≤ |t| := by
    have hpos : 0 < |t| := abs_pos.mpr ht0
    omega
  have hge : (2 : ℤ)^p ≤ |x'-x| := by
    rw [ht, abs_mul, abs_of_pos hp]
    simpa only [mul_one] using mul_le_mul_of_nonneg_left hta (le_of_lt hp)
  exact (not_lt_of_ge hge) hw

/-- Arithmetic induction step for the weighted 2/3-clock counting bound. -/
theorem hClockCountStep (u v t : ℚ) (ht : 0 ≤ t)
    (hu : u ≤ (3/4)^2*t) (hv : v ≤ (3/4)^3*t) : u+v ≤ t := by
  norm_num at hu hv
  linarith only [ht, hu, hv]

#print axioms hClockOvershoot
#print axioms hClockShellUnique
#print axioms hClockCountStep


/-- Exact affine shortcut chains. Integrality is enforced by integer states.
No assertion of parity legality is needed for the interval lemma. -/
def ShortChain : List Bool → ℤ → ℤ → Prop
  | [], x, y => y = x
  | b :: bs, x, y =>
      ∃ z, (if b then 2*z = 3*x+1 else 2*z = x) ∧ ShortChain bs z y

def shortWeight : List Bool → ℕ
  | [] => 0
  | false :: bs => shortWeight bs
  | true :: bs => shortWeight bs + 1

/-- A positive integer strictly below r*2^length lands strictly
below r*3^weight. This is the missing interval step in the Hexagon audit. -/
theorem shortcutBox (w : List Bool) (r x y : ℤ)
    (hx : 0 < x) (hb : x < r*(2 : ℤ)^w.length)
    (hc : ShortChain w x y) : 0 < y ∧ y < r*(3 : ℤ)^shortWeight w := by
  induction w generalizing r x y with
  | nil =>
    change y=x at hc
    subst y
    simp only [List.length_nil, pow_zero, mul_one] at hb
    simpa [shortWeight] using And.intro hx hb
  | cons b bs ih =>
    change ∃ z, (if b then 2*z=3*x+1 else 2*z=x) ∧ ShortChain bs z y at hc
    obtain ⟨z,hz,ht⟩ := hc
    have hh : x < (r*(2 : ℤ)^bs.length)*2 := by
      simpa only [List.length_cons,pow_succ,← mul_assoc] using hb
    cases b with
    | false =>
      simp at hz
      have hp : 0 < z := by omega
      have hl : z < r*(2 : ℤ)^bs.length := by omega
      exact ih r z y hp hl ht
    | true =>
      simp at hz
      have hp : 0 < z := by omega
      have hl : z < (3*r)*(2 : ℤ)^bs.length := by
        have hlt : z < 3*(r*(2 : ℤ)^bs.length) := by omega
        calc
          z < 3*(r*(2 : ℤ)^bs.length) := hlt
          _ = (3*r)*(2 : ℤ)^bs.length := by ring
      obtain ⟨hy,hyb⟩ := ih (3*r) z y hp hl ht
      refine ⟨hy,?_⟩
      calc
        y < (3*r)*(3 : ℤ)^shortWeight bs := hyb
        _ = r*(3 : ℤ)^shortWeight (true :: bs) := by
          change (3*r)*(3 : ℤ)^shortWeight bs = r*3^(shortWeight bs+1)
          rw [pow_succ]
          ring

/-- The affine shift preserves integrality along the whole shortcut word. -/
theorem shortcutShift (w : List Bool) (x y d : ℤ) (hc : ShortChain w x y) :
    ShortChain w (x+(2 : ℤ)^w.length*d) (y+(3 : ℤ)^shortWeight w*d) := by
  induction w generalizing x y d with
  | nil =>
    change y=x at hc
    simp [ShortChain,shortWeight,hc]
  | cons b bs ih =>
    change ∃ z, (if b then 2*z=3*x+1 else 2*z=x) ∧ ShortChain bs z y at hc
    obtain ⟨z,hz,ht⟩ := hc
    cases b with
    | false =>
      simp at hz
      refine ⟨z+(2 : ℤ)^bs.length*d,?_,?_⟩
      · simp only [Bool.false_eq_true,if_false,List.length_cons,pow_succ]
        nlinarith only [hz]
      · exact ih z y d ht
    | true =>
      simp at hz
      refine ⟨z+(2 : ℤ)^bs.length*(3*d),?_,?_⟩
      · simp only [if_true,List.length_cons,pow_succ]
        nlinarith only [hz]
      · have h := ih z y (3*d) ht
        have he : y+(3 : ℤ)^shortWeight bs*(3*d) =
            y+(3 : ℤ)^shortWeight (true :: bs)*d := by
          change y+(3 : ℤ)^shortWeight bs*(3*d) = y+3^(shortWeight bs+1)*d
          rw [pow_succ]
          ring
        rw [he] at h
        exact h

/-- Canonical endpoint interval for a positive start strictly inside
the dyadic shell (in particular any odd start for length >= 1). -/
theorem canonicalShortcutEndpoint (w : List Bool) (x y : ℤ)
    (hl : (2 : ℤ)^w.length < x) (hu : x < 2*(2 : ℤ)^w.length)
    (hc : ShortChain w x y) :
    (3 : ℤ)^shortWeight w < y ∧ y < 2*(3 : ℤ)^shortWeight w := by
  have ht := shortcutShift w x y (-1) hc
  have hpos : 0 < x+(2 : ℤ)^w.length*(-1) := by linarith only [hl]
  have hbound : x+(2 : ℤ)^w.length*(-1) < 1*(2 : ℤ)^w.length := by
    linarith only [hu]
  have hh := shortcutBox w 1 _ _ hpos hbound ht
  constructor <;> linarith only [hh.1,hh.2]

#print axioms shortcutBox
#print axioms shortcutShift
#print axioms canonicalShortcutEndpoint

end CollatzX.CompetitorEnvelope
