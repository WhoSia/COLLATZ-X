import Mathlib

/- The parameterized E45 identity was kernel-checked in hosted CI
   (run 46684222676; exact original source receipt in LEAN/README.md).
   This revision changes only this comment; see subsequent CI for its own hash.
   U is the shortcut map. The theorem proves the parameterized E45
   coalescence identity, not the entire Collatz conjecture. -/
namespace CollatzX

def U (n : ℕ) : ℕ := if n % 2 = 0 then n / 2 else (3 * n + 1) / 2

def run : ℕ → ℕ → ℕ
  | 0, n => n
  | k + 1, n => run k (U n)

theorem U_even (b : ℕ) : U (2*b) = b := by
  unfold U
  split <;> omega

theorem U_odd (b : ℕ) : U (2*b+1) = 3*b+2 := by
  unfold U
  split <;> omega

theorem U_minus_one (b : ℕ) (hb : 0 < b) : U (2*b-1) = 3*b-1 := by
  have h : 2*b-1 = 2*(b-1)+1 := by omega
  rw [h, U_odd]
  omega

theorem run_add (k l n : ℕ) : run (k+l) n = run l (run k n) := by
  induction k generalizing n with
  | zero => simp [run]
  | succ k ih => simpa only [Nat.succ_add, run] using ih (U n)

theorem run_odd_prefix (k b : ℕ) (hb : 0 < b) :
    run k (2^k*b-1) = 3^k*b-1 := by
  induction k generalizing b with
  | zero => simp [run]
  | succ k ih =>
    have hp : 0 < 2^k*b := by positivity
    have h1 : 2^(k+1)*b = 2*(2^k*b) := by rw [pow_succ]; ring
    have h2 : 3*(2^k*b) = 2^k*(3*b) := by ring
    have h3 : 3^k*(3*b) = 3^(k+1)*b := by rw [pow_succ]; ring
    change run k (U (2^(k+1)*b-1)) = 3^(k+1)*b-1
    rw [h1, U_minus_one _ hp, h2, ih (3*b) (by omega), h3]

theorem local_join (t : ℕ) : run 4 (16*t+3) = run 3 (8*t+1) := by
  have h1 : U (16*t+3) = 24*t+5 := by
    rw [show 16*t+3 = 2*(8*t+1)+1 by omega, U_odd]; omega
  have h2 : U (24*t+5) = 36*t+8 := by
    rw [show 24*t+5 = 2*(12*t+2)+1 by omega, U_odd]; omega
  have h3 : U (36*t+8) = 18*t+4 := by
    rw [show 36*t+8 = 2*(18*t+4) by omega, U_even]
  have h4 : U (18*t+4) = 9*t+2 := by
    rw [show 18*t+4 = 2*(9*t+2) by omega, U_even]
  have h5 : U (8*t+1) = 12*t+2 := by
    rw [show 8*t+1 = 2*(4*t)+1 by omega, U_odd]; omega
  have h6 : U (12*t+2) = 6*t+1 := by
    rw [show 12*t+2 = 2*(6*t+1) by omega, U_even]
  have h7 : U (6*t+1) = 9*t+2 := by
    rw [show 6*t+1 = 2*(3*t)+1 by omega, U_odd]; omega
  simp only [run, h1, h2, h3, h4, h5, h6, h7]

-- r=k+2, n=2^r*q-1, m=(n-1)/2.
-- The trigger 3^k*q=4*t+1 is equivalent to 3^(r-1)*q=3 (mod 4).
theorem e45 (k q t : ℕ) (hq : 0 < q) (h : 3^k*q = 4*t+1) :
    0 < 2^k*(2*q)-1 ∧
    2^k*(2*q)-1 < 2^k*(4*q)-1 ∧
    run (k+4) (2^k*(4*q)-1) = run (k+3) (2^k*(2*q)-1) := by
  have hp : 0 < 2^k*q := by positivity
  have hm : 2^k*(2*q) = 2*(2^k*q) := by ring
  have hn : 2^k*(4*q) = 4*(2^k*q) := by ring
  refine ⟨?_, ?_, ?_⟩
  · rw [hm]; omega
  · rw [hm, hn]; omega
  · rw [run_add k 4, run_add k 3, run_odd_prefix k (4*q) (by omega),
        run_odd_prefix k (2*q) (by omega)]
    have h1 : 3^k*(4*q) = 16*t+4 := by
      calc
        3^k*(4*q) = 4*(3^k*q) := by ring
        _ = 16*t+4 := by rw [h]; omega
    have h2 : 3^k*(2*q) = 8*t+2 := by
      calc
        3^k*(2*q) = 2*(3^k*q) := by ring
        _ = 8*t+2 := by rw [h]; omega
    rw [h1, h2, show 16*t+4-1 = 16*t+3 by omega,
        show 8*t+2-1 = 8*t+1 by omega]
    exact local_join t

#print axioms e45
end CollatzX
