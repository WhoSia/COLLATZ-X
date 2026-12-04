# Clock defect and an all-horizon obstruction to affine tripling joins

## Scope
Follow the directed-tripling reduction in TRIPLING_DESCENT.md. No engine expansion or priority audit. Related literature: rStation Papers 227, 228, 232 (tripling and branch separation); Papers 212 (Distinct affine branches of the signed Collatz maps have distinguishable continuations), 225 (Directed separation and the size of positive witnesses for signed Collatz branches), 287 (Deterministic Pair-Synchronization Horizons, All-Horizon Block Coalescence Capacity, and Sign-Separated Supercritical Mergers for Collatz Trajectories). The indexed excerpts identify related topics; the proof below is self-contained. No universal propagation established.

## 1. Integer clock defect
Use the shortcut U. For a finite path of k steps with s odd departures, define its imbalance E=k-2s. Each even step contributes +1 and each odd step -1. For R(n) true, let e(n) denote this imbalance up to the first arrival at 1. Appending any complete 1->2->1 cycle adds (2,1) to (k,s), preserving e. More generally, if U^k(n)=z then e(n)=k-2s+e(z), whenever n reaches 1. This includes z=1 and z=2 and paths passing through 1.

For every positive x, U(x)=x/2 for even x, and U(x)=(3x+1)/2<=2x for odd x. Multiplication along any path gives 2^k U^k(n)<=4^s n. In particular e(n)<=floor(log2 n). This is independent of how large the trajectory grows.

## 2. Exact characterization of affine joins, with unrestricted clocks
Let b=Aa+B>0 with A=2^u 3^v (integer exponents u,v, rational A>0), and suppose both actual starts converge. An affine join means that for some finite legal parity words at a and b the endpoints agree, AND their slopes as functions of the same parameter a agree. If the words have length/odd counts (k,s),(l,t), respectively, the slopes are 3^s/2^k and A*3^t/2^l. Unique factorization gives l-k=u and s-t=v. Endpoint equality then gives
  e(b)-e(a)= (l-k)-2(t-s)=u+2v.
Conversely, take the first arrival paths to 1. If this imbalance identity holds, append nonnegative numbers of complete trivial cycles independently to the two paths until their odd-count difference equals v. The imbalance identity then forces their clock difference to equal u. Slopes now agree; equality at the actual a forces the affine intercepts to agree too. All parity words are valid on a sufficiently fine binary cylinder around a (restricting to integer inputs on both arms). Thus the imbalance identity is necessary and sufficient for an all-horizon affine join, CONDITIONAL on both starts converging. If a converges and the identity fails for any hypothetical converging b, no affine join can exist at all; a join would itself prove b converges.

For tripling (u,v)=(0,1), the required difference is 2. For b=6a-1 it is 3. Do not confuse the imbalance identity with ordinary coalescence, or assume it holds for convergent pairs.

## 3. Infinite exact obstruction, even from explicitly convergent sources
For even h>=4 take q=(2^h-1)/3, q=1 mod4. Its first step is 2^(h-1), so e(q)=h-2. For h=3 mod6, h>=3, take q=(2^(h+2)-5)/9, q=3 mod16. Its first two steps are odd, ending at 2^h, so e(q)=h-2 again. In the first case 3q=2^h-1; in the second, two shortcut steps (one odd, one even) take 3q to 2^h-1. In either case the imbalance contribution before that Mersenne state is zero. Next there are exactly h consecutive odd steps, ending at 3^h-1. These are exact positive-integer paths, not stochastic or p-adic models.

If the triple ever reaches 1, e(3q)=-h+e(3^h-1)<=floor(log2(3^h-1))-h. Therefore at every ordinary join of the two arms, with counts (k,s),(l,t),
  (l-k)-2(t-s)-2 <= floor(log2(3^h-1))-2h < 0.
Equivalently the deviation from the affine-matching counts satisfies
  |l-k|+2|t+1-s| >= 2h-floor(log2(3^h-1)) > (2-log2 3)h.
If the triple does not converge, no join exists, so the exclusion of affine joins is unconditional. This proves infinitely many instances in EACH required residue class where an affine join cannot occur at any depth, even if ordinary coalescence is true. The mandatory count discrepancy grows on the logarithmic scale of q. In particular the method cannot be repaired by merely making the clock/odd-count tolerance a fixed constant. The examples vary with h and do not refute eventual ordinary coalescence or Collatz.

The corresponding b=6y-1 pairs in the preceding reduction inherit the same defect: y=U^2(q) or U^4(q) as appropriate, with imbalance zero on that source prefix; b=U(3q) or U^3(3q), with imbalance -1 on that triple prefix. Consequently e(b)-e(y)-3=e(3q)-e(q)-2. Thus the obstruction applies to the reduced propagation family too.

## 4. Computation and decision
PYTHON/clock_defect.py checks both arms for actual finite starts <=4096, verifies every observed matching pair by cycle padding and affine replay on another member of its binary cylinder, checks 170 explicit high-run prefixes up to h=256, and checks 15 complete small joins and their exact lower bounds. The 1280 tripling pairs include 171 affine matches; the 1821 reduced affine pairs include 257. All paths used in these finite counts reached 1 before the declared cap; no inference to general convergence. Source SHA256 68e99c08a1ca8dd229908802e4f5d27a104173c0180a300b3ee58bc29bbacde1; git blob e3791c3650cb89247b540e760c4255ae17f06a11.
Retire pure equal-affine-expression search as a universal solution even with arbitrary time and variable cylinders. Preserve ordinary joins with unequal slopes and genuinely integer-specific identities as the actual open target. This is stronger than a bounded-depth obstacle but does not discharge any universal tripling implication. Next research should address integer-specific intersection or exploit convergence information with nonzero count imbalance. No new Lean/Rust kernel test and no engine changes.
