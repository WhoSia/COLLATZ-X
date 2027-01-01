import NonFirstMeeting

/-! Synchronization after an arbitrary deterministic meeting. -/

namespace NonFirstMeeting
def advance {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | n + 1, x => advance f n (f x)

theorem advance_reachable {α : Type} (f : α → α) (n : Nat) (x : α) :
    Reach f x (advance f n x) := by
  induction n generalizing x with
  | zero => exact Reach.here x
  | succ n ih =>
      exact Reach.step (ih (f x))

theorem shared_future {α : Type} {f : α → α} {x y m : α}
    (hx : Reach f x m) (hy : Reach f y m) (n : Nat) :
    Reach f x (advance f n m) ∧ Reach f y (advance f n m) := by
  exact ⟨reach_trans hx (advance_reachable f n m),
         reach_trans hy (advance_reachable f n m)⟩

#print axioms shared_future
end NonFirstMeeting
