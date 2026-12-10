# H-clock packing and uniform multiplicative correction
2026-12-10. PROVED (unrefereed derivation); COMPUTATIONAL (exact finite shell certificate and independent reproduction of survival floors). No new cycle exclusion or universal convergence proof; priority AUDIT-PENDING.

## Source and scope
Read held rStation 319v1, Effective LP-Interpolation Rigidity, Rational-Cycle Saturation, and H-Single-Block Cycle Obstructions for Horner-Coupled Collatz H-Traces, all 125 lines, metadata SHA256 6fe9a5cbd689ca411169d674ced75d8efc6bfa8b7d8e3223f297f228d04efb60. https://drive.google.com/file/d/1E3ZN8G_iXnmVqD_4OYesRp38-Dei0h3_/view . Author metadata and original figures/supplement unresolved. Theorem 3 gives logarithmic correction by sorting distinct B-states. Here use legal H-clock cylinders to improve that remainder to O(1), with an explicit floor-sensitive tail. Compare prior 300v4, 190v1, E61/E93; no priority claim. No reliance on Rhin or the numerical delay records for the following packing.

## 1. Legal H cylinders
On positive integers the partial map H has A(z)=3z/4 for z divisible by 4 and B(z)=(9z+1)/8 for z=7 mod8. A costs two dyadic clock units, B costs three. Each word W has total cost p=2a+3b and q=a+2b, and endpoint satisfies 2^p y=3^q z+c_W with integer nonnegative c_W. Thus a realized word determines one residue mod2^p; subtract two identities and cancel the odd 3^q. Conversely that congruence forces each intermediate branch by peeling from the first step: reduce modulo 4 or 8 according to the first letter, cancel the odd suffix coefficient, then divide by the first denominator and induct. Domain disjointness gives disjoint first-crossing cylinders.

For any positive integer K, take words stopped immediately when their cumulative clock first reaches K. The final clock is K,K+1 or K+2. Let f(j)=1 for j<=0 and f(j)=f(j-2)+f(j-3) for j>0. The number of stopped words starting with B is f(K-3). This follows by spending the first 3 units and allowing the two branches recursively. For j>=-2,
 f(j) <= (4/3)^(j+2),
by induction since (3/4)^2+(3/4)^3=63/64<1. Hence for K>=2, f(K-3)<=(3/4)(4/3)^K.

## 2. Uniform correction on all finite distinct-B paths
Let z_i be all B-inputs on a legal finite H-path; assume these inputs are pairwise distinct, but the final endpoint may equal an earlier input. For B-input z in [2^K,2^(K+1)), K>=2, if remaining clock is >=K then its stopped word has p>=K and at most one representative in the shell of width 2^K. Since H is deterministic, each good input has one stopped word; uniqueness of a representative in the shell makes this assignment injective. There are at most f(K-3) such inputs in the shell. For all other (terminal) B-inputs use j, the number of remaining macro-steps including this B. Their available clock is >=2j+1; if <K then z>=2^(2j+2). Each j is used at most once; the sum of reciprocals of terminal exceptions is at most sum_{j>=1} 2^(-2j-2)=1/12. This avoids counting all possible terminal positions separately in every shell.

The formal generating series F(t)=sum_{j>=0}f(j)t^j satisfies (1-t^2-t^3)F=1+2t+t^2. The growth bound ensures convergence at t=1/2, where F=18/5. Therefore
 sum_{K>=2} f(K-3)2^-K = 1/4+F(1/2)/8=7/10.
It follows that R_B=sum_i 1/z_i <= 47/60 and natural log G= sum_i log(1+1/(9z_i)) <=47/540. For an infinite nonrepeating H orbit, or the distinct B-inputs of one primitive cycle with future continued cyclically, no terminal exceptions are needed, so R_B<=7/10. This does not presume the cycle is impossible.

## 3. Effective floor-sensitive bound and exact finite certificate
If all B-inputs are >=2^K0, K0>=2, the good-prefix contribution is <=(9/4)(2/3)^K0. For terminal inputs the bound sum_{K>=K0}(ceil(K/2)-1)2^-K <= K0*2^-K0 follows because a macro-word with at least ceil(K/2) remaining steps has clock >=K; ceil(K/2)-1 <= (K-1)/2. Consequently R_B <= (9/4)(2/3)^K0 + K0*2^-K0. For an infinite orbit without repeated B-inputs or a primitive cycle omit the terminal term. Thus the correction vanishes uniformly with the floor at rate O(X^-log_2(3/2)), unlike the harmonic bound in 319v1. The true recurrence's growth root is smaller than 4/3, but optimizing this exponent is not the priority.

