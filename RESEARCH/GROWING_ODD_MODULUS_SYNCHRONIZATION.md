# Growing Odd-Modulus Synchronization and Component Density

2026-12-13. Status: CONDITIONAL on Leen's uniform pair absorption estimate (S); the finite cylinder and counting arguments below are elementary. The density corollary also uses Leen's invariant-set density theorem (D), and the full-conjecture implication uses Mazur's reported predecessor positivity (P). None of these external developments was independently rebuilt here.

## Question and lineage

BUILDS_ON INTERVAL_RESIDUE_TRANSPORT §6 (fixed joint residue windows) and BALANCED_COMPETITOR_BOUNDARY (finite residue translation). REUSES Leen, Exact Rates in Collatz Synchronization (October 2026), Theorem 2.11 and Proposition 9.2; Brownian Motion in Collatz Orbits (October 2026), Input I1, Theorem 2, Lemma 3.6 and §9. LIMITS the strategy of choosing favourable fixed binary words by moving an odd modulus. No novelty or global proof claim.

Let C(n)=n/2 for even n and 3n+1 for odd n; T(n)=n/2 for even n and (3n+1)/2 for odd n. Let L(n) be a countable label invariant under C at every n>R0 (for a genuine connected-component label take R0=0). A first ordinary entrance label into [1,R0], with a separate symbol for failed entrance, is an example.

## 1. Exact finite sampling lemma

Fix integers h>=1, Q=2^h, q>=1, g=gcd(q,Q), P0=Q/g. For each offset d>=0 let F_h(d) be the set of residues modulo Q whose two roots n,n+d have not balanced-merged by shortcut time h (both endpoint and odd count must agree). Put f_h(d)=|F_h(d)|/Q. This is a residue predicate even when n+d crosses a period: the first h branches are determined by n mod Q; shifting both starts by Q adds 3^j to each endpoint if its odd count is j. Equal counts and endpoints are therefore unchanged by any common period shift.

Let I=[X,X+L) be an integer interval, with X>R0 Q and L>=2q. Select any residue b mod q. Let a be the first representative in I and retain N=floor((X+L-a)/q) complete q-blocks. The anchors are a+iq for 0<=i<N, and the corresponding entire block union is J=[a,a+Nq). At most 2(q-1) integers of I lie outside J.

For each d=0,...,q-1 the anchor residues repeat with exact period P0, visiting once each residue in the coset a mod g. Thus the failure proportion in a complete period is p_d<=min(1,g f_h(d)); if q is odd it is exactly f_h(d). On N anchors the failure count is at most N p_d+P0 (in fact one can replace P0 by P0 p_d(1-p_d)). Successful pairs have the same L-label: every shortcut state through h is >=X/Q>R0; the skipped ordinary states are above the next shortcut state. Both ordinary paths reach the common endpoint without leaving the invariant region.

Choose i uniformly and d uniformly and couple L(a+iq) with L(a+iq+d). Total variation (sup over subsets of labels) is bounded by the disagreement probability. Therefore
TV(empirical label on complete anchors, empirical label on J)
<= (1/q) sum_{d<q} min(1,g f_h(d)) + Q/(gN).
Restoring the discarded endpoints and any last incomplete anchor gives
TV(empirical label on I intersect (b mod q), empirical label on I)
<= (1/q) sum_{d<q} min(1,g f_h(d)) + Q/(gN) + 2q/L + 1/(N+1).
This is an actual integer statement; no independence of successive parities or of the offsets is assumed.

## 2. Uniform growing odd moduli

External input S: Leen, Exact Rates, Theorem 2.11 gives f_h(d)<=min(1,B sqrt((1+log(1+d))/h)) for all integer d>=1, h>=1, absolute B; f_h(0)=0. The finite-cylinder identity is the exact dictionary in §9 and the offset estimate used in Lemma 10.1. No asymptotic constant is presumed explicit.

For fixed relative width delta>0, L=floor(delta X), fixed R0 (or R0<=X^rho for any fixed rho<1/2), take h=floor(log2(X)/2). For odd q<=X^epsilon with epsilon<1/2, uniformly over b and all such labels,
TV <= min(1,B sqrt((1+log q)/h)) + O_delta(q X^(-1/2)).
For any family of odd q with log q=o(log X), the RHS tends to zero uniformly. More quantitatively q<=exp((log X)^beta), 0<beta<1, gives O_delta((log X)^((beta-1)/2)). For even q the same conclusion holds provided gcd(q,2^h) sqrt((1+log q)/h)->0 and the endpoint error tends to zero. In particular the crude g-loss cannot be silently discarded for highly even moduli.

Under D (Brownian Motion, Theorem 2), every fully invariant set A has natural density d_A. Hence its density in I tends to d_A. The progression estimate gives
sup_{odd q<=exp((log X)^beta), b mod q} |#(A intersect I intersect (b mod q))/#(I intersect (b mod q))-d_A| ->0.
Moreover if d_A>0, choose a fixed epsilon in (0,1/4) with B sqrt(2 epsilon log 2)<d_A/4. Then for all sufficiently large X, every odd q<=X^epsilon and every b has relative A-density >=d_A/2. The exponent depends on the component/density; no uniform exponent over components is claimed.

