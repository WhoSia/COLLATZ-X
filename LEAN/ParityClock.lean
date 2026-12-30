/-
Parity clock and affine certificate for the shortcut Collatz map (core Lean 4, no Mathlib).

For the shortcut map `T(n) = n/2` (n even), `(3n+1)/2` (n odd) and a start `n : Nat`,
write the first `k` iterates through exact integers

    T^k(n) = (3^{S_k(n)} n + B_k(n)) / 2^k,

with `S_k(n)` the number of odd values among `n, T n, ..., T^{k-1} n` and `B_k(n)` the
affine offset (`B_{k+1} = 3 B_k + 2^k` on an odd step, `B_{k+1} = B_k` on an even step;
this is the recurrence of `replay_word` in PYTHON/necessary_tree.py).

Proved here:
* `affine_repr` — the exact affine certificate above.
* `shift_clock` — adding `2^k * t` changes `T^k(n)` by `3^{S_k(n)} * t` and leaves the
  odd-step count and the offset unchanged.
* `word_shift`, `word_eq_congr`, `word_injective` — the length-`k` parity word depends
  only on `n mod 2^k`, and distinct residues modulo `2^k` have distinct words
  (Terras' periodicity fact (D) recorded in PYTHON/terras_stopping_check.py).
* `stopping_coeff_lt` — Terras fact (A): `T^k(n) < n` forces `3^{S_k(n)} < 2^k`.
* `cycle_no_multiple_of_three` — no periodic orbit of `T` contains a multiple of 3.

Not proved here: any statement about unbounded orbits, the Collatz conjecture, or the
converse of `stopping_coeff_lt` (Terras' coefficient stopping-time conjecture).
-/

namespace ParityClock

/-- Shortcut Collatz map on natural numbers. -/
def T (n : Nat) : Nat := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

/-- `k`-fold iterate of the shortcut map. -/
def iterT : Nat → Nat → Nat
  | 0, n => n
  | k + 1, n => T (iterT k n)

/-- Number of odd values among `n, T n, ..., T^{k-1} n`. -/
def oddCount : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => oddCount k n + iterT k n % 2

/-- Affine offset `B_k(n)` in `2^k * T^k(n) = 3^{S_k(n)} * n + B_k(n)`. -/
def off : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => if iterT k n % 2 = 1 then 3 * off k n + 2 ^ k else off k n

/-- Length-`k` parity word of `n`, least significant bit is the last step. -/
def word : Nat → Nat → Nat
  | 0, _ => 0
  | k + 1, n => 2 * word k n + iterT k n % 2

/-- Commutative-associative normalisation for `Nat` semiring expressions. -/
local macro "acn" : tactic =>
  `(tactic| simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm, Nat.mul_left_comm,
      Nat.mul_assoc, Nat.add_comm, Nat.add_left_comm, Nat.add_assoc, Nat.one_mul,
      Nat.mul_one])

theorem pow3_mod_two (s : Nat) : 3 ^ s % 2 = 1 := by
  induction s with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ, Nat.mul_mod, ih]

theorem mul_pow3_mod_two (s a : Nat) : 3 ^ s * a % 2 = a % 2 := by
  rw [Nat.mul_mod, pow3_mod_two, Nat.one_mul]
  have h : a % 2 < 2 := Nat.mod_lt a (by decide)
  omega

theorem add_odd_mul_mod_two (X U a : Nat) (hU : U % 2 = 1) :
    (X + U * a) % 2 = (X % 2 + a % 2) % 2 := by
  rw [Nat.add_mod, Nat.mul_mod, hU, Nat.one_mul]
  have h : a % 2 < 2 := Nat.mod_lt a (by decide)
  omega

theorem T_even {n : Nat} (h : n % 2 = 0) : T n = n / 2 := by
  simp [T, h]

theorem T_odd {n : Nat} (h : n % 2 = 1) : T n = (3 * n + 1) / 2 := by
  have h0 : n % 2 ≠ 0 := by omega
  simp [T, h0]

/-- Exact affine certificate: `2^k * T^k(n) = 3^{S_k(n)} * n + B_k(n)`. -/
theorem affine_repr (k n : Nat) :
    2 ^ k * iterT k n = 3 ^ oddCount k n * n + off k n := by
  induction k with
  | zero => simp [iterT, oddCount, off]
  | succ k ih =>
    have hx : iterT (k + 1) n = T (iterT k n) := rfl
    rw [hx]
    have hpar : iterT k n % 2 = 0 ∨ iterT k n % 2 = 1 := by omega
    rcases hpar with h0 | h1
    · -- even step: S and B do not change
      rw [T_even h0]
      have hS : oddCount (k + 1) n = oddCount k n := by
        simp only [oddCount, h0, Nat.add_zero]
      have hB : off (k + 1) n = off k n := by
        simp [off, h0]
      rw [hS, hB, Nat.pow_succ]
      have h2 : 2 * (iterT k n / 2) = iterT k n := by omega
      calc 2 ^ k * 2 * (iterT k n / 2)
          = 2 ^ k * (2 * (iterT k n / 2)) := by acn
        _ = 2 ^ k * iterT k n := by rw [h2]
        _ = 3 ^ oddCount k n * n + off k n := ih
    · -- odd step: S increases by one, B maps to 3 B + 2^k
      rw [T_odd h1]
      have hS : oddCount (k + 1) n = oddCount k n + 1 := by
        simp only [oddCount, h1]
      have hB : off (k + 1) n = 3 * off k n + 2 ^ k := by
        simp [off, h1]
      rw [hS, hB]
      have hp : 3 ^ (oddCount k n + 1) = 3 ^ oddCount k n * 3 := Nat.pow_succ _ _
      rw [hp, Nat.pow_succ]
      have h2 : 3 * iterT k n + 1 = 2 * ((3 * iterT k n + 1) / 2) := by omega
      calc 2 ^ k * 2 * ((3 * iterT k n + 1) / 2)
          = 2 ^ k * (2 * ((3 * iterT k n + 1) / 2)) := by acn
        _ = 2 ^ k * (3 * iterT k n + 1) := by rw [← h2]
        _ = 3 * (2 ^ k * iterT k n) + 2 ^ k := by acn
        _ = 3 * (3 ^ oddCount k n * n + off k n) + 2 ^ k := by rw [ih]
        _ = 3 ^ oddCount k n * 3 * n + (3 * off k n + 2 ^ k) := by acn

/-- Adding `2^k * t` to the start shifts `T^k` by `3^{S_k(n)} * t` and keeps the clock. -/
theorem shift_clock (k n t : Nat) :
    oddCount k (n + 2 ^ k * t) = oddCount k n ∧
    off k (n + 2 ^ k * t) = off k n ∧
    iterT k (n + 2 ^ k * t) = iterT k n + 3 ^ oddCount k n * t := by
  induction k generalizing t with
  | zero => exact ⟨rfl, rfl, by simp [iterT, oddCount]⟩
  | succ k ih =>
    have hsplit : n + 2 ^ (k + 1) * t = n + 2 ^ k * (2 * t) := by
      rw [Nat.pow_succ]; acn
    rw [hsplit]
    obtain ⟨hS, hB, hI⟩ := ih (2 * t)
    have hI2 : iterT k (n + 2 ^ k * (2 * t))
        = iterT k n + 2 * (3 ^ oddCount k n * t) := by
      rw [hI]; acn
    have hpar : iterT k (n + 2 ^ k * (2 * t)) % 2 = iterT k n % 2 := by
      rw [hI2]; omega
    have hS' : oddCount (k + 1) (n + 2 ^ k * (2 * t)) = oddCount (k + 1) n := by
      simp only [oddCount, hS, hpar]
    have hB' : off (k + 1) (n + 2 ^ k * (2 * t)) = off (k + 1) n := by
      simp only [off, hB, hpar]
    refine ⟨hS', hB', ?_⟩
    have hcert1 := affine_repr k (n + 2 ^ k * (2 * t))
    have hcert2 := affine_repr k n
    rw [hS, hB] at hcert1
    have hdiff : 2 ^ k * iterT k (n + 2 ^ k * (2 * t))
        = 2 ^ k * (iterT k n + 2 * (3 ^ oddCount k n * t)) := by
      rw [hcert1, Nat.mul_add, Nat.mul_add, hcert2]
      acn
    have hpos : 0 < 2 ^ k := Nat.pow_pos (by decide)
    have hx : iterT k (n + 2 ^ k * (2 * t))
        = iterT k n + 2 * (3 ^ oddCount k n * t) := Nat.mul_left_cancel hpos hdiff
    simp only [iterT]
    rw [hx]
    by_cases h0 : iterT k n % 2 = 0
    · have h0' : (iterT k n + 2 * (3 ^ oddCount k n * t)) % 2 = 0 := by omega
      rw [T_even h0, T_even h0']
      have hodd : oddCount (k + 1) n = oddCount k n := by
        simp only [oddCount, h0, Nat.add_zero]
      rw [hodd]
      have hhalf : (iterT k n + 2 * (3 ^ oddCount k n * t)) / 2
          = iterT k n / 2 + 3 ^ oddCount k n * t := by omega
      rw [hhalf]
    · have h1 : iterT k n % 2 = 1 := by omega
      have h1' : (iterT k n + 2 * (3 ^ oddCount k n * t)) % 2 = 1 := by omega
      rw [T_odd h1, T_odd h1']
      have hodd : oddCount (k + 1) n = oddCount k n + 1 := by
        simp only [oddCount, h1]
      rw [hodd, Nat.pow_succ]
      have hstep : (3 * (iterT k n + 2 * (3 ^ oddCount k n * t)) + 1) / 2
          = (3 * iterT k n + 1) / 2 + 3 * (3 ^ oddCount k n * t) := by omega
      rw [hstep]
      acn

/-- The length-`k` parity word depends only on `n mod 2^k`. -/
theorem word_shift (k n t : Nat) : word k (n + 2 ^ k * t) = word k n := by
  induction k generalizing t with
  | zero => rfl
  | succ k ih =>
    have hsplit : n + 2 ^ (k + 1) * t = n + 2 ^ k * (2 * t) := by
      rw [Nat.pow_succ]; acn
    obtain ⟨_, _, hI⟩ := shift_clock k n (2 * t)
    have hpar : iterT k (n + 2 ^ k * (2 * t)) % 2 = iterT k n % 2 := by
      rw [hI]
      have hassoc : iterT k n + 3 ^ oddCount k n * (2 * t)
          = iterT k n + 2 * (3 ^ oddCount k n * t) := by acn
      rw [hassoc]; omega
    simp only [word, hsplit, ih (2 * t), hpar]

/-- Remainder of `r + 2^k * a` modulo `2^{k+1}` keeps only the parity of `a`. -/
theorem add_mul_mod_two (k r a : Nat) (hr : r < 2 ^ k) :
    (r + 2 ^ k * a) % (2 ^ k * 2) = r + 2 ^ k * (a % 2) := by
  have hq : 2 * (a / 2) + a % 2 = a := Nat.div_add_mod a 2
  have hr2 : r < 2 ^ k * 2 := by omega
  have ham : a % 2 = 0 ∨ a % 2 = 1 := by omega
  generalize a / 2 = q at hq
  rcases ham with h | h
  · have ha : a = 2 * q := by omega
    have hmul : 2 ^ k * a = (2 ^ k * 2) * q := by rw [ha]; acn
    have hy : r + 2 ^ k * a = r + (2 ^ k * 2) * q := by rw [hmul]
    rw [hy, Nat.add_mul_mod_self_left, h, Nat.mul_zero, Nat.add_zero]
    exact Nat.mod_eq_of_lt hr2
  · have ha : a = 2 * q + 1 := by omega
    have hmul : 2 ^ k * a = 2 ^ k + (2 ^ k * 2) * q := by rw [ha]; acn
    have hy : r + 2 ^ k * a = (r + 2 ^ k) + (2 ^ k * 2) * q := by rw [hmul]; acn
    have hlt : r + 2 ^ k < 2 ^ k * 2 := by omega
    rw [hy, Nat.add_mul_mod_self_left, h, Nat.mod_eq_of_lt hlt, Nat.mul_one]

/-- Equal length-`k` parity words force congruence modulo `2^k`. -/
theorem word_eq_congr (k n m : Nat) (h : word k n = word k m) :
    n % 2 ^ k = m % 2 ^ k := by
  induction k generalizing n m with
  | zero => simp [Nat.mod_one]
  | succ k ih =>
    have hw : word k n = word k m := by
      simp only [word] at h
      omega
    have hb : iterT k n % 2 = iterT k m % 2 := by
      simp only [word] at h
      omega
    have hr : n % 2 ^ k = m % 2 ^ k := ih n m hw
    let r := n % 2 ^ k
    let a := n / 2 ^ k
    let b := m / 2 ^ k
    have hrlt : r < 2 ^ k := Nat.mod_lt n (Nat.pow_pos (by decide))
    have hn : n = r + 2 ^ k * a := (Nat.mod_add_div n (2 ^ k)).symm
    have hm : m = r + 2 ^ k * b := by
      have h1 := (Nat.mod_add_div m (2 ^ k)).symm
      rw [← hr] at h1
      exact h1
    obtain ⟨hS1, _, hI1⟩ := shift_clock k r a
    obtain ⟨hS2, _, hI2⟩ := shift_clock k r b
    have hSn : oddCount k n = oddCount k r := by rw [hn]; exact hS1
    have hSm : oddCount k m = oddCount k r := by rw [hm]; exact hS2
    have hIn : iterT k n = iterT k r + 3 ^ oddCount k r * a := by
      rw [hn]; exact hI1
    have hIm : iterT k m = iterT k r + 3 ^ oddCount k r * b := by
      rw [hm]; exact hI2
    have hbit : (iterT k r + 3 ^ oddCount k r * a) % 2
        = (iterT k r + 3 ^ oddCount k r * b) % 2 := by
      rw [hIn, hIm] at hb
      exact hb
    have hpa : 3 ^ oddCount k r * a % 2 = a % 2 := mul_pow3_mod_two _ _
    have hpb : 3 ^ oddCount k r * b % 2 = b % 2 := mul_pow3_mod_two _ _
    have hmod : a % 2 = b % 2 := by
      have e1 := add_odd_mul_mod_two (iterT k r) (3 ^ oddCount k r) a (pow3_mod_two _)
      have e2 := add_odd_mul_mod_two (iterT k r) (3 ^ oddCount k r) b (pow3_mod_two _)
      rw [e1, e2] at hbit
      omega
    have e1 : (r + 2 ^ k * a) % (2 ^ k * 2) = r + 2 ^ k * (a % 2) :=
      add_mul_mod_two k r a hrlt
    have e2 : (r + 2 ^ k * b) % (2 ^ k * 2) = r + 2 ^ k * (b % 2) :=
      add_mul_mod_two k r b hrlt
    rw [Nat.pow_succ, hn, hm, e1, e2, hmod]

/-- Distinct residues modulo `2^k` have distinct length-`k` parity words. -/
theorem word_injective (k n m : Nat) (hn : n < 2 ^ k) (hm : m < 2 ^ k)
    (h : word k n = word k m) : n = m := by
  have hc := word_eq_congr k n m h
  rw [Nat.mod_eq_of_lt hn, Nat.mod_eq_of_lt hm] at hc
  exact hc


/-- Terras fact (A): a descent `T^k(n) < n` forces `3^{S_k(n)} < 2^k`. -/
theorem stopping_coeff_lt (k n : Nat) (hn : 0 < n) (h : iterT k n < n) :
    3 ^ oddCount k n < 2 ^ k := by
  have hcert := affine_repr k n
  have h1 : 2 ^ k * iterT k n < 2 ^ k * n :=
    Nat.mul_lt_mul_of_pos_left h (Nat.pow_pos (by decide))
  have h3 : 3 ^ oddCount k n * n < 2 ^ k * n := by omega
  exact (Nat.mul_lt_mul_right hn).mp h3

/-- A predecessor of a multiple of 3 is even, equals `2 m`, and is itself a multiple of 3. -/
theorem pred_multiple_of_three (x m : Nat) (h : T x = m) (hm : m % 3 = 0) :
    x % 2 = 0 ∧ x = 2 * m ∧ x % 3 = 0 := by
  by_cases hx : x % 2 = 0
  · rw [T_even hx] at h
    refine ⟨hx, by omega, by omega⟩
  · have hx1 : x % 2 = 1 := by omega
    rw [T_odd hx1] at h
    omega

/-- Iterates commute with the first step: `T^{k+1}(n) = T^k(T n)`. -/
theorem iterT_succ_left (k n : Nat) : iterT (k + 1) n = iterT k (T n) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    simp only [iterT] at ih ⊢
    rw [ih]

/-- If the first `k` iterates are all even, then `T^k(n) = n / 2^k`. -/
theorem iterate_halve (k n : Nat) (h : ∀ j, j < k → iterT j n % 2 = 0) :
    iterT k n = n / 2 ^ k := by
  induction k generalizing n with
  | zero => simp [iterT]
  | succ k ih =>
    have h0 : n % 2 = 0 := h 0 (by omega)
    have hsub : ∀ j, j < k → iterT j (T n) % 2 = 0 := by
      intro j hj
      rw [← iterT_succ_left j n]
      exact h (j + 1) (by omega)
    rw [iterT_succ_left, ih (T n) hsub, T_even h0, Nat.div_div_eq_div_mul, Nat.pow_succ]
    acn

/-- No periodic orbit of the shortcut map contains a positive multiple of 3. -/
theorem cycle_no_multiple_of_three (k n : Nat) (hk : 1 ≤ k) (hn : 0 < n)
    (hcyc : iterT k n = n) (h3 : n % 3 = 0) : False := by
  have key : ∀ i, i ≤ k →
      iterT (k - i) n % 3 = 0 ∧ (1 ≤ i → iterT (k - i) n % 2 = 0) := by
    intro i
    induction i with
    | zero =>
      intro _
      refine ⟨?_, ?_⟩
      · have : k - 0 = k := by omega
        rw [this, hcyc]; exact h3
      · omega
    | succ i ih =>
      intro hi
      obtain ⟨h3i, _⟩ := ih (by omega)
      have hstep : iterT (k - i) n = T (iterT (k - (i + 1)) n) := by
        have heq : k - i = (k - (i + 1)) + 1 := by omega
        rw [heq]
        rfl
      have hp := pred_multiple_of_three _ _ hstep.symm h3i
      refine ⟨hp.2.2, ?_⟩
      intro _
      exact hp.1
  have hall : ∀ j, j < k → iterT j n % 2 = 0 := by
    intro j hj
    have := (key (k - j) (by omega)).2 (by omega)
    have heq : k - (k - j) = j := by omega
    rwa [heq] at this
  have hhalve := iterate_halve k n hall
  have hlt : n / 2 ^ k < n := by
    apply Nat.div_lt_self hn
    have : 2 ^ k ≥ 2 ^ 1 := Nat.pow_le_pow_right (by decide) hk
    omega
  omega

#print axioms affine_repr
#print axioms shift_clock
#print axioms word_shift
#print axioms word_eq_congr
#print axioms word_injective
#print axioms stopping_coeff_lt
#print axioms cycle_no_multiple_of_three
