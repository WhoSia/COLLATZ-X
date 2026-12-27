import Mathlib

/-!
# E103: Parseval barrier for uniform completion bounds (BARRIERS/E103.md)

For a family of `N` residues modulo `D` with Fourier coefficients `S(a)`, completion gives
`#{zero residues} = N/D + (1/D) * sum_{a ≠ 0} S(a)`, so the uniform bound is
`N/D + ((D-1)/D) * max_{a ≠ 0} |S(a)|`. Parseval gives
`sum_{a ≠ 0} |S(a)|^2 = D*C - N^2 ≥ N*(D - N)` (collision count `C ≥ N`).

This file checks the order-theoretic core: from the Parseval lower bound over the `D - 1`
nonzero frequencies, any uniform bound `M` on the coefficients satisfies `D ≤ N + (D-1) M`,
that is, the completion bound is at least `1` and cannot prove that a family with `N ≥ 1`
residues contains no zero residue.

* `completion_barrier_scalar`: `1 ≤ N ≤ D`, `0 ≤ M`, `N(D-N) ≤ (D-1) M^2` give `D ≤ N + (D-1) M`.
* `sum_sq_le_card_mul_sq`: `sum_{i ∈ s} x_i^2 ≤ |s| M^2` when every `|x_i| ≤ M`.
* `completion_barrier`: the combination over a finite frequency set of size `D - 1`.

Parseval's identity over `ZMod D` and the collision bound `C ≥ N` are standard and are not
formalized here; they are the hypothesis `hpars`. Nothing here concerns integer cycles directly.
-/

namespace CollatzX.FourierCompletion

theorem completion_barrier_scalar (N D M : ℝ) (hN : 1 ≤ N) (hND : N ≤ D) (hM : 0 ≤ M)
    (hpars : N * (D - N) ≤ (D - 1) * M ^ 2) : D ≤ N + (D - 1) * M := by
  have hD1 : 0 ≤ D - 1 := by linarith
  have hDN : 0 ≤ D - N := by linarith
  have hD0 : 0 ≤ D := by linarith
  have hN1 : 0 ≤ N - 1 := by linarith
  have hkey : D - N ≤ (D - 1) * N := by nlinarith [mul_nonneg hD0 hN1]
  have hsq : (D - N) * (D - N) ≤ ((D - 1) * M) * ((D - 1) * M) := by
    calc (D - N) * (D - N) ≤ ((D - 1) * N) * (D - N) := mul_le_mul_of_nonneg_right hkey hDN
      _ = (D - 1) * (N * (D - N)) := by ring
      _ ≤ (D - 1) * ((D - 1) * M ^ 2) := mul_le_mul_of_nonneg_left hpars hD1
      _ = ((D - 1) * M) * ((D - 1) * M) := by ring
  have hpos : 0 ≤ (D - 1) * M := mul_nonneg hD1 hM
  have hlin : D - N ≤ (D - 1) * M := by
    by_contra h
    push_neg at h
    have h2 := mul_self_lt_mul_self hpos h
    linarith
  linarith

theorem sum_sq_le_card_mul_sq {ι : Type*} (s : Finset ι) (x : ι → ℝ) (M : ℝ)
    (hx : ∀ i ∈ s, |x i| ≤ M) : (∑ i ∈ s, x i ^ 2) ≤ (s.card : ℝ) * M ^ 2 := by
  have hterm : ∀ i ∈ s, x i ^ 2 ≤ M ^ 2 := by
    intro i hi
    have h := hx i hi
    have h0 : 0 ≤ |x i| := abs_nonneg _
    have hm := mul_le_mul h h h0 (h0.trans h)
    nlinarith [abs_mul_abs_self (x i)]
  calc (∑ i ∈ s, x i ^ 2) ≤ ∑ _i ∈ s, M ^ 2 := Finset.sum_le_sum hterm
    _ = (s.card : ℝ) * M ^ 2 := by rw [Finset.sum_const, nsmul_eq_mul]

theorem completion_barrier {ι : Type*} (s : Finset ι) (S : ι → ℝ) (N D M : ℝ)
    (hN : 1 ≤ N) (hND : N ≤ D) (hcard : (s.card : ℝ) = D - 1)
    (hM : ∀ i ∈ s, |S i| ≤ M) (hM0 : 0 ≤ M)
    (hpars : N * (D - N) ≤ ∑ i ∈ s, S i ^ 2) : D ≤ N + (D - 1) * M := by
  apply completion_barrier_scalar N D M hN hND hM0
  have h := sum_sq_le_card_mul_sq s S M hM
  rw [hcard] at h
  linarith

end CollatzX.FourierCompletion

#print axioms CollatzX.FourierCompletion.completion_barrier_scalar
#print axioms CollatzX.FourierCompletion.sum_sq_le_card_mul_sq
#print axioms CollatzX.FourierCompletion.completion_barrier
