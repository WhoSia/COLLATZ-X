/-
Pair-offset kernel for two shortcut Collatz orbits (core Lean 4, no Mathlib).

State (s, D): the "other" orbit equals 3^s * base + D, where s is the
difference of odd-step counts. One shortcut step T of both orbits sends the
state to a new (s', D'), possibly swapping which orbit is the base (only from
s = 0 with odd D and odd base). This is the six-row kernel used by Leen's
pair absorption estimates (Exact Rates in Collatz Synchronization, Prop. 2.1;
Quantitative Synchronization, Section 2) and replayed in
PYTHON/pair_absorption_check.py.

Proved here: the exact one-step identity on all integers. Not proved here:
the drift inequality, the Green-function bounds, or any absorption rate.
-/

namespace PairKernel

/-- Shortcut Collatz map on integers: n/2 for even n, (3n+1)/2 for odd n. -/
def T (n : Int) : Int := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- Kernel row selection, mirroring `kernel` in PYTHON/pair_absorption_check.py.
`bit` is the parity of the base. Returns (s', D', swapped). -/
def kernel (s : Nat) (D : Int) (bit : Bool) : Nat × Int × Bool :=
  if D % 2 = 0 then
    (s, if bit then (3 * D + 1 - 3 ^ s) / 2 else D / 2, false)
  else match s with
    | k + 1 => if bit then (k, (D - 3 ^ k) / 2, false) else (k + 2, (3 * D + 1) / 2, false)
    | 0 => (1, if bit then (1 - 3 * D) / 2 else (3 * D + 1) / 2, bit)

theorem pow3_odd (s : Nat) : ((3 : Int) ^ s) % 2 = 1 := by
  induction s with
  | zero => decide
  | succ k ih => rw [Int.pow_succ, Int.mul_emod, ih]; decide

theorem emod_two (n : Int) : n % 2 = 0 ∨ n % 2 = 1 := by omega

theorem mul_half (P c : Int) (h : c % 2 = 0) : P * (c / 2) * 2 = P * c := by
  rw [Int.mul_assoc, Int.ediv_mul_cancel (Int.dvd_of_emod_eq_zero h)]

theorem T_even {n : Int} (h : n % 2 = 0) : T n = n / 2 := by simp [T, h]
theorem T_odd {n : Int} (h : n % 2 = 1) : T n = (3 * n + 1) / 2 := by simp [T, h]

/-- Row: D even, base even. -/
theorem row_ee (P b D : Int) (hD : D % 2 = 0) (hb : b % 2 = 0) :
    T (P * b + D) = P * T b + D / 2 := by
  have hX : (P * b) % 2 = 0 := by rw [Int.mul_emod, hb]; simp
  have hY := mul_half P b hb
  rw [T_even (by omega), T_even hb]
  omega

/-- Row: D even, base odd. -/
theorem row_eo (P b D : Int) (hP : P % 2 = 1) (hD : D % 2 = 0) (hb : b % 2 = 1) :
    T (P * b + D) = P * T b + (3 * D + 1 - P) / 2 := by
  have hX : (P * b) % 2 = 1 := by rw [Int.mul_emod, hb, hP]; decide
  have hY := mul_half P (3 * b + 1) (by omega)
  rw [Int.mul_add, Int.mul_one, Int.mul_left_comm] at hY
  rw [T_odd (by omega), T_odd hb]
  omega

/-- Row: D odd, base even (any s, including s = 0): s increases by one. -/
theorem row_oe (P b D : Int) (hD : D % 2 = 1) (hb : b % 2 = 0) :
    T (P * b + D) = (3 * P) * T b + (3 * D + 1) / 2 := by
  have hX : (P * b) % 2 = 0 := by rw [Int.mul_emod, hb]; simp
  have hY := mul_half P b hb
  rw [T_odd (by omega), T_even hb, Int.mul_assoc]
  omega

/-- Row: D odd, base odd, s = k+1 (so P = 3Q): s decreases by one. -/
theorem row_oo_pos (Q b D : Int) (hQ : Q % 2 = 1) (hD : D % 2 = 1) (hb : b % 2 = 1) :
    T ((3 * Q) * b + D) = Q * T b + (D - Q) / 2 := by
  have hX : (Q * b) % 2 = 1 := by rw [Int.mul_emod, hb, hQ]; decide
  have hY := mul_half Q (3 * b + 1) (by omega)
  rw [Int.mul_add, Int.mul_one, Int.mul_left_comm] at hY
  rw [Int.mul_assoc, T_even (by omega), T_odd hb]
  omega

/-- Row: D odd, base odd, s = 0: the other orbit becomes the base. -/
theorem row_oo_zero (b D : Int) (hD : D % 2 = 1) (hb : b % 2 = 1) :
    T b = 3 * T (b + D) + (1 - 3 * D) / 2 := by
  rw [T_odd hb, T_even (by omega)]
  omega

/-- The kernel identity: if other = 3^s * base + D, then after one shortcut
step of both orbits, other' = 3^s' * base' + D', where (s', D', swapped) is
`kernel s D (parity of base)` and the roles are exchanged when `swapped`. -/
theorem kernel_step (s : Nat) (b D : Int) :
    let r := kernel s D (b % 2 = 1)
    if r.2.2 then T b = 3 ^ r.1 * T (3 ^ s * b + D) + r.2.1
    else T (3 ^ s * b + D) = 3 ^ r.1 * T b + r.2.1 := by
  have hP := pow3_odd s
  rcases emod_two D with hD | hD <;>
  rcases emod_two b with hb | hb
  · simp [kernel, hD, hb, row_ee _ _ _ hD hb]
  · simp [kernel, hD, hb, row_eo _ _ _ hP hD hb]
  · cases s with
    | zero =>
      simp [kernel, hD, hb]
      have := row_oe 1 b D hD hb
      simpa using this
    | succ k =>
      simp [kernel, hD, hb]
      have := row_oe (3 ^ (k + 1)) b D hD hb
      rw [show (3 : Int) * 3 ^ (k + 1) = 3 ^ (k + 2) by
        rw [Int.pow_succ 3 (k + 1), Int.mul_comm]] at this
      exact this
  · cases s with
    | zero =>
      simp [kernel, hD, hb]
      have := row_oo_zero b D hD hb
      simpa using this
    | succ k =>
      simp [kernel, hD, hb]
      have := row_oo_pos (3 ^ k) b D (pow3_odd k) hD hb
      rw [show (3 : Int) * 3 ^ k = 3 ^ (k + 1) by
        rw [Int.pow_succ, Int.mul_comm]] at this
      exact this

/-- Balanced merge is absorbing: from (0, 0) both orbits coincide forever. -/
theorem merge_absorbing (b : Int) : kernel 0 0 (b % 2 = 1) = (0, 0, false) := by
  rcases emod_two b with hb | hb <;> simp [kernel, hb]

end PairKernel
