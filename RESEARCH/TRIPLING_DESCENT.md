# Directed tripling descent — restricted propagation and forced high joins

Research priority: prove mathematics rather than optimize the engine or audit priority exhaustively. Add relevant attribution as found. No novelty claim. Both universal obligations remain OPEN.

## Literature

Related indexed results: rStation Paper 227, A decidable sparse set of sufficient tripling implications for the Collatz map (https://rstation.ai/problems/collatz/papers/227); Paper 228, Sharp time and height bounds for tripling comparisons in the Collatz graph (https://rstation.ai/problems/collatz/papers/228); Paper 232, Height and sparsity of sufficient tripling implications for the Collatz map (https://rstation.ai/problems/collatz/papers/232). Their direct opens failed; search extracts suffice to identify the related subject, not certify the entire papers. Vasilyev arXiv:2611.20344v2 is already held in Drive. The proof below uses only elementary arithmetic; no result depends on those preprints.

## 1. Restricted directed implication suffices

U is the shortcut Collatz map and R(n) means its positive orbit reaches 1. The conjecture is equivalent to
  R(q) => R(3q)
for every positive q with q=1 mod4 or q=3 mod16.

Necessity is immediate. For sufficiency use strong induction at n>1. Read the following paths from n toward a smaller rank. E is even halving, O is the odd shortcut, D doubles, I is the ordinary odd inverse (2x-1)/3 at x=2 mod3, and C is division by3 ONLY as a hypothetical directed implication R(x/3)=>R(x). E,O,D,I preserve R in both directions; C preserves it from the smaller rank toward the original n. C is NOT a Collatz step.

Cases in priority order:
- n even: E, rank n/2.
- n=1 mod4: OE, rank (3n+1)/4.
- n=2 mod3: I, rank (2n-1)/3.
- n=0 mod3: C, rank n/3, which is 1 mod4 since remaining n=3 mod4.
- n=4 mod9: DII, rank (8n-5)/9.
- n=7 mod9: DIC, rank (4n-1)/9. Write n=36t+7; q=16t+3.
- n=1 mod9: ODDIIC, rank (8n+1)/9. Write n=36t+19; q=32t+17.

For the last path, ODDI takes n to 4n+1: U(4n+1)=4U(n). The second I takes 4n+1 to (8n+1)/3; this odd integer is divisible by3. Every rank is positive and strictly below n. Hence the induction closes under exactly the stated hypotheses. At most one hypothetical edge is used per rank reduction.

## 2. One affine propagation family

For q=4t+1, y=(3q+1)/4=3t+1=U^2(q), and U(3q)=6y-1.
For q=16t+3, y=(9q+5)/16=9t+2=U^4(q), and U^2(3q)=4y-1, U^3(3q)=6y-1.
These parametrizations are surjective on the indicated positive residue classes of y. Thus the restricted tripling implication is exactly equivalent to
  R(y) => R(6y-1), y=1 mod3 or y=2 mod9.
In the induction above the source y at a hypothetical edge is at most (2n+1)/3: the first C case and DIC give y=(n+1)/4; ODDIIC gives y=(2n+1)/3. This is a reduction of the unresolved proof obligation, not its discharge. The arithmetic families are not asserted to be novel.

## 3. Why even an already convergent source is insufficient for a bounded-height join

For even h>=4 set q=(2^h-1)/3. Then q=1 mod4, U(q)=2^(h-1), so R(q) is explicit. Its triple is N=2^h-1. For h=3 mod6, h>=3, set q=(2^(h+2)-5)/9. Then q=3 mod16, U^2(q)=2^h and U^2(3q)=N. Again R(q) is explicit. In both families the triple's orbit contains the h-step odd run
  x_j+1=3^j*2^(h-j), 0<=j<=h,
and arrives at 3^h-1. In the first family the entire source orbit is bounded by 2^(h-1); in the second it is bounded by 2^h. The triple's prefix does not meet that source orbit: its initial states before N in the second family exceed 2^h, N itself is not a power of two or one of the two initial source states (q and U(q) are strictly smaller), and all subsequent run states exceed 2^h. For the second family h=3 the same inequalities hold. Thus any eventual join must occur after this high excursion, and any ordinary undirected path connecting the two starts must include this excursion (a finite undirected path in a deterministic functional graph implies a forward meeting within that path; delete repeated vertices and inspect the orientation, or use closure under the next edge). Consequently the necessary peak is Omega(q^(log_2 3)) in both classes. No fixed linear-height cap can verify every required join, even with unbounded clocks and a source known to converge. This does NOT exclude eventual joins and is not a positive-integer counterexample. These families reduce to convergence of Mersenne starts; not claiming that Mersenne convergence alone implies full Collatz.

Independent negative controls: q=2^D-3 (class 1 mod4) and q=2^D-13 (class 3 mod16). Their two arms shadow distinct finite negative orbits of a and 3a for a=-3,-13. These negative orbits are disjoint modulo256 and lie in (-256,0); congruence loses at most one binary digit per shortcut. Hence no forward meeting with both clocks <=D-8. Again only a finite-clock obstruction.

## 4. Verification and decision

Exact Python replay: ranks 2..200000 (199999 cases), 27779 hypothetical C edges, 238 negative-shadow pairs and 170 forced-high-join controls. All assertions passed. No claim of convergence from those finite tests. Code SHA256 19214e6fe19e5fa8f208d255a9deb8138e7848ff4711925dbbac609c18cb3610; Git blob 3af5447c17f222c70a074ea4c851fb9b4fae78c5.
The proof is elementary on paper; no new Lean or Rust check. No engine changes.
Next: investigate the actual propagation R(y)=>R(6y-1) via variable-length identities and genuinely nonlocal arithmetic, rather than fixed-depth or fixed-linear-height searches. The conditional descent table has no remaining gaps, but the propagation itself remains unproved. Keep independent proof routes open.
