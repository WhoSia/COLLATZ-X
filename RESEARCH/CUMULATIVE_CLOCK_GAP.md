# Cumulative-clock gaps and asynchronous fixed-shift mergers
2026-12-10. PROVED (unrefereed derivation), COMPUTATIONAL (finite regression), priority AUDIT-PENDING. No universal cycle/divergence exclusion.

## Source
Read the held rStation 315v1, Fixed-Shift Twin-Orbit Coalescence Dichotomy on Positive Integers, §§1–6, 391 lines, SHA256 617853f05e727a72867488a5b4573aa2f60d04eacbc8ea7104f216c9b76423ac, https://drive.google.com/file/d/1w3DNtK_OYyCmcBJhKzW_9G99Y8WG8HdL/view. Theorem 1 gives effective same-horizon unequal-clock finiteness by gaps in individual exponents and a recursive threshold. Theorem 2 gives exact equal-clock cylinders. We replace individual exponents by cumulative clocks; no claim of priority before checking related 287v1/314v1 and other work. Supplement figures and executable package not inspected.

## 1. A simultaneous cumulative-clock obstruction, even without a final merger
Let n,n+d be positive odd starts, d positive even. Their accelerated words of lengths k,l>=1 have cumulative clocks A_i,B_j, starting at zero. A prefix alignment is an index i<=min(k,l), i>=1, such that both prefix clocks and actual states agree.
Define Q=3^(k+l)(d+1), G=floor(log2 Q)+1, T=(k+l-1)G.
Claim: if min(A_k,B_l)>T, a prefix alignment exists.

Indeed, among the k+l-1 disjoint intervals (rG,(r+1)G], r=0,...,k+l-2, at least one contains none of the positive cumulative clocks. The two terminal clocks lie above T, leaving at most k+l-2 entries in those intervals. Let the empty interval be (m,m+G]. The earliest prefix clocks A_i and B_j exceeding m must both exceed m+G. Every previous clock on each side is <=m. With C_i=sum_(t=0..i-1) 3^(i-1-t)2^A_t and D_j analogously, the affine identities give
  3^i n+C_i = 2^A_i x_i,
  3^j(n+d)+D_j = 2^B_j z_j.
Eliminating n gives Delta=3^j C_i-3^i D_j-3^(i+j)d divisible by 2^(m+G+1).
But 0<C_i/3^i<2^m/2, 0<D_j/3^j<2^m/2 by geometric summation. Hence |Delta|<Q*2^m<2^(m+G), so Delta=0. Each carry is a unit modulo 3. If i!=j, the term of least 3-adic valuation is unique, contradiction. Thus i=j. The exact equality 2^A_i x_i=2^B_i z_i and oddness give A_i=B_i and x_i=z_i. This proves the claim without any assumption on final endpoints or recurrence.

## 2. Unequal slopes and asynchronous first mergers
Suppose additionally x_k=z_l=y. If k=l and A_k!=B_l, no prefix alignment is possible by determinism. If k!=l and a prefix alignment exists, then y is periodic, with period dividing |k-l|: both paths have the same future after the aligned prefix. For a nonperiodic y, or more generally a merger without an earlier aligned prefix, min(A_k,B_l)<=T whenever the final slopes differ.

For an explicit height bound let K=max(k,l), h=|k-l|. Write y=a n+c=b(n+d)+c', where a=3^k/2^A_k, b=3^l/2^B_l, and 0<c,c'<= (3/2)^K-1<2^K. If a!=b, the ratio R=min(a,b)/max(a,b) has 1-R>=1/(2*3^h): if R<1/2 this is immediate; otherwise the reduced denominator in the quotient of powers of 2 and 3 is <=2*3^h (for a power of 2 in the denominator, use R>=1/2; for a power of 3 in the denominator the bound is immediate). The cases where both powers are in the denominator give R<=1/2 unless trivial. Since a,b<=2^K, subtract the affine identities. If a>b, (a-b)n<=bd+c'; if b>a, (b-a)n<=c. In either case y<=Y=2^K*(2*3^h*(d+1)+1). In the same-depth case use the sharper Y=floor(((d+2)3^k-1)/2^k) from 315v1 Theorem 1. The smaller final clock now gives
  n <= floor((2^T Y-1)/3^min(k,l)).
