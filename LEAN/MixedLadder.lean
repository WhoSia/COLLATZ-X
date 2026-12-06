import Mathlib

/-! Exact shortcut Collatz identities for arbitrary run lengths.
    No finite sampling is used. The valuation specialization and the
    least-counterexample reduction are separate paper arguments. -/
namespace CollatzX.MixedLadder

def shortcut (x : ℤ) : ℤ :=
  if x % 2 = 0 then x / 2 else (3*x+1)/2

def walk : ℕ → ℤ → ℤ
  | 0, x => x
  | k+1, x => walk k (shortcut x)

theorem stepEven (w : ℤ) : shortcut (2*w) = w := by
  unfold shortcut
  have h : (2*w)%2=0 := by omega
  rw [if_pos h]
  omega

theorem stepOddShift (w : ℤ) : shortcut (2*w-1)=3*w-1 := by
  unfold shortcut
  have h : (2*w-1)%2≠0 := by omega
  rw [if_neg h]
  omega

theorem walkAdd (k l : ℕ) (x : ℤ) :
    walk (k+l) x = walk l (walk k x) := by
  induction k generalizing x with
  | zero => simp [walk]
  | succ k ih =>
    simpa only [Nat.succ_add, walk] using ih (shortcut x)

theorem oddRun (h : ℕ) (u : ℤ) :
    walk h ((2 : ℤ)^h*u-1) = (3 : ℤ)^h*u-1 := by
  induction h generalizing u with
  | zero => simp [walk]
  | succ h ih =>
    have hs : shortcut ((2 : ℤ)^(h+1)*u-1) = (2 : ℤ)^h*(3*u)-1 := by
      rw [pow_succ]
      have he : (2 : ℤ)^h*2*u-1 = 2*((2 : ℤ)^h*u)-1 := by ring
      rw [he, stepOddShift]
      ring
    calc
      walk (h+1) ((2 : ℤ)^(h+1)*u-1) =
          walk h ((2 : ℤ)^h*(3*u)-1) := by rw [walk, hs]
      _ = (3 : ℤ)^h*(3*u)-1 := ih (3*u)
      _ = (3 : ℤ)^(h+1)*u-1 := by rw [pow_succ]; ring

theorem evenRun (d : ℕ) (v : ℤ) :
    walk d ((2 : ℤ)^d*v) = v := by
  induction d with
  | zero => simp [walk]
  | succ d ih =>
    have he : (2 : ℤ)^(d+1)*v = 2*((2 : ℤ)^d*v) := by
      rw [pow_succ]
      ring
    calc
      walk (d+1) ((2 : ℤ)^(d+1)*v) =
          walk d ((2 : ℤ)^d*v) := by rw [walk, he, stepEven]
      _ = v := ih

/-- An exact divisibility certificate produces a genuine shortcut path.
    It works for every pair of run lengths, not merely a finite grid. -/
theorem ladderCertificate (k d : ℕ) (u v : ℤ)
    (hc : (3 : ℤ)^k*u = (2 : ℤ)^d*v+1) :
    walk (k+d) ((2 : ℤ)^k*u-1) = v := by
  rw [walkAdd, oddRun]
  have h : (3 : ℤ)^k*u-1 = (2 : ℤ)^d*v := by linarith only [hc]
  rw [h, evenRun]

/-- Rank bound for a ladder ancestor, with no logarithms or rounding. -/
theorem ladderWeight (e k d : ℕ) (X u v m : ℤ)
    (hX : X = (2 : ℤ)^e*((2 : ℤ)^d*v))
    (hc : (3 : ℤ)^k*u = (2 : ℤ)^d*v+1)
    (hm : m ≤ (2 : ℤ)^k*u-1) :
    (2 : ℤ)^e*(3 : ℤ)^k*(m+1) ≤ (2 : ℤ)^k*(X+(2 : ℤ)^e) := by
  have hn : 0 ≤ (2 : ℤ)^e*(3 : ℤ)^k := by positivity
  have hl : m+1 ≤ (2 : ℤ)^k*u := by linarith only [hm]
  calc
    (2 : ℤ)^e*(3 : ℤ)^k*(m+1) ≤
        (2 : ℤ)^e*(3 : ℤ)^k*((2 : ℤ)^k*u) :=
      mul_le_mul_of_nonneg_left hl hn
    _ = (2 : ℤ)^k*((2 : ℤ)^e*((3 : ℤ)^k*u)) := by ring
    _ = (2 : ℤ)^k*(X+(2 : ℤ)^e) := by rw [hc,hX]; ring

/-- The sole rank assumption is explicitly exposed: every positive
    finite ancestor of v is at least m. -/
theorem minAncestorLadder (e k d : ℕ) (X u v m : ℤ)
    (hX : X = (2 : ℤ)^e*((2 : ℤ)^d*v))
    (hc : (3 : ℤ)^k*u = (2 : ℤ)^d*v+1)
    (hp : 0 < (2 : ℤ)^k*u-1)
    (hmin : ∀ p : ℤ, ∀ t : ℕ, 0<p → walk t p=v → m≤p) :
    (2 : ℤ)^e*(3 : ℤ)^k*(m+1) ≤ (2 : ℤ)^k*(X+(2 : ℤ)^e) := by
  exact ladderWeight e k d X u v m hX hc
    (hmin _ _ hp (ladderCertificate k d u v hc))

#print axioms stepEven
#print axioms stepOddShift
#print axioms walkAdd
#print axioms oddRun
#print axioms evenRun
#print axioms ladderCertificate
#print axioms ladderWeight
#print axioms minAncestorLadder
end CollatzX.MixedLadder
