# Complete fixed-scale dyadic merger decision
2026-12-11. PROVED (unrefereed derivation); COMPUTATIONAL (exact finite control). Priority AUDIT-PENDING. Both universal obligations OPEN.

## Scope
Strengthens CANONICAL_DYADIC_ESCAPE.md: remove the requirement that a rational anchor reaches -1, decide each supplied scale and fall length exactly, and decide ALL fall lengths at a fixed scale in finite time without assuming Collatz convergence. Same odd depth and division-total difference a only; no conclusion about other mergers. Weaver 1v3 is antecedent for negative shadows and smaller-source constructions. Re-searched 21v3,148v1,196v1 and Behajaina–Paran (2023); direct rStation pages inaccessible, and the 2024 Behajaina–Paran arXiv work is a different publication, not grounds to remove the 2023 entry. Full priority comparison remains incomplete. No new Lean or independent Claude verification claimed.

## 1. Exact carry recognition for arbitrary observed words
For chronological word w=(e1,...,er) with positive exponents, F_w(x)=(3^r*x+C_w)/2^A, A=sum(w), C_w=sum_(i=0..r-1)3^(r-1-i)*2^(e1+...+ei). Every nonempty carry is odd and independent of the last exponent. For r>=2, C_w=3^(r-1)+2^e1*C_tail. Since C_tail is odd, e1=v2(C_w-3^(r-1)) is unique. For any candidate integer C, subtract 3^(r-1); reject unless the difference is positive even, strip its full power of 2, decrease r by one, and repeat. At r=1 accept iff the residual carry is 1. Induction proves necessary and sufficient recognition, recovering a unique prefix of length r-1; the last exponent is freely chosen positive. O(r) big-integer arithmetic stages, not a claimed bit-complexity bound.

Let b=(n+c)/2^a-c with c rational, a>=1, b positive odd integral. A same-depth merger with total cost A-a requires and suffices for
  C_v=(C_w+(2^a-1)c*3^r)/2^a,
where C_v is an integer carry recognized above, and its uniquely determined prefix has total S<A-a. Then final exponent A-a-S is positive. Necessity is algebraic from the actual two path identities. Sufficiency is the exact affine equality plus InverseWords.inverseExact (existing Lean lemma for legality of integer reverse words); alternatively, reverse from the common positive odd endpoint, since a reduced factor 3 in an intermediate denominator cannot disappear through another inverse step. The formula works for every eligible actual n in that cylinder. It is not a claim of all same-depth competitors: the affine source relation and clock difference are supplied.

## 2. Closed carry for the dimer family
Use a>=1, k=ceil(a/3), u=3k-a in {0,1,2}, m>=k+1, t>=0 and e>=1. Original word D^m 2^t e, D=(1,2). D fixes -5 and multiplies x+5 by 9/8. Since the endpoint of D^m is odd, n+5 is divisible by 2^(3m+1); therefore b=(n+5)/2^a-5 is positive odd and <n. Both paths share the exact first m-k dimers: at every departing paired state, the shifted partner plus 5 is divisible by 16, which forces (1,2). The seam relation remains b'=(x+5)/2^a-5.

Remove this shared padding. Original remaining length r=2k+t+1, clock A=3k+2t+e. The reference x*=6*8^k/9^k-5 gives D^k(x*)=1, then 2^t stays at 1 and e gives 2^(2-e). Partner reference c_a=6*2^u/9^k-5. Its required clock is P+e where P=u+2t. Thus the exact required carry is
  C(a,t)=2^(P+2)+5*3^r-6*2^u*3^(t+1).
This is an integer independent of e. Decode it at length r. If rejected, no such merger at ANY e. If accepted with prefix sum S, the rule holds for EVERY e>=e_min=max(1,S-P+1), and for none below. These statements apply to every positive input realizing the original word, not just samples. The same conclusion holds at all m>=k+1 by the shared prefix. A merger at one actual input forces this carry, so no missed same-depth, exact-clock-difference-a cases within the given source transform.

## 3. Effective all-tail classification for fixed a
Use exact accelerated rational dynamics on an odd numerator with odd denominator. c_a has reduced denominator 3^(2k-1). For x=N/3^h, h>=1, gcd(N,3)=1, N odd, applying 3x+1 cancels exactly one denominator factor 3 (unless h=1 and N=-1 gives zero). Divide by the full power of 2 of the resulting numerator, preserving odd numerator. Hence in d0=2k-1 steps the exact orbit reaches an odd integer x0, except a possible encounter -1/3 at depth 2k-2. No convergence theorem is needed. Let C0 be the consumed clock on reaching x0, B=C0+bit_length(|x0|), T=4B+12, J=4B+8. The following finite test decides all t>=T.

At the seam, y0=F_D^k(x) has 2^t continuation to an odd integer, so v2(y0-1)>=2t+1 (including y0=1). The actual alternative seam minus c_a equals (8^k/9^k)*2^-a*(y0-1) and has valuation at least Pprec=u+2t+1. If a reference prefix has cost strictly <Pprec, the actual alternative follows it exactly: the perturbation after each division is even in the ring of rationals with odd denominator, so the reference's odd numerator and exact parity force the same valuations.

For an odd nonzero integer z!=1, |3z+1|/|z|<=10/3. The integer accelerated signed map never reaches zero from a nonzero odd integer. Before the first hit of 1, a j-step integer tail with clock H satisfies
  2^H=|x0|/|x_j| * product |3z+1|/|z| <= |x0|*(10/3)^j.
