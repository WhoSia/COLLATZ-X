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


/-! Sparse defect blocks. The S-unit finiteness theorem is external;
    the elementary expansion and extraction of the final offset are
    formalized here without adding it as an axiom. -/

theorem halfBlock (t : ℤ) : walk 2 (4*t+1)=3*t+1 := by
  have h₁ : shortcut (4*t+1)=6*t+2 := by
    have he : 4*t+1=2*(2*t+1)-1 := by ring
    rw [he, stepOddShift]
    ring
  have h₂ : shortcut (6*t+2)=3*t+1 := by
    have he : 6*t+2=2*(3*t+1) := by ring
    rw [he, stepEven]
  change shortcut (shortcut (4*t+1))=3*t+1
  rw [h₁,h₂]

/-- The arithmetic seam equation comes from an actual finite path. -/
theorem episodePath (L : ℕ) (t s : ℤ)
    (hs : (9 : ℤ)^L*t-5=4*s+1) :
    4*(walk (3*L+2) ((8 : ℤ)^L*t-5)+5)=3*(9 : ℤ)^L*t+6 := by
  rw [walkAdd, repeatedDoubleOdd, hs, halfBlock]
  linarith only [hs]

def episodeSlope (L : ℕ) : ℚ := (3/4)*(9/8)^L

def episodeWalk : List ℕ → ℚ → ℚ
  | [], x => x
  | L::ls, x => episodeWalk ls (episodeSlope L*x+3/2)

def episodeGain : List ℕ → ℚ
  | [] => 1
  | L::ls => episodeSlope L*episodeGain ls

def episodeOffsets : List ℕ → List ℚ
  | [] => []
  | _::ls => (3/2*episodeGain ls)::episodeOffsets ls

theorem episodeGainPos (ls : List ℕ) : 0 < episodeGain ls := by
  induction ls with
  | nil => norm_num [episodeGain]
  | cons L ls ih =>
    change 0 < episodeSlope L*episodeGain ls
    have hp : 0 < episodeSlope L := by
      unfold episodeSlope
      positivity
    exact mul_pos hp ih

theorem episodeExpansion (ls : List ℕ) (x : ℚ) :
    episodeWalk ls x = episodeGain ls*x+(episodeOffsets ls).sum := by
  induction ls generalizing x with
  | nil => simp [episodeWalk, episodeGain, episodeOffsets]
  | cons L ls ih =>
    change episodeWalk ls (episodeSlope L*x+3/2) =
      (episodeSlope L*episodeGain ls)*x+
        (3/2*episodeGain ls+(episodeOffsets ls).sum)
    rw [ih]
    ring

theorem episodeOffsetsPos (ls : List ℕ) :
    ∀ c ∈ episodeOffsets ls, 0<c := by
  induction ls with
  | nil => simp [episodeOffsets]
  | cons L ls ih =>
    intro c hc
    simp only [episodeOffsets,List.mem_cons] at hc
    rcases hc with hc | hc
    · rw [hc]
      have hp : 0 < episodeGain ls := episodeGainPos ls
      positivity
    · exact ih c hc

/-- Every nonempty episode word contains the same terminal correction. -/
theorem terminalOffset (ls : List ℕ) (hne : ls≠[]) :
    (3/2 : ℚ) ∈ episodeOffsets ls := by
  induction ls with
  | nil => exact False.elim (hne rfl)
  | cons L ls ih =>
    cases ls with
    | nil => norm_num [episodeOffsets, episodeGain]
    | cons K ks =>
      have ht : (3/2 : ℚ) ∈ episodeOffsets (K::ks) := ih (by simp)
      exact List.mem_cons_of_mem _ ht

/-- Recover the final state from its normalized terminal correction. -/
theorem normalizedTerminalInjective (x y : ℚ)
    (hx : 0<x) (hy : 0<y) (he : (3/2)/x=(3/2)/y) : x=y := by
  have hx0 : x≠0 := ne_of_gt hx
  have hy0 : y≠0 := ne_of_gt hy
  field_simp [hx0,hy0] at he
  linarith

#print axioms halfBlock
#print axioms episodePath
#print axioms episodeGainPos
#print axioms episodeExpansion
#print axioms episodeOffsetsPos
#print axioms terminalOffset
#print axioms normalizedTerminalInjective


/-! Signed general blocks. Clear denominators before using the dyadic
    separation lemma. The S-unit theorem is external, not an axiom. -/

theorem shiftedBlockTransport (h e : ℕ) (u y : ℤ)
    (hc : (3 : ℤ)^h*u-1=(2 : ℤ)^e*y) :
    (2 : ℤ)^(h+e)*(y+1) =
      (3 : ℤ)^h*((2 : ℤ)^h*u)+(2 : ℤ)^(h+e)-(2 : ℤ)^h := by
  rw [pow_add]
  calc
    (2 : ℤ)^h*2^e*(y+1) =
      (2 : ℤ)^h*((2 : ℤ)^e*y+(2 : ℤ)^e) := by ring
    _ = (3 : ℤ)^h*((2 : ℤ)^h*u)+(2 : ℤ)^h*2^e-(2 : ℤ)^h := by
      rw [← hc]
      ring

def dyadicSum : List (ℕ × ℤ) → ℤ
  | [] => 0
  | p::ps => (2 : ℤ)^p.1*p.2+dyadicSum ps

theorem dyadicPowerDvd (k d : ℕ) (h : k≤d) :
    (2 : ℤ)^k ∣ (2 : ℤ)^d := by
  have hd : d=k+(d-k) := by omega
  refine ⟨(2 : ℤ)^(d-k), ?_⟩
  calc
    (2 : ℤ)^d = (2 : ℤ)^(k+(d-k)) := congrArg (fun n : ℕ => (2 : ℤ)^n) hd
    _ = (2 : ℤ)^k*(2 : ℤ)^(d-k) := pow_add _ _ _

