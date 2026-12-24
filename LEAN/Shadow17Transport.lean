import Mathlib

/-! Transport and size step of Lemma V in RESEARCH/SHADOW17_TRANSFER.md
("Every excess"). A shortcut word with integer states is modelled exactly as in
CompetitorEnvelope.ShortChain (repeated here so the file is self-contained).
Formalized: the affine evaluation 2^L y = 3^b x + c with c >= 0, sign
preservation, the shift between an actual start Q and its 3-adic point q,
and the bound 0 < z' < N for a virtual join. Not formalized: the shadow
identity w = 2^h (Q+17) - v, the product comparison v <= 20.53 * 2^h, the
cut lemma, and the finite search itself. -/
namespace CollatzX.Shadow17Transport

def Chain : List Bool → ℤ → ℤ → Prop
  | [], x, y => y = x
  | b :: bs, x, y => ∃ z, (if b then 2*z = 3*x+1 else 2*z = x) ∧ Chain bs z y

def wt : List Bool → ℕ
  | [] => 0
  | false :: bs => wt bs
  | true :: bs => wt bs + 1

theorem chain_eval (w : List Bool) (x y : ℤ) (hc : Chain w x y) :
    ∃ c : ℤ, 0 ≤ c ∧ (2 : ℤ)^w.length * y = (3 : ℤ)^(wt w) * x + c := by
  induction w generalizing x y with
  | nil =>
    change y = x at hc
    exact ⟨0, le_refl _, by simp [hc, wt]⟩
  | cons b bs ih =>
    change ∃ z, (if b then 2*z = 3*x+1 else 2*z = x) ∧ Chain bs z y at hc
    obtain ⟨z, hz, ht⟩ := hc
    obtain ⟨c, hc0, hcz⟩ := ih z y ht
    cases b with
    | false =>
      simp at hz
      refine ⟨2*c, by linarith, ?_⟩
      simp only [List.length_cons, pow_succ, wt]
      linear_combination 2*hcz + (3 : ℤ)^(wt bs) * hz
    | true =>
      simp at hz
      have h3 : (0 : ℤ) < (3 : ℤ)^(wt bs) := pow_pos (by norm_num) _
      refine ⟨(3 : ℤ)^(wt bs) + 2*c, by linarith, ?_⟩
      simp only [List.length_cons, pow_succ, wt]
      linear_combination 2*hcz + (3 : ℤ)^(wt bs) * hz

theorem chain_nonpos (w : List Bool) (x y : ℤ) (hc : Chain w x y) (hx : x ≤ 0) :
    y ≤ 0 := by
  induction w generalizing x y with
  | nil =>
    change y = x at hc
    omega
  | cons b bs ih =>
    change ∃ z, (if b then 2*z = 3*x+1 else 2*z = x) ∧ Chain bs z y at hc
    obtain ⟨z, hz, ht⟩ := hc
    cases b with
    | false =>
      simp at hz
      exact ih z y ht (by omega)
    | true =>
      simp at hz
      exact ih z y ht (by omega)

/-- The affine shift of the start by 2^L t moves the end by 3^b t. -/
theorem chain_shift (w : List Bool) (x y d : ℤ) (hc : Chain w x y) :
    Chain w (x+(2 : ℤ)^w.length*d) (y+(3 : ℤ)^wt w*d) := by
  induction w generalizing x y d with
  | nil =>
    change y=x at hc
    simp [Chain,wt,hc]
  | cons b bs ih =>
    change ∃ z, (if b then 2*z=3*x+1 else 2*z=x) ∧ Chain bs z y at hc
    obtain ⟨z,hz,ht⟩ := hc
    cases b with
    | false =>
      simp at hz
      refine ⟨z+(2 : ℤ)^bs.length*d,?_,?_⟩
      · simp only [Bool.false_eq_true,if_false,List.length_cons,pow_succ]
        nlinarith only [hz]
      · exact ih z y d ht
    | true =>
      simp at hz
      refine ⟨z+(2 : ℤ)^bs.length*(3*d),?_,?_⟩
      · simp only [if_true,List.length_cons,pow_succ]
        nlinarith only [hz]
      · have h := ih z y (3*d) ht
        have he : y+(3 : ℤ)^wt bs*(3*d) =
            y+(3 : ℤ)^wt (true :: bs)*d := by
          change y+(3 : ℤ)^wt bs*(3*d) = y+3^(wt bs+1)*d
          rw [pow_succ]
          ring
        rw [he] at h
        exact h