Under P (Mazur's reported positive lower predecessor density), any counterexample component has d_A>0: an orbit reaches a 3-unit, and all its predecessors share the component. Thus a hypothetical counterexample cannot hide from *any* slowly growing odd-modulus progression in a fixed relative window. If the fraction of actually certified starts reaching 1 tends to one in one such varying progression along an unbounded X-sequence, S+D+P would imply full Collatz. This last criterion is equivalent under those premises; no construction of such certificates has been found. It is not sufficient to certify first descent.

## 3. Uniform terminal-law rate from I1 (separate conditional corollary)

Let mu_y be the empirical law of a countable label invariant above R0 on the odd integers of [y,2y). Set alpha=1001/1000. Leen, Brownian Motion, Input I1, at theta=0 supplies a uniform bounded-test approximation of first Syracuse landing below x, for x^alpha<=y<=x^(alpha^2), with error O((log x)^(-c)); passage failure is bounded by the same error since H_x(1)=1+O((log x)^(-c)). For x>=R0 the label of a successful source equals that of the landing P if P>R0, or of the first ordinary entry 2^floor(log2(R0/P))*P otherwise (Lemma 3.6). Use a bounded test of this label. Thus for y>=max(y0,R0^alpha), y<=y'<=y^alpha, TV(mu_y,mu_y')<=K(log y)^(-c). The constants are uniform over labels and R0 in this range.

Chain y,y^alpha,y^(alpha^2),... with a final partial step. The sum of errors is at most K(log y)^(-c)/(1-alpha^(-c)). Countable probability laws are complete in TV, hence there is a limiting law mu_infty^(label), with TV(mu_y,mu_infty)<=K'(log y)^(-c), uniformly whenever y>=max(y0,R0^alpha). This is an immediate uniformization of the paper's scalar density mechanism, not a novelty claim. The limit depends on the label; varying R0 does not mean the same law for every R0.

For any fixed rho<1/alpha and R0<=X^rho, pick gamma strictly between alpha*rho and 1. Decompose [1,Z) into odd parts n=2^e v and partition each v-range into full odd octaves above X^gamma (Z comparable to X). Discard v<=2X^gamma; at most O(X^gamma log X) original starts. The remaining odd octaves have lower endpoints >=X^gamma>=R0^alpha and L(n)=L(v) by invariance. Averaging the uniform TV bounds, then subtracting prefixes at X and X+L for a fixed positive relative width, gives TV(empirical law on I,mu_infty)=O_delta,rho((log X)^(-c)). This also proves ordinary density for every terminal-label cell in the fixed-label case.

Combining with §2 gives a quantitative distribution law even for moving terminal thresholds R0<=X^rho, rho<1/2, and odd subpower moduli. The limiting law for first entrance into [1,R0] can be compared to the finite positive landing functional H_R0 pushed through the entry correction: for R0 sufficiently large, its total mass is 1+O((log R0)^(-c)), and the limiting distribution (including failure) differs from the normalized corrected H_R0 by O((log R0)^(-c)). This follows from Proposition 3.4 at theta=0 for all y>=R0^alpha and I1 at y=R0^alpha. H_R0 is a finite shell sum, not an independently verified numeric estimate with explicit error constants. It provides no guaranteed concentration on 1; that is the missing mathematical step.

## 4. Fatal test and exact controls

Odd moduli do not fix parity: for every b mod odd q, CRT combines it with n=-1 mod 2^h. Such positive integers have h initial odd shortcut departures, T^i(n)=(3/2)^i(n+1)-1>n for i>0. Any interval of length at least q 2^h contains such a start. Consequently simply choosing a slowly growing odd modulus cannot force a uniformly favourable fixed binary prefix. No proof follows from making the AP sparse. Stop optimizing modulus exponents unless a direct reach-one certificate is found.

Independent finite code PYTHON/progression_sync.py: ordinary first entrance versus accelerated corrected entrance, all 4096 starts in [16384,20480), R0=31, h=8, 12 distinct labels. For q in {1,3,5,7,15,33,6,12,32}, all residues, 114 AP groups, 2602 complete-period controls, 464456 actual balanced-pair/cylinder checks, 60855 successful-pair equal-label checks. Exact Fraction TV maximum 529/4059. All tests passed; no asymptotic assumption tested. SHA256 of the executed Python source: a19f451a0e81792dbd43d0249d282b5d05fcd7e06eae5add3403902133158f86. The code tests the tighter empirical coupling before the endpoint correction, not the asymptotic S/D/I1 premises.

Both divergence and nontrivial cycles remain OPEN. External sources are preprints, S and I1 not independently proved or rebuilt; D derived in the cited paper using I1; P is separately tracked. Existing growing-block applications in Exact Rates §10 concern consecutive blocks and are not claimed as new. Priority comparison with other work remains incomplete. L=.9, P=.2, G=.8, V=.6 (formative, not probabilities). The next worthwhile move is to find or exclude a direct fixed-target certificate construction on a growing progression, rather than derive yet another density criterion.