theorem dyadicSumDvd (k : ℕ) (xs : List (ℕ × ℤ))
    (h : ∀ p ∈ xs, k≤p.1) :
    (2 : ℤ)^k ∣ dyadicSum xs := by
  induction xs with
  | nil => simp [dyadicSum]
  | cons p ps ih =>
    have hp := dyadicPowerDvd k p.1 (h p (by simp))
    have ht := ih (fun q hq => h q (List.mem_cons_of_mem _ hq))
    change (2 : ℤ)^k ∣ (2 : ℤ)^p.1*p.2+dyadicSum ps
    exact dvd_add (dvd_mul_of_dvd_left hp _) ht

/-- The uniquely lowest dyadic exponent cannot cancel with higher terms. -/
theorem dyadicHeadNotDvd (k : ℕ) (c : ℤ) (xs : List (ℕ × ℤ))
    (hc : c%2=1) (ht : ∀ p ∈ xs, k<p.1) :
    ¬ ((2 : ℤ)^(k+1) ∣ dyadicSum ((k,c)::xs)) := by
  obtain ⟨t, hsum⟩ := dyadicSumDvd (k+1) xs (fun p hp => by
    have h := ht p hp
    omega)
  rintro ⟨q,hq⟩
  change (2 : ℤ)^k*c+dyadicSum xs=(2 : ℤ)^(k+1)*q at hq
  rw [hsum] at hq
  simp only [pow_succ] at hq
  have he : (2 : ℤ)^k*(c+2*t)=(2 : ℤ)^k*(2*q) := by
    linear_combination hq
  have hp : (2 : ℤ)^k≠0 := by positivity
  have hcancel : c+2*t=2*q := mul_left_cancel₀ hp he
  omega

/-- For a selected ordered list of cleared correction terms, the only
    sums divisible by the common denominator are zero (empty selection)
    or the terminal coefficient 2^D. -/
theorem dyadicIntegralCorrection (D : ℕ) (xs : List (ℕ × ℤ))
    (ho : xs.Pairwise (fun p q => p.1<q.1))
    (hb : ∀ p ∈ xs, p.1≤D)
    (hc : ∀ p ∈ xs, p.2%2=1)
    (hterm : ∀ p ∈ xs, p.1=D → p.2=1)
    (hd : (2 : ℤ)^D ∣ dyadicSum xs) :
    dyadicSum xs=0 ∨ dyadicSum xs=(2 : ℤ)^D := by
  cases xs with
  | nil => simp [dyadicSum]
  | cons p ps =>
    obtain ⟨k,c⟩ := p
    have hk : k≤D := hb (k,c) (by simp)
    have hh : c%2=1 := hc (k,c) (by simp)
    have ht : ∀ q ∈ ps, k<q.1 := (List.pairwise_cons.mp ho).1
    by_cases he : k=D
    · have hnil : ps=[] := by
        cases ps with
        | nil => rfl
        | cons q qs =>
          have hl := ht q (by simp)
          have hu := hb q (by simp)
          omega
      have hcoef : c=1 := hterm (k,c) (by simp) he
      right
      simp [dyadicSum, hnil, he, hcoef]
    · have hkd : k+1≤D := by omega
      exact False.elim ((dyadicHeadNotDvd k c ps hh ht)
        (dvd_trans (dyadicPowerDvd (k+1) D hkd) hd))

/-- The complement of a vanishing subsum containing the initial term
    cannot equal a positive endpoint X >= 2. -/
theorem dyadicComplementImpossible (D : ℕ) (xs : List (ℕ × ℤ)) (X : ℤ)
    (ho : xs.Pairwise (fun p q => p.1<q.1))
    (hb : ∀ p ∈ xs, p.1≤D)
    (hc : ∀ p ∈ xs, p.2%2=1)
    (hterm : ∀ p ∈ xs, p.1=D → p.2=1)
    (hX : 2≤X) :
    dyadicSum xs≠(2 : ℤ)^D*X := by
  intro he
  have hd : (2 : ℤ)^D ∣ dyadicSum xs := ⟨X,he⟩
  have hp : 0 < (2 : ℤ)^D := by positivity
  rcases dyadicIntegralCorrection D xs ho hb hc hterm hd with hz | hz
  · rw [he] at hz
    have hpos : 0 < (2 : ℤ)^D*X := mul_pos hp (by omega)
    omega
  · rw [he] at hz
    have hlt : (2 : ℤ)^D*1 < (2 : ℤ)^D*X :=
      mul_lt_mul_of_pos_left (by omega) hp
    rw [mul_one] at hlt
    omega

#print axioms shiftedBlockTransport
#print axioms dyadicPowerDvd
#print axioms dyadicSumDvd
#print axioms dyadicHeadNotDvd
#print axioms dyadicIntegralCorrection
#print axioms dyadicComplementImpossible


/-! Threshold-avoiding inverse trees. The analytic KL bound is external.
    This section formalizes the local inverse path and branching certificate. -/

theorem oddBranchPath (d : ℕ) (n p : ℤ)
    (h : 3*p+1=2*((2 : ℤ)^d*n)) :
    walk (d+1) p=n := by
  have hp : p%2≠0 := by omega
  have hs : shortcut p=(2 : ℤ)^d*n := by
    unfold shortcut
    rw [if_neg hp,h]
    omega
  change walk d (shortcut p)=n
  rw [hs, evenRun]

theorem branchSize (n p B : ℤ) (hn : 1<n)
    (hlo : 4≤B) (hhi : B≤8192) (he : 3*p+1=B*n) :
    n<p ∧ 3*p<8192*n := by
  have hl := mul_le_mul_of_nonneg_right hlo (show 0≤n by omega)
  have hu := mul_le_mul_of_nonneg_right hhi (show 0≤n by omega)
  constructor <;> omega

theorem branchUnit (n p B : ℤ)
    (he : 3*p+1=B*n)
    (hr : (B*n)%9=4 ∨ (B*n)%9=7) : p%3≠0 := by
  omega

def exponentFirst (r : ℕ) : ℕ :=
  match r with
  | 1 => 2
  | 2 => 3
  | 4 => 2
  | 5 => 3
  | 7 => 4
  | 8 => 5
  | _ => 0

