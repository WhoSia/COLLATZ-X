import Mathlib.Tactic.Ring
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Algebra.Order.Group.Unbundled.Int
import Mathlib.Algebra.Ring.Parity

/-!
# Rotation-difference localization: divisibility core (RESEARCH/ROTATION_LOCALIZATION.md)

A shortcut parity word `w : List Bool` (true = odd step `x ↦ (3x+1)/2`, false = `x ↦ x/2`)
has cycle numerator `numer w` and denominator `den w = 2^|w| - 3^(ones w)`; its rational cycle
point is `numer w / den w`. This file checks, for arbitrary words:

* `rot1_identity`: `2 * numer (rot1 w) = 3^[b] * numer w + [b] * den w` for `w = b :: v`;
* `den_rotN`: the denominator is rotation invariant;
* `dvd_numer_rotN`: if `den w` is coprime to 2 and divides `numer w`, it divides the numerator
  of every rotation (all cycle elements are integers);
* `lemmaA_core`: under the same hypotheses, if a rotation difference equals `2^a * 3^b * y`
  with `y ≠ 0` and `den w` coprime to 3, then `|den w| ≤ |y|`.

The size bound `|y| ≤ σ 3^d 2^σ` of Lemma A and the near-Christoffel corollary are paper
proofs plus Rust/Python checks; they are not formalized here.
-/

namespace CollatzX.RotLoc

/-- Number of odd steps. -/
def ones : List Bool → ℕ
  | [] => 0
  | b :: v => (if b then 1 else 0) + ones v

/-- Cycle numerator: `numer (b :: v) = [b] * 3^(ones v) + 2 * numer v`. -/
def numer : List Bool → ℤ
  | [] => 0
  | b :: v => (if b then (3 : ℤ) ^ ones v else 0) + 2 * numer v

/-- Cycle denominator `2^n - 3^u`. -/
def den (w : List Bool) : ℤ := 2 ^ w.length - 3 ^ ones w

/-- Rotation by one letter. -/
def rot1 : List Bool → List Bool
  | [] => []
  | b :: v => v ++ [b]

/-- Rotation by `k` letters. -/
def rotN : ℕ → List Bool → List Bool
  | 0, w => w
  | k + 1, w => rot1 (rotN k w)

theorem ones_append_single (v : List Bool) (b : Bool) :
    ones (v ++ [b]) = ones v + (if b then 1 else 0) := by
  induction v with
  | nil => simp [ones]
  | cons a v ih => simp only [List.cons_append, ones, ih]; omega

theorem numer_append_single (v : List Bool) (b : Bool) :
    numer (v ++ [b]) = (if b then (3 : ℤ) else 1) * numer v
      + (if b then (2 : ℤ) ^ v.length else 0) := by
  induction v with
  | nil => cases b <;> simp [numer, ones]
  | cons a v ih =>
    simp only [List.cons_append, numer, ih, ones_append_single, List.length_cons]
    cases a <;> cases b <;> simp <;> ring

theorem ones_rot1 (w : List Bool) : ones (rot1 w) = ones w := by
  cases w with
  | nil => rfl
  | cons b v => simp only [rot1, ones_append_single, ones]; omega

theorem length_rot1 (w : List Bool) : (rot1 w).length = w.length := by
  cases w with
  | nil => rfl
  | cons b v => simp [rot1]

theorem den_rot1 (w : List Bool) : den (rot1 w) = den w := by
  simp only [den, ones_rot1, length_rot1]

theorem den_rotN (k : ℕ) (w : List Bool) : den (rotN k w) = den w := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [rotN, den_rot1, ih]

/-- The one-step shortcut recurrence, written over the integers. -/
theorem rot1_identity (b : Bool) (v : List Bool) :
    2 * numer (rot1 (b :: v)) =
      (if b then (3 : ℤ) else 1) * numer (b :: v) + (if b then (1 : ℤ) else 0) * den (b :: v) := by
  simp only [rot1, numer_append_single, numer, den, ones, List.length_cons]
  cases b <;> simp <;> ring

