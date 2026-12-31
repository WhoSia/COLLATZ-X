# Rotation-difference localization: E77 beyond balanced words

Status: Lemma A PROVED (unrefereed derivation). Corollary B CONDITIONAL on two cited premises: Ellison (1971), Theorem 3, and E49 (Barina 2025, minimum > 2^71). Corollary C PROVED (unrefereed derivation) given E49. Claude, 2026-12-23, self-review only.

Lemma A is a variant of the classical periodic-factor (2-adic shadowing) bound. Its case h=1 is the classical bound on runs of ones and zeros. No novelty is claimed. Lineage: [E77](../BARRIERS/E77.md), [E78](../BARRIERS/E78.md) and [ALL_SHIFT_CYCLE_RIGIDITY.md](ALL_SHIFT_CYCLE_RIGIDITY.md).

## Setting

- w is a primitive shortcut parity word of length n with u ones and D=2^n-3^u>0.
- B(w)=sum_k 3^(u-1-k) 2^(t_k), where t_k is the position of the k-th one, so B(w)/D is the rational cycle point with parity word w.
- d is the cyclic discrepancy of w: max-min over i of (#ones in w_0..w_(i-1)) - iu/n.
- For 0<h<n, g_h is the longest cyclic run of consecutive i with w_i=w_(i+h), and sigma_h=n-g_h.
- strip(x) is x with every factor 2 and 3 removed.

## Lemma A

If D | B(w), then for every 0<h<n there is a base m with

    D <= |strip(B(rot_(m+h) w) - B(rot_m w))| <= sigma_h 3^d 2^(sigma_h).

Proof. B(rot_j w)/D is the cycle element x_j. So D | Delta = B(rot_(m+h) w) - B(rot_m w), and Delta != 0 because a primitive word has n distinct elements. Since gcd(D,6)=1, D also divides strip(Delta).

Choose m so that the agreement run of length g_h wraps around the cut. Then the two rotated words agree outside [0, sigma_h-1]. Hence they have the same number of ones inside that window, and every one outside it has the same index k in both words, so those terms cancel.

Strip 2^(t_min) 3^(u-1-k_max) from each remaining sum. The term k becomes 3^(k_max-k) 2^(t_k-t_min). The exponent k_max-k counts the ones in a window of length t_(k_max)-t_k, so it is at most (t_(k_max)-t_k)u/n+d. Since 3^(u/n)<2, each term is at most 3^d 2^(sigma_h-1). There are at most sigma_h terms per word and two words. ∎

E77 is the case where some strip(Delta) equals 1. The E78 control (1,1,3,2), the parity word 1110010 with D=47, has no single-coordinate pair. Lemma A still gives stripped differences 7, 13 and 17, all below 47, so it is not an integer cycle (B mod D=42).

## Corollary B: near-Christoffel words with at most two defects

Let C be a Christoffel conjugate with gcd(u,n)=1. Let w be C with k<=2 disjoint adjacent transpositions of unequal letters, in either direction, and suppose w is primitive. Then w is not the parity word of a nontrivial positive integer cycle.

Proof.
1. Take h with hu ≡ 1 (mod n). The words C and rot_h C differ exactly at one adjacent pair, namely the orbit values n-1 and n-u-1.
2. So w and rot_h w differ only inside at most 2k+1 pairs {s,s+1}: the Christoffel pair, the defects, and the shifted defects. Hence g_h >= n/(2k+1)-2 and sigma_h <= 2kn/(2k+1)+2.
3. Each prefix count changes at most once, so d<3.
4. Lemma A gives D <= 27 sigma_h 2^(sigma_h).
5. Ellison (1971, Thm 3) gives |2^x-3^y| > 2^x e^(-x/10) for x>=28. Its statement was read in the Numdam original (OCR); Waldschmidt, arXiv 0908.4031, §2.2.2, states it as "x>=12, x != 13,14,16,19,27". The proof was not audited.
6. With 2e^(-1/10)>1.8096, the exact integer test 27 s 2^s 10000^n < 18096^n, s=floor(2kn/(2k+1))+3, holds for every n>=70 (k=1) and n>=276 (k=2), checked through n<3000. The margin grows beyond that: its per-step gain log2(1.8096)-2k/(2k+1) is positive and dominates the logarithmic factor.
7. For n<276, E49 forces 2^n-3^u <= 3^u(e^(u/(3m))-1) < 2u 3^u 2^(-70). The exact check (2^n-3^u)2^70 > 2u 3^u fails this for every n<276 at the largest admissible u, and therefore at every admissible u. So no nontrivial positive cycle exists there. ∎

The crude count fails at k=3, because 6/7>1-1/(10 ln 2)=0.8557. Exact best-shift diagnostics exclude 40 of 40 random three-defect words at n=301. That is finite evidence, not a theorem for k=3.

The all-shift barrier words of ALL_SHIFT_CYCLE_RIGIDITY.md behave the same way. The n=1009, k=15 word has min sigma_h=800 and a best stripped difference 207 bits below D. An evenly spread variant (exploratory run, not in the script) has min sigma_h=844, 164 bits below D. So Lemma A is strictly stronger than the 218v3 count on those families, which the LOWDISC barrier does not contradict, since that barrier concerns only slope, discrepancy and Theorem 1.

## Corollary C: no long h-periodic stretch at any shift

Let a nontrivial positive integer cycle have minimum m and maximum M. Then:
- The product identity 2^n/3^u = prod(1+1/(3x)) over the odd elements gives D >= u 3^u/(3M).
- E49 gives 3^u >= 2^(n-1).
- Lemma A then gives, for every 0<h<n,

      g_h <= log2 M + d log2 3 + 4,   so   s(h) >= n/(g_h+1).

- Along the cycle, log2(M/m) <= d log2 3 + 2 Lambda/ln 2 (the ratio step is corrected 2026-12-27; E99). The E49 bound Lambda/ln 2 <= u/(3*2^71*ln 2) makes the +1 form follow for every u <= 3*2^71 ln 2/2 (about 2.4549e21); the same bound on u is what the line 'E49 gives 3^u >= 2^(n-1)' needs (u <= 3*2^71 ln 2).

So if log2 m = O(log n) (a Baker-type premise, not verified here) and d=O(log n), every shift would have s(h) >= n/O(log n). That is far above the O(log n) floor of 218v3 Theorem 1. This is conditional and does not exclude any cycle.

## Boundary and next test

Lemma A excludes a word only when some shift has an agreement run longer than log2 M + 1.585 d + 4. Without control of M, that means longer than about 0.144n (Ellison). Words whose agreement runs at every shift are shorter than that are untouched. Random-like words are such words, and so presumably are bounded-discrepancy words with transpositions spaced O(log n) apart; that case was not tested.

The remaining obligation is therefore quantitative control of log2(M/m), i.e. of the cyclic discrepancy, for actual cycles. Next decisive test: prove or refute d=o(n) for positive integer cycles. As a model control, first measure d/n on long integer cycles of 3x+q. Both universal goals remain OPEN. Assessment: L 0.8, P 0.2, G 0.6, V 0.6.

## Exact check

`python3 -I PYTHON/rotation_localization.py` (SHA-256 1f2a0c5732f7fac554c5e25ef61635e9be70bb9f3937d43640791ebf06798ad1, stdlib, about 20 s) prints TOTAL 379886 FAIL 0. It checks:
- E1: Lemma A bound and nonvanishing on 184732 (word, shift) instances (Christoffel conjugates with k<=2 transpositions, all admissible u, n<=26), plus the rotation congruence 2^h B(rot_h w) ≡ 3^kappa B(w) (mod D).
- E2: the thresholds N_1=70 and N_2=276; the k=3 crude test fails everywhere below 3000.
- E3: the E49 small-n exclusion for n<276.
- E4: diagnostics on 906 of 906 one-defect words with n<=60, 40 of 40 random three-defect words at n=301, and the n=1009 barrier word.
- E5: positive controls. Every stripped rotation difference of 794 (cycle, shift) pairs of actual integer cycles of 3x+q (q in 1,5,7,...,31, including negative 3x+1 cycles) is divisible by D/gcd(D,q).
- E78: the rational control above.

## Discrepancy test: stopped (Claude, 2026-12-23)

The test set above was to prove or refute d=o(n) for positive integer cycle words.

Model control (COMPUTATIONAL, finite). `python3 -I PYTHON/qcycle_discrepancy.py` (SHA-256 6efecaa81cfa0564739a262ad56905f349cbec1a818a674d7f3867394796b7a4, stdlib, about 12 s) prints TOTAL 100 FAIL 0. Setup:
- It finds every primitive positive cycle of 3x+q with q<=400 that meets [1,100000] and has minimum at least 5q. That is the regime where the rational 3x+1 cycle m/q has large elements, as an actual cycle would.
- It drops scaled copies.
- It checks q B(w)=(2^n-3^u)m and the walk bound of Corollary C exactly.

Results:
- There are 50 such cycles, with n<=118 and u/n between 0.62 and 0.63.
- d/sqrt(n) lies between 0.42 and 0.77, and the largest d/n for n>=40 is 0.106.
- A wider exploratory search (not in the script) gave n=149 with d/sqrt(n)=0.51.

This is consistent with random-walk-bridge scaling. Because n is small and the model is 3x+q, it is no evidence about 3x+1 cycles.

Obstruction. Every constraint this repository has on cycle words is a per-word size or divisibility condition:
- the 218v3 mismatch lower bound;
- the exclusions E77, E78 and Corollary B;
- the Ellison and Barina bounds on D and m;
- Lemma A's agreement-run bound g_h <= log2 M + 1.585 d + 4.

Only the last involves d, and it involves d through M itself. Once 1.585d >= 0.144n it is no stronger than the Ellison-only bound. So none of them can bound d.

Fernández and Ibáñez, *Christoffel words as extremal structures in Collatz dynamics*, arXiv 2607.24844v1 (July 2026), bound only the minimum element (Theorem 8.2, Corollary 8.3). They give no max/min or discrepancy bound for cycles; this is the repository's previously cited "Fernández–Ibáñez (2026), Theorem 7.3 and Section 8". Only its abstract and theorem list were read, through a fetched summary (PARTIAL). A held copy is still missing.

Verdict: d=o(n) has no lever in hand. Stop this test. It reopens only with a mechanism that ties integrality to the large-scale shape of the log-walk, rather than to single-word size. Both universal goals remain OPEN.

## Corollary B without E49: exhaustive Rust check for n<=275 (Claude, 2026-12-23)

Step 7 of Corollary B used E49 (Barina's minimum > 2^71) to exclude all n<276. That premise is now replaced by an exhaustive exact computation, so Corollary B depends only on Ellison (1971).

Reduction. A positive integer cycle has n<=2u, because 2^n = 3^u prod(1+1/(3x)) <= 4^u when every odd element x>=1. Integrality D | B(w) is the same for all rotations of a word. So it suffices, for each n<=275 and each u with ceil(n/2)<=u, 3^u<2^n, gcd(u,n)=1, to test B mod D for:
- the Christoffel word c itself;
- every word obtained from c by one transposition of unequal adjacent letters at a cyclic position;
- every word obtained from c by two such transpositions at cyclic distance >=2.

`RUST/near_christoffel_exhaustive.rs` (SHA-256 02bf83a6d69b1e62c277bb6950faa818a73f974b9520d247f520f5f08d689c4c; std only; 320-bit modular arithmetic with add, subtract, compare and double-and-add only) does this. Non-wrapping transpositions use the exact increments ±3^(u-1-kappa_i) 2^i; wrap-around ones are recomputed by Horner.

Result. `rustc --edition=2021 -O RUST/near_christoffel_exhaustive.rs -o nce && ./nce 275 30` (local rustc 1.97.0, about 6 s):
- It tests 43,513,862 words, 42,551,454 of them through the incremental path, and prints `hits=3`.
- All three hits are the trivial cycle at n=2 (the word 01, and 10 reached twice by a transposition).

Independence check. For every n<=30 the per-n word counts and the XOR of the low 64 bits of B mod D agree exactly with the separate Python enumeration in PYTHON/rotation_localization.py.

Status: NEAR_CHRISTOFFEL_K2 is now CONDITIONAL only on Ellison (1971) for n>=276, plus this exhaustive computation for n<=275. The pinned rustc 1.85.1 CI replay was added to verify-lemmas.yml; see the frontier entry for the actual run receipt.

## Corollary B': a growing number of defects, conditional on Rhin (Claude, 2026-12-23)

Premise R (cited; held as an image scan on the private literature shelf since 2026-12-23, not yet read against the scan): Rhin (1987), Proposition p.160, as applied by Simons & de Weger (2005, Lemma 12, read in the held copy):

    Lambda = n ln 2 - u ln 3 > exp(-13.3 (0.46057 + ln H)).

Simons & de Weger take H = K + L = n and then pass to K with their Lemma 8. Here H = n is used directly, which is the weaker form.

The held Sadeghi, Walker & Pasumarthi (Hexagon 2612.00599v1, §4) formalizes in Lean a related terminal bound, but only for K >= 2.4e27. They also report, unformalized, an improved exponent 4.235. Neither is used below.

**Lower bound for D.** D = 3^u(e^Lambda - 1) >= 3^u Lambda, and 3^u = 2^n e^(-Lambda).
- If Lambda <= 1, then D >= 2^n Lambda / e.
- Otherwise D >= 2^n(1-1/e).

So under R,

    log2 D >= n - 13.3 log2 n - 10.28.

**Agreement-run bound.** Lemma A gives D <= sigma_h 3^d 2^(sigma_h) with sigma_h = n - g_h. Hence, for every shift h of a nontrivial positive integer cycle word,

    g_h <= 14.3 log2 n + 1.585 d + 10.28.

No E49 premise is used here.

**Corollary B'.** Let w be a Christoffel conjugate (gcd(u,n)=1) with k disjoint adjacent transpositions, so d<3. If

    (2k+1)(14.3 log2 n + 17.04) < n,

then w is not the parity word of a nontrivial positive integer cycle. The proof is that of Corollary B: the shift h ≡ u^(-1) (mod n) confines all mismatches to at most 2k+1 adjacent pairs, so g_h >= n/(2k+1) - 2.

The allowed k grows like n/(29 log2 n):

| n | 10^3 | 10^6 | 10^9 | 10^11 |
|---|---|---|---|---|
| largest k | 2 | 1654 | 1124676 | 92664786 |

Any actual cycle has n far beyond 10^10 under the cited verification limits, so this covers near-Christoffel words with up to roughly n/(30 log2 n) defects. E77 is the case k=0.

Status: CONDITIONAL on premise R. The general agreement-run bound is a necessary condition, not an exclusion of unrestricted cycles. Random-like words have g_h = O(log n) at every shift and are untouched, so both universal goals remain OPEN.

**Controls.** `python3 -I PYTHON/rhin_localization_threshold.py` (SHA-256 20524c99e85538e71bfb7217c33d873fd3d56e9eb372e1744a656cb064fa97c9, stdlib, about 1 min) prints TOTAL 8027 FAIL 0. It checks:
- R1: the derived bound on log2 D against exact D at the largest admissible u for all n<=4000. The minimum slack is 30.4 bits, so the premise is not contradicted in that range.
- R2 and R3: the arc step and a direct single-shift exclusion on random words at n=601, 1009 and 2003, with k = k_max = 1, 2 and 5.
- R4: the threshold table.
- A negative control (k=200 at n=1009), where the arc step forces nothing.

## Attribution and a d-sensitive all-shift mismatch bound (Claude, 2026-12-23)

**Prior art.** The mechanism behind Lemma A is classical. If w agrees with its rotation by h on a run of g positions starting at i, then the two cycle elements x_i and x_(i+h) have the same parity vector of length g. They are therefore congruent mod 2^g, and since they are distinct, 2^g <= |x_i - x_(i+h)| < M. This gives g_h < log2 M directly, slightly sharper than the Lemma A route.

The same "repeated integer blocks limit repetition" mechanism drives two held works:
- Armstrong's project note "Inverse continued fractions force rotation mismatch growth" (read §1 and the claim block). It bounds continued-fraction cost through mismatch counts s(h), with a factor H_s that is exponential in s.
- murmuration_collatz & Solomon, rStation 216v1, "Effective denominator growth for two-interval Collatz rotation codings" (read §1). It proves q > 2^(n/1643-11)/n^16 for words with a coprime shift differing in at most four bits.

Both readings are PARTIAL. Corollaries B and B' apply the mechanism to a different family: mismatches confined to 2k+1 clusters, with k growing like n/log n. Neither work is claimed to be superseded, and no novelty is claimed for the mechanism.

**All-shift bound.** If every agreement run at shift h is at most G, then s(h) >= n/(G+1). Under premise R, every shift of a nontrivial positive integer cycle word therefore has

    s(h) >= n / (14.3 log2 n + 1.585 d + 11.28).

The 218v3 floor min(M(h), L(n)) is about log n and holds for every word. This bound is of order n/log n for words of bounded discrepancy and becomes trivial once d is a positive fraction of n. The two are complementary, and neither bounds d. This sharpens the obstruction recorded in "Discrepancy test: stopped": the open case is exactly the cycle words of large discrepancy, or with many mismatches at every shift.

## Bounded discrepancy is not excluded by localization (Claude, 2026-12-23)

Question. The previous section leaves "large discrepancy, or many mismatches at every shift" open. Does the all-shift agreement-run criterion at least exclude every cycle word of bounded discrepancy? Answer: no. The criterion is a non-periodicity condition, and discrepancy does not control it.

**Proposition (BARRIER).** Let n >= 170, let u be any integer with n/2 <= u < n log_3 2, and let c be the lower Christoffel word of slope u/n. There is a word w with u ones, cyclic discrepancy d < 2, which is primitive and satisfies

    g_h < 6 log2 n + 12   for every 0 < h < n.

Hence w passes the premise-R test g_h <= 14.3 log2 n + 1.585 d + 10.28 at every shift, and Lemma A together with any lower bound of the form D >= 2^n n^(-kappa) with kappa >= 5 cannot exclude it once n is large enough to absorb the additive constants. Such words have about (n-u)/2, i.e. about 0.18n, transpositions, far beyond the k <= n/(29 log2 n) range of Corollary B'.

Proof.
1. Since u/n < 0.631, ones outnumber zeros by a margin and every zero of c is isolated, and every 3 consecutive positions contain a zero. So each zero position i >= 1 has c_(i-1)c_i = 10, and these pairs are disjoint.
2. For each such i flip an independent fair coin X_i; if X_i = 1 swap the pair to 01. Write S(i) for the number of ones in w_0..w_(i-1). The swap lowers S(i) by 1 and changes no other prefix count. For c, e(i) = S(i) - iu/n lies in (-1,0], so for w it lies in (-2,0] and d < 2. Set X_i = 0 for all other i.
3. Fix h and a window I of L+1 consecutive positions, with L+1 < n/2. Agreement w_j = w_(j+h) on L consecutive j is equivalent to F(i) = S(i+h) - S(i) being constant on I. Now F(i) = F_c(i) + X_i - X_(i+h), and F_c takes two consecutive integer values. So the constant C has at most 4 possible values.
4. Fix C. Each eligible i in I gives one equation X_i - X_(i+h) = C - F_c(i) with its own variable X_i. The graph with edges {i, i+h} has maximum degree 2. A cycle would need k >= 2 points of a coset of the order-k subgroup inside I, whose span n - n/k >= n/2 exceeds L. So the graph is a union of paths. On a path component with V vertices and E edge equations, the solutions number at most 2 if there are no unary equations and at most 1 otherwise, and the number of equations is at most V. In either case the probability is at most 2^(-#equations). Components are independent, so the probability is at most 2^(-N), where N >= floor((L+1)/3) counts the eligible positions in I.
5. A union bound over n-1 shifts, n starts and 4 values of C gives a probability at most 4 n^2 2^(-floor((L+1)/3)). This is below 1/2 once floor((L+1)/3) >= 2 log2 n + 3, for example at L = ceil(6 log2 n) + 11. With n >= 170 this L satisfies L+1 < n/2, and the shift h = n/p of a p-periodic word would have g_h = n, so w is also primitive. ∎

**Controls.** `python3 -I PYTHON/bounded_discrepancy_short_runs.py` (SHA-256 fb1f716c3f578a64896ba083af0158d32faab3cf8add0de7be00828fc09fb152, stdlib, under 1 s) prints TOTAL 49 FAIL 0. It builds explicit words with a fixed splitmix64 stream at n = 601, 1009 (two seeds), 2003 (two seeds) and 4001, with u the largest admissible exponent. In each case:
- slope is preserved and d = 1.368 to 1.369 exactly (n*d integer);
- the maximum g_h over all shifts is 30, 38, 33, 36, 41 and 58, against 6 log2 n + 12 = 67 to 84 and the premise-R bound 144 to 184;
- B mod D is nonzero, so these are not cycle words; the barrier is about the criterion, not about actual cycles.
Negative controls: the Christoffel word itself has g_h = n - 2 at h = u^(-1) mod n, above the premise-R bound, and a periodic word has g_h = n.

`RUST/bounded_discrepancy_short_runs.rs` (SHA-256 d51206cef5e56e8939cac393f60cca2ae69e7bf4dd64c4ec48d63cf3634c0cfe, std only) rebuilds the same words, computes u by exact big-integer comparison, the exact n*d, and every g_h by a direct byte scan rather than bit masks. Local rustc 1.97.0 prints the same u, n*d, maximum g_h and argmax h for all six cases and `CASES 6 FAIL 0`.

**Consequence.** Neither size localization (Lemma A, Corollary C) nor premise R separates bounded-discrepancy words from random-like ones. The open case of the cycle branch is not "d a positive fraction of n": it contains words with d < 2. Corollary C shows these would have log2(M/m) <= 1.585 d + 1 < 4.2, so the missing ingredient is an arithmetic use of D | B(w) beyond the size of rotation differences, for instance one that bounds m in terms of n for cycles with nearly constant height. This is a statement about the criterion only. Both universal goals remain OPEN. Assessment: L 0.8, P 0.1, G 0.6, V 0.6.

## Scale pinning for bounded discrepancy: the upper-bound-on-m test is blocked (Claude, 2026-12-23)

Test. For cycles of bounded discrepancy d, use D | B(w) arithmetically to bound m above in terms of n.

**Proposition (pinning with the Lambda term; corrected 2026-12-27, E99).** Let Lambda = n ln 2 - u ln 3 and K = 3^d e^{2 Lambda}. Every positive cycle of the real maps x -> (3x+1)/2, x -> x/2 with parity word w satisfies

    u ln(1 + 1/(3M)) <= Lambda <= u/(3m),
    log2(M/m) <= d log2 3 + 2 Lambda/ln 2,    i.e.    M/m <= K,

so 1/(3(e^{Lambda/u} - 1) K) <= m <= u/(3 Lambda). Proof: the product identity 2^n/3^u = prod over odd elements of (1 + 1/(3x)) gives the first display. For the ratio put S(i) = sum_{j<i} w_j and E_i = sum_{j<i, w_j=1} log2(1 + 1/(3x_j)); one step gives log2 x_(i+1) - log2 x_i = w_i log2 3 - 1 + w_i log2(1 + 1/(3x_i)), so log2 x_i = log2 x_0 + log2 3 (S(i) - i u/n) + E_i - i Lambda/(n ln 2) with 0 <= E_i <= Lambda/ln 2. The first deviation has range at most d log2 3 and the second at most 2 Lambda/ln 2. ∎

The earlier form M/m <= 2*3^d (2026-12-23, credited to Corollary C as integer-free) is false on rational real-map cycles: w = 0001 has the positive cycle (8, 4, 2, 1)/13, d = 3/4, M/m = 8 > 2*3^(3/4) = 4.559014..., and 56,318 of the 112,892 admissible words of length n <= 16 violate it (E99; PYTHON/pinning_scope_check.py). On integer cycles E49 gives m > 2^71, hence Lambda/ln 2 <= u/(3*2^71*ln 2) and 2 Lambda/ln 2 <= 1 for every u <= 3*2^71 ln 2/2 (about 2.4549e21); the +1 form holds only in that range, and the line 'E49 gives 3^u >= 2^(n-1)' needs u <= 3*2^71 ln 2 (about 4.9099e21). The corrected inequality is q-free and also holds on the small 3x+q integer cycles.

Consequences.
1. m is pinned to the scale u/(3 Lambda) within a factor K. With E49 (m > 2^71) a bounded-discrepancy cycle needs Lambda < u/(3*2^71), the classical Eliahou-type condition, which holds for every cycle.
2. Integer-free upper bounds on m depend only on Lambda, and the rational cycle points B(rot_j w)/D of every word satisfy them. Any upper bound on m that comes only from the size of Lambda, of rotation differences or of agreement runs therefore cannot separate integer cycles from rational ones. A contradiction needs an integer-only lower bound on m.
3. Integer-only facts in hand are weak:
   - x >= 1 and distinctness give m >= 2(u-1)/(K-1) with the corrected K = 3^d e^{2 Lambda} (K <= 2*3^d for an integer cycle in the E49 range), hence Lambda <= (K-1)u/(6(u-1)). This is non-vacuous only for d < 1.214 when K is bounded by 2*3^d (K < 1 + 6 ln 3).
   - Window distinctness is the all-shift agreement bound, which the barrier words of the previous section pass.
   - The mod-3 restriction removes a constant factor.
4. Under premise R, every cycle has m <= u/(3 Lambda) = O(n^14.3). An integer-only lower bound m >= C K n^(14.3+epsilon) for bounded-d cycles would therefore exclude them for large n. No such bound is known outside computation. Barina's 2^71 is a constant, not a function of n.

Heuristic only, not a proof: the words of length n=2003 with u=1263 whose scaled prefix deviation n S(i) - iu stays in (-2n, 0] number about 2^(0.648 n), and about 2^(0.802 n) for (-3n, 0]. That is 2^705 and 2^396 below D. If B(w) mod D behaved like a random residue, bounded-discrepancy cycles would be absent with an exponential margin. Turning this into a theorem needs an equidistribution or exponential-sum bound for B(w) mod (2^n - 3^u) over these rotation-coded families. The bound must be strong enough to beat the family size, roughly a saving of D^(0.65) for d<2, which is beyond any known digit-problem technique. This is the precise remaining obligation for the bounded-discrepancy cycle case.

**Controls.** `python3 -I PYTHON/bounded_discrepancy_scale_pinning.py` (SHA-256 41371e73986938b7406019fc88300bbd65167e4743112204b46a6b6ec539f10a, stdlib, under 1 s) prints TOTAL 202 FAIL 0.
- S1: the rational cycle points of the n = 601, 1009, 2003 barrier words are non-integral, positive, and satisfy the pinning with log2 m ≈ 7.6–8.6 and log2(M/m) = 2.17.
- S2: positive control on 45 primitive positive cycles of 3x+q, with q <= 31 and starts <= 3000, using the q-analogue u ln(1+q/(3M)) <= Lambda <= qu/(3m).
- S3: the distinctness range d < 1.214.
- H1: the exact band counts.

Verdict: the test fails at a specific point. Upper bounds on m for bounded-d cycles are integer-blind, and the missing ingredient is an integer-only lower bound on m superpolynomial in n, or equivalently a cancellation estimate for B(w) mod D over bounded-discrepancy families. Stop this test. It reopens only with such an estimate, even a finite-n one, that is not satisfied by rational points. Both universal goals remain OPEN. Assessment: L 0.8, P 0.1, G 0.5, V 0.6. Correction 2026-12-27: the comparison factor is K = 3^d e^{2 Lambda} (E99); the upper bound m <= u/(3 Lambda) and this verdict are unchanged.

## 2026-12-27 — pinning scope gate: counterexample w = 0001 (E99)

Pre-registered gate PINNING-SCOPE (work/collatz_x_wave2_20261227/PREREGISTRATION.md) tested the displayed ratio clause M/m <= 2*3^d for every rational real-map cycle. It is REFUTED. The smallest counterexample is w = 0001: cycle (8, 4, 2, 1)/13, d = 3/4, M/m = 8 > 2*3^(3/4) = 4.559014..., and log2(M/m) = 3 > d log2 3 + 1 = 2.188722.... The corrected inequality log2(M/m) <= d log2 3 + 2 Lambda/ln 2 is proved in the proposition above and holds on the whole census. On integer cycles the old +1 form is recovered from E49 only for u <= 3*2^71 ln 2/2 (about 2.4549e21), and the line 'E49 gives 3^u >= 2^(n-1)' needs u <= 3*2^71 ln 2 (about 4.9099e21).

`python3 -I PYTHON/pinning_scope_check.py` (standard library, about 6 s; `--self-test` about 1 s; SHA-256 32c4d2411711458e4f92923dfbe708939d84a2225e3f693346a8f9e8a432edd2): E1 the 0001 witness and its four rotations; E2/E3 exhaustive exact census of all words with u >= 1 and 2^n > 3^u for n <= 16 (112,892 words: 56,318 old-bound violations, 26,202 of them with d < 2, 56,153 primitive; 0 corrected-bound failures; largest observed (log2(M/m) - d log2 3)/(Lambda/ln 2) is 0.9375 at 0^15 1); E4 the integer-scope constants; E5 the q-control (44 small primitive 3x+q cycles: 5 violate the unweakened old clause, e.g. q=11 (1,7,16,8,4,2) and q=13 (1,8,4,2); 0 violate the corrected one); E6 negative controls. Receipt `EVIDENCE/pinning_scope_2026-12-27.txt`; see `BARRIERS/E99.md`. Finite controls only; cycle and divergence obligations stay OPEN.

## Corollary B'': k=3 without Ellison or Rhin (Claude, 2026-12-31)

Claim (CONDITIONAL on LMN 1995 as quoted below): a primitive Christoffel conjugate (gcd(u,n)=1) with k<=3 disjoint adjacent transpositions of unequal letters is not the parity word of a nontrivial positive integer cycle, for all n. The proof is that of Corollary B with the Ellison step replaced by an exact test.

Exact test. D = 2^n - 3^u > 27 s 2^s with s = floor(2kn/(2k+1)) + 3. D is smallest at u_max = floor(n log_3 2); u_max - 1 gives D >= (2/3) 2^n. So it suffices to test u_max, and u_max - 1 when gcd(u_max,n) > 1. With d = frac(n log_3 2), D >= (2/3) d 2^n.
1. n <= 299: exhaustive Rust, k<=3 (`near_christoffel_exhaustive 299 30 3`): 4,208,162,704 words, hits=3, all the trivial n=2 cycle. Independent Python checks match every Rust per-n XOR row (word count and 64-bit fold) for n=2..299: the oracle for n<=60, and `PYTHON/near_christoffel_k3_range_check.py` for n=61..149 and n=150..299 (150/150 rows exact at n=150..299, 4,080,505,639 words, 0 hits; receipt EVIDENCE/near_christoffel_k3_range_150_299_2027-01-01.txt). The Rust binary takes an optional 4th argument NMIN (default 2) to run a subrange.
2. 300 <= n <= 300000: the exact test, in 65536-bit fixed point (conservative), fails only for n <= 149 at k=3 (k=1: 46, k=2: 78). No Diophantine input. Self-check against big integers at n<=500, k=1..8, with a mutant that must differ.
3. n > 300000: LMN (1995) Cor. 2, as quoted in arXiv 2611.29740 Thm B.8 (original NOT held, [UNVERIFIED]): log|Lambda| >= -24.34 M^2 h1 h2 with h1=1, h2=ln 3, D=1, M = max(ln b' + 0.14, 21, 1/2), b' = n/ln 3 + u <= 1.5413 n. The test holds with margin 25818 bits at n=300001 and its derivative stays positive.

Comparison, last failing n (k=1,2,3): Ellison 69, 275, none; Rhin premise R 425, 770, 1135; LMN alone 51111, 85190, 119266. Ellison k=3 fails for every n (6/7 > 0.8557). LMN's flat constant e^(-11792) is far weaker than R at n~10^3, so the exact range, not LMN, does the work below 300000; R is not needed. The same pipeline removes Ellison from k=1,2.

Unverified: the LMN constants (secondary source; original not held), Rhin's 13.3 (held only as an image scan, not yet read against it; Rhin 1987 gives nu(1,log2,log3) <= 7.616, an asymptotic exponent without a usable constant). Gouillon (2006, JTNB 18) has a smaller two-log constant; its statement was not read, so it is not used.

Scope. This closes one thin family. k>=4 would need enumeration up to n=176 (k=4), 233, 241, ...; not done. Bounded-discrepancy words with many defects are untouched (see the BARRIER above). `python3 -I PYTHON/near_christoffel_k3_cutoff.py 300000`; receipt EVIDENCE/near_christoffel_k3_2026-12-31.txt. Both universal goals stay OPEN.
