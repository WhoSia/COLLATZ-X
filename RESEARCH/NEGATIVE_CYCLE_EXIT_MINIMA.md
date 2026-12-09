# Exact inverse-cost barrier at the negative two-cycle and its first exits
2026-12-10. Elementary proof, exact finite replay. No novelty claim. Both universal obligations OPEN.

## Source scope
Continue PERIODIC_SHADOW_SURGERY.md at 13512c38. Related primary sources: Weaver, Inverse minima and escape to smaller Collatz sources (rStation 1/v3); Bounded terminal words and eventual exact minima in Collatz inverse trees (108/v1); Post-Climb 3-Adic Persistence, Reachable-Cone Rigidity, and Farey Resonance Transitions (149). Public search excerpts identify closely related inverse-minimality questions, but complete original access failed for 1/108, and 149 has not been fully read. These are priority-audit targets, not premises of our proof. Re-read Monks (2006), author manuscript pp.1–11 (held SHA-256 08b71214f38860e8d9f20b721b79746a4c713c5e02be41d7b3c492825a94ec3c), on ordinary merge equivalence and admissible inverse words; its sufficient-progression theorem does not control smaller source size.

## 1. Negative-cycle inverse minima
Let M(x)=(3x-1)/2^v2(3x-1) for positive odd x. The cycle 5->7->5 has inverse exponents 2,1 from 5 and 1,2 from 7. For either root q, any genuine inverse word of length d has slope lambda=2^s/3^d. If it follows the cycle for p steps and then leaves it, compare the remaining l=d-p>0 steps at phase a in {5,7}. Once an inverse branch has left the cycle it cannot reenter, by determinism of forward M. All its departing forward states x_i are odd >=9: 1 and 3 belong to the fixed-point basin of 1, and 5,7 are excluded. If its endpoint is z, then
 lambda_off=(z/a) product_(i=0..l-1)(1-1/(3 x_i)) >= (9/a)(26/27)^l.
For the l-step pure-cycle alternative with endpoint c in {5,7},
 lambda_cycle=(c/a) product_(i=0..l-1)(1-1/(3 c_i)) <= (7/a)(20/21)^l.
Since 26/27>20/21 and 9>7, the off-cycle slope is strictly larger. The common first p inverse steps multiply both slopes by the same positive factor. Hence at every depth the unique minimum is the cycle word:
 C_d^-(5)=ceil(3d/2), C_d^-(7)=floor(3d/2).
This is not a bound on the number of steps of arbitrary trajectories. The proof uses the smallness of all cycle states relative to all noncycle ancestors; it need not extend to larger negative or positive cycles.

## 2. Exact positive-cylinder slope minimum at first exits e=2,3,4
Let U=(1,2), m>=0, e in {2,3,4}, w=U^m(e), r=2m+1, A=3m+e. Fix ANY positive odd n realizing w and y=S^r(n). Then
 y=Y+3^r(n+5)/2^A, Y=-7/2^(e-1).
For every inverse word v of length d<=r, its final affine inverse evaluation at y is integral iff the one at Y is 3-integral (rational denominator prime to 3), because y-Y is divisible by 3^r in Z_3 and the inverse slope has denominator 3^d. Integrality of the final evaluation is equivalent to all inverse prefix evaluations being 3-integral: any prefix denominator divisible by 3 remains so under subsequent affine inversions. At positive odd y, a 3-integral result is a positive odd integer and the whole word is physically legal by the exact inverse lemma (2^f y-1 positive odd multiple of 3). At Y, all evaluation is algebraic, not assumed physical.

For d>=1 the first reverse exponent f must obey f=e mod2, since 2^f Y=1 mod3. If f>=e, subtract e-1 from f: the resulting word is exactly a negative physical inverse word from -7 (the first inverse values coincide, and all subsequent states are negative odd integers). Its slope is scaled by 2^(e-1). By section 1 the unique minimum for each such d is 2^(e-1)*2^floor(3d/2)/3^d. Across 1<=d<=r, this is uniquely minimized at d=r: even-depth values are (8/9)^j, odd-depth values (2/3)(8/9)^j before multiplication by 2^(e-1). Every d<r has larger value.
If f<e, for e=2 no such admissible f exists. For e=3,4 the only possible f=e-2 produces -3/2, which is divisible by 3 in Z_3, so no further reverse step is 3-integral. This exceptional single-step word has slope 2^(e-2)/3. The empty word has slope 1.