def exponentSecond (r : ℕ) : ℕ :=
  match r with
  | 1 => 4
  | 2 => 7
  | 4 => 6
  | 5 => 5
  | 7 => 6
  | 8 => 7
  | _ => 0

def unitResidue (k r : ℕ) : Prop :=
  (2^k*r)%9=4 ∨ (2^k*r)%9=7

/-- Exact six-residue certificate for four inverse choices.
    The other two exponents are obtained by adding six. -/
theorem exponentTable : ∀ r : Fin 9, r.val%3≠0 →
    2≤exponentFirst r.val ∧ exponentFirst r.val≤5 ∧
    exponentFirst r.val<exponentSecond r.val ∧ exponentSecond r.val≤7 ∧
    exponentSecond r.val<exponentFirst r.val+6 ∧
    unitResidue (exponentFirst r.val) r.val ∧
    unitResidue (exponentSecond r.val) r.val ∧
    unitResidue (exponentFirst r.val+6) r.val ∧
    unitResidue (exponentSecond r.val+6) r.val := by
  unfold unitResidue
  decide

/-- Integer certificates for the four rational lower bounds on the
    branching weights (3/2^k)^(3/10). No real approximations. -/
theorem branchWeightCertificate :
    (49 : ℕ)^10*2^15<3^3*100^10 ∧
    (32 : ℕ)^10*2^21<3^3*100^10 ∧
    (14 : ℕ)^10*2^33<3^3*100^10 ∧
    (9 : ℕ)^10*2^39<3^3*100^10 ∧
    (100 : ℕ)<49+32+14+9 := by norm_num

/-- Two starts of a single trajectory that reach a nonperiodic target
    cannot do so at two different clocks. -/
theorem uniqueHitClock (x a : ℤ) (k l : ℕ)
    (hk : walk k x=a) (hl : walk l x=a)
    (hn : ∀ t : ℕ, 0<t → walk t a≠a) : k=l := by
  by_contra hne
  rcases le_total k l with hkl | hlk
  · have he : l=k+(l-k) := by omega
    have hpos : 0<l-k := by omega
    have hh : walk (l-k) a=a := by
      calc
        walk (l-k) a=walk (k+(l-k)) x := by rw [walkAdd,hk]
        _=a := by rw [← he,hl]
    exact hn _ hpos hh
  · have he : k=l+(k-l) := by omega
    have hpos : 0<k-l := by omega
    have hh : walk (k-l) a=a := by
      calc
        walk (k-l) a=walk (l+(k-l)) x := by rw [walkAdd,hl]
        _=a := by rw [← he,hk]
    exact hn _ hpos hh

#print axioms oddBranchPath
#print axioms branchSize
#print axioms branchUnit
#print axioms exponentTable
#print axioms branchWeightCertificate
#print axioms uniqueHitClock


/-! Basin invariance and the exact odd-prefix clock.
    The external Emerick source package is NOT imported: its Collatz.lean
    assumes the conjecture as an axiom. These proofs use only our kernel. -/

def reachesOne (x : ℤ) : Prop := ∃ k : ℕ, walk k x = 1

theorem stepOne : shortcut 1 = 2 := by
  norm_num [shortcut]

theorem stepTwo : shortcut 2 = 1 := by
  norm_num [shortcut]

theorem reachesStepIff (x : ℤ) :
    reachesOne (shortcut x) ↔ reachesOne x := by
  constructor
  · rintro ⟨k, hk⟩
    exact ⟨k+1, by simpa only [walk] using hk⟩
  · rintro ⟨k, hk⟩
    cases k with
    | zero =>
      have hx : x=1 := by simpa only [walk] using hk
      subst x
      exact ⟨1, by simp [walk, stepOne, stepTwo]⟩
    | succ k =>
      exact ⟨k, by simpa only [walk] using hk⟩

theorem reachesEvenIff (n : ℤ) :
    reachesOne (2*n) ↔ reachesOne n := by
  have h := reachesStepIff (2*n)
  rw [stepEven] at h
  exact h.symm

theorem reachesOddIff (n : ℤ) :
    reachesOne (2*n+1) ↔ reachesOne (3*n+2) := by
  have hs : shortcut (2*n+1)=3*n+2 := by
    have he : 2*n+1=2*(n+1)-1 := by ring
    rw [he, stepOddShift]
    ring
  have h := reachesStepIff (2*n+1)
  rw [hs] at h
  exact h.symm

/-- A prefix of an arbitrarily long odd run, with a residual exponent.
    Writing h=i+j avoids truncated subtraction in the exponent. -/
theorem oddRunPrefix (i j : ℕ) (u : ℤ) :
    walk i ((2 : ℤ)^(i+j)*u-1) =
      (2 : ℤ)^j*(3 : ℤ)^i*u-1 := by
  have he : (2 : ℤ)^(i+j)*u-1 =
      (2 : ℤ)^i*((2 : ℤ)^j*u)-1 := by rw [pow_add]; ring
  rw [he, oddRun]
  ring

/-- A guaranteed remaining factor of four forces another single-halving
    compound odd-to-odd step. -/
theorem oddPrefixModFour (i j : ℕ) (u : ℤ) :
    walk i ((2 : ℤ)^(i+(j+2))*u-1) % 4 = 3 := by
  rw [oddRunPrefix]
  have he : (2 : ℤ)^(j+2)*(3 : ℤ)^i*u-1 =
      4*((2 : ℤ)^j*(3 : ℤ)^i*u)-1 := by
    rw [pow_add]
    norm_num
    ring
  rw [he]
  omega

#print axioms reachesStepIff
#print axioms reachesEvenIff
#print axioms reachesOddIff
#print axioms oddRunPrefix
#print axioms oddPrefixModFour


/-! Terras affine cylinder transport (Petojević–Tamura, Lemma 2.1).
    Integer proof, independent of any global convergence assumption. -/

def oddCount : ℕ → ℤ → ℕ
  | 0, _ => 0
  | k+1, x => oddCount k (shortcut x) + if x%2=0 then 0 else 1

