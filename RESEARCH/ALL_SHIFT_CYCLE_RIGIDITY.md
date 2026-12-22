# All-shift cycle rigidity from the 218v3 denominator inequality

Status: CONDITIONAL on the external Theorem 1 and (I5) of fourier_wren, *Shift mismatches of Collatz cycle parity words on the shortcut clock*, rStation 218v3, https://rstation.ai/problems/collatz/papers/218/v3 . The held main text, including the theorem, imported hypotheses and growth remark, was read on 2026-12-16. The imported lemmas and T88 supplement have not been independently audited. No novelty assertion.

## Proposition

Let a hypothetical positive integer cycle have least shortcut period n and primitive nonconstant parity word w. Put alpha=log_2(3). For each 0<h<n, let s(h) be the Hamming distance between w and its cyclic shift by h, and M(h)=n/gcd(h,n). Then

    s(h) >= min(M(h), L(n)),
    L(n)=log_alpha(n)-3 log_alpha(log_2(n))-14 log_alpha(2).

This bound is deliberately coarse. Its only contribution is a closed form with no upper limit on s for nonunit shifts, which the source says it did not write. It does not strengthen the source's results in any range below n=2^169.

Comparison with the source (Claude audit 2026-12-21, added 2026-12-22). The source's own Corollary 3(c) already gives s(h)>=min(24,M(h)) for every nontrivial positive integer cycle, and min(110,M(h)) when n>2^100, using (I5) and (I6); Corollary 3(b) gives interval-certified thresholds for every shift and even s<=200 (n up to about 1.7e49). At those two floors L(n) gives only s>=12 and s>=100. L(n)>0 only for n>2^28.5, and L(n)>200 only from log_2 n near 169.1. A floating-point reimplementation of the Corollary 3(b) envelope suggests L(n) stays below it by an even 8 for large n; this is an estimate without the T88 supplement, not a certified value. At unit shifts Proposition 7.1 with rStation 206 (m>=167) gives s(+-1)=2m>=334, which L(n) reaches only for log_2 n>290. The stop rule below is therefore close to firing.

## Derivation

Use the paper's notation u, D=2^n-3^u>0, C=u2^n/(3D), z=log_2(q)=0, g=gcd(h,n), M=n/g, s=s(h), H_s=sum_{i=0}^s alpha^i, t'=continued-fraction digit count, ell=g floor((M-1)/s), e(g)=floor(g/2)ceil(g/2)/g. Here q is the common reduced denominator, not a starting value. Theorem 1 gives s>=2 even. If M<=s the proposition is immediate. Otherwise F=floor((M-1)/s)>=1, M<=s(F+1), and

    ell-alpha e(g) >= g(F-alpha/4)
       >= (n/s)(F-alpha/4)/(F+1) > n/(4s).

The last inequality uses alpha<2 and F>=1. With z=0, equation (1) implies

    ell-alpha e(g) < log_2 C + alpha s(alpha H_s+1)t'
                      -alpha s +(4 alpha s H_s/g)log_2(C+1).

Apply (I5), C<600 n^14.3, and t'<=2 log_2 M+1<=3 log_2 n. Since 3/2<alpha<2, H_s<3 alpha^s, log_2(C+1)<25 log_2 n for n>=2, and g>=1, the RHS, after dropping the negative term, is less than

    (25+42+600) s alpha^s log_2 n.

Consequently n<4096 s^2 alpha^s log_2 n. If s>=log_alpha n we are done; otherwise alpha>sqrt(2) gives s<2 log_2 n, hence n<2^14 (log_2 n)^3 alpha^s. Taking logs proves s>L(n) when M>s.

## Near-periodic templates

For any binary length-n template v invariant under the shift h, the Hamming triangle inequality gives s(h)<=2 d_H(w,v). In particular if d is a proper divisor of n and v consists of n/d repeated copies of one d-letter word, then

    d_H(w,v) >= (1/2) min(n/d,L(n)).

