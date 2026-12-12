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


## 2026-12-11 continuation: two actual sibling sources after five falls

PROVED (unrefereed derivation); COMPUTATIONAL (exact finite certificate); priority AUDIT-PENDING. Read held Weaver 1v3's safe-word comparison and shifted-anchor Lemma 8 / Proposition 9 / Theorem 10, 319v1's H=dimer correspondence, and 300v4 §§1–4. The classical 2n+1 merger is prior art (Andaloro, as credited by 1v3). The following 2n+5 variant and coverage calculation have not undergone a complete priority audit. No universal smaller-source theorem is asserted.

Let n>15 be a positive odd multiple of three, whose actual accelerated prefix is w=(1,2)^m (2)^t, m>=1, t>=5. Let r=2m+t and A=3m+2t. Define F_e(x)=(3x+1)/2^e. As rational affine maps, F_2 F_1 fixes -5 and multiplies x+5 by 9/8. Write R=(2,2,2,2,2) and V=(1,1,2,3,4) in chronological order. Their carries are C(R)=781, C(V)=347; costs 10,11; both have length 5. Therefore
  F_V(2x+5)=(243(2x+5)+347)/2048=(243x+781)/1024=F_R(x).
The identity 1215+347=2*781 proves this exactly, with no probabilistic assumption. Since F_(1,2)^m(2n+5)=2F_(1,2)^m(n)+5, z_5=2n+5 reaches y=U^r(n) by word (1,2)^m V (2)^(t-5). Its cost is A+1 and its length is r. Integrality and exact legality: the affine final value is the same positive odd integer y. For a positive odd final integer and a positive integer initial value, an exact inverse word with integral start is legal at every prefix: if a reduced intermediate denominator contains 3, subsequent inverse steps (2^e x-1)/3 cannot remove that factor; hence all intermediates are integers. All inverse integers are positive odd, and the forward exponents are exact by oddness. This also proves validity of the proposed alternative word rather than assuming arbitrary rational affine words are physical trajectories.

The classical z_1=2n+1 also reaches y at depth r with cost A+1: if the first three exponents are (1,2,e), replace them by (1,1,e+2). Indeed F_1 F_1(z_1)=4F_2 F_1(n)+1, and F_(e+2)(4x+1)=F_e(x). Append the same remaining suffix. Here m>=1,t>=5 ensures three observed exponents exist.

### Direct smaller-source theorem
If n=6 mod9, I_1^2(z_5)=(4z_5-5)/9=(8n+15)/9 is an integer, positive odd, and strictly smaller than n for n>15. Thus
  U^(2m+t)(n)=U^(2m+t+2)((8n+15)/9).
Total competitor cost is A+3; its inverse slope relative to n is 8/9. In a divergent component, Phi(competitor)/Phi(n)=8/9. This directly excludes every such n as either a numerical or amplitude minimal nonconvergent start. It does not establish convergence of the family without the induction hypothesis on all smaller positive integers. The binary prefix fixes one class mod2^(A+1), independently compatible with the mod9 condition by CRT. If 9^m*3^t>8^m*4^t then EVERY nonempty observed prefix has slope>1: the initial complete dimers grow by 9/8 and their first substep by 3/2, and the successive final twos decrease the slope to the stated final ratio. Since carries are positive, every actual prefix stays above n. For t=5 the smallest m meeting the inequality is 13. Example m=13,t=5:
  n=9300768859357179, b=8267350097206383, z_5=18601537718714363,
  y=10204881365558413.
This is a direct asynchronous descent certificate before any original prefix descent, not just a new necessary condition.