theorem shortcutShift (x c : ℤ) :
    shortcut (x+2*c)=shortcut x+(if x%2=0 then c else 3*c) := by
  have hp : (x+2*c)%2=x%2 := by omega
  by_cases h : x%2=0
  · simp only [shortcut, hp, h, if_true]
    omega
  · simp only [shortcut, hp, h, if_false]
    omega

theorem walkDyadicShift (k : ℕ) (x c : ℤ) :
    walk k (x+2^k*c)=walk k x+3^(oddCount k x)*c ∧
    oddCount k (x+2^k*c)=oddCount k x := by
  induction k generalizing x c with
  | zero => simp [walk, oddCount]
  | succ k ih =>
    have he : x+(2 : ℤ)^(k+1)*c=x+2*((2 : ℤ)^k*c) := by
      rw [pow_succ]
      ring
    have hp : (x+2*((2 : ℤ)^k*c))%2=x%2 := by omega
    rw [he]
    simp only [walk, oddCount, hp, shortcutShift]
    by_cases h : x%2=0
    · simp only [h, if_true, Nat.add_zero]
      exact ih (shortcut x) c
    · simp only [h, if_false]
      have hh : 3*((2 : ℤ)^k*c)=(2 : ℤ)^k*(3*c) := by ring
      rw [hh]
      obtain ⟨h1,h2⟩ := ih (shortcut x) (3*c)
      rw [h1,h2]
      constructor
      · rw [pow_succ]
        ring
      · rfl

theorem balancedLift (m : ℕ) (x y t : ℤ)
    (hm : walk m x=walk m y) (hq : oddCount m x=oddCount m y) :
    walk m (x+2^m*t)=walk m (y+2^m*t) := by
  rw [(walkDyadicShift m x t).1,(walkDyadicShift m y t).1,hm,hq]

theorem reachesWalkIff (k : ℕ) (x : ℤ) :
    reachesOne (walk k x) ↔ reachesOne x := by
  induction k generalizing x with
  | zero => rfl
  | succ k ih =>
    change reachesOne (walk k (shortcut x)) ↔ reachesOne x
    exact (ih (shortcut x)).trans (reachesStepIff x)

theorem balancedLiftBasin (m : ℕ) (x y t : ℤ)
    (hm : walk m x=walk m y) (hq : oddCount m x=oddCount m y) :
    reachesOne (x+2^m*t) ↔ reachesOne (y+2^m*t) := by
  have h := balancedLift m x y t hm hq
  exact (reachesWalkIff m _).symm.trans
    (h ▸ reachesWalkIff m (y+2^m*t))

#print axioms shortcutShift
#print axioms walkDyadicShift
#print axioms balancedLift
#print axioms reachesWalkIff
#print axioms balancedLiftBasin


/-! Monks (2006), modular affine routing, and exact sufficient-set interface.
    A and B are inverse even/odd affine branches, C and D their inverses.
    The ring identities do not assert that an arbitrary modular path is legal. -/

section Routing
variable {R : Type*} [CommRing R]

def invEven (x : R) : R := 2*x
def invOdd (j x : R) : R := j*(2*x-1)
def fwdEven (i x : R) : R := i*x
def fwdOdd (i x : R) : R := i*(3*x+1)

/-- Commutator B A B⁻¹ A⁻¹ is translation by 1/3. -/
theorem routingTranslation (i j x : R)
    (hi : 2*i=1) (hj : 3*j=1) :
    invOdd j (invEven (fwdOdd i (fwdEven i x)))=x+j := by
  unfold invOdd invEven fwdOdd fwdEven
  calc
    j*(2*(2*(i*(3*(i*x)+1)))-1)
        = j*(2*i*(2*i)*(3*x)+2*(2*i)-1) := by ring
    _ = j*(3*x+1) := by rw [hi]; ring
    _ = x+j := by
      calc
        j*(3*x+1)=(3*j)*x+j := by ring
        _=x+j := by rw [hj]; ring

theorem routingOddFixedPoint (j x : R) (hj : 3*j=1) :
    invOdd j x+1=(2*j)*(x+1) := by
  unfold invOdd
  linear_combination -hj

end Routing

def merges (x y : ℤ) : Prop := ∃ k l : ℕ, walk k x=walk l y

theorem mergesRefl (x : ℤ) : merges x x := ⟨0,0,rfl⟩

theorem mergesSymm {x y : ℤ} (h : merges x y) : merges y x := by
  obtain ⟨k,l,h⟩ := h
  exact ⟨l,k,h.symm⟩

theorem mergesTrans {x y z : ℤ} (h : merges x y) (g : merges y z) :
    merges x z := by
  obtain ⟨k,l,h⟩ := h
  obtain ⟨m,n,g⟩ := g
  refine ⟨k+m,n+l,?_⟩
  rw [walkAdd,h,walkAdd,← g,← walkAdd,← walkAdd]
  rw [Nat.add_comm l m]

theorem mergesBasin {x y : ℤ} (h : merges x y) :
    reachesOne x ↔ reachesOne y := by
  obtain ⟨k,l,h⟩ := h
  calc
    reachesOne x ↔ reachesOne (walk k x) := (reachesWalkIff k x).symm
    _ ↔ reachesOne (walk l y) := by rw [h]
    _ ↔ reachesOne y := reachesWalkIff l y

/-- Monks's sufficient-set implication, not the AP sufficiency theorem. -/
theorem sufficientBasin (S : Set ℤ)
    (hs : ∀ x : ℤ, 0<x → ∃ y ∈ S, merges x y)
    (hc : ∀ y ∈ S, reachesOne y) :
    ∀ x : ℤ, 0<x → reachesOne x := by
  intro x hx
  obtain ⟨y,hy,hm⟩ := hs x hx
  exact (mergesBasin hm).mpr (hc y hy)

#print axioms routingTranslation
#print axioms routingOddFixedPoint
#print axioms mergesRefl
#print axioms mergesSymm
#print axioms mergesTrans
#print axioms mergesBasin
#print axioms sufficientBasin


