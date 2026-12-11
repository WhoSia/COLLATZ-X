# Interval-and-residue ancestor transport
2026-12-12. PROVED (unrefereed derivation) for the transport lemma; COMPUTATIONAL exact controls. Localized count is a consequence of the cited Krasikov–Lagarias LP lower bound, not an independent replay of their LP. Priority AUDIT-PENDING. Both universal obligations OPEN.

## Solve-first motivation and literature
Retire the dimer anchor catalogue as a universal strategy. Try a different approach to the actual integer components: force every hypothetical nonconvergent component to occupy a prescribed real interval and a prescribed ternary class. Monks et al., Strongly sufficient sets and the distribution of arithmetic sequences in the 3x+1 graph, Discrete Math. 313 (2013), 468–489, is antecedent on sufficiency of arithmetic progressions; see https://doi.org/10.1016/j.disc.2012.11.019. Indexed rStation 227/232 are closely related to directed tripling sufficiency and height bounds, but direct text access failed; no attribution of our specific result to those papers and no priority claim.

Primary source inspected: Krasikov & Lagarias, Bounds for the 3x+1 Problem using Difference Inequalities, Acta Arith. 109 (2003), 237–258, https://arxiv.org/pdf/math/0205002, https://doi.org/10.4064/aa109-3-4. Read the definitions/Proposition 2.1, Theorem 2.2, and Theorem 6.1 with Table 2 (PDF pages 3,5,16; rendered pp.3,16 checked). The authors use pi*_a for paths whose height is bounded by the same cutoff, not a count restricted to unit starts. Their feasible k=11, lambda=1.7922310 is cited, not independently certified here. Its exponent exceeds .841, as certified by the integer inequality 1792231^1000>1000000^1000*2^841. For a fixed nonperiodic root a=2 mod3, the two cited theorems imply pi*_a(Y)>=c_a Y^.841 for all sufficiently large Y. Do not claim a new record exponent or full audit of their LP. Theorem 6.1 alone gives exponent .84 for every fixed unit a; the slight slack in Theorem 2.2 is useful below.

## 1. Constructive localization lemma (independent of KL)
Fix rational 0<delta<=1, s>=1, r mod3^s. Write T(n)=n/2 if even, (3n+1)/2 if odd; S is the accelerated odd map. Let H=2*3^(s+1), the order of 2 modulo 3^(s+2) (2 is a primitive root of every positive power of 3, by the usual lifting argument from 2^2-1=3).

For d=0..L, consider the normalized representatives of 3^(-d) on the multiplicative circle [1,2), with wraparound gap 2*first/last. Choose a finite L such that the largest multiplicative gap is <1+delta/4. Existence follows from irrationality of log2 3 and density of its rotation; it is effective using rational comparisons of powers of 3 and 2, and requires no Collatz assumption. Let M=ceil(12/delta), C=2^(7L+H+2). For every 3-unit integer x with M<=x<=X/C, we construct an odd positive b in [X,(1+delta)X] of residue r mod3^s with an actual T-path to x. In fact the map x->b has fibres of size at most 1+H+7L, uniformly in X and r.

### Proof: bounded preparatory path
Let I_e(y)=(2^e y-1)/3. For any positive unit y, even or odd, at least one exponent e in {4,5,6,7} gives a positive odd unit predecessor: the two choices of the correct parity are separated by 2 and cannot both have 2^e y=1 mod9. Every such step grows by at least factor 5 and has shortcut clock e. This last property holds even when y is even: T^e(I_e(y))=y, although e need not be the full accelerated valuation at that last forward step. Choose a deterministic chain of L steps, with depth d endpoint y and cumulative E<=7d. Then
 y = (2^E/3^d)x P_d,
 P_d=prod(1-1/(2^e_i y_(i-1))) >= 1-5/(64x),
since y_(i-1)>=5^(i-1)x. P_d<=1.

By the finite phase net there exist d<=L and integer B with ideal
 J=2^B x/3^(d+2) in [(1+delta/3)X,(1+2delta/3)X].
