# Optimal infinite inverse rays and the fixed-target critical-clock obstruction
2026-12-08. Elementary paper-level results using the uniform orbit packing in E61/E93; no new Lean certificate. No priority or Collatz proof claim.


Audit scope (2026-12-10): E61's coarse shell estimate and E93's finite-path extension as used by E95 are PROVED (unrefereed derivation; independent Claude hand-check within E95's scope). C0=249.0629...; the unfloored envelope is below 2n only for n>10^69.28; the log-separation lower bound becomes positive only for n>10^63.97. At n=10^5 the envelope ratio is about 3.35e25. The X=118098 diagnostic checks exact finite identities, not quantitative sharpness. This does not audit every downstream proof or establish a competing path's existence.

## Literature
Kayadibi, Critical-Line Tails and Summable Near-Return Costs in Accelerated Odd Collatz Dynamics, https://zenodo.org/records/23227554, held preprint pp.1–14: forward normalized mass, common summability threshold, ranked deficits and suffix minima. This note transfers the reciprocal argument to arbitrary backwards rays and uses it for an optimization existence theorem, not a forward escape result. Weaver, rStation 140v1, §§1–4: fixed positive sources cannot realize arbitrarily long critical Sturmian prefixes (stronger quantitative exponent 2/3, conditional here on imported Evertse and earlier lattices). Neither result implies arbitrary trajectories have that language. Related inverse-minimum literature rStation 1,108,167,195: public search excerpts reviewed; full 1/108 requests inaccessible, so priority audit incomplete. Continue from FIXED_CLOCK_INVERSE_MINIMA.md; notation retained.

## 1. A fixed-target obstruction at all bounded inverse slopes
Fix a positive odd unit x, and consider only unit-preserving inverse words w=(e_1,...,e_b). Set lambda_j=2^(e_1+...+e_j)/3^j, z_j=I_(prefix j)(x), V_j=z_j/lambda_j. Then
 V_0=x, V_j=V_(j-1)-1/(3 lambda_j),
 V_j=x-beta_j, beta_j=(1/3) sum_(i=1)^j lambda_i^(-1).
In particular z_b<=lambda_b*x.
For every fixed finite A>0, only finitely many legal words from x have lambda_b<=A. Each endpoint z_b<=Ax belongs to a finite set. For a nonperiodic x, a given endpoint has a unique word to x (forward accelerated determinism, no second visit). For periodic x, a fixed endpoint has a first arrival and any later arrival differs by a nonnegative number of full turns of the cycle; each turn multiplies the inverse slope by a fixed number >1, from the positive affine correction on a full cycle. Thus only finitely many arrivals have slope <=A. Hence min over words of length b lambda_b -> infinity for EVERY fixed positive odd unit x, including 1. Nonempty words of every length exist: among the three admissible parity exponents in 1..6, exactly two give unit outputs mod9. This extends E43's contracting-word statement to all bounded slopes; the depth cutoff can depend on x and A. In particular for any fixed real K, eventually no word has total s<=b log2(3)+K. Do not infer a uniform cutoff across x or a positive linear excess s-b log2(3).

## 2. Backwards summability and a uniform tail over paths from a nonperiodic root
Assume x nonperiodic. Every ancestor's forward path to x is injective, so all inverse vertices are distinct and the expanded shortcut path is injective. Apply E93's shell bound with theta=.97 (enlarging constants for endpoints) to any finite such segment. For p>theta and all H>=1, sum of v^(-p) over odd inputs >=H is <=C_p H^(theta-p), by dyadic summation. Hence for every infinite legal inverse ray,
 sum_(j>=1) lambda_j^(-p) <= x^p sum_(j>=1) z_j^(-p) <= C_p x^p .
Here lambda_j^-1=V_j/z_j<=x/z_j. No probabilistic input. Number of indices with lambda_j<=A (A>=1) is <=C (xA)^theta, by counting distinct inverse states <=xA in the uniform shell bound. For any finite/infinite ray, the k-th smallest inverse slope among its vertices is >=c k^(1/theta)/x, whenever defined. This is a ranked bound, not a lower bound at each time j.

For fixed x and H, the set of ancestors <=H is finite and each has a unique depth. Let D_H be the greatest such depth, or -1 if empty. ALL vertices at depth j>D_H on ALL rays are >H. For a path extension from z_(j+r) to z_j with j>D_H, the correction product P=prod(1+1/(3v)) has log P<=C_1 H^(theta-1)/3. Thus
 0 <= V_j-V_(j+r) <= x[1-exp(-C_1 H^(theta-1)/3)].
This proves uniform convergence of normalized endpoint values along inverse rays. The modulus expressed using D_H is not an effective algorithm for finding D_H, which requires knowing which small integers visit x. No claim that a bound on D_H follows from the result.

## 3. Exact Bellman minimum and realization by an infinite ray
Let L(x)=inf_w V_|w|, including the empty word. Each unit root has a legal unit child, so L(x)<x. For nonperiodic x, L(x)>0 by E93's product bound. From concatenation,
 L(x)=inf_{e legal} (3/2^e)L(I_e(x)).
In fact the infimum is a minimum. Fix H. Only finitely many first branches contain ANY descendant <=H, since each such integer has a unique word to x. For all other branches the entire inverse path after x consists of values >H. The same shell estimate gives, uniformly over paths in those branches, V>=x exp(-C_1 H^(theta-1)/3). Consequently branch values (3/2^e)L(I_e(x)) tend to x as e tends to infinity through legal exponents. Since L(x)<x, finitely many branches suffice to attain the minimum. This is existence, not a computed set of admissible optimal first letters.

Select the least minimizing exponent successively at every node. All selected nodes are nonperiodic: a periodic ancestor would force x periodic. Along the resulting ray, L(z_j)=lambda_j L(x). For j>D_H, every ancestor of z_j is also a descendant of x at depth >=j and therefore >H. Its correction product is <=exp(C_1 H^(theta-1)/3), so
 exp(-C_1 H^(theta-1)/3) <= L(z_j)/z_j <= 1.
Let j then H tend to infinity. L(z_j)/z_j ->1, and V_j=L(x) z_j/L(z_j) -> L(x). In particular this single infinite ray attains the maximum possible inverse normalized mass:
 sum_(j>=1) lambda_j^(-1)=3(x-L(x)).
All other infinite legal rays have sum <= that value. No finite word attains L: it can always be extended, strictly lowering V. For periodic x, L=0 and repeating the inverse cycle already realizes the limit; it is not necessary to invoke nonperiodic packing.

## 4. Finite horizon and non-greedy choice
At remaining depth d, beta of any tail of length d-1 is <=(3/2)^(d-1)-1 (all exponents >=1). If first exponent is e, beta<=2^-e[1+3((3/2)^(d-1)-1)]. Every odd unit admits a legal unit exponent <=4 (mod9 check) and an arbitrary continuation, so the optimal beta is >=1/16 at every positive horizon. Exponents for which the upper bound is <1/16 cannot maximize; this is a rigorous finite alphabet cutoff, recursively applicable to every state. In particular at depth <=5, all e>=8 are excluded, since 2^-8[1+3((3/2)^4-1)]=211/4096<1/16. The exact finite-depth extrema are thus computable.
At x=19, depth five, minimum available first exponent 2 is not optimal. The exact best continuation with e1=2 is (2,4,4,4,2), beta=20221/65536, states 19,25,133,709,3781,5041. The global optimum is (4,1,2,1,3), beta=761/2048, states 19,101,67,89,59,157. These are the only possible first exponents <=7. The larger initial exponent produces greater normalized mass. This refutes a greedy-first-exponent rule for finite horizons, not necessarily for the infinite horizon at that same root.
Independent local Python Fraction recursion and complete enumeration checked 33 odd unit roots <=100 at depth 5 (2229 words). For each word checked exact affine identity V=x-beta and compared maxima with dynamic recursion. No numerical claim on asymptotic L or on Lemma 7 of 48v2.

## 5. Research decision
Even for fixed actual x, bounded excess above critical cost eventually cannot occur at any depth. A uniform critical-clock atom floor on all positive integer roots would therefore be false. The previous central-clock limit can still hold; central total 2b is far above the critical cost. The actual amplitude competitor problem E95 concerns moving endpoints x_r with the source n fixed; this is not excluded by the fixed-target theorem. The optimal inverse ray theorem controls correction but does not show a cheaper competitor for the canonical forward chain. Next seek joint restrictions on a moving endpoint's low-cost ancestor versus its given forward prefix, and read the signed/critical inverse-cost work; do not continue optimizing central routing for its own sake. Both divergence and nontrivial-cycle exclusions OPEN.
