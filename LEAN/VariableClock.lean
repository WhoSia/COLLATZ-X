import BlockLattice

/-! E91: variable-cost odd valuation chains and modular phase transport.
Odd endpoints are explicit; no equal-clock block assumption. -/
namespace CollatzX.VariableClock

open CollatzX.BlockLattice

def ValStep (q : ℤ) (a : ℕ) (x y : ℤ) : Prop :=
  0 < a ∧ x % 2 = 1 ∧ y % 2 = 1 ∧ (2 : ℤ)^a * y = 3*x+q

def ValChain (q : ℤ) : List ℕ → ℤ → ℤ → Prop
  | [], x, y => y = x
  | a :: as, x, y => ∃ z, ValStep q a x z ∧ ValChain q as z y

def numerator : List ℕ → ℤ
  | [] => 0
  | a :: as => 3^as.length + 2^a * numerator as

/-- Odd endpoints certify the exact power of two, not just a divisor. -/
theorem largerExponentImpossible (a b : ℕ) (x y : ℤ)
    (hab : a < b) (hx : x % 2 = 1)
    (he : (2 : ℤ)^a*x = 2^b*y) : False := by
  have hs : b = a+(b-a) := by omega
  have hp : (2 : ℤ)^b = 2^a*2^(b-a) := by
    calc
      (2 : ℤ)^b = 2^(a+(b-a)) := congrArg (fun k : ℕ => (2 : ℤ)^k) hs
      _ = 2^a*2^(b-a) := pow_add _ _ _
  have hh : x = (2 : ℤ)^(b-a)*y := by
    apply mul_left_cancel₀ (show (2 : ℤ)^a ≠ 0 by positivity)
    calc
      (2 : ℤ)^a*x = 2^b*y := he
      _ = 2^a*(2^(b-a)*y) := by rw [hp]; ring
  have hk : b-a = (b-a-1)+1 := by omega
  have hp2 : (2 : ℤ)^(b-a) = 2^(b-a-1)*2 := by
    calc
      (2 : ℤ)^(b-a) = 2^((b-a-1)+1) := congrArg (fun k : ℕ => (2 : ℤ)^k) hk
      _ = 2^(b-a-1)*2 := pow_succ _ _
  have hx2 : x = 2*((2 : ℤ)^(b-a-1)*y) := by rw [hh, hp2]; ring
  omega

theorem valStepUnique (q x y z : ℤ) (a b : ℕ)
    (ha : ValStep q a x y) (hb : ValStep q b x z) : a=b ∧ y=z := by
  have he : (2 : ℤ)^a*y = 2^b*z := ha.2.2.2.trans hb.2.2.2.symm
  have hab : a=b := by
    rcases lt_trichotomy a b with h | h | h
    · exact (largerExponentImpossible a b y z h ha.2.2.1 he).elim
    · exact h
    · exact (largerExponentImpossible b a z y h hb.2.2.1 he.symm).elim
  subst b
  exact ⟨rfl, mul_left_cancel₀ (show (2 : ℤ)^a ≠ 0 by positivity) he⟩

/-- Arbitrary exact valuation words, including variable costs. -/
theorem valEval (q x y : ℤ) (as : List ℕ)
    (hc : ValChain q as x y) :
    (2 : ℤ)^as.sum*y = 3^as.length*x+q*numerator as := by
  induction as generalizing x y with
  | nil =>
    change y=x at hc
    simp [numerator, hc]
  | cons a as ih =>
    change ∃ z, ValStep q a x z ∧ ValChain q as z y at hc
    obtain ⟨z, hz, ht⟩ := hc
    have hs := hz.2.2.2
    have he := ih z y ht
    simp only [List.sum_cons, List.length_cons, numerator]
    calc
      (2 : ℤ)^(a+as.sum)*y = 2^a*(2^as.sum*y) := by rw [pow_add]; ring
      _ = 2^a*(3^as.length*z+q*numerator as) := by rw [he]
      _ = 3^as.length*(2^a*z)+q*2^a*numerator as := by ring
      _ = 3^(as.length+1)*x+q*(3^as.length+2^a*numerator as) := by
        rw [hs, pow_succ]; ring

theorem valClosed (q x : ℤ) (as : List ℕ)
    (hc : ValChain q as x x) :
    ((2 : ℤ)^as.sum-3^as.length)*x = q*numerator as := by
  have he := valEval q x x as hc
  rw [sub_mul, he]
  ring

def shifted (P q x : ℤ) : ℤ := (P-3)*x-q

/-- A common residue of the variable powers gives a fixed modular multiplier. -/
theorem phaseEdge (M P q x y : ℤ) (a : ℕ)
    (ha : ValStep q a x y) (hM : M ∣ (2 : ℤ)^a-P) :
    M ∣ P*shifted P q y-3*shifted P q x := by
  obtain ⟨k, hk⟩ := hM
  have he := ha.2.2.2
  refine ⟨-k*(P-3)*y, ?_⟩
  calc
    P*shifted P q y-3*shifted P q x =
        (P-3)*(P*y-(2 : ℤ)^a*y) := by unfold shifted; nlinarith [congrArg (fun z : ℤ => (P-3)*z) he]
    _ = -(P-3)*((2 : ℤ)^a-P)*y := by ring
    _ = M*(-k*(P-3)*y) := by rw [hk]; ring

