import Mathlib

/-! Arithmetic kernel for E89. This file formalizes a homogeneous evaluation
and its normalized-span obstruction, not the entire Collatz-cycle reduction. -/
namespace CollatzX.BlockLattice

/-- Homogeneous evaluation with weights Q^(m-1-i) P^i. -/
def evalDigits (P Q : ℤ) : List ℤ → ℤ
  | [] => 0
  | d :: ds => Q ^ ds.length * d + P * evalDigits P Q ds

/-- Bézout cancellation; the certificate makes the coprimality premise explicit. -/
theorem cancelFactor (P Q u v z : ℤ) (hbez : u * Q + v * P = 1)
    (hd : P ∣ Q * z) : P ∣ z := by
  obtain ⟨k, hk⟩ := hd
  refine ⟨u * k + v * z, ?_⟩
  calc
    z = (u * Q + v * P) * z := by rw [hbez, one_mul]
    _ = u * (Q * z) + v * P * z := by ring
    _ = P * (u * k + v * z) := by rw [hk]; ring

theorem cancelPower (P Q u v : ℤ) (hbez : u * Q + v * P = 1)
    (n : ℕ) (z : ℤ) (hd : P ∣ Q ^ n * z) : P ∣ z := by
  induction n with
  | zero => simpa using hd
  | succ n ih =>
    apply ih
    apply cancelFactor P Q u v (Q ^ n * z) hbez
    have h : Q * (Q ^ n * z) = Q ^ (n + 1) * z := by rw [pow_succ]; ring
    rw [h]
    exact hd

theorem smallMultiple (P z : ℤ) (hp : 0 < P) (hl : -P < z)
    (hu : z < P) (hd : P ∣ z) : z = 0 := by
  obtain ⟨k, hk⟩ := hd
  rcases lt_trichotomy k 0 with h | h | h
  · have hk' : k ≤ -1 := by omega
    have hh := mul_le_mul_of_nonneg_left hk' (le_of_lt hp)
    rw [hk] at hl
    linarith
  · simp [hk, h]
  · have hk' : 1 ≤ k := by omega
    have hh := mul_le_mul_of_nonneg_left hk' (le_of_lt hp)
    rw [hk] at hu
    linarith

/-- A nonzero homogeneous zero cannot have every coefficient in (-P,P). -/
theorem homogeneousZero (P Q u v : ℤ) (hp : 0 < P)
    (hbez : u * Q + v * P = 1) (ds : List ℤ) :
    (∀ d ∈ ds, -P < d ∧ d < P) → evalDigits P Q ds = 0 →
    ∀ d ∈ ds, d = 0 := by
  induction ds with
  | nil => simp
  | cons a ds ih =>
    intro hbound heval
    have hh : Q ^ ds.length * a + P * evalDigits P Q ds = 0 := by
      simpa [evalDigits] using heval
    have hd : P ∣ Q ^ ds.length * a := by
      refine ⟨-evalDigits P Q ds, ?_⟩
      calc
        Q ^ ds.length * a = -(P * evalDigits P Q ds) := by linarith
        _ = P * (-evalDigits P Q ds) := by ring
    have haBound := hbound a (by simp)
    have ha : a = 0 := smallMultiple P a hp haBound.1 haBound.2
      (cancelPower P Q u v hbez ds.length a hd)
    have hm : P * evalDigits P Q ds = 0 := by simpa [ha] using hh
    have ht : evalDigits P Q ds = 0 := (mul_eq_zero.mp hm).resolve_left (ne_of_gt hp)
    intro d hd'
    rcases List.mem_cons.mp hd' with h | h
    · simpa [h] using ha
    · exact ih (fun e he => hbound e (List.mem_cons_of_mem _ he)) ht d h

theorem evalShift (P Q W t : ℤ) (ds : List ℤ) :
    evalDigits P Q (ds.map fun d => W*d-t) =
      W * evalDigits P Q ds - t * evalDigits P Q (ds.map fun _ => (1 : ℤ)) := by
  induction ds with
  | nil => simp [evalDigits]
  | cons a ds ih => simp [evalDigits, ih]; ring

