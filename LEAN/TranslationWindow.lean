import Mathlib

/-!
# E104: translation barrier for window counts (BARRIERS/E104.md)

For finite sets `R` and `I` in a finite additive group `G` (in the application `G = ZMod (2^L)`,
`R` the Terras residues of the non-descending words `Pi_L`, `I = [0, 2^t)`), put
`transCount R I x = #{r ∈ R : r - x ∈ I} = #(R ∩ (I + x))`.

* `sum_transCount`: summing over all translates gives `|R| * |I|`.
* `translation_barrier`: a bound `B` valid for every translate satisfies `|R| |I| ≤ |G| B`.
* `translation_barrier_one`: if `R` and `I` are nonempty, such a bound satisfies `1 ≤ B`.

The Fourier completion bounds of E103/E104 depend on `I` only through `|J_I(a)|`, which is the same
for every translate `I + x`; that standard fact is not formalized here and enters as the hypothesis
`hB` (the bound holds for every translate). Nothing here concerns Collatz orbits directly.
-/

namespace CollatzX.TranslationWindow

variable {G : Type*} [AddCommGroup G] [Fintype G] [DecidableEq G]

/-- Number of points of `R` in the translate `I + x`. -/
def transCount (R I : Finset G) (x : G) : ℕ := (R.filter (fun r => r - x ∈ I)).card

theorem sum_transCount (R I : Finset G) :
    ∑ x, transCount R I x = R.card * I.card := by
  have h1 : ∀ x, transCount R I x = ∑ r ∈ R, if r - x ∈ I then 1 else 0 := by
    intro x
    simp [transCount, Finset.sum_boole]
  have h2 : ∀ r : G, (∑ x : G, if r - x ∈ I then 1 else 0) = I.card := by
    intro r
    have hf : (∑ x : G, if r - x ∈ I then 1 else 0)
        = (Finset.univ.filter (fun x => r - x ∈ I)).card := by
      simp [Finset.sum_boole]
    rw [hf]
    apply Finset.card_bij (fun x _ => r - x)
    · intro x hx
      exact (Finset.mem_filter.mp hx).2
    · intro a _ b _ h
      exact sub_right_injective h
    · intro y hy
      exact ⟨r - y, by simp [hy], by simp⟩
  simp_rw [h1]
  rw [Finset.sum_comm]
  simp_rw [h2]
  simp [Finset.sum_const, mul_comm]

theorem translation_barrier (R I : Finset G) (B : ℝ)
    (hB : ∀ x, (transCount R I x : ℝ) ≤ B) :
    (R.card : ℝ) * I.card ≤ (Fintype.card G : ℝ) * B := by
  have hle : (∑ x, (transCount R I x : ℝ)) ≤ ∑ _x : G, B :=
    Finset.sum_le_sum (fun x _ => hB x)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at hle
  have hc : (∑ x, (transCount R I x : ℝ)) = (R.card : ℝ) * I.card := by
    exact_mod_cast sum_transCount R I
  linarith

theorem translation_barrier_one (R I : Finset G) (B : ℝ) (hR : R.Nonempty)
    (hI : I.Nonempty) (hB : ∀ x, (transCount R I x : ℝ) ≤ B) : 1 ≤ B := by
  obtain ⟨r, hr⟩ := hR
  obtain ⟨i, hi⟩ := hI
  have hpos : 0 < transCount R I (r - i) := by
    unfold transCount
    exact Finset.card_pos.mpr ⟨r, Finset.mem_filter.mpr ⟨hr, by simpa using hi⟩⟩
  have h1 : (1 : ℝ) ≤ transCount R I (r - i) := by
    have : 1 ≤ transCount R I (r - i) := hpos
    exact_mod_cast this
  linarith [hB (r - i)]

end CollatzX.TranslationWindow

#print axioms CollatzX.TranslationWindow.sum_transCount
#print axioms CollatzX.TranslationWindow.translation_barrier
#print axioms CollatzX.TranslationWindow.translation_barrier_one
