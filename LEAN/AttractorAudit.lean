import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


/-!
# Audit of the rational jets in arXiv:2611.11641 (Dağlı et al., 2026)

`CollatzAttractor.lean` in the arXiv source of 2611.11641 certifies 20 rational identities
over `ℚ` with the cosine value `c = ±1` and `s_pi = 0` taken as formal parameters.  It does
not import real analysis, `π`, `sin`, `cos`, complex dynamics or 2-adic measure theory, so
the analytic statements (Theorems 3.1, 4.1, 5.1, 6.1 of the paper) are not formalized there.

This file is an independent reimplementation (no code copied from the arXiv source, which
carries no `LICENSE` file; its arXiv licence is the non-exclusive distribution licence).
It recomputes the rational coefficients that do appear in the paper's Lean table and
records two arithmetic disagreements with the paper text:

* `schwarzian_odd_formula` — at odd integers `n = 2k + 1` the Schwarzian derivative of
  `f` is `-π² - (3 + 4k)² π⁴ / 24`, not `-π² - (3 + 4k)² π⁴ / 6` as printed in eq. (17).
* `koenigs_c2_true` / `koenigs_d2_true` — the Koenigs quadratic coefficients solving the
  paper's own equation `2 c₂ (μ² - μ) + g'' = 0` are `+13π²/2` and `+9π²/2`; the paper's
  `-13π²/2`, `-9π²/2` (and its Lean `koenigs_quadratic_coeff_at_1/2`) carry the opposite sign.

Confirmed rational identities: cycle multipliers `3/4`, second-iterate jets
`g''(1)/π² = 39/16`, `g''(2)/π² = 27/16`, the ten-cycle damping and the 2-adic block value.
-/

namespace CollatzX.AttractorAudit

/-- Schwarzian derivative assembled from a derivative triple. -/
def schwarzian (fp fpp fppp : ℚ) : ℚ := fppp / fp - (3 / 2) * (fpp / fp) ^ 2

/-- The paper's odd-node Schwarzian candidate (eq. 17), with `P = π²`. -/
def paperSchwarzianOdd (k P : ℚ) : ℚ := -P - (1 / 6) * (3 + 4 * k) ^ 2 * P ^ 2

/-- Corrected odd-node Schwarzian with `P = π²`. -/
def schwarzianOdd (k P : ℚ) : ℚ := -P - (1 / 24) * (3 + 4 * k) ^ 2 * P ^ 2

