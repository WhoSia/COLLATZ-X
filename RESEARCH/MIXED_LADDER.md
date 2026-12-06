# Mixed ladder: all halving levels and the undecidability boundary

2026-12-06. Elementary paper proof; no Collatz solution or priority claim. Extends MINIMAL_WITNESS_RANK.md. Lean source is submitted; do not assert kernel success before receipt.

## 1. All intermediate halving levels

Use the previous least nonconvergent rank m=rho(z), z=2^a*u=2 mod3, u odd, h=a+3, X=3^h*u-1, b=v2(X). Since m>=27z/8 and X/2^b>=m, 2^b<8*(3/2)^a<=2^h, so b<h (strict improvement over the previous b<=h statement). For every 0<=e<=b define y_e=X/2^e, k_e=v3(y_e+1), w=(y_e+1)/3^k_e and p_e=2^k_e*w-1. All are positive; the exact odd-run identity U^k(2^k*w-1)=3^k*w-1 yields U^k_e(p_e)=y_e. Thus U^(k_e+b-e)(p_e)=X/2^b, and every p_e>=m. Multiplying out gives the necessary inequalities
    2^e*3^k_e*(m+1) <= 2^k_e*(X+2^e).
Since 2^e*(y_e+1)=3^h*u+2^e-1 and u is a 3-adic unit, k_0=h. For 1<=e<=b<h, k_e=0 for odd e and k_e=1+v3(e) for even e by LTE and 1+v3(e)<h. As p_e<= (2/3)^k_e*y_e < (2/3)^k_e*3^h*u/2^e, we get the strict necessary condition
    max_{1<=e<=b} 2^e*(3/2)^k_e < 8*(3/2)^a.
This replaces the single endpoint e=b; the weight is nonmonotone.

## 2. Strict improvement and limit

a=7,b=7 satisfies the prior endpoint inequality but e=6 has weight 64*(3/2)^2=144 > 8*(3/2)^7=136.6875. Thus the pair is excluded. Actual diagnostic z=199808, a=7,u=1561,h=10,b=7,X=92175488, rho(z)=710427. p_7=720121 is above rank; p_6=640107 is below. This is a rank exclusion only, not a counterexample or proof of all convergence.

Exact local replay in Python, without committing more Python: 100000 z<=300000, 300005 ladder paths, 18111 prior endpoint exclusions, 18112 full-ladder exclusions, one additional case (z=199808). Further 8208 long controls a<=512, 24623 ladder paths. All assertions passed. Prior counts 50000 b>=2, 5556 special rank branches, 18111 endpoint exclusions reproduced. For b=1, p_0=8z-1 and p_1>=rank in all 50000 sampled b=1 cases. More fundamentally, the weak weight bound accepts b=1 for every a; increasing this local ladder alone cannot force a contradiction. Need a fixed-source constraint connecting successive runs or a different global argument.

## 3. Lean transition

LEAN/MixedLadder.lean has eight declarations with no intentional sorry or added axiom: shortcut even and odd-shift, iteration composition, arbitrary odd and even runs, actual ladder path certificate, integer rank weight, and conditional minimum-ancestor ladder bound. The latter states the minimum-ancestor premise explicitly; LTE, the least-counterexample rank theorem and the final logarithmic/max specialization remain paper proofs. The existing pinned Lean/Mathlib 4.19.0 read-only workflow now checks this file and audits printed axioms. Run 47646743098 (commit 35775078a30a4ee4ff66a3ec549fa3456456b8a0) was queued when first queried. No local lean/lake toolchain. Do not report a successful check until a real successful receipt. No new Python module or engine change.

## 4. Generalized Collatz decidability is a scope boundary

Conway (1972), Unpredictable Iterations, Proc. 1972 Number Theory Conference, Boulder, 49–52; reprint https://gwern.net/doc/cs/computable/1972-conway.pdf . Drive title search found no standalone copy; missing-ledger candidate, raw remote TXT not changed. Kurtz & Simon (2007), The Undecidability of the Generalized Collatz Problem, DOI https://doi.org/10.1007/978-3-540-72504-6_49 ; Theorems 1.4–1.6 in author text https://people.cs.uchicago.edu/~simon/RES/collatz.pdf ; held PDF in Drive 1jbhvUE6TBb8wqOy_TshNA60Zmk-zfEba. Their general universal hitting problem is Pi^0_2-complete, not a proof of independence of the specific classical 3n+1 statement. A useful consequence: no total computable B(g,n) can bound the hitting time for every n and every universally convergent generalized g. Otherwise universal convergence would be equivalent to the Pi^0_1 property that all inputs hit within B, contradicting completeness and the strict arithmetical hierarchy. Also no sound recursively enumerable proof system can prove every true instance of this uniformly encoded family (its theorem set restricted to the instances would enumerate a non-c.e. set). These are uniform obstructions, not a prohibition on a proof for the fixed classical map. A successful proof may exploit the particular 2/3 arithmetic and the exact +1 offset. No engine expansion. Both universal obligations OPEN.