/-- If a weighted mean is integral and strictly interior, a normalized digit
span at most P forces all digits to equal the mean. No Collatz premise hidden. -/
theorem normalizedSpan (P Q u v W K t : ℤ) (ds : List ℤ)
    (hp : 0 < P) (hbez : u * Q + v * P = 1) (hW : 0 ≤ W)
    (ht0 : 0 < t) (ht1 : t < W*K) (hK : W*K ≤ P)
    (hbound : ∀ d ∈ ds, 0 ≤ d ∧ d ≤ K)
    (hmean : W * evalDigits P Q ds = t * evalDigits P Q (ds.map fun _ => (1 : ℤ))) :
    ∀ d ∈ ds, W*d = t := by
  have heval : evalDigits P Q (ds.map fun d => W*d-t) = 0 := by
    rw [evalShift, hmean, sub_self]
  have hsmall : ∀ z ∈ ds.map (fun d => W*d-t), -P < z ∧ z < P := by
    intro z hz
    obtain ⟨d, hd, rfl⟩ := List.mem_map.mp hz
    have hb := hbound d hd
    have h0 := mul_nonneg hW hb.1
    have h1 := mul_le_mul_of_nonneg_left hb.2 hW
    constructor <;> linarith
  have hz := homogeneousZero P Q u v hp hbez _ hsmall heval
  intro d hd
  have h := hz (W*d-t) (List.mem_map.mpr ⟨d, hd, rfl⟩)
  linarith

/-- Concrete obstruction when zero occurs among the normalized digits. -/
theorem mixedSpanLower (P Q u v W K t : ℤ) (ds : List ℤ)
    (hp : 0 < P) (hbez : u * Q + v * P = 1) (hW : 0 ≤ W)
    (ht0 : 0 < t) (ht1 : t < W*K)
    (hbound : ∀ d ∈ ds, 0 ≤ d ∧ d ≤ K) (hzero : (0 : ℤ) ∈ ds)
    (hmean : W * evalDigits P Q ds = t * evalDigits P Q (ds.map fun _ => (1 : ℤ))) :
    P < W*K := by
  by_contra h
  have hK : W*K ≤ P := by omega
  have heq := normalizedSpan P Q u v W K t ds hp hbez hW ht0 ht1 hK hbound hmean 0 hzero
  simp at heq
  omega

/-- Transport a divisibility constraint through arbitrary-length affine words. -/
theorem transportDvd (P Q g : ℤ) (d : ℕ → ℤ)
    (hstep : ∀ i, g ∣ P * d (i+1) - Q * d i) (n : ℕ) :
    g ∣ P^n * d n - Q^n * d 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨a, ha⟩ := hstep n
    obtain ⟨b, hb⟩ := ih
    refine ⟨P^n*a+Q*b, ?_⟩
    calc
      P^(n+1)*d (n+1)-Q^(n+1)*d 0 =
          P^n*(P*d (n+1)-Q*d n)+Q*(P^n*d n-Q^n*d 0) := by rw [pow_succ, pow_succ]; ring
      _ = g*(P^n*a+Q*b) := by rw [ha, hb]; ring

/-- Span of a cyclic affine system from the predecessors of its extrema. -/
theorem spanBound (P Q q lo hi bmin bmax x y bx by' : ℤ)
    (hq : 0 ≤ q) (hQ : 0 ≤ Q)
    (hx : lo ≤ x) (hy : y ≤ hi) (hbmin : bmin ≤ bx) (hbmax : by' ≤ bmax)
    (hmin : P*lo = Q*x+q*bx) (hmax : P*hi = Q*y+q*by') :
    (P-Q)*(hi-lo) ≤ q*(bmax-bmin) := by
  have h1 := mul_le_mul_of_nonneg_left hx hQ
  have h2 := mul_le_mul_of_nonneg_left hy hQ
  have h3 := mul_le_mul_of_nonneg_left hbmin hq
  have h4 := mul_le_mul_of_nonneg_left hbmax hq
  nlinarith

#print axioms cancelPower
#print axioms homogeneousZero
#print axioms mixedSpanLower
#print axioms transportDvd
#print axioms spanBound

end CollatzX.BlockLattice
