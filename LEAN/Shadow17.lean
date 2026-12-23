import Mathlib

/-! Arithmetic components of the minus-seventeen shadow argument.
The orbit-to-product representation is a separate hypothesis. -/
namespace CollatzX.Shadow17

theorem block_bound : (2048 / 2187 : ℚ)^3 < 207 / 250 := by norm_num

theorem cheaper_impossible (q v z R : ℚ) (hq : 1000 ≤ q) (hv : 21 ≤ v)
    (hr : 207 / 250 ≤ R)
    (hz : z = v * ((q + 17) / 17 * R - 1)) : q < z := by
  have ha : 0 ≤ (q + 17) / 17 := by linarith
  have hb := mul_le_mul_of_nonneg_left hr ha
  have hc : 0 ≤ (q + 17) / 17 * R - 1 := by linarith
  have hd := mul_le_mul_of_nonneg_right hv hc
  rw [hz]
  linarith

theorem cancel_block (a b x y : ℚ) (h : b ≤ a) (hb : 0 ≤ b)
    (hxy : 207 / 250 * y ≤ x) (hy : 0 ≤ y) :
    207 / 250 * (b * y) ≤ a * x := by
  have hx : 0 ≤ x := by linarith
  calc
    _ = b * (207 / 250 * y) := by ring
    _ ≤ b * x := mul_le_mul_of_nonneg_left hxy hb
    _ ≤ a * x := mul_le_mul_of_nonneg_right h hx

#print axioms cheaper_impossible
#print axioms cancel_block
end CollatzX.Shadow17
