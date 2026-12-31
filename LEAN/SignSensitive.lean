/-! E108 sign-sensitive lemmas, core Lean only (no Mathlib, no placeholder goals).
T e n = n/2 (n even), (3n+e)/2 (n odd), e = 1 or -1.
Checked here: the sign dictionary T(-1)(-n) = -T(1)(n), the orbit of 31 under
T(-1) never reaches 1 (it enters the closed 11-cycle through 17), 155 and 217
reach 1, and the 5-cycle {5,7,10} is a different cycle from the 17-cycle.
NOT checked here: any statement for all q, any census (Rust/Python), and
whether FIVE_SEVEN holds for 3x+1 on the positive integers. -/

def T (e n : Int) : Int := if n % 2 = 0 then n / 2 else (3 * n + e) / 2

def iter (e : Int) : Nat → Int → Int
  | 0, n => n
  | k + 1, n => iter e k (T e n)

def Reaches (e n : Int) : Prop := ∃ k, iter e k n = 1

theorem T_sign (n : Int) : T (-1) (-n) = -(T 1 n) := by
  unfold T; split <;> split <;> omega

theorem iter_sign (k : Nat) : ∀ n : Int, iter (-1) k (-n) = -(iter 1 k n) := by
  induction k with
  | zero => intro n; rfl
  | succ k ih => intro n; simp only [iter]; rw [T_sign]; exact ih _

/-- Closed finite sets: an orbit that enters one never leaves it. -/
def C17 : List Int := [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]
def C5 : List Int := [5, 7, 10]

theorem C17_closed : C17.all (fun n => decide (T (-1) n ∈ C17)) = true := by decide
theorem C5_closed : C5.all (fun n => decide (T (-1) n ∈ C5)) = true := by decide

theorem stays (S : List Int) (hS : S.all (fun n => decide (T (-1) n ∈ S)) = true) :
    ∀ k n, n ∈ S → iter (-1) k n ∈ S := by
  intro k; induction k with
  | zero => intro n h; exact h
  | succ k ih =>
    intro n h; simp only [iter]; apply ih
    have := List.all_eq_true.mp hS n h
    simpa using this

theorem never_one (S : List Int) (hS : S.all (fun n => decide (T (-1) n ∈ S)) = true)
    (h1 : (1 : Int) ∉ S) (n : Int) (hn : n ∈ S) : ¬ Reaches (-1) n := by
  rintro ⟨k, hk⟩
  have := stays S hS k n hn
  rw [hk] at this; exact h1 this

theorem not_reach_34 : ¬ Reaches (-1) 34 := never_one C17 C17_closed (by decide) 34 (by decide)
theorem not_reach_5 : ¬ Reaches (-1) 5 := never_one C5 C5_closed (by decide) 5 (by decide)

theorem iter_add (e : Int) (j : Nat) : ∀ (m : Nat) (n : Int),
    iter e (j + m) n = iter e j (iter e m n) := by
  intro m; induction m with
  | zero => intro n; rfl
  | succ m ih => intro n; exact ih (T e n)

theorem not_reach_31 : ¬ Reaches (-1) 31 := by
  rintro ⟨k, hk⟩
  have h3 : iter (-1) 3 31 = 34 := by decide
  by_cases hk3 : k < 3
  · have : k = 0 ∨ k = 1 ∨ k = 2 := by omega
    rcases this with rfl | rfl | rfl <;> revert hk <;> decide
  · obtain ⟨j, rfl⟩ : ∃ j, k = j + 3 := ⟨k - 3, by omega⟩
    rw [iter_add, h3] at hk
    exact not_reach_34 ⟨j, hk⟩

theorem reach_155 : Reaches (-1) 155 := ⟨12, by decide⟩
theorem reach_217 : Reaches (-1) 217 := ⟨22, by decide⟩

/-- The two non-trivial cycles are disjoint (5 never meets 17). -/
theorem cycles_disjoint : (17 : Int) ∉ C5 ∧ (5 : Int) ∉ C17 := by decide

/-- Sign dictionary consequence: -31 never reaches -1 under 3x+1. -/
theorem neg31_plus_one : ∀ k, iter 1 k (-31) ≠ -1 := by
  intro k h
  have := iter_sign k (-31)
  simp only [Int.neg_neg] at this
  rw [h] at this
  exact not_reach_31 ⟨k, by omega⟩

#print axioms not_reach_31
#print axioms reach_155
#print axioms reach_217
#print axioms neg31_plus_one
#print axioms T_sign
