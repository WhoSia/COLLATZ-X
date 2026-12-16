# Four-arm common inverse transport

2026-12-16. Both universal obligations OPEN. REUSES the three-arm carry construction of rStation 343/v1 §3 (12 Dec; indexed section excerpt, original download unavailable). EXTENDS the common construction to the multiplier 35. No novelty claim pending full source access. The following exact integer identities do not depend on the paper's separate affine-cover equivalence theorem.

Let S(x)=(3x+1)/2^v2(3x+1) for positive odd x; L(x) is any label constant on ordinary Collatz components (in particular R(x), the reach-one indicator). Use m in M={1,5,7,35}. For a length-four valuation word with proper prefix (a,b,c), its carry is
B(w)=27+9*2^a+3*2^(a+b)+2^(a+b+c).
For m=1,5,7,35 respectively, proper prefixes are (1,1,2),(1,5,1),(2,4,2),(5,1,5), with exact carries 73,365,511,2555=73*m. The largest proper clock is 11.

For any positive odd unit y (3 does not divide y) and total valuation A>=12 satisfying 81 | (2^A*y-73), put P_A(y)=(2^A*y-73)/81. This is a positive odd integer, greater than 2*y. For each m append the positive exponent A minus the corresponding proper clock. The identity 2^A*m*y=81*m*P_A(y)+73*m is exactly the four-step carry identity. Starting from odd m*y, inverse each exponent from last to first. Reducing the carry identity modulo 3 proves the first reversed numerator is divisible by 3, and dividing by 3 recovers the shorter carry identity; repeat. Each integral reverse value is positive odd, so all exponents are exact, not merely divisibility lower bounds. Consequently S^4(m*P_A(y))=m*y for all four m.

Thus the entire vector (L(y),L(5y),L(7y),L(35y)) is preserved. In particular the signed square R(y)-R(5y)-R(7y)+R(35y) is preserved, not merely a subset of its coordinates. No convergence or monotonicity assumption. For any fixed s>=1 and ternary residue r, 2 is primitive modulo 3^(4+s); choose A by 2^A*y=73+81*r mod3^(4+s), a unit right side. Arbitrarily large choices give P_A(y)=r mod3^s and 81*P_A(y)=-73 mod2^k for any fixed k with A>=k. This is an actual common inverse path; the full original paper's priority and coverage remain unaudited.

## Uniform four-branch growth and a power lower count

Write A0 for the unique integer in [12,65] satisfying 2^A0*y=73 mod81. The order of 2 modulo81 is 54. Among A0+54j for j=0,...,5, precisely two per group of three yield a unit child P_A(y); the remaining one is excluded by divisibility by243. In ascending order the four allowed clocks are bounded by (119,173,281,335). Each child exceeds 2*y, and because 81>64 each ratio is bounded above by 2^(A-6). Set kappa=1/100. The four lower bounds on child/parent reciprocal kappa-weight are strictly greater than 45/100,31/100,14/100,10/100 respectively, verified by the integer inequalities w^100*2^(Amax-6)<100^100. Their sum exceeds 1. Every positive odd unit has four distinct common-lift unit children with total kappa-weight at least the parent's.

Start at any positive odd unit y with the specified four-label vector. If y is periodic, at most one of its four distinct S^4-preimages is on the cycle; take a nonperiodic child as a new root. All later common-lift descendants remain nonperiodic. Different depths cannot give the same vertex, since applying S^(4d) and S^(4e) to such a vertex would make the root periodic. At the same depth determinism implies uniqueness of the forward path and all block parents. Stop each branch at its first value above X/C, C=2^329, for X sufficiently large. Growth by >2 guarantees finite stopping, and every leaf is <=X. Total leaf weight n^(-kappa) is at least the root weight, while each leaf has weight <=(C/X)^kappa. Thus the number of DISTINCT positive odd unit starts <=X carrying the entire specified vector is >=c_y X^(1/100) for all sufficiently large X. This holds for any actually realized component-label vector, not only the hypothetical failure of the 5/7 implication. No imported density theorem.

