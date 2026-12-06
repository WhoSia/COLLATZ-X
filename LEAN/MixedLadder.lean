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
/-- Two consecutive odd runs, with exactly one intervening halving.
    All equations are explicit, so no valuation oracle is assumed. -/
theorem twoRunTransport (h j e : ℕ) (u w y : ℤ)
    (h₁ : (3 : ℤ)^h*u+1=(2 : ℤ)^(j+1)*w)
    (h₂ : (2 : ℤ)^e*y=(3 : ℤ)^j*w-1) :
    (2 : ℤ)^(j+1)*(2 : ℤ)^e*(y+1) =
      (3 : ℤ)^j*(3 : ℤ)^h*u + (3 : ℤ)^j +
        (2 : ℤ)^(j+1)*((2 : ℤ)^e-1) := by
  calc
    (2 : ℤ)^(j+1)*(2 : ℤ)^e*(y+1) =
        (2 : ℤ)^(j+1)*((2 : ℤ)^e*y+(2 : ℤ)^e) := by ring
    _ = (2 : ℤ)^(j+1)*((3 : ℤ)^j*w-1+(2 : ℤ)^e) := by rw [h₂]
    _ = (3 : ℤ)^j*((2 : ℤ)^(j+1)*w) +
          (2 : ℤ)^(j+1)*((2 : ℤ)^e-1) := by ring
    _ = _ := by rw [← h₁]; ring

theorem twoRunPath (h j e : ℕ) (u w y : ℤ)
    (h₁ : (3 : ℤ)^h*u+1=(2 : ℤ)^(j+1)*w)
    (h₂ : (2 : ℤ)^e*y=(3 : ℤ)^j*w-1) :
    walk (h+1+j+e) ((2 : ℤ)^h*u-1)=y := by
  have hs : (3 : ℤ)^h*u-1=2*((2 : ℤ)^j*w-1) := by
    rw [pow_succ] at h₁
    linear_combination h₁
  calc
    walk (h+1+j+e) ((2 : ℤ)^h*u-1) =
      walk e (walk j (walk 1 (walk h ((2 : ℤ)^h*u-1)))) := by
        rw [walkAdd (h+1+j) e, walkAdd (h+1) j, walkAdd h 1]
    _ = walk e (walk j ((2 : ℤ)^j*w-1)) := by
        rw [oddRun, hs]
        simp only [walk, stepEven]
    _ = y := by rw [oddRun, ← h₂, evenRun]

/-- Weight bound using a positive ancestor of the second run. -/
theorem twoRunRank (h j e k : ℕ) (u w y r : ℤ)
    (h₁ : (3 : ℤ)^h*u+1=(2 : ℤ)^(j+1)*w)
    (h₂ : (2 : ℤ)^e*y=(3 : ℤ)^j*w-1)
    (hr : (3 : ℤ)^k*r=y+1)
    (hm : (2 : ℤ)^h*u ≤ (2 : ℤ)^k*r) :
    (2 : ℤ)^(j+1)*(2 : ℤ)^e*(3 : ℤ)^k*((2 : ℤ)^h*u) ≤
      (2 : ℤ)^k*((3 : ℤ)^j*(3 : ℤ)^h*u + (3 : ℤ)^j +
        (2 : ℤ)^(j+1)*((2 : ℤ)^e-1)) := by
  have hn : 0 ≤ (2 : ℤ)^(j+1)*(2 : ℤ)^e*(3 : ℤ)^k := by positivity
  calc
    (2 : ℤ)^(j+1)*(2 : ℤ)^e*(3 : ℤ)^k*((2 : ℤ)^h*u) ≤
        (2 : ℤ)^(j+1)*(2 : ℤ)^e*(3 : ℤ)^k*((2 : ℤ)^k*r) :=
      mul_le_mul_of_nonneg_left hm hn
    _ = (2 : ℤ)^k*((2 : ℤ)^(j+1)*(2 : ℤ)^e*((3 : ℤ)^k*r)) := by ring
    _ = _ := by rw [hr, twoRunTransport h j e u w y h₁ h₂]

/-- Two odd shortcuts and one even shortcut, with exact shift by five. -/
theorem doubleOddBlock (t : ℤ) :
    walk 3 (8*t-5)=9*t-5 := by
  have h₁ : shortcut (8*t-5)=12*t-7 := by
    have he : 8*t-5=2*(4*t-2)-1 := by ring
    rw [he, stepOddShift]
    ring
  have h₂ : shortcut (12*t-7)=18*t-10 := by
    have he : 12*t-7=2*(6*t-3)-1 := by ring
    rw [he, stepOddShift]
    ring
  have h₃ : shortcut (18*t-10)=9*t-5 := by
    have he : 18*t-10=2*(9*t-5) := by ring
    rw [he, stepEven]
  change shortcut (shortcut (shortcut (8*t-5)))=9*t-5
  rw [h₁,h₂,h₃]

/-- Arbitrarily many blocks are realized by explicit integer starts. -/
theorem repeatedDoubleOdd (L : ℕ) (t : ℤ) :
    walk (3*L) ((8 : ℤ)^L*t-5)=(9 : ℤ)^L*t-5 := by
  induction L generalizing t with
  | zero => simp [walk]
  | succ L ih =>
    have hc : 3*(L+1)=3+3*L := by omega
    have hx : (8 : ℤ)^(L+1)*t-5=8*((8 : ℤ)^L*t)-5 := by
      rw [pow_succ]; ring
    have hy : 9*((8 : ℤ)^L*t)-5=(8 : ℤ)^L*(9*t)-5 := by ring
    calc
      walk (3*(L+1)) ((8 : ℤ)^(L+1)*t-5) =
        walk (3*L) (walk 3 (8*((8 : ℤ)^L*t)-5)) := by rw [hc, hx, walkAdd]
      _ = walk (3*L) ((8 : ℤ)^L*(9*t)-5) := by rw [doubleOddBlock,hy]
      _ = (9 : ℤ)^L*(9*t)-5 := ih (9*t)
      _ = (9 : ℤ)^(L+1)*t-5 := by rw [pow_succ]; ring

#print axioms twoRunTransport
#print axioms twoRunPath
#print axioms twoRunRank
#print axioms doubleOddBlock
#print axioms repeatedDoubleOdd

end CollatzX.MixedLadder