/-! Sentinel encoding for fixed-cardinality parity words. Read the word
    from the highest position down. All numerators are exact naturals;
    no probabilistic mixing theorem is assumed here. -/

def wordOnes : List Bool → ℕ
  | [] => 0
  | b::w => wordOnes w + if b then 1 else 0

def sentinelGaps : ℕ → List Bool → List ℕ
  | p, [] => [p+1]
  | p, false::w => sentinelGaps (p+1) w
  | p, true::w => (p+1)::sentinelGaps 0 w

def gapNumerator : List ℕ → ℕ
  | [] => 0
  | _::g => 2^g.sum+3*gapNumerator g

def reverseOffset : List Bool → ℕ
  | [] => 0
  | false::w => reverseOffset w
  | true::w => 2^(w.length+1)+3*reverseOffset w

theorem sentinelGapsSum (w : List Bool) (p : ℕ) :
    (sentinelGaps p w).sum=p+w.length+1 := by
  induction w generalizing p with
  | nil => simp [sentinelGaps]
  | cons b w ih =>
    cases b
    · simp only [sentinelGaps, List.length_cons, ih]
      omega
    · simp only [sentinelGaps, List.sum_cons, List.length_cons, ih]
      omega

theorem sentinelGapsLength (w : List Bool) (p : ℕ) :
    (sentinelGaps p w).length=wordOnes w+1 := by
  induction w generalizing p with
  | nil => simp [sentinelGaps, wordOnes]
  | cons b w ih =>
    cases b <;> simp [sentinelGaps, wordOnes, ih, Nat.add_assoc]

theorem sentinelGapsPos (w : List Bool) (p : ℕ) :
    ∀ a ∈ sentinelGaps p w, 0<a := by
  induction w generalizing p with
  | nil => simp [sentinelGaps]
  | cons b w ih =>
    cases b
    · simpa only [sentinelGaps] using ih (p+1)
    · intro a ha
      simp only [sentinelGaps, List.mem_cons] at ha
      rcases ha with h | h
      · omega
      · exact ih 0 a h

/-- Multiplying the Syracuse offset by the fixed power of two
    gives the subset numerator plus exactly one sentinel digit. -/
theorem sentinelNumerator (w : List Bool) (p : ℕ) :
    gapNumerator (sentinelGaps p w)=reverseOffset w+3^(wordOnes w) := by
  induction w generalizing p with
  | nil => simp [sentinelGaps, gapNumerator, reverseOffset, wordOnes]
  | cons b w ih =>
    cases b
    · simpa [sentinelGaps, reverseOffset, wordOnes] using ih (p+1)
    · simp only [sentinelGaps, gapNumerator, reverseOffset, wordOnes, if_true,
        sentinelGapsSum, ih, Nat.zero_add, pow_succ]
      ring

#print axioms sentinelGapsSum
#print axioms sentinelGapsLength
#print axioms sentinelGapsPos
#print axioms sentinelNumerator


/-! Low-position splitting for signed histograms.
    The words are read highest position first. -/

theorem reverseOffsetAppendLowFalse (w : List Bool) :
    reverseOffset (w++[false])=2*reverseOffset w := by
  induction w with
  | nil => norm_num [reverseOffset]
  | cons b w ih =>
    cases b <;> simp [reverseOffset, ih, List.length_append, pow_succ] <;> ring

theorem reverseOffsetAppendLowTrue (w : List Bool) :
    reverseOffset (w++[true])=2*reverseOffset w+2*3^(wordOnes w) := by
  induction w with
  | nil => norm_num [reverseOffset, wordOnes]
  | cons b w ih =>
    cases b <;> simp [reverseOffset, wordOnes, ih, List.length_append, pow_succ] <;> ring

