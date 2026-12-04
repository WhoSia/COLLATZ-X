# Single-class directed tripling: an unbounded odd-run reduction

Status: proved elementary conditional reduction on paper, not a solution of Collatz. No novelty claim. Related Papers 227, 228, 232 concern sufficient tripling conditions; they are already in the pending literature ledger. The nu_2 Countdown theorem (Zenodo 19371947) concerns the elementary odd-run length used here; record it without a priority audit.

## 1. Main statement

Let U(n)=n/2 for even n, (3n+1)/2 for odd n, and R(n) mean that its positive orbit reaches 1. The full conjecture is equivalent to the single restricted implication:

    R(q) => R(3q) for every positive q = 5 mod 8.             (T)

This reduces the earlier joint hypothesis q=1 mod 4 or q=3 mod 16 (TRIPLING_DESCENT.md) to one class of density 1/8. Density is not a measure of proof difficulty. The implication (T) itself remains unproved.

## 2. Exact unbounded odd-run dichotomy

For n=3 mod4, write n=2^h u-1, h=v2(n+1)>=2, u positive odd. The exact first h shortcut steps are odd and terminate at x=3^h u-1, which is even. Indeed at j<=h the state is 3^j 2^(h-j)u-1.

If x=0 mod4, set m=(3n-1)/4=3*2^(h-2)u-1. The first h-2 odd steps of m (possibly zero steps) terminate at v=3^(h-1)u-1. Since x=3v+2 and x=0 mod4, v=2 mod4. Therefore U(v)=v/2 is odd and U^2(v)=(3v+2)/4=x/4. Thus

    U^(h+2)(n) = U^h(m) = x/4,       0<m<n.                 (A)

If x=2 mod4, set w=2n+1=2^(h+1)u-1. The first h+1 steps of w are odd and terminate at 3^(h+1)u-1=3x+2, divisible by4. On the original arm, U(x)=x/2 is odd, so U^2(x)=(3x+2)/4. Thus

    U^(h+2)(n) = U^(h+3)(2n+1) = (3x+2)/4.                (B)

Both are actual ordinary coalescences, not hypothetical edges. They hold for arbitrary h>=2; the identities apply when the indicated terminal congruence holds. In particular they address the variable-length problem rather than a larger finite parity scan. Appending the ordinary paths to a common endpoint preserves convergence in both directions.

## 3. Strong induction assuming (T)

Suppose all positive integers below n>1 converge.

(a) If n is even, reduce to n/2.
(b) If n=1 mod4, reduce by two ordinary steps to (3n+1)/4<n.
(c) If n=2 mod3, the smaller positive integer (2n-1)/3 is odd and maps directly to n. This includes any remaining n=3 mod4 in that residue.
(d) For remaining n=3 mod4, use (A) whenever its terminal x is 0 mod4.
(e) Otherwise use the following cases, with x=2 mod4.

If n=1 mod3, (B) gives n~2n+1=3q, with q=(2n+1)/3<n. Since n=3 mod4, 3q=2n+1=7 mod8 and q=5 mod8. Apply (T) and induction.

If n=0 mod3 and h>=3, n=7 mod8 and n=3q with q=5 mod8 and q<n. Apply (T).

If n=0 mod3 and h=2, then n=3 mod8, and x=(9n+5)/4=2 mod4. Consequently n=27 mod48, so n>=27. Follow three ordinary steps to the odd z=x/2=(9n+5)/8. Since n=0 mod3, z=1 mod3 (8z=9n+5).
  - If z=1 mod4, reduce to m=(3z+1)/4=(27n+23)/32<n.
  - If z=3 mod4 and its own odd-run terminal is 0 mod4, (A) gives m=(3z-1)/4=(27n+7)/32<n.
  - Otherwise (B) gives z~2z+1=3q, q=(2z+1)/3=(3n+3)/4<n. Again z=3 mod4 implies q=5 mod8. Apply (T).

Every branch terminates at a strictly smaller positive integer; at most one conditional tripling implication occurs on any branch. This proves (T) sufficient. Necessity follows from the full conjecture. The proof uses no assumption about divergence versus cycles; it addresses both universal obligations.

The selected smaller rank m always satisfies 32m<=27n+23, and when a conditional edge is used its source q satisfies 4q<=3n+3. These are explicit rank bounds, not bounds on the maximum intermediate height or actual U stopping time.

## 4. Equivalent affine formulation

Write q=8t+5, z=(3q+1)/8=3t+2. Then U^3(q)=z and U(3q)=12z-1. The map q->z is a bijection between q=5 mod8 and positive z=2 mod3. Therefore (T) is exactly equivalent to

    R(z) => R(12z-1) for every positive z=2 mod3.

No proof of this propagation is given here. Earlier high-join and clock-defect obstructions survive: for even h>=4, q=(2^h-1)/3 is 5 mod8; the triple reaches 3^h-1 before meeting the explicitly convergent q arm. No fixed linear height or bounded clock-difference shortcut can solve all such pairs (TRIPLING_DESCENT.md, CLOCK_DEFECT.md). The new variable-length identities in (A),(B) join other pairs and do not contradict that obstruction.

## 5. Exact diagnostics and decision

Executed PYTHON/single_class.py locally. 999999 ranks n=2..1000000 and 12264 additional long-run controls (h=2..512, u odd 1..47) passed exact assertions. Both terminal cases were exercised 6132 times in the long-run controls. The test checks actual ordinary coalescence in (A),(B), smaller-rank inequalities and the exact residue of every hypothetical edge; it does not assert the truth of (T). Local source SHA256 90808ea3ed3b8414ede68b7057969bd42939d4873e32755a574dca28a73964da, git blob d65353f647a897bb9e3262a3a3ab95af2e1be1d3.

Do not build a new engine or deepen the old affine-join search. Next attack R(z)=>R(12z-1) with z=2 mod3 via actual orbit-specific relations, or seek a genuine alternative to the remaining implication. No claim of proximity to a full proof based on reduction of source density. Both universal obligations OPEN. No new Lean/Rust check in this round.