/-- Even-node Schwarzian with `P = π²` (agrees with the paper's eq. 16). -/
def schwarzianEven (k P : ℚ) : ℚ := 3 * P - (3 / 8) * (1 + 4 * k) ^ 2 * P ^ 2

/-- Fundamental Syracuse 2-cycle `{1,2}` multiplier: `f'(1) f'(2) = (3/2)(1/2)`. -/
theorem cycle_multiplier_O12 : (3 / 2 : ℚ) * (1 / 2) = 3 / 4 := by norm_num

/-- Chamberland 3-cycle `{1,4,2}` multiplier: `F'(1) F'(4) F'(2) = 3 (1/2)(1/2)`. -/
theorem cycle_multiplier_O142 : (3 : ℚ) * (1 / 2) * (1 / 2) = 3 / 4 := by norm_num

/-- Second derivative of the Syracuse interpolation at even nodes, in units of `π²`. -/
def d2fEven (k : ℚ) : ℚ := (1 + 4 * k) / 4

/-- Second derivative of the Syracuse interpolation at odd nodes, in units of `π²`. -/
def d2fOdd (k : ℚ) : ℚ := -(3 + 4 * k) / 4

/-- `g''(1)/π² = f''(2)(f'(1))²/π² + f'(2) f''(1)/π² = 39/16`. -/
theorem second_iterate_jet_at_1 :
    d2fEven 1 * (3 / 2 : ℚ) ^ 2 + (1 / 2) * d2fOdd 0 = 39 / 16 := by
  norm_num [d2fEven, d2fOdd]

/-- `g''(2)/π² = f''(1)(f'(2))²/π² + f'(1) f''(2)/π² = 27/16`. -/
theorem second_iterate_jet_at_2 :
    d2fOdd 0 * (1 / 2 : ℚ) ^ 2 + (3 / 2) * d2fEven 1 = 27 / 16 := by
  norm_num [d2fEven, d2fOdd]

/-- Koenigs coefficient at `z = 1`, solving the paper's equation `2c(μ² - μ) + g'' = 0`: `c₂ = +13/2`. -/
theorem koenigs_c2_true :
    -((39 / 16 : ℚ)) / (2 * ((3 / 4 : ℚ) ^ 2 - 3 / 4)) = 13 / 2 := by norm_num

/-- The paper's printed sign convention `g'' / (2(μ² - μ))` evaluates to `-13/2`. -/
theorem koenigs_c2_paper :
    ((39 / 16 : ℚ)) / (2 * ((3 / 4 : ℚ) ^ 2 - 3 / 4)) = -13 / 2 := by norm_num

/-- Koenigs coefficient at `z = 2`: `d₂ = +9/2`. -/
theorem koenigs_d2_true :
    -((27 / 16 : ℚ)) / (2 * ((3 / 4 : ℚ) ^ 2 - 3 / 4)) = 9 / 2 := by norm_num

/-- The paper's printed sign convention at `z = 2` evaluates to `-9/2`. -/
theorem koenigs_d2_paper :
    ((27 / 16 : ℚ)) / (2 * ((3 / 4 : ℚ) ^ 2 - 3 / 4)) = -9 / 2 := by norm_num

/-- Even-node Schwarzian from `f' = 1/2`, `f'' = (1+4k)π²/4`, `f''' = 3π²/2`. -/
theorem schwarzian_even_formula (k P : ℚ) :
    schwarzian (1 / 2) ((1 + 4 * k) / 4 * P) (3 / 2 * P) = schwarzianEven k P := by
  unfold schwarzian schwarzianEven
  ring

/-- Corrected odd-node Schwarzian from `f' = 3/2`, `f'' = -(3+4k)π²/4`, `f''' = -3π²/2`. -/
theorem schwarzian_odd_formula (k P : ℚ) :
    schwarzian (3 / 2) (-(3 + 4 * k) / 4 * P) (-(3 / 2) * P) = schwarzianOdd k P := by
  unfold schwarzian schwarzianOdd
  ring

/-- The printed eq. (17) differs from the correct odd-node value whenever `P = π² ≠ 0`. -/
theorem paper_schwarzian_odd_erratum (k P : ℚ) (hP : P ≠ 0) (hk : 3 + 4 * k ≠ 0) :
    paperSchwarzianOdd k P ≠ schwarzianOdd k P := by
  have hdiff : paperSchwarzianOdd k P - schwarzianOdd k P
      = -(1 / 8) * ((3 + 4 * k) ^ 2 * P ^ 2) := by
    unfold paperSchwarzianOdd schwarzianOdd
    ring
  have hne : -(1 / 8) * ((3 + 4 * k) ^ 2 * P ^ 2) ≠ 0 := by
    have hC : (-(1 / 8 : ℚ)) ≠ 0 := by norm_num
    exact mul_ne_zero hC (mul_ne_zero (pow_ne_zero 2 hk) (pow_ne_zero 2 hP))
  intro h
  exact hne (hdiff ▸ sub_eq_zero.mpr h)

/-- Ten Syracuse cycles contract the multiplier to `(3/4)^10 = 59049/1048576 < 3/50`. -/
theorem ten_cycle_damping :
    (3 / 4 : ℚ) ^ 10 = 59049 / 1048576 ∧ (3 / 4 : ℚ) ^ 10 < 3 / 50 := by
  constructor <;> norm_num

/-- 2-adic Haar block: `2^10 * (1/2)^5 (3/2)^5 = 243 < 1024`. -/
theorem haar_block_contraction :
    (2 : ℚ) ^ 10 * (1 / 2) ^ 5 * (3 / 2) ^ 5 = 243 ∧ (243 : ℚ) < 1024 := by
  constructor <;> norm_num

#print axioms cycle_multiplier_O12
#print axioms second_iterate_jet_at_1
#print axioms second_iterate_jet_at_2
#print axioms koenigs_c2_true
#print axioms koenigs_d2_true
#print axioms schwarzian_even_formula
#print axioms schwarzian_odd_formula
#print axioms paper_schwarzian_odd_erratum
#print axioms ten_cycle_damping
#print axioms haar_block_contraction

end CollatzX.AttractorAudit