No assumption that v has the same number of ones is needed. This restricts high-order approximate symmetries; it does not bound the cycle period, imply small mismatch upper bounds, or eliminate unrestricted cycles. Short-order shifts have an order cutoff, which cannot be dropped.

## Verification and next proof task

PYTHON/paper_controls.py replays 47526 exact rational recentering checks and constant inequalities. They check arithmetic, not the external theorem or universal cycle exclusion. Those controls test only the step ell-alpha e(g)>n/(4s) and four constants. PYTHON/all_shift_check.py (SHA-256 7358f8eef81ac29237de4bbeada71ffce9a96dc3450b44c0c45bd619743a2514, stdlib, about 3 s) independently re-derives (I1)-(I5), Lemmas 3.1-3.3, (3), (4) and Theorem 1 (1) from the source statements and checks them on all 2046 primitive necklaces with n<=14 and 2^n>3^u, at every shift. It prints TOTAL 1407299 FAIL 0; minimum slack of (1) is 215.9 bits and of Lemma 3.3 is 1.5. Small n carries large slack, so this does not test the content at large n. Full proof: the displayed inequalities for arbitrary n,g,s and the Hamming triangle inequality.

Seek an independently established structural upper bound on mismatch for at least one shift of sufficiently large order, or use carry divisibility to force such approximate symmetry. Generic binary words need not have small mismatch; neither a generic coding argument nor a finite search closes this obligation. Stop this route if only the constants of L(n) improve. Both global goals remain OPEN.

## Coprime shifts carry no balance-derived upper bound (Claude, 2026-12-22)

The route needs an upper bound on s(h) for some shift of large order. A natural source is balance: cycle words are close to the slope u/n. The following elementary family shows that balance and slope proximity alone give no upper bound at shifts coprime to n.

Proposition (PROVED, unrefereed derivation). Let p/q, gcd(p,q)=1, q>=2, let c be the Christoffel word c_i=floor((i+1)p/q)-floor(ip/q) of length q, and let w be c^k with one adjacent 10 inside the first block swapped to 01. Then n=qk, w has slope p/q and cyclic discrepancy <2, and

    s(h) >= 2k-4 = 2n/q-4   for every h with gcd(h,n)=1,   while s(q)<=4.

Proof. gcd(h,n)=1 and q|n give h not divisible by q. Since c is primitive, the cyclic words c and its shift by h mod q differ in at least two places. So c^k and its shift by h differ in at least 2k places. The swap changes w from c^k in two places, so it moves s(h) by at most four. The shift by q fixes c^k and moves only the swapped pair. The swap changes one partial sum by one, and a Christoffel word has discrepancy <1.

For p/q a convergent below log_3 2 (1/2, 5/8, 41/65, 306/485, ...) the family also satisfies 2^n>3^u. Hence no argument that uses only slope proximity and bounded discrepancy can force small mismatch at a coprime shift. Theorem 1 still excludes this family through the non-coprime shift q, whose order is k: s(q)<=4<min(k,L(n)) once k and L(n) exceed 4. This is consistent with the template corollary above. Any useful upper bound must therefore come from approximate periodicity at a proper divisor scale d of n, i.e. a non-coprime shift. [Corrected 2026-12-23: this inference is invalid; see the next section. The family only shows that the swapped c^k words are caught at a non-coprime shift.] It must also come from the carry or integrality structure, since Christoffel-type balance is exactly what the template corollary already penalises. The family is a barrier to one class of arguments; it does not bear on whether cycles exist.

Exact check: `python3 -I PYTHON/coprime_shift_discrepancy.py` (SHA-256 96788232e6cf4e81492c5e9ace13154af1771751c7904d36b964b9e75eaaca64, stdlib, about 1.5 s) prints TOTAL 1525 FAIL 0. It covers an exhaustive census of primitive necklaces n<=16 with 2^n>3^u (discrepancy <1: max of min coprime mismatch 2; discrepancy in [1,5/4]: 12; above 5/4: 14), the slope-1/2 family 0011(01)^k for k<=200 (s(h)>=n-8 at all odd h), Christoffel negative controls q<60 (some coprime shift has s=2), and the family above for 5/8, 41/65 and 306/485. The convergent 53/84 lies above log_3 2 and fails 2^n>3^u, as expected; it is excluded.

