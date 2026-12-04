# Nontrivial positive cycles — OPEN

The full Collatz conjecture is equivalent to the conjunction of two statements: no divergent positive orbit; no positive cycle other than the trivial 1,2 shortcut cycle. A repeated state forces eventual periodicity; a nonrepeating positive-integer orbit tends to infinity since every bounded interval is finite. Excluding divergence alone is not enough.

For a positive odd accelerated cycle x_0,...,x_(r-1), let a_i=v2(3x_i+1), A=sum a_i, A_j=sum_{i<j} a_i. Exact closure gives

(2^A-3^r)x_0 = B = sum_{j=0}^{r-1} 3^(r-1-j) 2^A_j > 0.

Also Lambda=A ln 2-r ln 3=sum_i ln(1+1/(3x_i))>0. With M=min x_i, Lambda < r/(3M). Effective lower bounds for nonzero linear forms in two logarithms restrict possible r,A; since A is O(r) for positive cycles, they yield bounds depending on the period. A lower bound on M alone does not give an upper bound on r or rule out all cycles. Do not substitute the number of odd terms for the number of local minima.

Published baseline: Simons & de Weger (2005), Acta Arithmetica 117, 51–70, DOI 10.4064/aa117-1-3, gives bounds for m-cycles by transcendence methods and computational Diophantine approximation. Hercher (2023), JIS 26, Article 23.3.5, https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html, excludes m<=91 conditional on the specified finite verification through 3*2^69, covered by the cited 2^71 floor in E49. The author supplies a June 14, 2026 corrigendum linked on the journal page. We have not independently replayed Hercher's proof or its correction in this audit; no new best-bound claim. m denotes local minima, not total period.

Current status: both branches OPEN; there is no complete proof route in this repository. Immediate research question for cycles: can the exact numerator divisibility and variable prime support restrict large m beyond the existing finite bound? No affirmative answer yet. Compare LITERATURE/DIOPHANTINE_AUDIT.md. No claim that another equivalent reformulation reduces difficulty.

## 2026-12-02: local audit of Hercher's 2026 corrigendum
Read the held two-page corrigendum (not the entire 2023 proof). Its key convex maximization can be made rigorous despite the unbounded inequality polytope. Write h=m2, delta=log_2(3)>1, B=h*K/m and G=1+delta+...+delta^(h-1), with B>G by the stated m2 choice. Close the cyclic ratio constraints: x_i>=1, x_(i+1)<=delta*x_i including wraparound, sum x_i>=B. Starting from a minimum coordinate, the cyclic ratios imply sum x_i<=G*min x_i. If sum>B, scale all coordinates by B/sum; the resulting minimum is >=B/G>1 and all cyclic ratios remain valid. The function S=sum 3/(2^x_i-1) strictly increases under this scaling, so it suffices to maximize over the compact polytope sum=B. There all x_i>1. Each vertex has at least h-1 active ratio inequalities, and all h cannot be active since delta>1; hence each vertex is a cyclic permutation of (v,delta*v,...,delta^(h-1)*v), v=B/G. Convexity therefore yields the exact geometric-vertex bound, which is at least as strong as the two-level bound used in the corrigendum. For h=1 the sum constraint already fixes the point. This fills a compactness detail in the local corrected argument; it is not a new m-cycle exclusion or a full audit of the prerequisites or numerical thresholds.

E74 also gives a lower bound on the number of primes in each wave of any hypothetical cycle, but there is no known conflicting upper bound. Cycle track remains OPEN.

## DFS continuation: integer rotation swaps

E77 gives an independent special-case balanced-cycle exclusion (related to Knight 2026 and Christoffel/high-cycle work): for two rotations differing at one internal cumulative exponent by d, the common denominator D must divide 2^d-1 if the cycle is integral. In the unit-spacing balanced case D=1, excluding primitive periods p>=2 by reduction modulo 8. This is an infinite restricted subclass, not a new general cycle lower bound. The next unresolved step is multiple cumulative-exponent defects and genuinely unbalanced cycles; their weighted differences need not be units. See RESEARCH/ATTACK_CARDS.md. Both universal branches remain open.

## Beyond balanced cycles: E78

[Discrepancy defect budget](../BARRIERS/E78.md) starts from the Christoffel extremal numerator and quantifies its gap for an unbalanced valuation word. For K internal prefix defects, the minimum rational cycle state obeys m < B*/D - K*3^(p-1)/(4D). The explicit rational word (1,1,3,2) has K=1 but no pair of rotations differing at exactly one internal prefix coordinate: E77's unit-swap method does not automatically cover this class. Neither a new integer-cycle lower bound nor universal exclusion is established. Next: combine denominator divisibility with the complete weighted defect profile, not only its count.