Enumerate all stopped words beginning B for K=2..20. With M=2^p, find the unique residue (-c_W)*(3^q)^(-1) mod M and its possible representative in the shell; independently replay every retained word, and directly scan all shell starts through K=16 as a cross-check. Exact sum over 375 retained distinct shell candidates from 613 words is 0.3152398494700182... . For K>=21 use (9/4)(2/3)^21=0.0004510929897325762... . All sums are Fraction; decimals are displays. Thus exact R_B<8/25 for infinite injective paths or a primitive cycle, and R_B<2/5 for finite distinct-B paths after adding 1/12. In particular
 log G < 2/45
for every such finite H path. Source PYTHON/h_clock_packing.py SHA256 c765887b9f145b988e6b34334cb009d83c8fbfbdf1bb5fcc3bbc670e9a38c7d8. Executed separately in local Python; exact rational comparisons passed. Also reproduced Theorem 1's eight survival floors (7,63,319,4095,6471,77671,262143,977215) by all 500001 eligible starts through 4000007, stopping on exit or eighth B; zero capped cases at cap 400, maximum 14 macro attempts to classification. This reproduces the minima, not original supplementary code or Theorem 4's Rhin argument.

## 4. Direct transfer to Theorem 3 of 319v1
Use its eta>=log_4 3, eta<1, alpha=2(1-eta)/(2-log_2 3), theta=(2log_2 3-3)/(2-log_2 3), lambda*=(1-eta)(3+2theta).
The exact LP inequality is
 log_2 L_eta <= lambda* b + alpha log_2 G
 + ((1-eta)-alpha) log_2 y +(alpha-1) log_2 x.
Both endpoint coefficients are nonpositive under the supplied assumptions. Replace the source's 1/63+(log b)/72 by 2/45:
 log_2 L_eta < lambda* b + 2 alpha/(45 ln 2).
If x,y>=X>=1, keep the endpoint terms, whose coefficients sum to -eta, yielding
 log_2 L_eta < lambda* b -eta log_2 X + 2 alpha/(45 ln 2).
If the B-input floor also grows, replace 2/45 by the floor-sensitive bound from section 3 divided by 9. This is a uniform constant error, not a strict improvement in the limiting per-B coefficient lambda*. For infinite nonrepeating H paths, the normalized correction product converges to a finite positive limit; for a primitive cycle the exact count relation p ln2 - q ln3 = ln G is bounded by the stronger no-terminal estimate. Neither property eliminates all cycles or divergent H trajectories. The map H itself covers only the restricted dimer subclass, not arbitrary Collatz paths.

## 5. Verification layers and limitations
Trivial arithmetic sanity check (not a substantive extra verification layer): MCP-Hub live gateway build 1b4b72a1a1e6b3afce7121722ff8206ebfc8d2e1 advertised integer_difference_route. Actual integer solver call on P-K<=-1, C-P<=3, K-C<=0 entailed C-K<=2; returned negative cycle of weight -1 for the negation. Strengthening to C-K<=1 returned valid witness P=-3,K=-2,C=0. This checks the clock overshoot arithmetic only, not the H theorem. Independent model dispatch disabled; local Lean toolchain not installed. The three Lean arithmetic interfaces passed hosted run 48379632492 at commit 4ab1d8c779a48d54a12eda7c92dbe49607638017, job 148573772544, source SHA256 f0bc1d3972d902bcfc71dfe7391de919d4bc1335927d762b500d09b9678d425f. Exact logs and standard axioms verified. See LEAN/README.md. No formal proof of the generating function, shell packing or LP transfer asserted. Both universal obligations OPEN. Independent Claude audits of TWO_SIDED and H_CLOCK are now complete within their stated scope. Claude independently reproduced the 613 words, 375 representatives, weighted sum and eight floors, and checked sections 1–4 including 319v1 LP transfer. No errors found in scope; no global novelty or Lean check of the whole theorem. Stop polishing the unchanged leading LP exponent.
