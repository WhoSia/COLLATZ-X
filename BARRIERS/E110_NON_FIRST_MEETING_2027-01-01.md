# E110 — Non-first meetings before descent

Status: REFUTED candidates A and B; exact finite controls below. The
Collatz convergence claim and the needed noncircular forcing step are OPEN.

Let T_e(x)=x/2 for even x and (3x+e)/2 for odd x, e in {+1,-1}.
Let O(x) be the finite distinct prefix through the first repeat, for
cases where a repeat was actually reached. Let q>=5 be odd, 3∤q,
and assume 1 lies on both O(5q) and O(7q). Let t be the least
positive index for which T_e^t(q)<q, if it exists.

Candidate A: before t (or before first repeat if no t), the q orbit
hits a point common to both O(5q) and O(7q).
Candidate B: t exists and the first smaller value T_e^t(q) is common
to both O(5q) and O(7q). Neither candidate assumes R(q)=1.

Both are false for e=+1 at q=17. The q prefix is 17,26,13 and
t=2. O(85) = 85,128,64,32,16,8,4,2,1,..., so none of
17,26,13 is on O(85). Both 85 and 119 reach 1. Thus A and B fail
even for a convergent positive integer, independently of q=1.
For e=-1, q=31 is also a counterexample to both.

COMPUTED, q<=1000: PYTHON/e110_first_drop_controls.py uses the
existing exact orbit routine and checks that each enumerated orbit
really repeats, rather than treating a cap as a repeat.
For +1, 332 units met the arm premise: A failed 318, B failed 315.
For -1, 34 met it: A and B each failed 34. First failures: +1 q=17;
-1 q=31. q=23 separates the candidates: A false and B true.

A weaker unrestricted meeting somewhere on all three orbits is
sufficient for convergence when an arm reaches 1, but using the
point 1 after assuming convergence is circular. The remaining task
is to force a meeting independently of convergence.

LEAN/NonFirstMeeting.lean establishes reachability transitivity and
the join-to-target implication for an arbitrary deterministic map.
Lean 4.19.0 CI job 164557266232 compiled the exact source with no
sorry; #print axioms reports no axioms for join_transfers_target.
It does not establish existence of a join.