theorem phaseTransport (M P q x y : ℤ) (as : List ℕ)
    (hc : ValChain q as x y)
    (hM : ∀ a ∈ as, M ∣ (2 : ℤ)^a-P) :
    M ∣ P^as.length*shifted P q y-3^as.length*shifted P q x := by
  induction as generalizing x y with
  | nil =>
    change y=x at hc
    simp [hc]
  | cons a as ih =>
    change ∃ z, ValStep q a x z ∧ ValChain q as z y at hc
    obtain ⟨z, hz, ht⟩ := hc
    obtain ⟨k, hk⟩ := phaseEdge M P q x z a hz (hM a (by simp))
    obtain ⟨l, hl⟩ := ih z y ht (fun b hb => hM b (List.mem_cons_of_mem _ hb))
    refine ⟨P*l+3^as.length*k, ?_⟩
    simp only [List.length_cons]
    calc
      P^(as.length+1)*shifted P q y-3^(as.length+1)*shifted P q x =
          P*(P^as.length*shifted P q y-3^as.length*shifted P q z)+
          3^as.length*(P*shifted P q z-3*shifted P q x) := by
        rw [pow_succ, pow_succ]; ring
      _ = M*(P*l+3^as.length*k) := by rw [hl, hk]; ring

theorem phaseClosed (M P q x : ℤ) (as : List ℕ)
    (hc : ValChain q as x x)
    (hM : ∀ a ∈ as, M ∣ (2 : ℤ)^a-P) :
    M ∣ (P^as.length-3^as.length)*shifted P q x := by
  rw [sub_mul]
  exact phaseTransport M P q x x as hc hM

/-- A Bézout form of the reduced-modulus condition avoids division side conditions. -/
theorem gcdCofactor (M u c : ℤ) (hd : M ∣ c*u) :
    M ∣ c*(Int.gcd M u : ℤ) := by
  obtain ⟨k, hk⟩ := hd
  refine ⟨c*Int.gcdA M u+k*Int.gcdB M u, ?_⟩
  calc
    c*(Int.gcd M u : ℤ) =
        c*(M*Int.gcdA M u+u*Int.gcdB M u) := by rw [Int.gcd_eq_gcd_ab]
    _ = c*M*Int.gcdA M u+(c*u)*Int.gcdB M u := by ring
    _ = M*(c*Int.gcdA M u+k*Int.gcdB M u) := by rw [hk]; ring

theorem phaseGcdClosed (M P q x : ℤ) (as : List ℕ)
    (hc : ValChain q as x x)
    (hM : ∀ a ∈ as, M ∣ (2 : ℤ)^a-P) :
    M ∣ (P^as.length-3^as.length)*(Int.gcd M (shifted P q x) : ℤ) :=
  gcdCofactor M (shifted P q x) _ (phaseClosed M P q x as hc hM)

/-- Pure word congruence, no actual orbit hypothesis. -/
theorem numeratorPhase (M P : ℤ) (as : List ℕ)
    (hM : ∀ a ∈ as, M ∣ (2 : ℤ)^a-P) :
    M ∣ (P-3)*numerator as-((2 : ℤ)^as.sum-3^as.length) := by
  induction as with
  | nil => simp [numerator]
  | cons a as ih =>
    obtain ⟨k, hk⟩ := hM a (by simp)
    obtain ⟨l, hl⟩ := ih (fun b hb => hM b (List.mem_cons_of_mem _ hb))
    refine ⟨2^a*l-3^as.length*k, ?_⟩
    simp only [List.sum_cons, List.length_cons, numerator]
    calc
      (P-3)*(3^as.length+2^a*numerator as)-((2 : ℤ)^(a+as.sum)-3^(as.length+1)) =
        2^a*((P-3)*numerator as-((2 : ℤ)^as.sum-3^as.length))-
        3^as.length*((2 : ℤ)^a-P) := by rw [pow_add, pow_succ]; ring
      _ = M*(2^a*l-3^as.length*k) := by rw [hl, hk]; ring

/-- c is the common factor removed from the raw affine numerator/denominator. -/
theorem reducedNumeratorPhase (M P q c x : ℤ) (as : List ℕ)
    (hD : (2 : ℤ)^as.sum-3^as.length=c*q)
    (hB : numerator as=c*x)
    (hM : ∀ a ∈ as, M ∣ (2 : ℤ)^a-P) :
    M ∣ c*shifted P q x := by
  have h := numeratorPhase M P as hM
  rw [hD, hB] at h
  have he : c*shifted P q x = (P-3)*(c*x)-c*q := by unfold shifted; ring
  rw [he]
  exact h

theorem oneEdgeGap (M q x y : ℤ) (ha : ValStep q 1 x y)
    (hd : M ∣ y-x) : M ∣ x+q := by
  obtain ⟨k, hk⟩ := hd
  have he := ha.2.2.2
  norm_num at he
  refine ⟨2*k, ?_⟩
  calc
    x+q = 2*(y-x) := by linarith
    _ = M*(2*k) := by rw [hk]; ring

#print axioms valStepUnique
#print axioms valEval
#print axioms valClosed
#print axioms phaseTransport
#print axioms phaseGcdClosed
#print axioms numeratorPhase
#print axioms reducedNumeratorPhase
#print axioms oneEdgeGap

end CollatzX.VariableClock