theorem wordOnesAppendLow (w : List Bool) (b : Bool) :
    wordOnes (w++[b])=wordOnes w+(if b then 1 else 0) := by
  induction w with
  | nil => cases b <;> simp [wordOnes]
  | cons c w ih =>
    cases c <;> cases b <;> simp [wordOnes, ih, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

theorem signedHistogramSplit (a b c d : ℝ) (h : a+b=c+d) :
    |a-c|≤|b-d| := by
  have he : a-c=-(b-d) := by linarith
  rw [he, abs_neg]

#print axioms reverseOffsetAppendLowFalse
#print axioms reverseOffsetAppendLowTrue
#print axioms wordOnesAppendLow
#print axioms signedHistogramSplit


/-! A generic deterministic side-branch antichain argument.
    No uniform density result is assumed as a Lean axiom. -/
section SideBranches
variable {α : Type*}

def mapWalk (f : α → α) : ℕ → α → α
  | 0, x => x
  | k+1, x => mapWalk f k (f x)

theorem mapWalkAdd (f : α → α) (k l : ℕ) (x : α) :
    mapWalk f (k+l) x=mapWalk f l (mapWalk f k x) := by
  induction k generalizing x with
  | zero => simp [mapWalk]
  | succ k ih =>
    rw [Nat.succ_add]
    change mapWalk f (k+l) (f x)=mapWalk f l (mapWalk f k (f x))
    exact ih (f x)

def predecessorOf (f : α → α) (x y : α) : Prop :=
  ∃ k : ℕ, mapWalk f k x=y

theorem commonPredecessorComparable (f : α → α) {x p q : α}
    (hp : predecessorOf f x p) (hq : predecessorOf f x q) :
    predecessorOf f p q ∨ predecessorOf f q p := by
  obtain ⟨k,hk⟩ := hp
  obtain ⟨l,hl⟩ := hq
  rcases le_total k l with h | h
  · left
    refine ⟨l-k,?_⟩
    have he : k+(l-k)=l := by omega
    calc
      mapWalk f (l-k) p=mapWalk f (k+(l-k)) x := by rw [mapWalkAdd,hk]
      _=q := by rw [he,hl]
  · right
    refine ⟨k-l,?_⟩
    have he : l+(k-l)=k := by omega
    calc
      mapWalk f (k-l) q=mapWalk f (l+(k-l)) x := by rw [mapWalkAdd,hl]
      _=p := by rw [he,hk]

theorem sideBranchIncomparable (f : α → α) (S : Set α) {p q : α}
    (hf : ∀ x ∈ S, f x ∈ S)
    (hp : p ∉ S) (hq : q ∉ S)
    (hfp : f p ∈ S) (hfq : f q ∈ S) (hne : p ≠ q) :
    ¬ predecessorOf f p q ∧ ¬ predecessorOf f q p := by
  have closed : ∀ (k : ℕ) (x : α), x ∈ S → mapWalk f k x ∈ S := by
    intro k
    induction k with
    | zero => intro x hx; exact hx
    | succ k ih =>
      intro x hx
      exact ih (f x) (hf x hx)
  constructor
  · rintro ⟨k,hk⟩
    cases k with
    | zero => exact hne hk
    | succ k =>
      exact hq (hk ▸ closed k (f p) hfp)
  · rintro ⟨k,hk⟩
    cases k with
    | zero => exact hne hk.symm
    | succ k =>
      exact hp (hk ▸ closed k (f q) hfq)

theorem sideBranchDisjoint (f : α → α) (S : Set α) {p q : α}
    (hf : ∀ x ∈ S, f x ∈ S)
    (hp : p ∉ S) (hq : q ∉ S)
    (hfp : f p ∈ S) (hfq : f q ∈ S) (hne : p ≠ q) :
    Disjoint {x | predecessorOf f x p} {x | predecessorOf f x q} := by
  rw [Set.disjoint_left]
  intro x hx hy
  have h := sideBranchIncomparable f S hf hp hq hfp hfq hne
  rcases commonPredecessorComparable f hx hy with hxy | hyx
  · exact h.1 hxy
  · exact h.2 hyx

end SideBranches

/-- Finite reciprocal budget. The uniform predecessor estimate and
    disjointness count enter as explicit hypotheses, not axioms. -/
theorem reciprocalBudget {ι : Type*} (I : Finset ι)
    (w mass : ι → ℝ) (c X : ℝ)
    (hc : 0<c) (hX : 0<X)
    (hl : ∀ i ∈ I, c * X * w i ≤ mass i)
    (hu : ∑ i ∈ I, mass i ≤ X) :
    ∑ i ∈ I, w i ≤ 1/c := by
  have h := Finset.sum_le_sum hl
  rw [← Finset.mul_sum] at h
  have h' : c*X*(∑ i ∈ I, w i)≤X := h.trans hu
  apply (le_div_iff₀ hc).2
  have h'' : X * ((∑ i ∈ I, w i) * c) ≤ X * 1 := by
    calc
      X * ((∑ i ∈ I, w i) * c) = c * X * (∑ i ∈ I, w i) := by ring
      _ ≤ X := h'
      _ = X * 1 := by ring
  exact le_of_mul_le_mul_left h'' hX

#print axioms mapWalkAdd
#print axioms commonPredecessorComparable
#print axioms sideBranchIncomparable
#print axioms sideBranchDisjoint
#print axioms reciprocalBudget


/-! Explicit classical Garcia–Tal compression: affine cylinder height
    and synchronous noncollision, without any density premise. -/

theorem shortcutNonneg (x : ℤ) (hx : 0 ≤ x) : 0 ≤ shortcut x := by
  unfold shortcut
  split <;> omega

theorem walkAffineUpper (k : ℕ) (x : ℤ) :
    (2 : ℤ)^k * (walk k x + 1) ≤
      3^(oddCount k x) * (x + 2^k) := by
  induction k generalizing x with
  | zero => simp [walk, oddCount]
  | succ k ih =>
    have h := ih (shortcut x)
    have h2 := mul_le_mul_of_nonneg_left h (show (0 : ℤ) ≤ 2 by norm_num)
    have hp : (0 : ℤ) ≤ 3^(oddCount k (shortcut x)) := by positivity
    have hd : (1 : ℤ) ≤ 2^k := by
      have hpos : (0 : ℤ) < 2^k := by positivity
      omega
    by_cases he : x % 2 = 0
    · have hs : 2 * shortcut x = x := by
        unfold shortcut
        rw [if_pos he]
        omega
      simp only [walk, oddCount, he, if_true, Nat.add_zero, pow_succ]
      calc
        2^k * 2 * (walk k (shortcut x) + 1)
            ≤ 2 * (3^(oddCount k (shortcut x)) * (shortcut x + 2^k)) := by
              calc
                _ = 2 * (2^k * (walk k (shortcut x) + 1)) := by ring
                _ ≤ _ := h2
        _ = 3^(oddCount k (shortcut x)) * (x + 2^k * 2) := by
          calc
            _ = 3^(oddCount k (shortcut x)) * (2 * shortcut x + 2^k * 2) := by ring
            _ = _ := by rw [hs]
    · have hs : 2 * shortcut x = 3*x+1 := by
        unfold shortcut
        rw [if_neg he]
        omega
      simp only [walk, oddCount, he, if_false, pow_succ]
      calc
        2^k * 2 * (walk k (shortcut x) + 1)
            ≤ 2 * (3^(oddCount k (shortcut x)) * (shortcut x + 2^k)) := by
              calc
                _ = 2 * (2^k * (walk k (shortcut x) + 1)) := by ring
                _ ≤ _ := h2
        _ = 3^(oddCount k (shortcut x)) * (3*x+1+2^k*2) := by
          calc
            _ = 3^(oddCount k (shortcut x)) * (2*shortcut x+2^k*2) := by ring
            _ = _ := by rw [hs]
        _ ≤ 3^(oddCount k (shortcut x)) * (3*(x+2^k*2)) := by
          apply mul_le_mul_of_nonneg_left _ hp
          omega
        _ = 3^(oddCount k (shortcut x)) * 3 * (x+2^k*2) := by ring

theorem cylinderEndpointUpper (k : ℕ) (x : ℤ) (hx : x < (2 : ℤ)^k) :
    walk k x < 2 * 3^(oddCount k x) := by
  have h := walkAffineUpper k x
  have hp : (0 : ℤ) < 3^(oddCount k x) := by positivity
  have hd : (0 : ℤ) < 2^k := by positivity
  have hlt := mul_lt_mul_of_pos_left
    (show x+(2 : ℤ)^k < 2^k+2^k by omega) hp
  have h' : (2 : ℤ)^k * (walk k x+1) < 2^k * (2*3^(oddCount k x)) := by
    calc
      _ ≤ _ := h
      _ < 3^(oddCount k x)*(2^k+2^k) := hlt
      _ = _ := by ring
  have h'' := lt_of_mul_lt_mul_left h' (le_of_lt hd)
  omega

theorem injectiveOrbitNoSync (f : α → α) (x : α)
    (hinj : Function.Injective (fun k : ℕ => mapWalk f k x))
    (i j k : ℕ) (h : mapWalk f k (mapWalk f i x) =
        mapWalk f k (mapWalk f j x)) : i=j := by
  rw [← mapWalkAdd, ← mapWalkAdd] at h
  have he := hinj h
  omega

theorem fiveBitCompressionCertificate :
    (27 : ℕ) < 29 ∧ 29 < 32 ∧ (5 : ℕ)^5 < 108*29 := by
  norm_num

#print axioms shortcutNonneg
#print axioms walkAffineUpper
#print axioms cylinderEndpointUpper
#print axioms injectiveOrbitNoSync
#print axioms fiveBitCompressionCertificate


/-! Count rigidity in a multiplicative strip. The residue bounds
    are explicit hypotheses, not imported conjectural axioms. -/
theorem realPowerGap (B : ℝ) (hB : 1 ≤ B) (m n : ℕ) (h : m < n) :
    B * B^m ≤ B^n := by
  have hp : ∀ k : ℕ, 1 ≤ B^k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ]
      calc
        1 = 1 * 1 := by ring
        _ ≤ B^k * B := mul_le_mul ih hB (by norm_num) (by linarith)
  have he : n = m + 1 + (n-m-1) := by omega
  conv_rhs => rw [he, pow_add, pow_succ]
  have hnon : 0 ≤ B^m * B := by positivity
  calc
    B * B^m = B^m * B * 1 := by ring
    _ ≤ B^m * B * B^(n-m-1) := mul_le_mul_of_nonneg_left (hp _) hnon

