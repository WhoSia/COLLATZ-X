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

- Along the cycle, log2(M/m) <= d log2 3 + 1.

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
