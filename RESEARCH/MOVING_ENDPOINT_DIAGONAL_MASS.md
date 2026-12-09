# Diagonal localization of inverse first-crossing mass at moving endpoints
2026-12-09. Conditional on a hypothetical divergent component, but not on an unverified external mixing theorem. Elementary proof, independent finite arithmetic control. This is a constraint on a putative counterexample, not its exclusion. No novelty priority claim.


Audit scope (2026-12-10): E61's coarse shell estimate and E93's finite-path extension as used by E95 are PROVED (unrefereed derivation; independent Claude hand-check within E95's scope). C0=249.0629...; the unfloored envelope is below 2n only for n>10^69.28; the log-separation lower bound becomes positive only for n>10^63.97. At n=10^5 the envelope ratio is about 3.35e25. The X=118098 diagnostic checks exact finite identities, not quantitative sharpness. This does not audit every downstream proof or establish a competing path's existence.

## Source and return to the actual problem
Reread the held original lean_assurance_lab, Worst-Root Inverse Cost and Smaller Visitors to Collatz Triples, rStation 229v1 §§1–6, especially §5's conditional weight and visit-square summation. https://drive.google.com/file/d/18wp-LS6xqJ2H6dkrzvnoOgli5FOM4ecA/view ; SHA-256 metadata 81ed1f3428322961a099db1f9f44f7ee9af9f5f48b3bd0bc4d911ef8005d053c ; improved educational note https://app.notion.com/p/430ef561cf9281289c0ed6553422eb11 . The source's stationary inverse policy theorem is not used in the deductions below. It bounds late visits for fixed reference integers; here the target moves on a given hypothetical divergent orbit. In contrast to TWO_SIDED_CORRECTION.md, do not attempt to identify two distinct optimizers: bound the total mass available for an E95 competitor at the supplied target. Related 127v1 is not located in Drive by title; public original is https://rstation.ai/problems/collatz/papers/127/v1 ; not studied as a full held source.

## 1. Setting and exact change of normalization
Let C be the positive odd coalescence component of a hypothetical nonrepeating divergent orbit, including odd multiples of 3 as potential starting leaves. Let S(z)=(3z+1)/2^v2(3z+1). E61/E65 give finite positive amplitude Phi(z)=z prod_{j>=0}(1+1/(3 S^j(z))) and Phi(Sz)=3*Phi(z)/2^v2(3z+1). In particular Phi(z)>=z. Choose n minimizing Phi over C (least integer on ties); existence follows from this lower bound and finite sublevel sets. Unlike a unit-only inverse optimization, n may itself be divisible by 3. Put m0=Phi(n), y_r=S^r(n), h_r=m0/Phi(y_r). All y_r for r>=1 are units. For a legal integral inverse word w of length d and total exponent s ending at a positive odd ancestor z, let lambda_w=2^s/3^d. Then Phi(z)=lambda_w Phi(y_r). Each word gives one positive odd z, and each ancestor at depth d determines its unique word. Include the empty word at depth zero. Include final nonunit ancestors: m digits constrain m steps of integrality but do not constrain the final unit digit.

Define J_d(y)=sum over integral d-step inverse words from y of lambda_w^(-2). At the actual integer y_r this is an absolutely convergent sum, since distinct ancestors z give distinct terms and
 h_r^2 J_d(y_r) = sum_{S^d(z)=y_r} (m0/Phi(z))^2.                 (1)
No conditional mixing assumption is needed.

## 2. First-crossing estimate (source §5, independently reconstructed)
For a 3-adic root chosen with Haar probability, each word of length d is integral on one class mod3^d. Assign independent gap probabilities p(e)=3/4^e. For a word, p(w)=3^d/4^s and its cylinder mass is 3^(-d)=p(w)lambda_w^2. Words whose slope first falls below h are prefix-free. Hence their total cylinder union has measure at most h^2 by a union bound (for h>=1 the same bound is trivial).
Fix the first d ternary digits of y_r. No word of length at most d can cross below h_r: every integral prefix at a point in this cylinder is also integral at y_r, would give a positive odd ancestor z, and would contradict amplitude minimality. The strict inequality matters. Each integral d-prefix maps the conditional Haar distribution of the free digits to Haar on Z_3, since the remaining multiplier 2^s is a unit. The remaining tail must cross h_r/lambda_w. Thus, defining P_{r,d} as the conditional Haar probability of existence of ANY integral word with slope <h_r,
 P_{r,d} <= min(1,h_r^2 J_d(y_r)).                              (2)
For d=0 this is the unconditional estimate. The bound is for perturbed roots, not a probability that the actual fixed y_r has a cheaper ancestor (it does not, by assumption).

## 3. Integer-level profile and uniform diagonal localization
For each z in C define its integer level k(z)=i-j where S^j(z)=S^i(n); it is independent of the meeting because the orbit of n is injective. Then k(n)=0, k(Sz)=k(z)+1, and whenever z is an ancestor of y_r its unique depth is d=r-k(z).
Set
 nu_r(k)=h_r^2 J_{r-k}(y_r) for k<=r, zero otherwise;
 nu(k)=sum_{z in C, k(z)=k} (m0/Phi(z))^2.
By (1), nu_r(k) increases to nu(k) for each k as r increases: the ancestors of y_r form an increasing family exhausting C. All sums are finite because
 sum_k nu(k) <= m0^2 sum_{z odd positive} 1/z^2 = m0^2*pi^2/8.
Monotone convergence gives l1 convergence ||nu-nu_r||_1 -> 0, with the exact difference equal to the weighted mass of vertices not yet joined to y_r.
For any integer H>=1, choose K(H)>=max{|k(z)|:z in C, z<=H}, with zero for an empty set. For every r>=1,
 sum_{d>=0, |d-r|>K(H)} h_r^2 J_d(y_r)
 <= m0^2 sum_{z>H} z^(-2) <= m0^2/H.                            (3)
Together with (2), this bounds the SUM of conditional competitor probabilities over depths outside the diagonal strip, uniformly in r. The conditional measures for different d need not be coupled; no Borel-Cantelli conclusion about varying r is asserted. K(H) depends on unknown component membership and meetings and is not an effective clock bound. In particular as K->infty the sup over r of this off-diagonal sum tends to zero. The strip cannot simply be discarded: nu_r(0)>=1 because n itself is an ancestor at depth r with slope h_r.

## 4. Exact remaining obstruction on the diagonal
Write A_r=sum of the r forward valuations from n. At depth d=r-k, any competitor with inverse total s satisfies
 Phi(z)/m0=2^(s-A_r) 3^k >=1.
For each fixed integer k let b_k=ceil(-k log_2 3); then s-A_r>=b_k. At k=0 the possible relative amplitudes are 1,2,4,..., and a strict cheaper rival requires s<A_r. In an arbitrary strip of fixed K only finitely many k occur. At any fixed amplitude threshold R, the allowed s-A_r for |k|<=K lie in a finite set, and z<=R*m0. Thus every bounded-relative-amplitude competitor eventually occurs in a fixed level and clock-offset class; an exact finite set of genuine integer vertices determines the bounded part. This does not force a cheaper competitor: integer-level zero contains the canonical path, and density/first-crossing arguments can allow its exceptional digit sequence. No transfer from perturbations to that exact root is proved. Next target: force a strict cheaper path at one of these moving targets by joint forward-prefix and inverse congruences; do not treat the diagonal localization or an empty numerical sample as proof.

## 5. Independent arithmetic control (actually run)
Reproduction PYTHON/diagonal_audit.py; local Python standard library Fraction. Odd vertices 1..10000, outgoing accelerated edges restricted to cap, 1 treated as absorbing terminal with no outgoing edge. Reference n=27 has 42 vertices including 1, all within cap. Independent forward first-meeting enumeration and reverse traversal of each of the 42 reference targets compared exact profiles; 3,015 joined sources, 47,302 ancestor visits, 64 final levels; all exact comparisons and monotonicity checks passed. Anchored finite multiplicative potential, not infinite divergent Phi. Test checks (1) and combinatorial profile exhaustion only. It cannot establish the conditional Haar estimate or a divergent component. Also independently reproduced the §4 affine example on s=0,3,9,27: n=27+2^64*s, z=13+2*3^39*s, both land at 20+3^40*s (64 and 1 shortcut steps); 2z+1<n iff s>0 for these lifts. Separately checked the §3 D=1 example v=6971,n=4647,z=2175, inverse word (3,2,1,1,1,1,1,1); not a proof of every lift.

## 6. Research judgment
A04 assumptions: E65 finite amplitude and divergent injective component; 229v1 first-crossing identity, not stationary mixing. A07 falsification: include final 3-multiple leaves and empty path, otherwise exact profile can fail; do not erase the depth-r canonical contribution. A14: independent forward and inverse exact finite computation with cap, script and actual counts. A16: no divergence or cycle exclusion, no novelty or new Lean verification. Direct return to E95: locate the precise strip in which bounded-amplitude competitors can occur; the existence of a strict cheaper integer competitor is still OPEN. Do not increase the number of auxiliary extremal problems merely to report progress.
