# Timed certificate mesh and shallow inverse-word obstruction

2026-12-13. Both global obligations OPEN. Status: conditional mesh/localization results; unconditional elementary shallow-word bound (unrefereed derivation). No novelty claim. Supersedes the previous next-test route; does not close the prior external audit.

## Inputs

C is the ordinary Collatz map, U the shortcut map, S the odd accelerated map. tau_y is first ordinary hitting time, infinity on failure. Shaik, *Positive Density of Collatz Convergence at Every Rate above 3/log(4/3)*, Theorem I.2, v1.0.0 (2026), DOI https://doi.org/10.5281/zenodo.22871622, reports positive lower natural density of tau_y(n)<=c log n for each fixed 3-unit y and c>c0=3/log(4/3), with bound independent of c. Source: [unverified direct URL removed; use the DOI] . Treat as an OPEN external dependency pending independent proof/source build. Also use LOCAL_TRANSPORT and Leen S (Exact Rates Theorem 2.11); no use of Leen I1 or D for the following argument.

## Timed local transport (conditional)

Fix odd 3-unit y, c>c0, rational 0<delta<=1. Choose c0<c'<c. Shaik I.2 supplies at least dY timely starts <=Y for all sufficiently large Y, for some d>0. Discard n<eta Y and n divisible by 2^(J+1), with eta+2^(-J-1)<d/2. If 3 does not divide n leave x=n; otherwise write n=2^j m with m odd and set x=(3m+1)/2, requiring at most J+2 ordinary steps. Since y is an odd 3-unit, it cannot occur before this unitization on a path from a multiple of 3. Thus tau_y(x)<=c' log Y. The unitization fibre is at most J+2; x lies in [eta Y/2^J,2Y]. For X=2CY, use INTERVAL_RESIDUE_TRANSPORT §1 (with width delta/2 and a fixed ternary class); x lies between a fixed positive multiple of X and X/C. The ideal ratio 2^B x/3^(d'+2) lies in the prescribed relative interval, with d' bounded, hence B=O(1). Its ordinary clock is B+d'+2=O(1), and its fibre is uniformly bounded. Therefore at least c_y X distinct starts in [X,(1+delta)X) hit y by c log X. No uniform c_y over targets is implied.

For h=floor(log2 X/3), balanced shortcut merger at h implies common ordinary state at equal clock h+odd_count<=2h, before either start can hit fixed y since C^j(n)>=X/2^(2h)>y. Thus the truncated first-hit time labels (including infinity if not certified by a common deadline T) agree exactly on successful pairs. The periodic coupling from GROWING_ODD_MODULUS_SYNCHRONIZATION §1 applies directly. Under Leen S, for odd q with log q=o(log X), the total variation discrepancy between the full interval and a q-class is o(1), uniformly in b mod q: O(sqrt((1+log q)/h)+q2^h/X+q/X). Each such class has a positive relative fraction reaching y by c log X. This timed statement requires neither invariant-density theorem D nor terminal-law input I1.

## Block mesh (conditional)

Partition the interval into disjoint complete consecutive blocks of size q=o(sqrt(log X)), q any parity. Call a block good when every adjacent internal pair has balanced-merged at h. By periodic counting, the number of failed adjacent pairs is <=L f_h(1)+2^h, where L is interval length. Bad blocks therefore cover at most q[L f_h(1)+2^h]=o(X) sites under S. All starts in each good block share exactly the same truncated first-hit label by the argument above. Thus a positive relative fraction of blocks have every member reaching the fixed y within c log X, for each y independently. In particular if a counterexample component exists, select an odd 3-unit y in it; a positive relative fraction of blocks consist entirely of counterexamples. If along an unbounded sequence of windows all but o(X/q) blocks contain at least one actual reach-one certificate, the conjecture follows, conditional on S and positive predecessor density (Shaik I.2 or Mazur P). Converse is trivial without a clock restriction. This is equivalent, not a reduction in known proof difficulty. No dense mesh construction was obtained.

## Unconditional obstruction to shallow certificates

For a first hit S^r(n)=1 with n odd and r>=1, let A=sum a_i, a_i=v2(3n_i+1). The r odd pre-hit states are distinct and >1. Telescoping yields 2^A=n 3^r prod_i(1+1/(3n_i))<=n 3^r(r+1): after sorting the distinct states, the jth is >=2j+1 and each factor <=1+1/j. Each reverse word identifies at most one odd start. At a unit y, reverse exponents have a fixed parity; unit predecessors exclude precisely one of its three exponent classes mod 6, because 2 has order 6 modulo 9. For z=2/3 the total z^a weight for a unit-predecessor step is at most w=(z+z^3)/(1-z^6)=702/665, and for an unrestricted final leaf v=z/(1-z^2)=6/5. Every intermediate reverse vertex must be a unit, while the original start need not be. Summing the weights over all admissible words of depth r gives <=v w^(r-1), without assuming probabilistic independence.

Write K=log2 X, R=floor(2K/5), alpha=log2(3/2). Since 3^5<2^8, A<=K+8r/5+log2(r+1). Hence the number of odd starts <=X at exact first-hit depth r is <=v w^(r-1) z^(-K-8r/5-log2(r+1)). Sum r<=R and allow <=1+K dyadic lifts per odd start (r=0 adds O(log X) powers of 2). This proves N(X)=O(X^gamma (log X)^3), gamma=(41/25)log2(3/2)+(2/5)log2(702/665)=0.990585177149..., strictly <1 by exact integer comparison 3^41*702^10<2^66*665^10. No Collatz conjecture or external analytic input used. Applied to the enlarged endpoint (1+delta)X, the bound is o(X/q) for q=o(sqrt(log X)). A mesh consisting only of these shallow reach-one words cannot even supply a positive fraction of blocks. Stop the fixed/shallow catalogue route rather than optimize the constant absent a new global implication.

## Exact controls

PYTHON/timed_mesh_check.py, SHA256 bcaebcf45ce69df21f887fd2ba6c2bd2c985d03916b87a903f74a45c4349acc3, locally executed after fixing a variable-shadowing bug (valuation v had overwritten the weight cap v; reran using val). 293570 pair controls, 46085 successful pairs, 184340 exact first-hit labels, 1414 AP discrepancy checks, 24516 block checks, 1648 fully synchronized blocks, 2783 failed adjacent edges (174 per period). For odd starts <=20000, first-hit counts at depths 0..5 = [1,6,17,33,47,77], independent reverse enumeration agrees exactly at depths 1..5; 18 modular row controls and strict rational exponent inequality passed. These are finite regression checks, not analytic-input verification or a kernel check.

Next: abandon mesh construction by shallow reverse words. Reopen direct integer inverse competitors with variable depth/height and compare actual endpoint-specific costs; require a genuine reduction in a global obligation before promoting. Maintain cycle branch separately. Sole outstanding external review target remains MAZUR_P; Shaik timed input is an alternate external route, not an additional dispatch.

## 2026-12-14 — sharpened shallow-depth cutoff

The unconditional shallow-word estimate is valid for any fixed 0<c<c*, where
c*=(1-log2(3/2))/((8/5)log2(3/2)+log2(702/665))=0.4092843160878585...
The exponent is gamma(c)=(1+8c/5)log2(3/2)+c log2(702/665). Hence the previously arbitrary c=2/5 can be increased to c=409/1000. The strict inequality gamma(409/1000)<1 is certified without floating point by
3^41360 * 702^10225 < 2^66360 * 665^10225,
which is exactly the common-denominator form of
(3/2)^(41360/25000) * (702/665)^(10225/25000) < 2.
PYTHON/shallow_exponent_check.py checks this integer inequality. This is a sharper quantitative obstruction to shallow reverse certificates, not a global convergence argument; it does not change either OPEN goal or the mesh stop rule.

## 2026-12-14 — sharper rational bound for log2(3)

The 8/5 estimate for log2(3) was unnecessarily coarse. Since 3^200 < 2^317, use log2(3)<317/200. Then
A <= K + (317/200)r + log2(r+1),
and the exponent becomes
gamma_200(c) = (1 + (317/200)c) log2(3/2) + c log2(702/665).
Its exact threshold is approximately 0.4128566856. In particular c=103/250=0.412 is certified strictly below threshold by
3^82651 * 702^20600 < 2^132651 * 665^20600.
PYTHON/shallow_exponent_check_refined.py verifies both integer inequalities exactly. This supersedes the previous 409/1000 cutoff; the count of first-hit starts with r <= (103/250) log2 X is still O(X^gamma log^3 X) for an explicit gamma<1. This remains a shallow-depth counting obstruction, not a Collatz proof.

## 2026-12-16 replay

Re-executed the exact existing timed_mesh_check.py source (repository blob 402bfb9138a27e33457e7a9edf17ab22064b5983, SHA256 bcaebcf45ce69df21f887fd2ba6c2bd2c985d03916b87a903f74a45c4349acc3). All previously recorded 293570 pair checks, 24516 block checks, first-hit enumeration and rational inequalities reproduced. Both sharpened exponent comparisons separately passed exact Python big-integer arithmetic. Neither external density input nor the entire shallow-certificate proof has thereby been independently certified.
