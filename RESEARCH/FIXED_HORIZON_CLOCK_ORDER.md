# All-clock census and the exact clock-order threshold
2026-12-10. PROVED (unrefereed derivation); COMPUTATIONAL (complete finite census conditional only on the cumulative-gap theorem and 315v1 landing bound). No priority claim, no universal cycle/divergence exclusion.

## 1. Turn effective finiteness into a census
For fixed equal odd horizons k and even shift d>0, let T=(2k-1) bit_length(3^(2k)(d+1)) and Y=floor(((d+2)3^k-1)/2^k). CUMULATIVE_CLOCK_GAP.md and rStation 315v1 Theorem 1 respectively show that every unequal-clock merger has min(A,B)<=T and odd landing y<=Y. Thus enumerate all legal inverse words of exactly k edges from every positive odd y<=Y, with total exponent <=T, and for each source x test both x-d and x+d (positive) by actual forward evaluation. Accept only equal landings and unequal clocks; deduplicate by smaller source. No bound on the other side's clock is assumed. The inverse exponents must be even for y=1 mod3, odd for y=2 mod3, and none for y=0 mod3. Terminal multiples of 3 are retained. Every remaining edge costs at least one, so the branching cap at a partial word of cost s and depth j is T-s-(k-j-1). This is an exhaustive classification of all positive starts for the prescribed parameters, not a finite start-range sample. It is still exponential in horizon; no efficiency guarantee for arbitrary k.

PYTHON/fixed_horizon_census.py executed, SHA256 30e070b4db989c2eca258045b61b847918e8f88ca0af53b956a0168399998b19. Exact enumeration for d=2,4,...,30 and k=1,2,3:
k=1: 96 nodes, 72 leaves, 6 pairs.
k=2: 2976 nodes, 2520 leaves, 16 pairs.
k=3: 152624 nodes, 135050 leaves, 29 pairs.
Total 51 distinct parameter-tagged pairs. All have B>A. Independent forward scan of odd n<=20001 for each parameter agrees; that scan is a regression, not the completeness argument. Full result JSON emitted by program, local SHA256 0703f2755ceb3a0ba43e9609e6f84f19d6ffa92331f2706abf7cc51cf53bf9ad. The maximum n/d in this parameter set is 9/28 at k=1, 13/8 at k=2, 15/2 at k=3 (n=75,d=10, y=1). Do not claim these are universal sharp height ratios.

## 2. Clock order holds at all shifts through depth three
Suppose n<m are positive odd and U^k(n)=U^k(m)=y. Let A,B denote total valuations, and P_n=prod_(j=0..k-1)(1+1/(3 U^j(n))) (and similarly P_m). The exact identities yield
  2^(A-B)=n P_n/(m P_m).
If A>B then P_n>2, because m>n and P_m>=1. For n>=3 and k<=3,
  P_n <= (10/9)*(4/3)^(k-1) <=160/81<2,
a contradiction. If n=1, y=1 and A=2k. If B<A, the positive affine carry implies m<2^B/3^k<=2^(2k-1)/3^k<=32/27<3, another contradiction. Therefore A<=B for all same-depth mergers through k=3, with B>A when unequal. This gives an elementary proof for the previously known k=1,2 cases of 315v1 and extends the clock order to k=3 without any d restriction. This is about clock order, not the existence of mergers.

## 3. Depth four is the first possible failure: an infinite explicit family
For every j>=0 set E=6+18j, n=(2^E-1)/3, m=(10*2^E-19)/27. Since 2^E=10 mod27, both are positive odd integers and m-n=(2^E-10)/27 is positive even. Their actual four-step words are
  n: (E,2,2,2)
  m: (1,1,E-1,4).
Indeed U(n)=1, then the fixed point persists. For m the first two affine steps give U^2(m)=(5*2^(E-1)-1)/3, an odd positive integer; the first and second exponents are exactly 1 because the displayed final odd state and the inverse formulas force the two preceding steps. The next step sends this state to 5 with exponent E-1, and the last sends 5 to 1 with exponent 4. Equivalently the full affine carry is 57+2^(E+1) and 81m+C=2^(E+5), so exact inverse legality also proves the word. Thus A=E+6, B=E+5, and B<A although m>n. Example n=21,m=23 (d=2) gives 21->1->1->1->1 and 23->35->53->5->1, A=12 and B=11. Twenty family members (j=0..19) replayed with exact integer valuations. This is an actual infinite counterfamily to extending the clock order to every horizon; it does not refute a nonrepeating high-floor version. In fact the factor >2 obstruction in section 2 is caused here by repeated visits to 1. A first-loss segment with floor n>D has P_n<1.06 by the Hexagon audit; it cannot have A>B at matched odd depth for a larger source. The latter was already implicit in E95, not a new existence result.

## 4. Research decision
The quantitative improvement provides a complete solver for fixed small horizons and a sharp universal depth threshold, but unequal-clock coalescence at arbitrary, growing horizons remains unresolved. The family varies d; it does not contradict the fixed-shift finiteness theorem. Do not increase census depth solely for bigger counts. Next use the cumulative-gap mechanism at a moving pair of low-height competitors, or seek a constructive pointwise merger rather than additional necessary conditions. Preserve the single independent Claude target TWO_SIDED_CORRECTION.md. No new Lean check.