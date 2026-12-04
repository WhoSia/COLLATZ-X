import Mathlib

/-! E96: exact finite-state certificate for the mod-27 occupation bound.
The height-dependent exit-time corollary is a paper proof. -/
namespace CollatzX.Return27

def potential (r : ℕ) : ℤ :=
  match r with
  | 2 | 8 | 11 | 22 => 1
  | 13 | 17 => 2
  | 20 | 26 => 3
  | _ => 0

def nextResidue (r : ℕ) (b : Bool) : ℕ :=
  (14 * (if b then 3*r+1 else r)) % 27

def step (r : Fin 27) (b : Bool) : Fin 27 :=
  ⟨nextResidue r.val b, Nat.mod_lt _ (by decide)⟩

def weight (r : Fin 27) (b : Bool) : ℤ :=
  (if b then 1 else -1) -
  (if r.val = 20 then 2 else 0) -
  (if r.val = 26 ∧ b = true then 1 else 0)

theorem unitTransition : ∀ (r : Fin 27) (b : Bool),
    r.val % 3 ≠ 0 → (step r b).val % 3 ≠ 0 := by decide

theorem edgeCertificate : ∀ (r : Fin 27) (b : Bool),
    r.val % 3 ≠ 0 →
    weight r b ≤ potential (step r b).val - potential r.val := by decide

theorem potentialRange : ∀ r : Fin 27, 0 ≤ potential r.val ∧ potential r.val ≤ 3 := by decide

theorem exit26 :
    nextResidue 26 false = 13 ∧
    nextResidue 13 false = 20 ∧ nextResidue 13 true = 20 := by decide

theorem actualResidue (x y : ℕ) (b : Bool)
    (he : 2*y = if b then 3*x+1 else x) :
    y % 27 = nextResidue (x % 27) b := by
  cases b <;> simp [nextResidue] at * <;> omega

def walkEnd (r : Fin 27) : List Bool → Fin 27
  | [] => r
  | b :: bs => walkEnd (step r b) bs

def walkWeight (r : Fin 27) : List Bool → ℤ
  | [] => 0
  | b :: bs => weight r b + walkWeight (step r b) bs

theorem walkBound (r : Fin 27) (bs : List Bool) (hu : r.val % 3 ≠ 0) :
    walkWeight r bs ≤ potential (walkEnd r bs).val - potential r.val := by
  induction bs generalizing r with
  | nil => simp [walkWeight, walkEnd]
  | cons b bs ih =>
    have he := edgeCertificate r b hu
    have ht := ih (step r b) (unitTransition r b hu)
    simp only [walkWeight, walkEnd]
    linarith

theorem globalBound (r : Fin 27) (bs : List Bool) (hu : r.val % 3 ≠ 0) :
    walkWeight r bs ≤ 3 := by
  have h := walkBound r bs hu
  have h1 := (potentialRange r).1
  have h2 := (potentialRange (walkEnd r bs)).2
  linarith

theorem rationalCutoffs :
    (10/3 : ℚ)^3 * (5/6)^20 < 1 ∧
    (10/3 : ℚ)^5 * (5/6)^34 < 1 ∧
    (5/3 : ℚ)^3 < 5 ∧ (5/3 : ℚ)^5 < 13 := by norm_num

#print axioms edgeCertificate
#print axioms actualResidue
#print axioms exit26
#print axioms walkBound
#print axioms globalBound
#print axioms rationalCutoffs

end CollatzX.Return27
