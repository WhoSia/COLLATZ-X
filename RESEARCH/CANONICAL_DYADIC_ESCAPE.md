# Canonical dyadic descent from a signed rational anchor
2026-12-11. PROVED (unrefereed derivation), COMPUTATIONAL (exact controls); priority AUDIT-PENDING. Both universal obligations OPEN.

## Source and scope
Continue FIRST_DEEPER_EXIT_COMPETITOR.md rather than propose another equivalent reformulation. Reopened Weaver 1v3, shifted-anchor and phase-criterion sections, including the rational half-source discussion and Theorem 15. Its negative-shadow and half-source technique is antecedent; the present terminal construction is a variant and no novelty is claimed. Weaver 21v3 and Mahler 148v1 were searched again; indexed excerpts confirm closely related power-gain/phase-shell work, but direct manuscript access failed and both remain on the single missing ledger. No assertion that our specific formulas are new. https://rstation.ai/problems/collatz/papers/1/v3 ; https://rstation.ai/problems/collatz/papers/21/v3. The existing kernel-checked InverseWords.inverseExact supplies the general inverse legality argument (not a kernel check of this new theorem).

## 1. Transfer a rational anchor into an actual positive descent
Let F_e(x)=(3x+1)/2^e and use chronological composition, D=(1,2). F_D(x)+5=(9/8)(x+5). Let a>=1, k>=ceil(a/3), and let the original positive odd n realize D^m (2)^t (e) with m>=k+1. Set b=(n+5)/2^a-5. The original D^m endpoint is odd, so 2^(3m+1) divides n+5. Therefore b is a positive odd integer and b<n (indeed b/n<2^-a). The common D^(m-k) prefix preserves the relation b'=(x+5)/2^a-5 at its end. Its exact legality follows from the same dyadic divisibility (or the final affine identity and inverseExact).

The rational reference for x is x_* = 6*8^k/9^k-5, since F_D^k(x_*)=1. The partner anchor is c=6*8^k/(9^k*2^a)-5. Suppose a finite word R of positive exponents, length d and cost C, sends c to -1. For the necessity result below require R to be the exact accelerated rational word: denominators odd, numerators odd, and each valuation of the numerator of 3c+1 is removed. For sufficiency just the affine evaluation is enough.

For ell=2 or 3 let t=C-k+a-d-ell, L=2k+t+1-d-ell. Assume t,L>=0 and e>=5. Use alternative suffix V=R (1)^L E, where E=(3,e-4) if ell=2 and E=(2,1,e-4) if ell=3. Both escapes send -1 to 1/2^(e-2), using cost e-1:
  -1 -> -1/4 -> 1/2^(e-2), or
  -1 -> -1/2 -> -1/4 -> 1/2^(e-2).
The original suffix W=D^k (2)^t (e) sends x_* to the same value. V and W have equal length r=2k+t+1, and cost(V)=C+L+e-1=3k+2t+e-a=cost(W)-a. Thus F_V((x+5)/2^a-5) and F_W(x) have equal linear coefficients and agree at x_*. They are identical affine functions for every rational x.

For actual n the proposed full alternative word has integral start b and same positive odd terminal y. An inverse step (2^j y-1)/3 preserves positivity/oddness when integral, and a reduced denominator containing 3 cannot be cleared by subsequent inverse steps. Hence integral start implies every intermediate is integral and all exponents are exact. Equivalently use InverseWords.inverseExact with reverse chronological word and its affine carry. This is an actual common-future certificate, with no ternary congruence on n. If divergent, E65 gives Phi(b)/Phi(n)=2^-a exactly, so both numerical and amplitude minima are excluded; also no minimal nonconvergent start (whether cyclic or divergent) can satisfy the cylinder.

## 2. Exhaustion of terminal escape and a necessity theorem in the exact-prefix regime
From -1, F_1 fixes the anchor. The first nontrivial step has exponent j>=2 and value -1/2^(j-1). Thereafter a nonintegral dyadic fraction with odd numerator N and denominator 2^D has next odd numerator 3N+2^D, with denominator exponent D+e'. Denominator exponent strictly increases. Once the numerator is positive it strictly increases at each further step. To finish at 1/2^(e-2) with e>=3, the first positive numerator must be 1 and must be final. At first fractional state N=-1: if D>=2 the next numerator is 2^D-3, positive, and equals 1 only for D=2. If D=1 the next numerator remains -1, and the next D is at least 2; equality requires D=2. Consequently exactly the two escape words E in section 1 are possible, with e>=5. If e=1 or 2, the target is a positive integer, impossible after leaving -1 since dyadic denominator persists. This exhaustion holds for every e, not just the tested range.

Suppose R is the exact rational valuation prefix reaching -1, and the actual seam x comes from the prescribed W. If y_0=F_D^k(x), then F_2^t(y_0)=1+(3/4)^t(y_0-1) is odd, hence v2(y_0-1)>=2t+1 (infinity if zero). For e>=3 the latter odd state is 5 mod8, so v2(y_0-1)=2t+2. Thus b'-c=(8^k/9^k)2^-a(y_0-1) has dyadic valuation >=P=3k-a+2t+1, increased to 3k-a+2t+2 when e>=3 (v2(y0-1)=2t+2; the perturbation gains one bit). If P>C and 2k+t+1>=d, the actual alternate path follows all R exactly, by induction on consumed valuation: the difference at each step remains divisible by 2 after dividing by the specified power, so the partner endpoint stays odd and its valuation is exact.