## Phase-weighted defect density (E79)
Paper 113/v1 already proves a positive canonical-defect density. E79 improves its finite window capacity by weighting the positive defect count and terminal height jointly, retaining the number of mechanical rises. Under the same imported polynomial clean-height bound, the sufficient entropy condition improves to (B+1)[f J(rho/f)+rho ln 2]<ln 3 for rho<f/2 and an upper bound f on A/p-1. This does not exclude arbitrary unbalanced cycles. See ../BARRIERS/E79.md.

## E80 — Complementary-factor barrier
Paper 252/253 use integer comparisons of shifted shortcut states; at |h|<=1 the sign invariant excludes a nonperiodic resonant shift. E80 constructs primitive positive rational cycles with |h|<=2, nonzero integer comparison values in {-2,-1,1,2}, both signs, full complementary-factor divisibility, and arbitrarily large minimum. Their actual reduced denominator satisfies q>3 epsilon 2^m/(4+3 epsilon), and grows without bound along an explicit existence subsequence. Therefore the remaining divisor 2^L-3^K cannot be discarded. Next: genuine common-denominator constraints at crossing anchors and global propagation. Neither nontrivial positive integer cycles nor divergence is ruled out.

## E81 — All parameters in the E80 family excluded
The E80 long odd run and bounded affine correction imply epsilon < (3/2)2^(-m) for any integral member. Matveev bounds m<10^12; exact rational logarithm enclosures reduce m<=45. Of 252 remaining parameter pairs, 145 have positive d, none satisfy the necessary inequality; direct denominator calculation agrees. Complete restricted family classification, no general cycle exclusion. Transfer target: bound affine correction and find long forced repeated blocks for general resonant anchors, or find another independent arithmetic condition. Do not optimize an already excluded family.

## E82 — Bounded-run distributed comparison family
A mechanically distributed version of E80 has all odd runs <=13, |h|<=2 and integral nonzero Z with |Z|<=2, arbitrarily high rational minima and uniform max/min<2^54. Its parity complexity C(n)<=5n+150. Whenever C(n)<P for a primitive rational cycle of period P and denominator q, q(max-min)>=2^n by common-word transport. Matveev plus the height cap gives L<10^13 under q=1; exact rational approximation reduces L<=432, with 19 admissible cases, zero integral. Entire defined family excluded, but arbitrary arrangements or high-complexity words remain open. See E82.

## E89 — normalized equal-clock block obstruction
For mixed equal-clock blocks of length r, total cost C, P=2^C>Q=3^r, m blocks, S=(P^m-Q^m)/(P-Q), common reduced denominator q, g=gcd of block-numerator differences from the minimum, and K=range/g, one necessarily has gcd(qg,S)*K>P. Binary alphabets satisfy gcd(qg,S)>=P+Q. The homogeneous zero-evaluation kernel is Lean-checked (run 47136889484); the Collatz reduction and binary refinement are paper proofs. Paper 270/273 contain related stronger restricted results; no novelty claim. Equal-clock decomposition of arbitrary cycles remains unforced; do not generalize to unrestricted cycles.

## E90 — normalized cyclic states
Under E89's equal-clock hypotheses, every rotation yields an integer t_i with 0<t_i<HK and q*g*t_i=H*((P-Q)*z_i-q*b0). They satisfy P*t_(i+1)=Q*t_i+H*(P-Q)*d_i. Hence t_i=H*d_i mod P and t_i=H*d_(i-1) mod Q. Binary repeated adjacent digits force H>PQ. As any actual valuation block has numerator below PQ, q=1 gives H<=g<PQ and binary mixed words must alternate (related Paper 270 result, not a priority claim). Alternation alone does not exclude an arbitrary two-block cycle. See E90 for bounds on the number of distinct states and Lean verification status.

## E91 — shifted congruence phases without equal clocks
For nonconstant valuation words let a0=min a_i, d=gcd(a_i-a0), M=2^d-1, P=2^a0. With integer numerators z_i and denominator q, u_i=(P-3)z_i-q satisfies P*u_(i+1)=3*u_i mod M. If g=gcd(M,u_0), L=M/g divides both P^r-3^r and c=gcd(D,B); the phase order ord_L(3/P) divides the least period. For mixed a=1 and a>=2 cycles, the exact state-gap gcd equals gcd_i(z_i+q)=2g, and distinct-state height span is at least max(2g(N-1),2M(N/h-1)). See E91. VariableClock.lean checked exact valuation chains, modular transport and cofactor divisibility in run 47311055954; global lattice and order conclusions are paper proofs. d=1 gives no extra obstruction; no universal exclusion.
