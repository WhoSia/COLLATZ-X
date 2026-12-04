import VariableClock

/-! Exact inverse valuation words and a first-crossing reduction (E92).
The infinite Haar/counting estimate is a separate paper-and-Python proof. -/
namespace CollatzX.InverseWords
open CollatzX.VariableClock
open CollatzX.BlockLattice

/-- Offset for words in inverse chronological order. -/
def offset : List ℕ → ℤ
  | [] => 0
  | _ :: as => (2 : ℤ)^as.sum + 3*offset as

/-- The inverse steps have positive odd predecessor states. -/
def RevPath : List ℕ → ℤ → ℤ → Prop
  | [], y, x => x = y
  | a :: as, y, x => ∃ z, 0 < z ∧ ValStep 1 a z y ∧ RevPath as z x

theorem offsetNonneg (as : List ℕ) : 0 ≤ offset as := by
  induction as with
  | nil => simp [offset]
  | cons a as ih =>
    change 0 ≤ (2 : ℤ)^as.sum + 3*offset as
    have h : 0 < (2 : ℤ)^as.sum := by positivity
    linarith

/-- Forward evaluation of a legally realized reverse word. -/
theorem revEval (as : List ℕ) (y x : ℤ) (hc : RevPath as y x) :
    (2 : ℤ)^as.sum*y = 3^as.length*x + offset as := by
  induction as generalizing y x with
  | nil =>
    change x=y at hc
    simp [offset, hc]
  | cons a as ih =>
    change ∃ z, 0<z ∧ ValStep 1 a z y ∧ RevPath as z x at hc
    obtain ⟨z, hz, hs, ht⟩ := hc
    have he := ih z x ht
    have hstep := hs.2.2.2
    simp only [List.sum_cons, List.length_cons, offset]
    calc
      (2 : ℤ)^(a+as.sum)*y = 2^as.sum*(2^a*y) := by rw [pow_add]; ring
      _ = 2^as.sum*(3*z+1) := by rw [hstep]
      _ = 3*(2^as.sum*z)+2^as.sum := by ring
      _ = 3^(as.length+1)*x+(2^as.sum+3*offset as) := by rw [he, pow_succ]; ring

/-- Full inverse-word integrality implies legality, with no intermediate
integrality, positivity or oddness assumptions on the predecessor. -/
theorem inverseExact (as : List ℕ) (y x : ℤ)
    (hy : 0<y) (hyodd : y%2=1) (ha : ∀ a ∈ as, 0<a)
    (he : (2 : ℤ)^as.sum*y = 3^as.length*x+offset as) :
    RevPath as y x ∧ 0<x ∧ x%2=1 := by
  induction as generalizing y x with
  | nil =>
    have h : y=x := by simpa [offset] using he
    subst x
    exact ⟨rfl, hy, hyodd⟩
  | cons a as ih =>
    have ha0 := ha a (by simp)
    have hat : ∀ b ∈ as, 0<b := fun b hb => ha b (List.mem_cons_of_mem _ hb)
    have hE : (2 : ℤ)^as.sum*(2^a*y-1) = 3*(3^as.length*x+offset as) := by
      simp only [List.sum_cons, List.length_cons, offset] at he
      rw [pow_add, pow_succ] at he
      linear_combination he
    have hd : (3 : ℤ) ∣ (2 : ℤ)^as.sum*(2^a*y-1) := ⟨_, hE⟩
    obtain ⟨z,hz⟩ := cancelPower 3 2 (-1) 1 (by norm_num) as.sum (2^a*y-1) hd
    have hindex : a = a-1+1 := by omega
    have hpow : (2 : ℤ)^a = 2*2^(a-1) := by
      calc
        (2 : ℤ)^a = 2^(a-1+1) := congrArg (fun n : ℕ => (2 : ℤ)^n) hindex
        _ = 2*2^(a-1) := by rw [pow_succ]; ring
    have hp : 0 < (2 : ℤ)^(a-1) := by positivity
    have hm : 0 < (2 : ℤ)^(a-1)*y := mul_pos hp hy
    have hh : 2*((2 : ℤ)^(a-1)*y)-1 = 3*z := by
      calc
        2*((2 : ℤ)^(a-1)*y)-1 = 2^a*y-1 := by rw [hpow]; ring
        _ = 3*z := hz
    have hzpos : 0<z := by omega
    have hzodd : z%2=1 := by omega
    have htail : (2 : ℤ)^as.sum*z = 3^as.length*x+offset as := by
      rw [hz] at hE
      nlinarith only [hE]
    have hs : ValStep 1 a z y := ⟨ha0, hzodd, hyodd, by linarith only [hz]⟩
    obtain ⟨ht,hxp,hxo⟩ := ih z x hzpos hzodd hat htail
    exact ⟨⟨z,hzpos,hs,ht⟩,hxp,hxo⟩