/-- Actual start Q = q + 3^b t to its 3-adic point q (the direction used to
show that an actual join forces coverage of q). -/
theorem virtual_of_actual (w : List Bool) (z Q q t v : ℤ) (h : ℕ)
    (hQ : Q = q + (3 : ℤ)^(wt w) * t)
    (hc : Chain w z ((2 : ℤ)^h*(Q+17) - v)) :
    Chain w (z + (2 : ℤ)^w.length * (-((2 : ℤ)^h * t))) ((2 : ℤ)^h*(q+17) - v) := by
  have hs := chain_shift w z _ (-((2 : ℤ)^h * t)) hc
  have e : (2 : ℤ)^h*(Q+17) - v + (3 : ℤ)^(wt w) * (-((2 : ℤ)^h * t))
      = (2 : ℤ)^h*(q+17) - v := by rw [hQ]; ring
  rw [e] at hs
  exact hs

/-- Converse transport: a virtual chain lifts to every Q = q + 3^b t. -/
theorem actual_of_virtual (w : List Bool) (z Q q t v : ℤ) (h : ℕ)
    (hQ : Q = q + (3 : ℤ)^(wt w) * t)
    (hc : Chain w z ((2 : ℤ)^h*(q+17) - v)) :
    Chain w (z + (2 : ℤ)^w.length * ((2 : ℤ)^h * t)) ((2 : ℤ)^h*(Q+17) - v) := by
  have hs := chain_shift w z _ ((2 : ℤ)^h * t) hc
  have e : (2 : ℤ)^h*(q+17) - v + (3 : ℤ)^(wt w) * ((2 : ℤ)^h * t)
      = (2 : ℤ)^h*(Q+17) - v := by rw [hQ]; ring
  rw [e] at hs
  exact hs

/-- Size step of Lemma V: a virtual join with positive end w' < N 2^h along an
expanding word (2^(L+h) < 3^b) starts at some 0 < z' < N. -/
theorem virtual_bound (w : List Bool) (z w' N : ℤ) (h : ℕ)
    (hc : Chain w z w') (hpos : 0 < w')
    (hexp : (2 : ℤ)^(w.length + h) < (3 : ℤ)^(wt w))
    (hlt : w' < N * (2 : ℤ)^h) : 0 < z ∧ z < N := by
  have hz : 0 < z := by
    by_contra hn
    have := chain_nonpos w z w' hc (by omega)
    omega
  obtain ⟨c, hc0, hcz⟩ := chain_eval w z w' hc
  have h1 : (2 : ℤ)^(w.length + h) * z < (3 : ℤ)^(wt w) * z :=
    mul_lt_mul_of_pos_right hexp hz
  rw [pow_add] at h1
  have h2 : (2 : ℤ)^w.length * ((2 : ℤ)^h * z) < (2 : ℤ)^w.length * w' := by
    nlinarith only [h1, hcz, hc0]
  have hL : (0 : ℤ) < (2 : ℤ)^w.length := pow_pos (by norm_num) _
  have hH : (0 : ℤ) < (2 : ℤ)^h := pow_pos (by norm_num) _
  have h3 : (2 : ℤ)^h * z < w' := lt_of_mul_lt_mul_left h2 hL.le
  have h4 : (2 : ℤ)^h * z < (2 : ℤ)^h * N := by linarith
  exact ⟨hz, lt_of_mul_lt_mul_left h4 hH.le⟩

#print axioms chain_eval
#print axioms chain_nonpos
#print axioms chain_shift
#print axioms virtual_of_actual
#print axioms actual_of_virtual
#print axioms virtual_bound
end CollatzX.Shadow17Transport