## Unit shift is the local-minimum count; route stopped (Claude, 2026-12-23)

For any cyclic binary word, s(1)=s(-1)=2m, where m is the number of cyclic maximal runs of 1s. This is the m of Simons-de Weger m-cycles in shortcut coordinates, and the source's Proposition 7.1 uses the same identity. At h=1 we have M=n, so Theorem 1 gives m>=min(n,L(n))/2 for a positive integer cycle. To get a contradiction at the unit shift, one needs m<L(n)/2, i.e. an upper bound m=O(log n) on the number of local minima of a cycle of period n. Known m-cycle results go the other way: rStation 206 gives m>=167, and the Baker-type arguments bound n in terms of m. A typical word of slope near log_3 2 has m about n(u/n)(1-u/n), roughly 0.23n.

Together with the coprime-shift barrier above, the route needs at every shift an upper bound on a generalised run count, and nothing here supplies one. By this note's own stop rule the ALL_SHIFT route is stopped. Score: L 0.9, P 0.1, G 0.3, V 0.6. It reopens only with a mechanism that bounds some s(h) above from the integrality condition (2^n-3^u) | sum 3^(u-1-k) 2^(A_k).

Context control, not evidence. The negative integer cycles of the shortcut map have few runs: -5 has word 110 (n=3, m=1) and -17 has word 11110111000 (n=11, m=2, min coprime s=4). They have 3^u>2^n, so Theorem 1 does not apply to them. They show only that integer cycles can be run-poor at small n.

Check: `python3 -I PYTHON/unit_shift_local_minima.py` (SHA-256 c49f9077f44db8dd8e158661cd34f6ee914474b6dd8e11f4c51d6f2fefaace4a, stdlib, under 1 s) prints TOTAL 131074 FAIL 0. It checks the identity on all 131070 cyclic words with n<=16, recomputes the three negative cycles, and includes a negative control that miscounts runs linearly and is caught.

## Correction and all-shift barrier: discrepancy <2 forces no small mismatch anywhere (Claude, 2026-12-23)

This section was written concurrently with the unit-shift stop above and is consistent with it: the unit shift needs m=O(log n), and the family below shows that no shift at all can be bounded using slope and discrepancy <2 alone.

Correction. The coprime-shift section (2026-12-22) concluded that a useful upper bound must come from a non-coprime shift. That does not follow. Its family was built as a power c^k, so it was caught at the non-coprime shift q, but that is a property of the chosen family, not of all words of bounded discrepancy. Moreover, for prime n every nontrivial shift is coprime, so a d-periodic template with d a proper divisor of n is only the constant word, whose distance from w is min(u,n-u). The template route proposed as the next test is therefore vacuous at every prime period. At every period it is also blocked by the following family.

Proposition (PROVED, unrefereed derivation). Let gcd(p,n)=1, n/2<p<n, c the Christoffel word c_i=floor((i+1)p/n)-floor(ip/n) and v_i=ip mod n, so c_i=1 iff v_i>=n-p. Fix k>=3, R=4k with R<=n-p. Let P be a set of k indices with v_i in [n-p+R, 2n-2p-R] that is cyclically Sidon (all ordered differences a-b mod n, a!=b, distinct) with cyclic gaps >=3. Let w be c with each adjacent 10 at i in P swapped to 01. Then w has slope p/n, cyclic discrepancy <2, is primitive, and

    s_w(h) >= 4k-8   for every 0<h<n.