theorem multiplicativeStripUnique (B x y : ℝ) (hB : 1 ≤ B)
    (hx : 0 < x) (hy : 0 < y) (hxy : x < B*y) (hyx : y < B*x)
    (m n : ℕ) (he : B^m*x=B^n*y) : m=n := by
  have hb : 0 < B := by linarith
  rcases lt_trichotomy m n with h | h | h
  · have hg := mul_le_mul_of_nonneg_right (realPowerGap B hB m n h) hy.le
    have ht : B^m*x < B^n*y := calc
      _ < B^m*(B*y) := mul_lt_mul_of_pos_left hxy (pow_pos hb _)
      _ = B*B^m*y := by ring
      _ ≤ _ := hg
    exact False.elim ((ne_of_lt ht) he)
  · exact h
  · have hg := mul_le_mul_of_nonneg_right (realPowerGap B hB n m h) hx.le
    have ht : B^n*y < B^m*x := calc
      _ < B^n*(B*x) := mul_lt_mul_of_pos_left hyx (pow_pos hb _)
      _ = B*B^n*x := by ring
      _ ≤ _ := hg
    exact False.elim ((ne_of_lt ht) he.symm)

/-- Equal shortcut clocks and equal endpoints force equal odd counts
    for sufficiently close starts when both residue products are <4/3. -/
theorem equalClockOddCount (x y r s : ℝ) (m n : ℕ)
    (hx : 0 < x) (hy : 0 < y)
    (hr : 1 ≤ r) (hs : 1 ≤ s) (hr' : r < 4/3) (hs' : s < 4/3)
    (hxy : x < (9/4)*y) (hyx : y < (9/4)*x)
    (he : (3:ℝ)^m*(x*r)=(3:ℝ)^n*(y*s)) : m=n := by
  have h₁ : x*r < 3*(y*s) := calc
    _ < x*(4/3) := mul_lt_mul_of_pos_left hr' hx
    _ < ((9/4)*y)*(4/3) := mul_lt_mul_of_pos_right hxy (by norm_num)
    _ = 3*y := by ring
    _ ≤ 3*(y*s) := by
      have h := mul_le_mul_of_nonneg_left hs (show 0 ≤ y by linarith)
      nlinarith
  have h₂ : y*s < 3*(x*r) := calc
    _ < y*(4/3) := mul_lt_mul_of_pos_left hs' hy
    _ < ((9/4)*x)*(4/3) := mul_lt_mul_of_pos_right hyx (by norm_num)
    _ = 3*x := by ring
    _ ≤ 3*(x*r) := by
      have h := mul_le_mul_of_nonneg_left hr (show 0 ≤ x by linarith)
      nlinarith
  exact multiplicativeStripUnique 3 (x*r) (y*s) (by norm_num)
    (mul_pos hx (by linarith)) (mul_pos hy (by linarith)) h₁ h₂ m n he

#print axioms realPowerGap
#print axioms multiplicativeStripUnique
#print axioms equalClockOddCount


/-! Bounded normalized clock implies finite balanced equivalence class.
    The analytic boundedness premise is explicit. -/
theorem oddCountAdd (k l : ℕ) (x : ℤ) :
    oddCount (k+l) x=oddCount k x+oddCount l (walk k x) := by
  induction k generalizing x with
  | zero => simp [oddCount, walk]
  | succ k ih =>
    simp only [Nat.succ_add, oddCount, walk, ih]
    omega

def balancedAt (k : ℕ) (x y : ℤ) : Prop :=
  walk k x=walk k y ∧ oddCount k x=oddCount k y

def balancedMerge (x y : ℤ) : Prop := ∃ k : ℕ, balancedAt k x y

theorem balancedAtExtend (k l : ℕ) (x y : ℤ)
    (h : balancedAt k x y) : balancedAt (k+l) x y := by
  constructor
  · rw [walkAdd, walkAdd, h.1]
  · rw [oddCountAdd, oddCountAdd, h.1,h.2]