Indeed the ratio of interval endpoints is 1+delta/(3+delta)>=1+delta/4, and multiplying the phase net by x/9 preserves its circular gaps. Since x<=X/C and J>=X, B>=7L+H+2. Put A=B-E>=H+2.

### Proof: two final reverse steps at one supplied total clock
We want b=I_f(I_e(y)), e+f=A, e in [1,H], and b=r mod3^s. The identity is
 9b=2^A y-2^f-3.
Consequently choose f modulo H so that
 2^f=2^A y-3-9r mod3^(s+2).
The right side is a unit; the primitive-root property gives a unique class. Pick e in [1,H] with e=A-f mod H, set f=A-e>=2. The congruence implies 2^e y=1 mod3 (reduce modulo3 and cancel 2^f), so v=I_e(y) is positive odd. It also gives 2^f v=1 mod3 and v is a 3-unit, by dividing the numerator condition by3. Thus b=I_f(v) is positive odd, and b=r mod3^s exactly. The reverse steps are physically legal. T^f(b)=v, T^(e+E)(v)=x, so the complete route has B shortcut steps.

The height check is independent of the residue:
 b=J P_d(1-1/(2^e y)-3/(2^A y)).
Both factors are <=1. Since y>=x, e>=1 and A>=H+2>=20, the product is >=1-2/x. For x>=12/delta, b>=(1+delta/3)(1-delta/6)X>=X, while b<=J<=(1+delta)X. The construction uses exact comparisons only.

For bounded multiplicity, S(b)=v because v is odd and 3b+1=2^f v. Any source x sent to this b occurs among T^j(v) for 0<=j<=H+7L. Thus at most 1+H+7L distinct x map to one b. In particular large f does not cause a logarithmic loss in the transport. This argument does not assume different reverse paths never intersect or that their common component is acyclic.

## 2. Localized component lower bound using KL
Fix ANY coalescence component D. It contains a unit (one odd step after the initial halving run), and a nonperiodic unit a=2 mod3: if the component contains a finite cycle, take sufficiently large legal inverse ancestors outside that cycle and double if needed. If the component is divergent every vertex is nonperiodic. All actual ancestors of a belong to D. For Y=X/(2C), KL's cited bound gives at least c_a Y^.841 starts n<=Y reaching a. To get unit inputs x<=2Y, leave unit n unchanged; for 3|n write n=2^j m with odd multiple-of-three m and map to T(m)=(3m+1)/2, a unit. This map stays in D and has fibres at most floor(log2 Y)+2: for a given x there is at most one m=(2x-1)/3, with finitely many powers-of-two lifts, and at most one unchanged start. Discard the finitely many x<M. Then apply section 1 with bounded additional multiplicity. Hence
 # {b in D intersect [X,(1+delta)X]: b odd, b=r mod3^s}
 >= c_(D,delta,s) X^.841/(1+log X)
 >= c'_(D,delta,s) X^.84
for all sufficiently large X, uniformly over the finitely many residues r. Constants and onset depend on D, delta,s; no uniform positive natural density is claimed. The small exponent slack uses KL's reported feasible lambda, not an independently checked LP. Without using that slack, the quoted Theorem 6.1 by itself gives X^.84/O(log X) instead.

## 3. A convergence criterion that addresses both obstructions
If the conjecture is false, let D be a component not containing 1. Every b counted above fails to reach 1, whether D is divergent or eventually in a nontrivial cycle. Thus for any fixed delta>0,s,r, all sufficiently large windows contain at least c_D X^.84 NONCONVERGENT odd b in that residue. In particular an unbounded sequence X_i on which the number of uncertified starts among those odd b is o(X_i^.84) would prove the full conjecture (if all the certified starts have actual paths to 1). The same holds for an unbounded sequence of windows all of whose indicated odd b converge, regardless of the rest of N. The localization lemma alone proves the latter criterion, without KL.

A finite-window transport variant: if all unit x<M are verified convergent and the prescribed odd b in one window are verified, all positive n<=X/(2C) converge. For unit n use x=n; otherwise the one-odd-step preprocessing gives x<=2n, and if x<M the supplied small check applies. This is a sufficient condition, not a practical improvement in exhaustive verification: C is huge and the number of checked b can be much larger than X/(2C).