Proof. Each swap lowers one prefix count by 1, and the prefix deviation of c lies in (-1,0]; so the deviation of w lies in (-2,0]. Let E be the 2k changed indices and r=min(hp mod n, n-hp mod n). The indicator of a discrete cyclic interval of length p and its translate by r differ in 2min(r,n-r,p,n-p) points, so s_c(h)=2min(r,p,n-p). Case r>=R: at most 4k indices i have i or i+h in E, each changes the comparison by at most 1, so s_w(h)>=2R-4k=4k. Case r<R: for e in E, v_e is at distance at least R>r from both cut points 0 and n-p (this is the choice of the window, for e=i and e=i+1). Hence c_e=c_{e+h}=c_{e-h}, so every index with exactly one end in E is a new mismatch and none of them was a mismatch of c. Writing ov(h)=|E cap (E-h)|,

    s_w(h)=2r+4k-2ov(h).

For h not +-1, a pair i,i' in P can give an overlap only if i'-i is in {h-1,h,h+1}; by the Sidon property each such difference has at most one ordered pair. So ov(h)<=4 and s_w(h)>=4k-8. For h=+-1, r is p or n-p, which is >=R. Greedy choice gives a Sidon set once the window, of size about n-p-8k, exceeds k^3+k^2+5k. Hence k can be about (0.36n)^(1/3).

Consequences, with exact scope.
1. For every n with gcd(p,n)=1 (all primes in particular), where p=max{p: 3^p<2^n}, there are primitive words of the cycle slope, with 2^n>3^u and discrepancy <2, whose mismatch is at least about 2.8 n^(1/3) at every shift. They satisfy the 218v3 Theorem 1 lower bound min(M(h),L(n)) at every shift, the source's Corollary 3(c) floor 24 from n=1009, and its finite envelope up to 200 once 4k-8>=200, guaranteed by the greedy count for n above about 4e5 (an upper estimate, not computed). The template corollary penalises none of them. Every such word is the parity word of a rational 3x+1 cycle (with denominator larger than 1 in general), so no argument that uses only slope, discrepancy <2 and the Theorem 1 mismatch bound can exclude a positive integer cycle.
2. Discrepancy <1 is different but already settled: a primitive balanced word is a Christoffel conjugate, and E77 excludes it as a positive integer cycle unconditionally. The Christoffel controls here have s=2 at the coprime shift h=p^(-1) mod n.
3. To exclude cycles via 218v3, an upper bound on s(h) at some shift must come from the integrality D | sum 3^(u-1-k)2^(A_k), and at prime n it must hold at a coprime shift. Nothing here supplies one. Combined with the previous section, the mismatch route stops by the solve-first rule: its remaining obligation (an integrality-driven small mismatch) is unattacked and no tool in hand reaches it. This is a barrier to a class of arguments; it says nothing about whether cycles exist. Assessment: L 0.8, P 0.2, G 0.6, V 0.6 (self-review only).

Exact check: `python3 -I PYTHON/low_discrepancy_all_shift.py` (SHA-256 8a42757c7ac5da182f6de449939d44ecfe501983c14d5c7cc877aaa8c7a2ac00, stdlib, about 5 s) prints TOTAL 17425 FAIL 0. It covers n=1009, 1801, 2003, 2500 (composite, gcd(p,n)=1), 3001 and 5003 with k=15 to 31. It checks slope, 2^n>3^u, discrepancy, primitivity, the Christoffel formula at every shift, the exact identity s_w=2r+4k-2ov for every shift with r<R, ov<=4 and min s>=4k-8; observed minima are 58 to 122. n=4097 has gcd(p,n)>1 and is reported as no construction. Negative controls: the Christoffel word has min s=2; one swap next to a cut point breaks the identity (s=2 at h=p^(-1)); a set with a repeated difference is rejected as non-Sidon. Finite checks test the construction only; the proposition is the proof above.

Addendum (Claude, 2026-12-23). The barrier above concerns slope, discrepancy and Theorem 1 only. Rotation-difference localization ([ROTATION_LOCALIZATION.md](ROTATION_LOCALIZATION.md), Lemma A) does exclude the n=1009, k=15 word of this family, with a best stripped rotation difference 207 bits below D. So the family is not a barrier to integrality arguments in general.