### Complete first slope-crossing catalogue through six additional inverse steps
From either z_c=2n+c, c in {1,5}, let a reverse word have length h and total exponent s. Its endpoint is (a n+b)/3^h, with a=2^(s+1). Start (a,b)=(2,c); append exponent e at index j (zero based) by (a,b)->(2^e a,2^e b-3^j). Require a<3^h and every proper prefix has slope>=1. A first strictly contracting word suffices to represent coverage by any contracting word of depth <=H, because its earlier prefix is legal. Enumerate all compositions of s into h positive parts with 2^(s+1)<3^h. The congruence n=-b*a^(-1) mod3^h is necessary and sufficient for all prefix integrality, and 3|n filters the triple sources. Positivity and oddness follow from reverse legality. The ten resulting rows at H=6 are:
| c | reverse exponents | modulus | residue | numerator a*n+b |
|---|---|---:|---:|---|
|1|2,1,1,1|81|60|64n-33|
|1|2,1,1,2,1,1|729|330|512n-561|
|1|2,1,2,1,1,1|729|159|512n-489|
|1|2,2,1,1,1,1|729|45|512n-441|
|5|1,1|9|6|8n+15|
|5|1,2,1,1|81|48|64n+87|
|5|1,2,1,2,1,1|729|237|512n+399|
|5|1,2,2,1,1,1|729|66|512n+471|
|5|1,3,1,1,1,1|729|681|512n+519|
|5|3,1,1,1,1,1|729|453|512n+615|

All rows have b/(3^h-a)<=15, so n>15 ensures strict numerical descent as well as slope descent. At depth H=2,3,4,5,6 the union sizes among the 3^(H-1) triple classes are 1/3, 3/9, 10/27, 30/81, 93/243. At H=6 z_1 covers 12, z_5 covers 92, union 93, i.e. 81 new classes over z_1. These are exact finite congruence coverage counts within this supplied binary prefix, not evidence of pointwise universal coverage or a bound for all ancestors. The enumeration concerns first slope crossings, not all numerical descent words with noncontracting slope. The finite table can be generated with the stated cost cap, without a cap on n.

### All-horizon obstruction to completing the cover with these two siblings at a fixed depth
For ANY H>=1 and n=0 mod3^H, every legal inverse word of length h<=H from z_c=2n+c is also legal from c=1 or5. The affine input difference 2n is divisible by 3^H; after i inverse steps the difference is (2^s_i/3^i)*2n, an even integer. Hence the reference path remains integral, positive and odd (I_e(c)>0 whenever integral). If its endpoint is b_0, its slope lambda=2^s/3^h equals b_0*product(1+1/(3x_i))/c. From c=1 necessarily b_0>=1, so lambda>=1. From c=5 necessarily b_0>=3, since 1 stays at 1, so lambda>=3/5. Therefore the actual endpoint is b(n)=2lambda*n+b_0>n in both cases. This is a genuine all-word exclusion up to H (not just slope crossings). CRT with the binary prefix gives infinitely many such positive n for each H. There is no bounded number of extra reverse steps that makes the two-sibling scheme complete even within these triple-source cylinders. This does not exclude other matched-depth sources, other forward endpoints, or unbounded-depth descent. In particular, n divisible by 3^H for every H would force n=0, not a positive counterexample.

### Evidence
PYTHON/sibling_descent_audit.py SHA256 0796b06c7d5c7dfc209e83b83c69da767f54a063ffcc97ff2ebaf19d07e66aa8 executed locally: all ten certificate rows, coverage counts, 450 exact positive pair replays (m in 1,2,13,20,40; t in 5,6,9; three lifts per row), fully expanding example, and finite n=0 sanity checks for h<=8 passed. The all-depth obstruction follows by the proof, not by those finite tests. No Lean check of this sibling theorem or independent audit yet. No universal proof; both obligations OPEN. Formative L=.9 P=.3 G=.6 V=.6; P reflects an actual infinite-family exclusion from minimal counterexample status, not a resolution probability. Stop finite coverage expansion; seek genuinely different sibling forms or a mechanism to force one of the covered ternary classes along every actual surviving path.

## Independent audit disposition (2026-12-13)
Claude's 2026-12-11 sibling audit at 328cc99 independently checked the continuation's affine identities, legality, smaller source, ten rows and 93/243 union, and the all-depth obstruction in its stated scope; 96 direct replays and 40 finite controls passed. No error reported. Barina (2025), §§3.2–3.3, is a related smaller-source sieve antecedent (Claude's source comparison, not a fresh full-text audit here); different residue scope, no equivalence claimed. P reduced to .3 because the eliminated families do not give a general covering theorem. This does not establish priority or formal verification.
