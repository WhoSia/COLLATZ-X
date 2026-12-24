/-
Offset-one union bound for balanced merging of shortcut Collatz orbits
(core Lean 4, no Mathlib). See RESEARCH/OFFSET_ONE_REDUCTION.md.

`run h x` is (T^h x, number of odd terms among the first h terms).
x and y are balanced-merged by time h when `run h x = run h y`.
Proved: in every integer window [a, a+N), the number of n with n, n+d not
merged is at most the sum over i < d of the number of m in [a+i, a+i+N)
with m, m+1 not merged. Not proved here: that each such count over a full
period 2^h depends only on residues (the Terras cylinder lemma), so the
passage to f_h(d) <= d f_h(1) uses that external step.
-/

namespace OffsetOne

def T (n : Int) : Int := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

def step (p : Int × Nat) : Int × Nat :=
  (T p.1, p.2 + (if p.1 % 2 = 0 then 0 else 1))

def run : Nat → Int → Int × Nat
  | 0, x => (x, 0)
  | h + 1, x => step (run h x)

/-- Balanced merge by time h (merging is absorbing, so time h suffices). -/
def merged (h : Nat) (x y : Int) : Bool := decide (run h x = run h y)

theorem merged_iff (h : Nat) (x y : Int) : merged h x y = true ↔ run h x = run h y := by
  simp [merged]

theorem merged_trans {h : Nat} {x y z : Int} (hxy : merged h x y = true)
    (hyz : merged h y z = true) : merged h x z = true := by
  rw [merged_iff] at *; exact hxy.trans hyz

/-- If n and n+d are not merged, some consecutive pair n+i, n+i+1 with i<d is not. -/
theorem chain (h : Nat) (n : Int) :
    ∀ d : Nat, merged h n (n + d) = false →
      ∃ i, i < d ∧ merged h (n + i) (n + i + 1) = false := by
  intro d
  induction d with
  | zero => intro hd; simp [merged] at hd
  | succ d ih =>
    intro hd
    cases hm : merged h n (n + d) with
    | false =>
      obtain ⟨i, hi, hb⟩ := ih hm
      exact ⟨i, by omega, hb⟩
    | true =>
      refine ⟨d, by omega, ?_⟩
      cases hc : merged h (n + d) (n + d + 1) with
      | false => rfl
      | true =>
        have := merged_trans hm hc
        have e : n + ((d + 1 : Nat) : Int) = n + d + 1 := by omega
        rw [e] at hd
        rw [this] at hd
        exact absurd hd (by simp)

/-- Number of k < N with P (a + k). -/
def cnt (P : Int → Bool) (a : Int) : Nat → Nat
  | 0 => 0
  | N + 1 => cnt P a N + (if P (a + N) then 1 else 0)

/-- Sum over i < d of cnt (Q i) a N. -/
def sumCnt (Q : Nat → Int → Bool) (a : Int) (N : Nat) : Nat → Nat
  | 0 => 0
  | d + 1 => sumCnt Q a N d + cnt (Q d) a N

/-- Sum over i < d of the indicator of Q i x. -/
def ind (Q : Nat → Int → Bool) (x : Int) : Nat → Nat
  | 0 => 0
  | d + 1 => ind Q x d + (if Q d x then 1 else 0)

theorem ind_pos (Q : Nat → Int → Bool) (x : Int) :
    ∀ d i, i < d → Q i x = true → 1 ≤ ind Q x d := by
  intro d
  induction d with
  | zero => intro i hi; omega
  | succ d ih =>
    intro i hi hq
    simp only [ind]
    by_cases e : i = d
    · subst e; simp [hq]
    · have := ih i (by omega) hq; omega

theorem sumCnt_succ (Q : Nat → Int → Bool) (a : Int) (N : Nat) :
    ∀ d, sumCnt Q a (N + 1) d = sumCnt Q a N d + ind Q (a + N) d := by
  intro d
  induction d with
  | zero => rfl
  | succ d ih => simp only [sumCnt, ind, cnt, ih]; omega

/-- Counting union bound. -/
theorem cnt_le_sumCnt (P : Int → Bool) (Q : Nat → Int → Bool) (d : Nat)
    (hPQ : ∀ x, P x = true → ∃ i, i < d ∧ Q i x = true) (a : Int) :
    ∀ N, cnt P a N ≤ sumCnt Q a N d := by
  intro N
  induction N with
  | zero => simp [cnt]
  | succ N ih =>
    rw [sumCnt_succ]
    simp only [cnt]
    cases hp : P (a + N) with
    | false => simp; omega
    | true =>
      obtain ⟨i, hi, hq⟩ := hPQ _ hp
      have := ind_pos Q (a + N) d i hi hq
      simp; omega

theorem cnt_shift (P : Int → Bool) (a : Int) (i : Nat) :
    ∀ N, cnt (fun x => P (x + i)) a N = cnt P (a + i) N := by
  intro N
  induction N with
  | zero => rfl
  | succ N ih =>
    simp only [cnt, ih]
    have e : a + (N : Int) + (i : Int) = a + (i : Int) + N := by omega
    simp only [e]

/-- Bad pairs at offset d. -/
def badD (h d : Nat) (x : Int) : Bool := !merged h x (x + d)
/-- Bad consecutive pairs. -/
def bad1 (h : Nat) (x : Int) : Bool := !merged h x (x + 1)

/-- Sum over i < d of the bad-consecutive counts in the shifted windows [a+i, a+i+N). -/
def shiftedSum (h : Nat) (a : Int) (N : Nat) : Nat → Nat
  | 0 => 0
  | d + 1 => shiftedSum h a N d + cnt (bad1 h) (a + d) N

theorem sumCnt_eq_shifted (h : Nat) (a : Int) (N : Nat) :
    ∀ d, sumCnt (fun i x => bad1 h (x + i)) a N d = shiftedSum h a N d := by
  intro d
  induction d with
  | zero => rfl
  | succ d ih =>
    simp only [sumCnt, shiftedSum, ih]
    rw [cnt_shift (bad1 h) a d N]

/-- Main theorem: in [a, a+N), #{n : n, n+d not merged by time h} is at most
the sum over i < d of #{m in [a+i, a+i+N) : m, m+1 not merged by time h}. -/
theorem offset_one_union (h d : Nat) (a : Int) (N : Nat) :
    cnt (badD h d) a N ≤ shiftedSum h a N d := by
  rw [← sumCnt_eq_shifted]
  apply cnt_le_sumCnt
  intro x hx
  have hm : merged h x (x + d) = false := by
    simp [badD] at hx; simpa using hx
  obtain ⟨i, hi, hb⟩ := chain h x d hm
  refine ⟨i, hi, ?_⟩
  simp [bad1, hb]

end OffsetOne
