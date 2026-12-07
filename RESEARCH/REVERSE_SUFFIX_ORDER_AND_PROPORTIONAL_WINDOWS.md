# Reverse suffix order and proportional-scale integer windows

2026-12-07. Two separate results, not a convergence proof, and no novelty claim. COLLATZ-X only.

## 1. Equal-clock reverse-word comparison

Use shortcut T and accelerated odd valuation steps. For a legal reverse word a=(a_1,...,a_r) in reverse chronological order, let s=sum a_i and
D(a)=sum_{i=1}^r 3^(i-1) 2^(sum_{j>i} a_j).
Thus 2^s y=3^r x+D(a), where y is the common target and x the source. This is the existing E92 offset, not a new evaluation formula.

Take legal words a,b at the same y, with equal length and total cost. If every proper remaining suffix sum of a is <= the corresponding sum of b, then D(a)<=D(b), directly term by term, hence x_a>=x_b. If a != b, at least one proper suffix sum differs (the full sum is equal); the offset inequality and source inequality are strict. Equivalently: under equal total cost, a dominates b in cumulative reverse prefix sums iff it is below b in the corresponding suffix sums. This is a sufficient comparison, not an iff for source order.

Example: y=17, a=(7,1), b=(1,7), r=2, s=8; D(a)=5, D(b)=131; x_a=483, x_b=469. Actual accelerated paths 483 -> 725 -> 17 and 469 -> 11 -> 17 have exact valuations (1,7) and (7,1), respectively. Both sources have the same shortcut clock 8 and odd count 2. The smaller source 469 is certified by the suffix order. A comparison of total costs alone cannot decide this tie.

In a hypothetical divergent component, choose the least integer among the minimizers of the normalized amplitude Phi as in E65. At any odd endpoint on its forward path, the reverse word to this root must be maximal in the componentwise suffix-sum order among legal words of that same length and total cost: a strictly larger suffix profile would have a smaller source with the same amplitude, contradicting the tie-break. Equivalently, its reverse prefix-cost vector must be minimal in the corresponding partial order. This says nothing about existence of a dominating legal word. Incomparable profiles remain possible. It does not establish that the minimizing root equals a canonical mechanical/Sturmian word, nor rule out cycles. The idea is connected to rStation 222v1 §3 (every-suffix comparison), with its external critical-word hypotheses removed here by fixing the total and requiring the explicit order.

A bounded local exploration of fixed-total words (total 2r, r<=11) did not cover all unit target residues. For r=11, the number of represented residue classes modulo 3^11 was 95625 out of 118098 units (without a terminal-unit constraint); the finite enumeration is exploratory, not a Lean result or an all-depth noncoverage theorem. Do not replace the required realized joint bound by this finite count. No continued parameter sweep.

### Verification
Commit 0d2851ee3705d10836b5ea7fd48f379f53e7df33, blob 7b1397d0d04a163c0ce48600f61f6cb7e1775d6b. Run 47805634278 succeeded first attempt, Lean job 146582756632 and Rust job 146582756892. Hosted InverseWords.lean SHA-256 39dd63364cfd9c1a954a9133b91fca11c5f3948c967a8fe6526b0aec955fd422. Five new audited declarations: suffixLELength (propext), suffixLEOffset, suffixLEOffsetEq, suffixLESourceOrder, suffixLESourceStrict (propext, Classical.choice, Quot.sound). No sorryAx. The amplitude-minimizer corollary above is a paper proof using E65, not formalized. Rust regression covers E45, not the new suffix-order theorem.

## 2. Study of tame_orbits, rStation 170v1