Thus the exact minimum of all actual positive inverse slopes of depths 0<=d<=r, without exponent cap, is
 e=2: min(1, L);
 e=3,4: min(1, L, 2^(e-2)/3);
 L=(2^e/3)(8/9)^m.
In particular the original w is the unique slope minimizer exactly when m>=3,12,15 respectively. Strictness follows from unique factorization (none of the boundary equalities holds). For smaller m the competing word is explicitly the empty path or the exceptional one-step inverse. In a hypothetical divergent component this is an exact E95 amplitude comparison, not just a rational-shadow collision. It rules out all no-deeper cheaper and equal-amplitude rivals for the stated long prefixes, including different odd counts and cross anchors. It does not constrain deeper d>r alternatives, which can depend on the actual ternary digits of n. It also does not exclude continuation beyond the supplied endpoint y.

## 3. Actual integer minimum for large lifts
For any legal inverse word of length d<=r and slope lambda, write z=lambda(y-beta), beta=sum_(i=1..d)3^(i-1)/2^(e_1+...+e_i) <= B_r=(3/2)^r-1. If the original word is the unique slope minimizer and a rival has larger slope, lambda/L=2^(s-A)3^(r-d)>=1+2^(-A) (multiply by 2^A to see an integer strictly exceeding 2^A). If y>=(2^A+1) B_r, then
 z >= (1+2^(-A))L(y-B_r) >= Ly >= n.
The original word is the only equal-slope word, so n is the unique minimum positive odd ancestor of y among all depths <=r for sufficiently large positive lifts of each fixed prefix cylinder. This size threshold is sufficient and not asserted sharp. This reinforces the limitation of equal-or-shorter-depth prefix replacement, not a counterexample to Collatz.

## 4. Exact control
Actually ran PYTHON/negative_cycle_audit.py (SHA256 0d8d3f83ae9a8aa81eb2a337f20c4785bcba05410f77a0171199a37b6192cea1): exhaustive inverse words at each depth 1..16 from negative -5,-7 up to the predicted minimum cost, and all words of depth <=r and slope <= original for e=2,3,4, m=0..16. The finite cost cap is floor(log2(floor(2^A/3^(r-d)))) because slope<=L, using integers only. No intermediate prefix cost cap imposed except one exponent per remaining step. 51 cases, 117623 search nodes (including negative-cycle tests), 306 actual positive path replays on three distinct representatives per eligible word. All assertions passed, thresholds 3/12/15 reproduced. This calculation is an exact finite cross-check, not the all-depth proof. No Lean or independent external certification.

## 5. Next attack
The previous same-anchor barrier is strengthened to complete actual inverse-cost minimization at all d<=r, not a positive step toward universal coverage in these hard cylinders. Retire searching such rivals for these long first exits; study d>r with specified ternary source, and longer forward continuations. In particular Monks' sufficiency of progressions implies each coalescence component meets each of these fixed prefix cylinders, but that does not imply that its amplitude-minimal source lies in one. A reduction must control the actual size or amplitude. No claim of resolution or priority.


## 2026-12-10 primary-source attribution
Weaver's rStation 1v3 is now held and its Lemmas 1/3, Theorems 2/4/6 and Proposition 5 were directly inspected. Proposition 5 already supplies the source (64n-33)/81 for n=1275 mod2592; Theorem 4 excludes all smaller ancestors through r+3 for the larger safe-word family (1/2 letters, no adjacent twos, initial one, 3|n). Attribute the overlapping construction and sharp safe-word depth gap to Weaver; our mod1296 identity allows a variable third exponent, and the e=3,4 first-exit slope classification falls outside that safe-word theorem. No priority claim for those variants either. See https://rstation.ai/problems/collatz/papers/1/v3 and NONPERIODIC_SIGNED_ANCHOR_MINIMA.md. This correction changes attribution/scope, not the earlier exact calculations.