theorem dvd_numer_rot1 (w : List Bool) (h2 : IsCoprime (den w) 2) (h : den w ∣ numer w) :
    den w ∣ numer (rot1 w) := by
  cases w with
  | nil => simp [rot1, numer]
  | cons b v =>
    have key : den (b :: v) ∣ 2 * numer (rot1 (b :: v)) := by
      rw [rot1_identity]
      exact dvd_add (dvd_mul_of_dvd_right h _) (dvd_mul_left _ _)
    exact h2.dvd_of_dvd_mul_left key

/-- Integrality propagates to every rotation: all cycle elements are integers. -/
theorem dvd_numer_rotN (w : List Bool) (h2 : IsCoprime (den w) 2) (h : den w ∣ numer w) :
    ∀ k, den w ∣ numer (rotN k w) := by
  intro k
  induction k with
  | zero => exact h
  | succ k ih =>
    have h2' : IsCoprime (den (rotN k w)) 2 := by rw [den_rotN]; exact h2
    have ih' : den (rotN k w) ∣ numer (rotN k w) := by rw [den_rotN]; exact ih
    have := dvd_numer_rot1 (rotN k w) h2' ih'
    rw [den_rotN] at this
    simpa [rotN] using this

/-- Removing powers of 2 and 3 keeps divisibility by a modulus coprime to 6. -/
theorem dvd_strip (d y : ℤ) (a b : ℕ) (h2 : IsCoprime d 2) (h3 : IsCoprime d 3)
    (h : d ∣ 2 ^ a * 3 ^ b * y) : d ∣ y := by
  induction a with
  | zero =>
    induction b with
    | zero => simpa using h
    | succ b ihb =>
      apply ihb
      have : d ∣ 3 * (2 ^ 0 * 3 ^ b * y) := by
        have e : (2 : ℤ) ^ 0 * 3 ^ (b + 1) * y = 3 * (2 ^ 0 * 3 ^ b * y) := by ring
        rwa [e] at h
      exact h3.dvd_of_dvd_mul_left this
  | succ a iha =>
    apply iha
    have e : (2 : ℤ) ^ (a + 1) * 3 ^ b * y = 2 * (2 ^ a * 3 ^ b * y) := by ring
    rw [e] at h
    exact h2.dvd_of_dvd_mul_left h

/-- Lemma A, divisibility half: a nonzero stripped rotation difference is at least `|den w|`. -/
theorem lemmaA_core (w : List Bool) (h2 : IsCoprime (den w) 2) (h3 : IsCoprime (den w) 3)
    (h : den w ∣ numer w) (m k a b : ℕ) (y : ℤ)
    (hy : numer (rotN k w) - numer (rotN m w) = 2 ^ a * 3 ^ b * y) (hy0 : y ≠ 0) :
    |den w| ≤ |y| := by
  have hk := dvd_numer_rotN w h2 h k
  have hm := dvd_numer_rotN w h2 h m
  have hdiff : den w ∣ 2 ^ a * 3 ^ b * y := hy ▸ dvd_sub hk hm
  have hdy : |den w| ∣ y := (abs_dvd _ _).mpr (dvd_strip _ _ a b h2 h3 hdiff)
  by_contra hlt
  push_neg at hlt
  exact hy0 (Int.eq_zero_of_abs_lt_dvd hdy hlt)

/-- For a nonempty word the denominator is coprime to 2. -/
theorem den_coprime_two (w : List Bool) (hn : 0 < w.length) : IsCoprime (den w) 2 := by
  obtain ⟨s, hs⟩ : Odd ((3 : ℤ) ^ ones w) := Odd.pow ⟨1, by decide⟩
  obtain ⟨n, hn'⟩ : ∃ n, w.length = n + 1 := ⟨w.length - 1, by omega⟩
  refine ⟨-1, 2 ^ n - s, ?_⟩
  simp only [den, hn', hs, pow_succ]
  ring

/-- Small sanity instance: the trivial cycle word `[true, false]` has `numer = den = 1`. -/
example : numer [true, false] = 1 ∧ den [true, false] = 1 := by decide

end CollatzX.RotLoc

#print axioms CollatzX.RotLoc.rot1_identity
#print axioms CollatzX.RotLoc.dvd_numer_rotN
#print axioms CollatzX.RotLoc.dvd_strip
#print axioms CollatzX.RotLoc.lemmaA_core
#print axioms CollatzX.RotLoc.den_coprime_two
