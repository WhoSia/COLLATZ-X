/-
Offset-one union bound for balanced merging of shortcut Collatz orbits
(core Lean 4, no Mathlib). See RESEARCH/OFFSET_ONE_REDUCTION.md.

`run h x` is (T^h x, number of odd terms among the first h terms).
x and y are balanced-merged by time h when `run h x = run h y`.
Proved: in every integer window [a, a+N), the number of n with n, n+d not
merged is at most the sum over i < d of the number of m in [a+i, a+i+N)
with m, m+1 not merged (`offset_one_union`). With the pair form of the
Terras cylinder lemma (`run_shift`, `merged_shift`) every window of length
2^h has the same count, giving f_h(d) <= d f_h(1) (`offset_one_period`).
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

theorem T_shift (v P m : Int) :
    T (v + 2 * (P * m)) = T v + (if v % 2 = 0 then P * m else 3 * (P * m)) := by
  unfold T
  by_cases hv : v % 2 = 0
  · have h1 : (v + 2 * (P * m)) % 2 = 0 := by omega
    simp [hv, h1]; omega
  · have h1 : ¬ (v + 2 * (P * m)) % 2 = 0 := by omega
    simp [hv, h1]; omega

/-- Pair form of the Terras cylinder lemma: shifting the start by 2^h m shifts
T^h by 3^s m and keeps the odd count s. -/
theorem run_shift : ∀ (h : Nat) (x m : Int),
    run h (x + 2 ^ h * m) = ((run h x).1 + 3 ^ (run h x).2 * m, (run h x).2) := by
  intro h
  induction h with
  | zero => intro x m; simp [run]
  | succ h ih =>
    intro x m
    have e : x + 2 ^ (h + 1) * m = x + 2 ^ h * (2 * m) := by
      rw [Int.pow_succ]; rw [Int.mul_assoc, Int.mul_comm 2 m]
    rw [e]
    simp only [run]
    rw [ih x (2 * m)]
    obtain ⟨v, s⟩ := run h x
    simp only [step]
    have e2 : (3 : Int) ^ s * (2 * m) = 2 * (3 ^ s * m) := by
      rw [Int.mul_left_comm]
    rw [e2, T_shift]
    have par : (v + 2 * (3 ^ s * m)) % 2 = v % 2 := by omega
    rw [par]
    by_cases hv : v % 2 = 0
    · simp [hv]
    · have e3 : (3 : Int) ^ (s + 1) * m = 3 * (3 ^ s * m) := by
        rw [Int.pow_succ, Int.mul_comm ((3 : Int) ^ s) 3, Int.mul_assoc]
      simp [hv, e3]

theorem merged_shift (h : Nat) (x y m : Int) :
    merged h (x + 2 ^ h * m) (y + 2 ^ h * m) = merged h x y := by
  simp only [merged, run_shift]
  obtain ⟨v, s⟩ := run h x
  obtain ⟨w, t⟩ := run h y
  simp only [Prod.mk.injEq]
  by_cases hst : s = t
  · subst hst
    have : (v + 3 ^ s * m = w + 3 ^ s * m) ↔ v = w := by omega
    simp [this]
  · simp [hst]

theorem bad1_periodic (h : Nat) (x : Int) : bad1 h (x + 2 ^ h) = bad1 h x := by
  have := merged_shift h x (x + 1) 1
  simp only [Int.mul_one] at this
  have e : x + 1 + 2 ^ h = x + 2 ^ h + 1 := by omega
  rw [e] at this
  simp [bad1, this]

/-- A full-period window count does not depend on its start. -/
theorem cnt_period (P : Int → Bool) (p : Nat) (hP : ∀ x, P (x + p) = P x) (a : Int) :
    ∀ i : Nat, cnt P (a + i) p = cnt P a p := by
  have step1 : ∀ b : Int, ∀ N : Nat,
      cnt P (b + 1) N + (if P b then 1 else 0) = cnt P b N + (if P (b + N) then 1 else 0) := by
    intro b N
    induction N with
    | zero => simp [cnt]
    | succ N ih =>
      simp only [cnt]
      have e : b + 1 + (N : Int) = b + ((N + 1 : Nat) : Int) := by omega
      have e' : b + (N : Int) + 1 = b + ((N + 1 : Nat) : Int) := by omega
      rw [e]
      have : (b + 1 + ((N : Nat) : Int)) = b + (N : Int) + 1 := by omega
      omega
  intro i
  induction i with
  | zero => simp
  | succ i ih =>
    have h1 := step1 (a + i) p
    rw [hP] at h1
    have e : a + ((i + 1 : Nat) : Int) = a + i + 1 := by omega
    rw [e]; omega

theorem shiftedSum_period (h : Nat) (a : Int) :
    ∀ d, shiftedSum h a (2 ^ h) d = d * cnt (bad1 h) a (2 ^ h) := by
  have hp : ∀ x, bad1 h (x + ((2 ^ h : Nat) : Int)) = bad1 h x := by
    intro x
    have e : ((2 ^ h : Nat) : Int) = (2 : Int) ^ h := by norm_cast
    rw [e]; exact bad1_periodic h x
  intro d
  induction d with
  | zero => simp [shiftedSum]
  | succ d ih =>
    simp only [shiftedSum, ih]
    rw [cnt_period (bad1 h) (2 ^ h) hp a d]
    rw [Nat.succ_mul]

/-- f_h(d) <= d f_h(1), for counts over any window of one full period 2^h. -/
theorem offset_one_period (h d : Nat) (a : Int) :
    cnt (badD h d) a (2 ^ h) ≤ d * cnt (bad1 h) a (2 ^ h) := by
  have := offset_one_union h d a (2 ^ h)
  rwa [shiftedSum_period] at this

end OffsetOne