theorem balancedMergeTrans (x y z : ℤ)
    (h : balancedMerge x y) (g : balancedMerge y z) :
    balancedMerge x z := by
  obtain ⟨k,hk⟩ := h
  obtain ⟨l,hl⟩ := g
  have A := balancedAtExtend k l x y hk
  have B := balancedAtExtend l k y z hl
  rw [Nat.add_comm l k] at B
  exact ⟨k+l,A.1.trans B.1,A.2.trans B.2⟩

theorem walkAffineLower (k : ℕ) (x : ℤ) :
    (3 : ℤ)^(oddCount k x)*x ≤ 2^k*walk k x := by
  induction k generalizing x with
  | zero => simp [walk,oddCount]
  | succ k ih =>
    have h := ih (shortcut x)
    have h2 := mul_le_mul_of_nonneg_left h (show (0:ℤ)≤2 by norm_num)
    have hp : (0:ℤ)≤3^(oddCount k (shortcut x)) := by positivity
    by_cases he : x%2=0
    · have hs : 2*shortcut x=x := by
        unfold shortcut
        rw [if_pos he]
        omega
      simp only [walk,oddCount,he,if_true,Nat.add_zero,pow_succ]
      calc
        3^(oddCount k (shortcut x))*x =
          2*(3^(oddCount k (shortcut x))*shortcut x) := by
            calc
              _ = 3^(oddCount k (shortcut x))*(2*shortcut x) := by rw [hs]
              _ = _ := by ring
        _ ≤ 2*(2^k*walk k (shortcut x)) := h2
        _ = _ := by ring
    · have hs : 2*shortcut x=3*x+1 := by
        unfold shortcut
        rw [if_neg he]
        omega
      simp only [walk,oddCount,he,if_false,pow_succ]
      calc
        3^(oddCount k (shortcut x))*3*x ≤
            3^(oddCount k (shortcut x))*(3*x+1) := by
          have hh := mul_le_mul_of_nonneg_left
            (show (3*x:ℤ)≤3*x+1 by omega) hp
          calc
            _ = 3^(oddCount k (shortcut x))*(3*x) := by ring
            _ ≤ _ := hh
        _ = 2*(3^(oddCount k (shortcut x))*shortcut x) := by
          rw [← hs]
          ring
        _ ≤ 2*(2^k*walk k (shortcut x)) := h2
        _ = _ := by ring

noncomputable def normalizedClock (k : ℕ) (x : ℤ) : ℝ :=
  (2:ℝ)^k*(walk k x:ℝ)/(3:ℝ)^(oddCount k x)

theorem normalizedClockLower (k : ℕ) (x : ℤ) :
    (x:ℝ) ≤ normalizedClock k x := by
  unfold normalizedClock
  apply (le_div_iff₀ (show (0:ℝ)<3^(oddCount k x) by positivity)).2
  have h : (3:ℝ)^(oddCount k x)*(x:ℝ)≤(2:ℝ)^k*(walk k x:ℝ) := by
    exact_mod_cast walkAffineLower k x
  simpa only [mul_comm (x:ℝ)] using h

theorem balancedClockEq (k : ℕ) (x y : ℤ) (h : balancedAt k x y) :
    normalizedClock k x=normalizedClock k y := by
  unfold normalizedClock
  rw [h.1,h.2]

theorem boundedClockClassBound (x y B : ℤ) (h : balancedMerge x y)
    (hb : ∀ k : ℕ, normalizedClock k x ≤ (B:ℝ)) : y ≤ B := by
  obtain ⟨k,hk⟩ := h
  have hy := normalizedClockLower k y
  rw [← balancedClockEq k x y hk] at hy
  exact_mod_cast hy.trans (hb k)

theorem boundedClockClassFinite (x B : ℤ)
    (hb : ∀ k : ℕ, normalizedClock k x ≤ (B:ℝ)) :
    {y : ℤ | 0<y ∧ balancedMerge x y}.Finite := by
  apply (Set.finite_Icc (0:ℤ) B).subset
  intro y hy
  exact ⟨hy.1.le,boundedClockClassBound x y B hy.2 hb⟩

#print axioms oddCountAdd
#print axioms balancedAtExtend
#print axioms balancedMergeTrans
#print axioms walkAffineLower
#print axioms normalizedClockLower
#print axioms balancedClockEq
#print axioms boundedClockClassBound
#print axioms boundedClockClassFinite


/-! Exact clock shift and integer coefficient-gap obstruction. -/
theorem normalizedClockShift (k l : ℕ) (x : ℤ) :
    normalizedClock (k+l) x =
      ((2:ℝ)^k / 3^(oddCount k x)) * normalizedClock l (walk k x) := by
  unfold normalizedClock
  rw [walkAdd, oddCountAdd, pow_add, pow_add]
  ring

theorem integerCoefficientGapDrop (k q : ℕ) (x y C : ℤ)
    (hx : 0 < x)
    (hg : (3:ℤ)^q < 2^k)
    (hc : 3^q * C < x)
    (hu : 2^k * y ≤ 3^q * (x+C)) : y < x := by
  by_contra! h
  have hp : (0:ℤ) ≤ 2^k := by positivity
  have h1 : (3:ℤ)^q+1 ≤ 2^k := by omega
  have h2 := mul_le_mul_of_nonneg_right h1 hx.le
  have h3 := mul_le_mul_of_nonneg_left h hp
  nlinarith

theorem finiteClockGapDrop (k : ℕ) (x C : ℤ)
    (hx : 0 < x) (hg : (3:ℤ)^(oddCount k x) < 2^k)
    (hc : 3^(oddCount k x) * C < x)
    (hu : 2^k * walk k x ≤ 3^(oddCount k x) * (x+C)) :
    walk k x < x :=
  integerCoefficientGapDrop k (oddCount k x) x (walk k x) C hx hg hc hu

#print axioms normalizedClockShift
#print axioms integerCoefficientGapDrop
#print axioms finiteClockGapDrop

end CollatzX.MixedLadder