Primary text in Drive: https://drive.google.com/file/d/1uMoCwA3cYyLK1I3j402wbK0nug0QcE_m/view .
Full bibliographic source: https://rstation.ai/problems/collatz/papers/170/v1 .
Detailed study note: https://app.notion.com/p/42fef561cf928134bcccc8ba388e3955 .
Sections 1–6 and references read. Theorem 1 is a deterministic time-height telescoping invariance; Theorem 2 transports entropy from time-first invariant measures to height-average limits, using Rudolph rigidity as an external theorem. Proposition 5 gives single-height uniform limits for Bernoulli parity measures with any fixed p in (0,1), including above the divergence threshold. Proposition 6 locates the gap: full lower-bit conditioning is not bounded preceding-window conditioning. No exclusion of divergent integers follows. Supplement and external theorem proofs not audited (PARTIAL).

## 3. Elementary integer-specific refinement at proportional scales

Let x_j=T^j(n), n a fixed positive integer, v_j=1 if x_j odd and 0 otherwise, Q_j=sum_{i<j}v_i. Set beta=log_2(3/2). Exact one-step relation for odd input: T(x)+1=(3/2)(x+1). For even positive input: T(x)+1<=x+1. Induction gives
    x_j+1 <= (n+1)(3/2)^Q_j.
No reciprocal summability or conjectural probability input. At the Q=Q_J odd inputs with j<J, the prefix counts Q_j take the values 0,...,Q-1 exactly once.

For height D>=1, define the empirical probability mu_{J,D} as in paper 170, giving equal mass 1/(DQ) to each w_d(x_j)=(x_j mod 2^d)/2^d over odd inputs j<J and 1<=d<=D. For a fixed integer L>=1, a height d>=log_2(n+1)+beta Q_j+L guarantees the window lies in the closed circle ball around 0 of radius 2^-L. Put C=log_2(n+1)+L. The number of such heights for odd input number q is at least max(0,D-C-beta q)-1 (the bound may be negative but remains valid). Therefore
    mu_{J,D}(closed ball) >= (1/(DQ)) sum_{q=0}^{Q-1} max(0,D-C-beta q) - 1/D.
This is a deterministic estimate for every fixed positive integer, including periodic orbits. Q_J->infinity since a positive integer cannot have infinitely many consecutive divisions by two.

If D_J/Q_J -> c>0, take the Riemann sum as J->infinity to obtain for each fixed L a lower bound
    F(c)= (1/c) integral_0^1 max(0,c-beta t) dt
        = c/(2 beta) for c<=beta,
          1-beta/(2c) for c>=beta.
Portmanteau for the closed balls and continuity from above as L->infinity show every subsequential weak limit lambda has lambda({0})>=F(c)>0. In fact the same bound holds if D_J/J->c>0: Q_J<=J, and the average of the nonnegative decreasing function of q over q=0,...,Q_J-1 is at least its average over q=0,...,J-1. This is sharper than the preliminary alpha F(c) estimate in the study note, where alpha=log_3 2; the odd-input indexing removes alpha and the need for E61.

For a nonrepeating positive orbit, the elementary odd-density lower bound from Lemma 7 of paper 170 ensures liminf Q_J/J>=log_3 2; Theorem 1 then gives both ×2 and ×3 invariance along a proportional-scale joint subsequence. Thus these joint weak limits are never pure Lebesgue, despite possibly having a Lebesgue component. If D_J/J->infinity the window limit is delta_0 (also follows by the height bound directly). This is about joint time-height limits of actual positive integers, not the iterated time-first invariant measure and its entropy in Theorem 2. No contradiction to the Bernoulli countermodel or to convergence. Positive atomic mass arises from zero-padding above the real integer's finite bit length, so do not mistake it for a deep obstruction to divergence. A useful next test is the moving height window restricted to actual significant digits, where this trivial padding is absent; an entropy transfer uniform in observation height would need a separate proof.

## 4. Stop and next question
No external PR or independent Claude endorsement obtained in this pass. E95 remains the designated hand-proof audit from audit 08. Do not expand E86/E87 or another finite-depth sweep. Try to prove a legal strictly dominating reverse word must exist for a hypothetical amplitude-minimal integer, or characterize the exact congruence obstruction to such a word. The new suffix order supplies a certified comparison only. Preserve universal divergence and cycle exclusions OPEN.