In this regime, if b shares the original endpoint at the SAME odd depth and its total cost is exactly a smaller, the equal linear coefficients and one actual equality force equality of the affine functions at x_*. The remaining alternate word starting from -1 must therefore be one of the two escape patterns with any leading 1 padding. This forces e>=5 and precisely t=C-k+a-d-ell for ell=2 or3 with L>=0. Conversely section 1 supplies every such certificate. For each fixed (k,a,R) the same-depth, cost-difference-a construction thus fails for all sufficiently large t. This is not a statement about mergers with unequal clocks beyond the specified difference, different source scaling, or later endpoints. The exact-prefix hypothesis is essential; no inference made outside it.

## 3. Canonical reduction in the scale parameter
For k>k0=ceil(a/3), the rational anchor c(k,a)+5 has dyadic valuation 1+3k-a>=4. Its exact first dimer is (1,2); applying it gives c(k-1,a). Thus all k>k0 give the same rational problem after padding with dimers. Each padding increments C by 3, d by 2 and k by 1, leaving C-k+a-d-ell invariant. This is a one-dimensional scale problem, not independent choices of two large parameters. It prevents artificially counting padding duplicates as distinct discoveries.

## 4. Explicit exact certificates
The following nine scales were found in a bounded scan a=1..90 using k0 and cap 10*k0+40 for the rational orbit. The scan is not proof that other scales never reach -1. Each listed R reaches -1 exactly; both t values have L>=0. All e>=5 and m>=k0+1 are covered, not just the finite replays.

|a|k0|d|C|t (ell=3,2)|
|---:|---:|---:|---:|---|
|3|1|2|5|2,3|
|4|2|4|8|3,4|
|6|2|4|8|5,6|
|7|3|6|11|6,7|
|8|3|7|13|8,9|
|11|4|7|12|9,10|
|14|5|11|19|14,15|
|29|10|20|33|29,30|
|30|10|20|30|27,28|

For a=30, k0=10, R=(2,2,1,2,1,1,2,1,2,1,1,2,1,1,1,3,1,1,1,3), d=20,C=30. In particular D^m (2)^27 (e) with m>=11,e>=5 admits b=(n+5)/2^30-5, with same odd depth 2m+28 and 30 fewer divisions. The full affine identity (including e variable) follows from sections 1–2, not just a large integer example. For m=110,e=5 all observed original homogeneous prefix coefficients exceed 1: the final coefficient is (9/8)^110*(3/4)^27*(3/32)>1, and all intervening prefix coefficients are at least its minimum or the first (3/2),(9/8). The actual positive orbit therefore stays above n through all 248 odd steps. The local check found this even on the least representative of its dyadic cylinder, with 389 versus 359 divisions.

## 5. Exact computation and stop rule
PYTHON/canonical_dyadic_escape.py, executed SHA256 644e68b22679ff3e374c22bbf9a20e1a060b6b0d6cbc58f599dd129ec1a84e25. First explored 1395 (k,a) pairs and obtained 478 padded parameter rows; these are NOT independent. Canonical reduction gives nine successful scales, 18 parameter rows in the stated bounded scan. Verified each on all e in {5,6,9,20}, 3 padding counts and 3 lifts (648 actual positive mergers, 153 entirely above source). Independent actual forward replay for necessity in stated prefix regime: 108 predicted successes and 5336 predicted failures, all correct, t<=60,e<=10. Also 2046 compositions considered for rational escape e=3..12, exact comparison, with the all-e theorem supplied separately. Initial scratch carry check omitted factor 2^a on the alternate carry; assertion failed, corrected to 2^a*C(V)+5*(1-2^a)*3^r=C(W), and reran. The final script is the canonical independent control, not a numerical oracle for unbounded a. No new Lean receipt claimed for the full rational-anchor theorem.

The method bypasses the earlier two-sibling ternary obstruction, but trades it for a binary suffix restriction. This is a real infinite-family exclusion, not universal coverage. The restricted terminal classification explains why repeatedly increasing t at a fixed scale is not a solution. Need either prove a matching scale exists for every surviving positive trajectory or construct different terminal anchors/mergers. In particular no infinite sequence of successful scales, no unbounded power-saving theorem, and no eventual membership in these cylinders is proved. The existing audit target remains the 2026-12-11 continuation of FIRST_DEEPER_EXIT_COMPETITOR.md until Claude completes it; do not add parallel assignments. L=.9, P=.3, G=.7, V=.6 (formative, not probabilities).

## Independent audit disposition (2026-12-13)
Claude independently checked §§1–3, the nine-scale table, 324 positive replays and 2710 necessity controls, with zero failures. Weaver 1v3 Prop.9 is an antecedent for the a=1 transform (n-5)/2 in its own word family; this note generalizes the scale and classifies the particular terminal escape, not priority. Rational zero cases a=13,79 reach -1/3; hit() explicitly rejects 3x+1=0 and FIXED_SCALE_DYADIC_DECISION §3 handles the exception. Fully expanding controls require sufficiently large m, not all eligible m. The formerly outstanding sibling audit is closed.