The carry is at least 1 and the source in either equation is >=n. This is a genuinely effective bound of bit length O((k+l)^2+(k+l)log(d+1)). For k=l=3,d=2, Q=2187, G=12,T=60,Y=13, bound has 59 bits, vs source Table 1's 16382 bits. The asymptotic bit bound is not a feasible exhaustive algorithm at large horizons.

The nonperiodic / no-alignment condition cannot be dropped for unequal horizons. Take n=469+512t, d=14, giving exact equal-clock two-step merge at y=17+18t with clock 8 by 315v1 Theorem 2. For e=10 mod54, y=(2^e-1)/3 satisfies y=17 mod18 (2^e=52 mod81, and y odd). Choose t=(y-17)/18>=0. Then U^3(n)=U^4(n+14)=1 with arbitrarily large n. Hence fixed unequal odd counts alone do not imply finite coalescence. This is a constructive counterexample to the naive extension of 315v1, not a counterexample to Collatz.

## 3. Fixed rational anchors cannot track the full inverse depth indefinitely
Return to NONPERIODIC_SIGNED_ANCHOR_MINIMA.md. For a fixed divergent start n, y_r=U^r(n), A_r its cumulative exponent, Z_r=2^A_r*y_r/3^r increases to the finite amplitude Phi(n) (E65). If positive fixed p,q satisfy q*y_r+p=0 mod3^r, then 3^r<=q*y_r+p. Consequently
  1<=q*Z_r/2^A_r+p/3^r.
The right side tends to zero because A_r>=r. More explicitly, for 3^r>=2p, 2^A_r<=2q*Phi(n). Thus no fixed negative rational anchor supplies full inverse precision at arbitrarily late times. For ANY negative anchor allowed to vary, if p<=3^r/2, necessarily q>=2^A_r/(2Phi(n)). This forces an exponentially growing denominator in the depth r; it invalidates treating the fixed-q dictionary from the preceding theorem as a uniform moving-endpoint tool. Lower precision R<r may still be useful but does not see the original n in its protected inverse window. No approximation or statistical assumption is needed. This is a negative research result, not universal competitor existence. For finite paths replace Phi(n) by Z_r; there is no cycle assertion.

## 4. Executed regression
PYTHON/cumulative_gap_audit.py, SHA256 78974d26dc78e770839c0d97764efcfe8cc096c6a615fd545413d8d1b91c20ec. Starts all odd <=20001, shifts 2,4,...,30, independent horizons 1..8. 38446 merger events, 26592 equal-clock same-depth, 1010 unaligned unequal-clock same-depth, 7498 unaligned unequal-depth, 3346 aligned periodic unequal-depth. All relevant landing and source bounds passed; maximum observed min(clock)/T=1/2. Ten periodic counterfamily witnesses with root bit lengths 68..554. 36000 finite full-shadow congruence checks, 2502 hits, all exact inequalities passed. Initial test failed because lift increment was incorrectly set to 27 rather than 18; corrected by exact slope 9/256 times 512, then reran all assertions. No Lean, no independent model audit, no novelty claim. Census tests only mergers; section 1's stronger no-final-merger conclusion is proved algebraically, not exhaustively tested here.

## Research decision
The gap result substantially improves the quantitative fixed-horizon theorem, but remains a restriction, not an existence theorem. The full-precision obstruction rules out a direct fixed-anchor solution to E95. Do not accumulate more fixed-horizon upper bounds as a substitute for pointwise descent. Next examine bounded-clock-offset mergers at moving horizons with genuinely new existence mechanisms, and keep both universal obligations OPEN. Claude review target TWO_SIDED_CORRECTION.md remains unchanged.
