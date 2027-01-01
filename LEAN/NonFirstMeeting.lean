/-! A finite reachability lemma for non-first meetings.
This is a general deterministic-orbit statement. It does not assert that
the required meeting exists for any Collatz starting value. -/

namespace NonFirstMeeting

inductive Reach {α : Type} (f : α → α) : α → α → Prop where
  | here (x : α) : Reach f x x
  | step {x y : α} : Reach f (f x) y → Reach f x y

theorem reach_trans {α : Type} {f : α → α} {x y z : α}
    (hxy : Reach f x y) (hyz : Reach f y z) : Reach f x z := by
  induction hxy with
  | here _ => exact hyz
  | step _ ih => exact Reach.step (ih hyz)

theorem join_transfers_target {α : Type} {f : α → α} {q m target : α}
    (hq : Reach f q m) (hm : Reach f m target) : Reach f q target :=
  reach_trans hq hm

#print axioms join_transfers_target
end NonFirstMeeting
