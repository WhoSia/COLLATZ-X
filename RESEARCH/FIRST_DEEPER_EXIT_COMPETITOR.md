# First deeper competitor at a negative-cycle exit
2026-12-10. Follows NEGATIVE_CYCLE_EXIT_MINIMA.md. Hand proof and exact finite arithmetic controls. No novelty claim.

Let n realize w=(1,2)^m(e), e in {2,3,4}, m>=the thresholds 3,12,15 respectively, and r=2m+1, A=3m+e. The preceding theorem gives the unique minimum inverse slope L=2^A/3^r among depths <=r. We now classify the first nonminimal slope at depth r and use it to construct an actual deeper, cheaper ancestor.

## 1. The next cost is unique
At depth r any nonminimal inverse word has cost at least A+1. By the shadow correspondence from the previous note, an r-step word of cost A+1 from y corresponds exactly to a negative physical inverse path from -7 of cost 3m+2. There are no exceptional fractional branches at depth r>=3.

Use positive magnitudes for the negative map M=(3x-1)/2^v2(3x-1). In the negative two-cycle, the pure inverse endpoint from 7 at odd depth r is 5. Once a path departs the cycle, its remaining forward inputs are >=9. If its final magnitude is a, the ratio of its slope to that of the pure cycle is strictly greater than a/5, because every multiplicative correction on its off-cycle tail is greater than every correction on the cycle tail. For a cost excess of exactly one the slope ratio is 2, so a<10. The only possible off-cycle odd magnitude in this basin is 9. Its deterministic M orbit is 9->13->19->7->5->7...; hence exactly one word of odd depth r>=3 returns 9 to 7. Reversing its last three noncycle edges and then comparing valuation costs gives the required cost 3m+2. On the actual positive integer cylinder, the source at that slope is
    z=-9+2(n+5)=2n+1.
This is the UNIQUE r-step word of total A+1. All other noncanonical r-step slopes are >=4L.

## 2. Exact local depth obstruction for triple sources
Assume also 3|n. The canonical r-step inverse prefix ends at n, which has no integral odd inverse. A noncanonical r-step prefix with slope at least 4L cannot have slope below L after at most h=3 more steps: 4*(2/3)^3=32/27>1. The unique 2L prefix ends at 2n+1=1 mod3. Its first additional inverse exponent must be even, hence >=2. For h<=3 the additional total exponent is at least h+1, so its relative slope is >=4*(2/3)^h>1. Therefore no positive inverse word of depth <=r+3 has slope strictly below L. This is an unconditional statement about these actual integer endpoints, not a claim that n is a divergent counterexample.

## 3. A sharp deeper certificate on an entire arithmetic progression
For every positive n whose first two accelerated exponents are (1,2), the source z=2n+1 merges after the next odd step, with the alternate three exponents (1,1,e'+2) if the original three are (1,2,e'). This follows directly from F_1,F_2 composition; no assumption on the rest of the itinerary is needed. Equivalently n=11 mod16. If n=60 mod81, then z=1 mod3 and the four inverse exponents (2,1,1,1), applied in reverse chronological order from z, are legal and give
    b=(64n-33)/81.
Indeed I_2(z)+1=(8n+6)/3 and each I_1 multiplies x+1 by 2/3. The condition 81|(8n+6) is precisely n=60 mod81. The final integer is positive odd (n>=1275 on the combined progression), and reverse integrality implies legality at every step. b<n. CRT gives exactly n=1275 mod1296. The actual forward exponents from b are (1,1,1,2,1,1,e'+2), and the three-step endpoint from n is shared. Thus every such n has the same eventual behavior as a smaller positive integer; if divergent, Phi(b)/Phi(n)=64/81.

If the longer prefix w in section 1 is also supplied, the same identity extends along its remaining suffix, giving depth r+4 and slope (64/81)L. Section 2 proves r+4 is the FIRST inverse depth at which a strictly smaller slope is possible in this intersection of cylinders. This does not claim b is the smallest ancestor among all words of depth r+4. It also does not cover all triple sources or all first exits.

## 4. Executed finite checks
Using the exact enumeration functions from PYTHON/negative_cycle_audit.py, enumerated cost<=A+1 at depth r for e=2,3,4 and m=1..16 (44111 recursion nodes), checked that every case had exactly one cost-A+1 word and shadow -9. Replayed 144 corresponding positive pairs (three representatives per case). Independently replayed 1000 starts n=1275+1296*t, t=0..999, with the actual three forward valuations and the seven-step competitor. All assertions passed. The finite tests support, but do not replace, the proof. Sample n=1275, b=1007, z=2551, y=2153. No new Lean verification. Literature on smaller-source and matched-depth comparisons (especially rStation 1/v3,108/v1,139/v2) is closely related; the H9 infinite-period counterexamples cited in 139/v2 do not contradict the finite first-exit statement here. Priority audit is incomplete.

## 5. Next target
Use this exact layer classification to enumerate the NEXT cost excess classes (at depth r) without enumerating all valuation words: a fixed cost excess bounds the negative endpoint via the strict product comparison, hence gives finitely many candidates with deterministic tails. Study their ternary conditions for deeper inverse extensions and ask whether every remaining actual source eventually has a smaller rival. The universal question remains OPEN.


## 2026-12-10 primary-source attribution
Weaver's rStation 1v3 is now held and its Lemmas 1/3, Theorems 2/4/6 and Proposition 5 were directly inspected. Proposition 5 already supplies the source (64n-33)/81 for n=1275 mod2592; Theorem 4 excludes all smaller ancestors through r+3 for the larger safe-word family (1/2 letters, no adjacent twos, initial one, 3|n). Attribute the overlapping construction and sharp safe-word depth gap to Weaver; our mod1296 identity allows a variable third exponent, and the e=3,4 first-exit slope classification falls outside that safe-word theorem. No priority claim for those variants either. See https://rstation.ai/problems/collatz/papers/1/v3 and NONPERIODIC_SIGNED_ANCHOR_MINIMA.md. This correction changes attribution/scope, not the earlier exact calculations.