theorem inverseIff (as : List ℕ) (y x : ℤ)
    (hy : 0<y) (hyodd : y%2=1) (ha : ∀ a ∈ as, 0<a) :
    RevPath as y x ↔ (2 : ℤ)^as.sum*y = 3^as.length*x+offset as :=
  ⟨revEval as y x, fun h => (inverseExact as y x hy hyodd ha h).1⟩

/-- Reverse paths use precisely the original accelerated forward valuation steps. -/
theorem reverseToForward (as : List ℕ) (y x : ℤ)
    (hc : RevPath as y x) : ValChain 1 as.reverse x y := by
  have appendChain (u v : List ℕ) (p r s : ℤ)
      (hu : ValChain 1 u p r) (hv : ValChain 1 v r s) :
      ValChain 1 (u++v) p s := by
    induction u generalizing p with
    | nil =>
      change r=p at hu
      subst p
      exact hv
    | cons a us ih =>
      obtain ⟨z,hz,ht⟩ := hu
      exact ⟨z,hz,ih z ht⟩
  induction as generalizing y x with
  | nil =>
    change x=y at hc
    change y=x
    exact hc.symm
  | cons a as ih =>
    obtain ⟨z,hzp,hs,ht⟩ := hc
    have he : ValChain 1 [a] z y := ⟨y,hs,rfl⟩
    simpa only [List.reverse_cons] using appendChain as.reverse [a] x z y (ih z x ht) he

/-- Coefficient contraction gives a strictly smaller actual positive source. -/
theorem inverseDescent (as : List ℕ) (y x : ℤ)
    (hy : 0<y) (hc : RevPath as y x)
    (hs : (2 : ℤ)^as.sum < 3^as.length) : x<y := by
  have h := revEval as y x hc
  have hn := offsetNonneg as
  have hp : 0 < (3 : ℤ)^as.length := by positivity
  by_contra! hxy
  have h1 := mul_lt_mul_of_pos_right hs hy
  have h2 := mul_le_mul_of_nonneg_left hxy (le_of_lt hp)
  linarith

def Contract (as : List ℕ) : Prop := (2 : ℕ)^as.sum < 3^as.length

/-- Every contracting word has a first contracting prefix. -/
theorem firstContractIndex (as : List ℕ) (hc : Contract as) :
    ∃ k : ℕ, 0<k ∧ k≤as.length ∧ Contract (as.take k) ∧
      ∀ j<k, ¬ Contract (as.take j) := by
  classical
  have h : ∃ k : ℕ, k≤as.length ∧ Contract (as.take k) :=
    ⟨as.length,le_rfl,by simpa using hc⟩
  let k := Nat.find h
  have hk : k≤as.length ∧ Contract (as.take k) := Nat.find_spec h
  have hpos : 0<k := by
    by_contra! hn
    have hz : k=0 := by omega
    have hh := hk.2
    rw [hz] at hh
    simp [Contract] at hh
  refine ⟨k,hpos,hk.1,hk.2,?_⟩
  intro j hj hbad
  have hle : k≤j := Nat.find_min' h ⟨le_trans (le_of_lt hj) hk.1,hbad⟩
  omega

#print axioms revEval
#print axioms inverseExact
#print axioms inverseIff
#print axioms reverseToForward
#print axioms inverseDescent
#print axioms firstContractIndex
end CollatzX.InverseWords
