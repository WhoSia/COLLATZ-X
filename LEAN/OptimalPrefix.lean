import VariableClock

/-! E94: finite loss under an almost-injective map and the suffix
invariance of the exact slope-and-source ordering.
The infinite density theorem is proved separately on paper. -/
namespace CollatzX.OptimalPrefix
open CollatzX.VariableClock

section Packing
variable {α : Type*} [DecidableEq α]

theorem lossFromBad (f : α → α) (t b : Finset α)
    (hinj : Set.InjOn f (↑(t \ b) : Set α)) :
    t.card ≤ (t.image f).card + b.card := by
  have h : t.card ≤ (t \ b).card+b.card := Finset.card_le_card_sdiff_add_card
  have h2 : (t \ b).card ≤ (t.image f).card :=
    Finset.card_le_card_of_injOn f
      (fun a ha => Finset.mem_image.mpr ⟨a,(Finset.mem_sdiff.mp ha).1,rfl⟩) hinj
  omega

def imageIter (f : α → α) : ℕ → Finset α → Finset α
  | 0,t => t
  | k+1,t => imageIter f k (t.image f)

theorem iterLoss (f : α → α) (S : Set α) (b : Finset α)
    (hclosed : ∀ x ∈ S, f x ∈ S)
    (hbad : Set.InjOn f (S \ (↑b : Set α)))
    (k : ℕ) (t : Finset α) (ht : ∀ x ∈ t, x ∈ S) :
    t.card ≤ (imageIter f k t).card+k*b.card := by
  induction k generalizing t with
  | zero => simp [imageIter]
  | succ k ih =>
    have hlocal : Set.InjOn f (↑(t \ b) : Set α) := by
      intro x hx y hy hxy
      have hx' := Finset.mem_sdiff.mp (show x ∈ t \ b from hx)
      have hy' := Finset.mem_sdiff.mp (show y ∈ t \ b from hy)
      exact hbad ⟨ht x hx'.1,hx'.2⟩ ⟨ht y hy'.1,hy'.2⟩ hxy
    have h1 := lossFromBad f t b hlocal
    have h2 : ∀ x ∈ t.image f, x ∈ S := by
      intro x hx
      obtain ⟨z,hz,rfl⟩ := Finset.mem_image.mp hx
      exact hclosed z (ht z hz)
    have h3 := ih (t.image f) h2
    simp only [imageIter, Nat.succ_mul]
    omega
end Packing

def slopeDiff (u v : List ℕ) : ℤ :=
    (2 : ℤ)^u.sum * 3^v.length - (2 : ℤ)^v.sum * 3^u.length

def preferred (u v : List ℕ) (m n : ℤ) : Prop :=
    slopeDiff u v < 0 ∨ (slopeDiff u v = 0 ∧ m<n)

theorem slopeDiffAppend (u v w : List ℕ) :
    slopeDiff (u++w) (v++w) =
      ((2 : ℤ)^w.sum * 3^w.length)*slopeDiff u v := by
  unfold slopeDiff
  simp only [List.sum_append,List.length_append,pow_add]
  ring

theorem preferredAppend (u v w : List ℕ) (m n : ℤ)
    (h : preferred u v m n) : preferred (u++w) (v++w) m n := by
  rcases h with h | ⟨h,hm⟩
  · left
    rw [slopeDiffAppend]
    exact mul_neg_of_pos_of_neg (by positivity) h
  · right
    rw [slopeDiffAppend,h,mul_zero]
    exact ⟨rfl,hm⟩

theorem chainAppend (q x z y : ℤ) (u v : List ℕ)
    (hu : ValChain q u x z) (hv : ValChain q v z y) :
    ValChain q (u++v) x y := by
  induction u generalizing x with
  | nil =>
    change z=x at hu
    subst x
    exact hv
  | cons a us ih =>
    obtain ⟨r,hr,ht⟩ := hu
    exact ⟨r,hr,ih r ht⟩

/-- Lexicographic optimality among every finite actual accelerated path
to the specified endpoint; no search-depth restriction. -/
def Optimal (u : List ℕ) (n y : ℤ) : Prop :=
    ValChain 1 u n y ∧ (0 < n) ∧
      (∀ (v : List ℕ) (m : ℤ), (0 < m) → ValChain 1 v m y →
        ¬ preferred v u m n)

theorem optimalPrefix (u v : List ℕ) (n z y : ℤ)
    (hopt : Optimal (u++v) n y)
    (hu : ValChain 1 u n z) (hv : ValChain 1 v z y) :
    Optimal u n z := by
  refine ⟨hu,hopt.2.1,?_⟩
  intro w m hm hw hp
  exact hopt.2.2 (w++v) m hm (chainAppend 1 m z y w v hw hv)
    (preferredAppend w u v m n hp)

#print axioms lossFromBad
#print axioms iterLoss
#print axioms slopeDiffAppend
#print axioms preferredAppend
#print axioms chainAppend
#print axioms optimalPrefix
end CollatzX.OptimalPrefix