Do not infer that Tao's almost-bounded theorem supplies this criterion: it controls visits below a growing threshold, not visits to 1, and does not give the required local power-saving count of nonconvergent starts. Nor does a global inverse count exponent prove that all components coincide. This is a localized necessary condition plus a sufficient verification criterion, not a universal merger. The actual unresolved task is to produce a power-saving certificate/error bound in at least one fixed class in an unbounded family of windows. Its practical difficulty has not been demonstrated lower than the original conjecture.

## 4. Executed exact controls
PYTHON/interval_residue_transport.py SHA256 a79651fff61e8a8e6ee06ab0478ae57cb5b84bd4389078f004355d00d46f69ca executed locally. Nine parameter combinations: delta=1/2,1/10,1/50; s=1,2,3; every residue; 26 unit inputs near M and two X per setting. 6084 exact routes, each verified by direct forward replay, oddness, modulus and rational interval comparisons; all passed. For these deltas L=11,52,305; H=18,54,162 according to s. The corresponding log2 C for s=1 are 97,384,2155, illustrating why this is not a feasible numerical shortcut. Collisions occurred for delta=1/2, which confirms the importance of the bounded-fibre argument rather than asserting injection. The finite tests do not prove the asymptotic counting lower bound; its proof is the deterministic transport plus cited KL. No new Lean kernel receipt, no independent audit, no new novelty claim. Both universal obligations OPEN. L=.9 P=.2 G=.8 V=.6, separate formative judgments. Avoid turning this into further exponent-polishing unless it provides a usable convergence certificate.


## 5. Simultaneous binary and ternary cylinder localization
Fix K>=1 and an odd residue a0 modulo 2^K, as well as s>=1, r modulo 3^s, and 0<delta<=1. Choose a positive odd representative a0 and its actual finite accelerated word W with d>=1 and total valuation A>=K-1. Write its affine function as F_W(n)=(3^d n+B)/2^A, where B is the integer carry.

For any desired interval [X,(1+delta)X], the endpoints of this affine image are Y0=(3^d X+B)/2^A and Y1=(3^d(1+delta)X+B)/2^A. For all sufficiently large X, [ceil(Y0),(1+delta/2)ceil(Y0)] lies inside [Y0,Y1]. Choose the endpoint residue
   y = (3^d r+B)*2^(-A) mod 3^(d+s).
Apply sections 1–2 to this fixed new ternary class and relative width delta/2. Each positive odd y obtained gives an integer n=(2^A y-B)/3^d in the original interval, with n=r mod3^s. This n is odd and the inverse word is legal by the exact integrality lemma of InverseWords (or the elementary denominator-3 argument). Its exact valuation word is W. Since both endpoints for n and a0 are odd, subtracting their affine equations yields 2^(A+1) | (n-a0), hence n=a0 mod2^K. The pullback is injective and Y0 is asymptotic to (3^d/2^A)X. Therefore for EVERY component D, for every fixed odd binary class and ternary class,
  # {n in D intersect [X,(1+delta)X] : n=a0 mod2^K, n=r mod3^s} >= c_(D,delta,K,a0,s,r) X^.84
eventually, using the same cited KL bound. Even binary classes other than zero can be handled by factoring the fixed power of 2; the zero class by taking any fixed odd class and multiplying by 2^K. Thus the statement extends to all classes modulo 2^K 3^s.

In particular a hypothetical nonconvergent component must have this lower count even in the fixed class n=3 mod12 (odd multiples of three with n=3 mod4), a class relevant to previous minimum-counterexample reductions. The result neither asserts that such n are component minima nor proves nonconvergence. A proof of o(X^.84) exceptional actual starts on unbounded windows in any one fixed class would suffice to settle both cycle and divergence branches. There is no known such bound from the present argument.

Independent finite check: PYTHON/binary_interval_lift.py, executed SHA256 53f3bc7bae025b4a13a6ec62104c05f446d4b805108375f50f91408c6593f1cc; K=1..5, every odd class, all residues mod3, 744 actual integer replays with exact interval and residue checks. All passed. This is a finite regression of the constructive lemma, not a replay of KL. No new Lean or independent model verification. 