The count does not establish positive density or the existence of any nonconvergent vector. It proves quantitative abundance conditional only on a vector being realized. A periodic root is not silently assumed nonperiodic.

## Fixed relative windows and ternary residue transport

Fix rational 0<delta<=1, binary precision k>=1, ternary precision s>=1 and residue r mod3^s. Write H=2*3^(3+s), H'=2*3^(7+s), the orders of 2 modulo 3^(4+s) and 3^(8+s). Let u=73/(1-81) modulo 3^(4+s), a unit residue. Choose the initial lift from a positive odd unit y to z0 congruent to u modulo 3^(4+s), by solving 2^A*y=73+81*u mod3^(8+s) with A in [12,11+H']. Each further preparatory lift from zj to zj+1 in that same residue is possible with a clock in the same bounded range. Since 73+81*u=u modulo 3^(4+s), every such preparatory clock is divisible by H. Thus z_d=(2^E/81^d)*z0 times a relative correction in (0,1], with E multiple of H and E<=d(11+H'). Each lift grows by >2.

The final lift to residue r modulo3^s requires one fixed clock class A=A_* mod H, because z_d=u modulo3^(4+s) and 2^A*u=73+81*r there. The real phases of 81^(-d) on the multiplicative circle [1,2^H) are dense: log_2(81)/H is irrational. Choose a finite D for which all circular multiplicative gaps are strictly less than 1+delta/4. For any X and z0, some d<=D and A=A_* modH put the ideal J=2^(A+E)*z0/81^(d+1) in [(1+delta/3)X,(1+2delta/3)X]. The ratio of these endpoints is >=1+delta/4. This uses E=0 modH, not independence of ternary and real phases.

Set C=2^((D+1)(11+H')+max(12,k)), M=ceil(12/delta). For M<=y<=X/C, z0<=2^(11+H')*y, so 2^A=J*81^(d+1)/(2^E*z0)>=2^max(12,k). The final lift is legal. The product of relative correction factors for the d preparations and final lift equals product (1-73/(2^a*z_j)); each clock >=12, z_j>=2^j*z0. Hence that product is >=1-146/(4096*z0)>=1-1/z0. The resulting b satisfies X<=b<=J<(1+delta)X, b=r mod3^s, and 81*b=-73 mod2^k. Its entire four-label vector is unchanged, even when the final b is divisible by3. Each possible d fixes a unique y=S^(4(d+2))(b); fibres have size <=D+1. The initial lift is included in that count.

Apply the preceding lower count to unit inputs y<=X/C; delete the finitely many below M, then divide by D+1. Every fixed relative window and every fixed ternary class in the fixed binary progression 81*b=-73 mod2^k therefore contains >=c_(y,delta,k,s,r) X^(1/100) starts with ANY realized four-label vector, eventually. All constants may be huge. The result does NOT give transport to every binary residue. Conditional on the reported equivalence theorem of 343, a false Collatz conjecture would force such a lower count of witnesses with R(b)=0,R(5b)=R(7b)=1 in each of these windows for unit r. That equivalence is an open external dependency here; the four-label transport itself is elementary.

## Upper obstruction for the single carry family

Do not attempt density amplification by repeating only the carry 73. All valid clocks at one unit root are in one class mod54, with smallest >=12. For y>=1 and A>=12, P_A(y)/y >=2^(A-7), by direct comparison 2^A-73/y >=81*2^(A-7). Put theta=1/20. Even allowing the nonunit children, the total child/parent reciprocal theta-weight is at most
2^(-1/4)/(1-2^(-27/10)) < (841/1000)/(1-154/1000)=841/846<1.
The two strict bounds follow from 2*841^4>1000^4 and 2^27*154^10>1000^10. With only units continued, the total weight over all depths is bounded by a geometric series times y^(-theta). Consequently the number of distinct starts <=X obtainable from a fixed unit root through this repeated common lift is O_y(X^(1/20)), including terminal nonunit leaves. This is an upper bound even if the same node is counted multiple times in the tree. The 1/100 lower and 1/20 upper are not claimed sharp.

This closes the proposed density-one strategy using this single carry, at arbitrary depth and unbounded clocks. It does not bound all possible four-arm trajectories or the entire label-vector set.

## Canonical first-return decomposition

Let (T) denote the shortcut map, (M={1,5,7,35}), and (N_t(x)) the number of odd departures through the first (t) shortcut steps. A common return of an odd positive (q) at (t>0) means (T^t(q)) is odd, (N_t(mq)=N_t(q)), and (T^t(mq)=mT^t(q)) for every (m\in M). Every common-return block can be cut at its first earlier return, since its suffix is again a common return with matching increments of the counts. Repeating gives canonical first-return blocks. If the original blocks each contain at most (R) odd departures, the refined blocks also do.

On odd Haar inputs, a first-return cylinder at time (t) is determined modulo (2^{t+1}): all parity words through step (t), including endpoint parity, are fixed there, and when odd counts agree the proportional endpoint difference is constant there. On such a cylinder,
$
 T^t(q_0+2^{t+1}j)=T^t(q_0)+2\cdot3^r j,\qquad r=N_t(q_0).
$
Thus the conditional endpoint is exactly odd Haar, because (3^r) is a 2-adic unit; every other arm restarts as its corresponding multiple. This is an exact cylinder calculation, not an independence assumption on arbitrary Collatz orbits.

## Obstruction to bounded odd-depth renewal

Fix (R\ge1). Let (p_R) be the odd-Haar probability of a first common return with at most (R) odd departures. On the cylinder (q\equiv-1\pmod {2^{R+1}}), the base has its first (R) accelerated valuations equal to one, and is odd at each shortcut time (0,\ldots,R). The (7q) arm is (1\pmod4), so its first shortcut endpoint is even. At time one it cannot equal seven times the odd base endpoint; at times (2\le t\le R) its odd count is strictly smaller than the base count (t). Beyond time (R) the base has already made at least (R+1) odd departures. Hence this cylinder has no eligible return, and
$
p_R\le1-2^{-R}.
$
The preceding conditional endpoint calculation and disjointness of first-return cylinders give probability (p_R^K) of (K) consecutive eligible first returns. No restriction on total valuations or carries is imposed.

## Power-saving theorem for every bounded odd-depth common-block strategy

**Theorem (elementary).** Fix a positive odd target (y) and (R\ge1). The number of positive odd (q\le X) that can reach (y) through a concatenation of the above four-arm common blocks, each with at most (R) odd departures, is (O_{R,y}(X^{1-\eta_R})) for some (\eta_R>0). Arbitrarily many blocks, arbitrary valuations and carries, and adaptive block choices are allowed.

Proof. Work on (X\le q<2X), put (h=\lfloor(\log_2X)/2\rfloor), (K=\lfloor h/(4R)\rfloor). For sufficiently large (X), (T^i(q)\ge q/2^i>y) for (0\le i\le h). Refine the purported path into canonical first returns. Either the first (K) eligible returns finish by (h), or the base has at most (RK\le h/4) odd departures by (h), because it remains within the first (K) blocks. The first event has Haar probability at most (p_R^K). For the second, the exact parity-cylinder bijection gives one initial odd departure and (h-1) fair binary digits. With (b=2^{1/4}(3/4)<1), Markov's inequality yields
$
\Pr(N_h\le h/4)\le 2^{h/4}\mathbb E[2^{-N_h}]
=\tfrac23 b^h\le b^h.
$
Both truncated events are determined modulo (2^{h+1}). Counting complete periods and one remainder bounds the number on the shell by
$
O\left(X[(1-2^{-R})^K+b^h]+2^{h+1}\right).
$
For example, (\eta_R=\min\{1/2,-\tfrac12\log_2 b,-\tfrac1{8R}\log_2(1-2^{-R})\}>0) works. Sum dyadic shells; finitely many small (q) are absorbed in the constant. QED.

This rules out density amplification via *any fixed odd-depth bound* on common blocks, rather than merely repeating carry 73 or a finite catalogue of clocks. It does not bound all starts sharing the four convergence labels, and does not cover blocks of unbounded odd depth or paths with unequal odd counts. It does not prove Collatz.

## Unit-residue transfer operator obstruction

For a prefix-free family of exact common-return base words \(w\), with odd depth \(r_w\), total valuation \(A_w\), and carry \(B_w\), write \(P_w(y)=(2^{A_w}y-B_w)/3^{r_w}\). Restrict both input and output to 3-adic units. The domain where \(P_w(y)\) is a unit consists of two residue classes modulo \(3^{r_w+1}\), of normalized unit-Haar mass \(3^{-r_w}\). On that domain the inverse map sends conditional Haar to unit Haar. For nonnegative integrable \(f\), define

$$
Lf(y)=\sum_w 3^{r_w}2^{-A_w}1_{\{P_w(y)\in\mathbb Z_3^\times\}}f(P_w(y)).
$$

By change of variables and Tonelli,
$$
\int Lf\,d\mu=\left(\sum_w2^{-A_w}\right)\int f\,d\mu.
$$
The factor is the exact odd-Haar Kraft mass of the base valuation words. For first common returns of odd depth at most \(R\), it is at most \(p_R\le1-2^{-R}\). Thus no nonzero nonnegative integrable potential can satisfy \(Lf\ge f\) almost everywhere for such a family. This excludes one class of uniform linear-mass transfer arguments; it is not a claim about nonintegrable potentials, pointwise positive-integer exceptional sets, or unbounded odd depth. The unit-Haar calculation does not assert joint 2-adic/3-adic independence along actual trajectories.

## Executed evidence (2026-12-16)

* `PYTHON/four_arm_carry.py`: 286 base words at proper clock cap 13, one common solution; 162 unit residue classes mod 243, 2592 exact four-arm path replays, 85 distinct nodes through depth 3, 256 anchor/final replays. SHA256 af28c07f4fbb20d852d75e6b80548f08c747bab912a76b4a5d4b8bda05c51be3.
* `PYTHON/four_arm_phase.py`: exact phase-gap inequalities for (H,delta,D)=(54,1,256),(162,1,1024),(162,1/2,2048). SHA256 32a288339ebaac2de8c1d270208770dff2c425a9bf42cf38426adbf9530ba3c5. These are finite net checks, not a full independent replay of the localization theorem.
* `CPP/four_arm_returns.cpp`: compiled and ran with g++ -O3 -std=c++17 -Wall -Wextra -Werror; 4,194,304 odd residues mod 2^23, first-return cylinders for t=12..22: 1,1,1,1,2,3,3,4,5,6,10. Total conditional Haar mass through t=22 is 2266/4194304. SHA256 780a9d846985e1d7c6d1baddc7e7ef1d99d667815881fb46d41fbf1177dd3809.
* `PYTHON/four_arm_return_words.py`: independent carry enumeration over 262143 proper clock subsets through h=18, matching the forward cylinder counts. SHA256 bd434ced7da8c83b88d77e2b94406c31e45bcb4c013a0a4723fc386c5b3c1fab.
* `PYTHON/four_arm_renewal.py`: 12 first-return cells, 48 shifted cylinder checks, 144 composed returns, 100 all-one obstructions, 17 low-count and two exact upper inequalities. SHA256 170351616a0001755665638ac3a2661409e1884369d5b691224391a10e184af8.

All five executed source blobs matched their repository counterparts. Numerical first-return mass through t=22 is not an estimate of the infinite-horizon limit without a tail theorem. No Lean run or independent proof audit was performed.
