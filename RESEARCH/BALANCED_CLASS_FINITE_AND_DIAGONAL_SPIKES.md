# Balanced-class finiteness and realized joint atom spikes

2026-12-07. No novelty claim, no convergence proof. Related: EXPLICIT_ORBIT_COMPRESSION_AND_ROUTING_BUDGET.md and SENTINEL_SYRACUSE_MIXING.md.

## 1. Unconditional bounded clock for a nonrepeating positive orbit

T is the classical shortcut map and q_k(n) its odd count. A_k(n)=2^k T^k(n)/3^q_k(n)=n product_{i<k,T^i(n) odd}(1+1/(3T^i(n))). The sequence is nondecreasing. If the orbit is nonrepeating, Garcia–Tal (1999) eq. (6), or the explicit classical compression in our preceding note, gives summability of the reciprocals of its states. Thus A(n)=lim A_k(n) exists, n<=A(n)<infinity. This does NOT require the more recent Nikzad et al. four-thirds bound. In particular, if all orbit states are >=32^R, then A(n)<=n exp((7936/9)(29/32)^R).

For a nonrepeating orbit, L(n)=A(n) satisfies L(Tn)=L(n)/2 on even n and L(Tn)=(3/2)L(n) on odd n, by shifting the clock (A(n)=2^k/3^q_k(n) times A(T^k(n))). Define balanced merge B(n,m) by existence of k with T^k(n)=T^k(m) and q_k(n)=q_k(m). Equality persists for all later k by additivity of q; hence B is an equivalence relation (reflexivity and symmetry immediate, transitivity align the clocks). Balanced partners of a nonrepeating n are themselves nonrepeating: a repeated state would force a periodic common future. They have equal L. As m<=L(m)=L(n), the positive balanced class is finite. Conversely, within ONE asynchronous nonperiodic component, if L(n)=L(m) then choose i,j with T^i(n)=T^j(m). The exact shift relation gives L(n)/L(m)=2^(i-j)3^(q_j(m)-q_i(n)). Unique factorization forces i=j and equal odd counts. No equality conclusion across distinct components. Thus L is a complete invariant for balanced classes within a nonperiodic component.

Corollary: proving every positive start has infinitely many balanced partners would exclude all nonrepeating (divergent) orbits. Periodic nontrivial cycles must still be excluded separately. Ordinary positive eventually periodic trajectories enter a cycle, whose identity is not decided here.

## 2. Stabilizing exact-clock inverse fibers

For odd y0=n, let y_k be the kth accelerated odd iterate, with total valuations s_k. Let C_k be the set of positive odd starts z reaching y_k after exactly k accelerated steps with total s_k. C_k is nested; each member is a balanced partner at shortcut clock s_k. Every odd balanced partner eventually belongs to some C_k: extend its common shortcut endpoint to the next odd state if necessary, maintaining equal counts. If n has a nonrepeating orbit, union C_k is its finite odd balanced class; thus C_k stabilizes at that class after some finite k, N_k=|C_k|=N_infty>=1 eventually.

With independent positive geometric exponents P(e)=2^-e and X_k=sum 3^(i-1)2^(-S_i) mod3^k, S_i prefix totals, there is an exact equality
N_k = 2^s_k P(X_k=y_k mod3^k, S_k=s_k).
Reverse the forward valuation sequence to read the inverse words. A congruent offset gives final integral start; nonintegral 3-primary denominators cannot be eliminated by later inverse steps. Positive odd targets and integral inverse steps I_e(z)=(2^e z-1)/3 give positive odd values and exact valuations, so each admissible word corresponds to a distinct starting odd integer.

Hence
3^k P(X_k=y_k mod3^k, S_k=s_k)/y_k
= N_k / A_s_k(n) -> N_infty/A(n)>0.
A nonrepeating positive orbit has y_k->infinity. Thus its normalized joint atom diverges along its realized diagonal. A uniform boundedness theorem on each such realized diagonal would rule out divergence, but a universal pointwise upper over all residues and totals is FALSE: the all-one exponent word alone gives normalized mass >=(3/2)^k. The condition must exploit the relation to a fixed starting integer. Also s_k<= k log_2 3+O_n(1) since A_s_k(n) bounded and y_k>=1; in divergence k log_2 3-s_k tends to infinity. Central-slice mixing near total 2k does not apply. Existing El Jaouhari claimed L^p upper bounds for p<2 allow pointwise size O_p(3^(k/p)), larger than the elementary growth ceiling O_n((3/2)^k). No contradiction follows.

## 3. Finite-path arithmetic

Nikzad, Frinkle & Bagherzadeh, Hexagon 2611.00033v1, §§2.20–2.22 and 3.1: their sharper bound rho_F<4/3 relies on finite records and the high-range appendix count, not fully independently verified. Distinguish shortcut clock E from ordinary height H=E+O. For equal shortcut clock and common endpoint, 3^q_a a rho_a=3^q_b b rho_b. If both residues lie in [1,4/3) and a/b,b/a<9/4, then odd counts coincide since the ratio of a rho_a and b rho_b lies in (1/3,3). This algebraic implication is formalized, not the paper's global numerical bound. Our earlier reciprocal tail estimate gives a weaker but unconditional four-thirds strip on sufficiently high nonrepeating finite paths.

## 4. Lean scope and source study

First implementation 3c90dc7653de917a0c2ecb1c3099815fc9186633, CI 47774335675 Lean/Rust passed. realPowerGap, multiplicativeStripUnique, equalClockOddCount. Second a139afc7a6c742e825d1ec8c94f72e66e9340cc1 formalizes oddCountAdd, balancedAtExtend, balancedMergeTrans, walkAffineLower, normalizedClockLower, balancedClockEq, boundedClockClassBound and boundedClockClassFinite. First CI 47774776984 failed because real division was used in a computable definition; corrected a2d3547350881a6349880391e88f7bad085a25d6 marks normalizedClock noncomputable. Check CI 47775484625 for final verification. Analytic existence of the limit, full reciprocal tail estimate, exact joint probability count, and limit proof remain written mathematics, not Lean-verified here. No external conjectural axiom, no Python numeric search.

Two deep partial source study notes created:
- Nikzad et al. https://app.notion.com/p/42fef561cf928148a7dcc75c13451dfb ; 127 pp., focus §§2–3, high-range proof and residue comparison. Hexagon ID corrected in Drive.
- El Jaouhari https://app.notion.com/p/42fef561cf9281ae9fb6d155587d0fef ; 40 pp., focus §§2–4, positive-cylinder selected approximation, fixed-total weighted residue counting, stationary measure. The exact L^p theorem and quantitative timed predecessor proof not fully audited.

Next attack: determine which rare total/residue pairs can be realized by fixed source n and whether any diagonal atom estimate or constructive unbounded balanced class theorem can exclude divergence. Audit source overlap before public contribution. No external issue or PR submitted.