Because (10/3)^4<2^7, C0+H < B+7j/4 (also for j=0 by bit length). If t>=T and j<=t+2 (r-d0), this is <Pprec. The entire exact prefix to first 1, or to depth r if no 1, is therefore forced. In the no-hit case, the rational endpoint is a nonzero odd integer other than 1. It cannot equal 2^(2-e) (2 for e=1, 1 for e=2, noninteger for e>=3). Hence no matching affine merger.

If first 1 occurs at depth d=d0+j, cost C_d, every remaining word from reference 1 to 2^(2-e) must consist of exponent 2 padding followed by final e. For e=2 the all-2 word suffices; zero remaining steps can only occur at e=2. Indeed F_1(1)=2 and any subsequent step produces odd numerator 7 over a power of 2. For exponent >=3 one obtains a positive dyadic fraction with numerator 1, and any further step strictly increases its odd numerator (the dyadic denominator keeps increasing). Thus the total cost required is C_d+2(r-d-1)+e, even in the zero-remaining-step case e=2. Matching P+e forces
  C_d+k+a=2d.
If this equality holds, the pre-hit bound gives
  j/4 < B+k+a-2d0 = B+2-u <= B+2,
so j<J. Consequently inspecting at most J integer steps suffices to find ANY possible hit satisfying the equality. If it is found, for all t>=T the remaining padding length is nonnegative (r-d-1=t+1-j), and every e>=1 works by the affine identity and inverse legality. If not found, all t>=T and all e>=1 fail, even if the reference eventually hits 1 much later. This proves a finite decision without assuming convergence or periodicity of x0.

Exceptional zero: if exact orbit hits -1/3, let C0 be its consumed clock there and T=4(C0+1)+12. For t>=T the exact prefix to -1/3 is forced by the same precision argument. From -1/3 any exponent yields 0, and one more gives 1/2^j, j>=1. Subsequent numerator strictly increases, so 2^(2-e) cannot be reached after more than two remaining steps. But r-(2k-2)=t+3>=3. Thus all tail t fail. This handles the singular rational reference without applying a valuation to zero.

Conclusion: for each fixed positive integer a, all t>=0 are decided by finite computation: exact carry decoding below T, and the single first-hit defect test above. The successful t-set is finite or cofinite, with every e>=1 allowed on the cofinite tail. There is no uniform bound over all a here and no universal descent result.

## 4. Executed complete scale audit
PYTHON/scale_decision.py, local executed SHA256 9b4c94ec54503f6f7a4efe93f1ec5149695a574c9d3be613a5a7b044d5d098c3. For a=1..90, inspected every t=0..T (22,846 pairs; max T=500), with 270 additional tail-boundary checks; all exact. Tail theorem excludes every remaining t for these 90 scales, because none satisfies the first-hit defect. Fifteen references did not reach 1 within the proved decision budget; this is NOT a nonconvergence assertion. Found 35 rules over 16 distinct scales (previous -1-specific method found 18 over 9). Every listed rule admits all e>=e_min and all m>=ceil(a/3)+1. 420 actual positive replays and 35 negative controls just below threshold passed. Each success tested three e, two padding lengths and two positive lifts. No new kernel check or independent-model audit. The actual source bytes were committed after SHA comparison.

All successful (t,e_min) grouped by a:
1: (0,5)
3: (0,7),(1,7),(2,5),(3,5)
4: (3,5),(4,5)
5: (6,7)
6: (5,5),(6,5)
7: (6,5),(7,5)
8: (0,13),(1,11),(4,11),(8,5),(9,5)
9: (1,11)
10: (4,11),(7,11),(15,7)
11: (2,13),(9,5),(10,5)
14: (3,17),(14,5),(15,5)
16: (1,19)
20: (1,25)
21: (1,23)
29: (6,29),(29,5),(30,5)
30: (27,5),(28,5)

Example a=1,t=0,e>=5, m>=2: after common D^(m-1), replace (1,2,e) by (1,5,e-4) from b=(n-5)/2. Prefix carry at length 3 is 9+3*2+2^6=79; clock is e+2, one less than e+3. Indeed original carry is 9+3*2+2^3=23 and 2*79-5*27=23. Example a=5,t=6,e>=7: canonical rational orbit first reaches -7, not -1, and the decoded prefix is (1,1,2,2,1,2,1,2,1,6); the final exponent is e-6. This new rule uses a different negative cycle, so the old -1-hit hypothesis was genuinely restrictive.

## 5. Next obligation
The effective completeness is for a supplied scale and a particular word family only. It makes clear that simply increasing t with a bounded set of scales fails for the tested scales. To go further, prove a growing-scale law, use genuinely different affine source transforms, or construct a pointwise certificate along arbitrary surviving actual trajectories. Do not equate a larger list with universal coverage. Outstanding Claude target remains FIRST_DEEPER_EXIT_COMPETITOR.md's 2026-12-11 continuation; no parallel request. L=.9 P=.3 G=.8 V=.6 (formative, not probabilities). Both universal obligations OPEN.


## Independent audit disposition (2026-12-13)
Claude independently checked §§1–3 and the exceptional zero guard; 21,960 carry comparisons, 22,846 parameter pairs, 35 rules on 16 scales, 41,820 actual integer controls and 261 boundary controls reproduced without reported discrepancy. Of the 15 references not reaching 1 within budget, 13 enter the negative cycles in the audited finite scan and two (a=13,79) encounter -1/3. Twelve of the sixteen successful scales have a negative-cycle reference; the other four (9,16,20,21) have only t=1 in this range. No cofinite tail in 1..90. No inference to arbitrary scale, no new Lean check. The previous independent-audit-pending statement is superseded for these sections.
