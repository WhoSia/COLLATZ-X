# Offset-one reduction of the pair absorption input

2026-12-24, Claude. Status: the lemma is PROVED (unrefereed derivation, elementary); the corollaries are CONDITIONAL on external absorption results for the single offset D=1. Both global obligations (divergence, nontrivial cycles) remain OPEN. Nothing here shows that any integer reaches 1.

## Placement (STRATEGY_MAP entry filters)

1. Line: density / almost all. Its known limit is that a density statement leaves an exceptional set that can hold a divergent orbit or a cycle.
2. Escape: none. This note lowers the premise of an existing conditional result (GROWING_ODD_MODULUS §1–2) from the uniform-in-D bound S to statements about D=1 only. It is a refinement of the line and is scored as one.
3. Model test: the lemma uses only that balanced merging is an equivalence relation and a residue predicate, so it holds verbatim for 3x−1 and 3x+q. That is consistent, because the conclusion is an equidistribution of invariant labels across residue classes, not convergence. The argument uses nothing specific to 3x+1 beyond its external input, so it cannot settle the conjecture.
4. Prior work: Leen's bound already carries the much better factor 1+log(1+|D|) (Quantitative Synchronization, Theorem 1.5; Exact Rates, Theorem 2.11). The union bound below is elementary and is recorded as an import-level observation, not a new result. Said Duran (Zenodo 10.5281/zenodo.23003524, v1, 2026-09-27; Lean sources 10.5281/zenodo.23003500) proves qualitative absorption at D=1 in Lean.

## Setting

T is the shortcut map. For h>=1 write x ~_h y when T^h(x)=T^h(y) and the first h terms of x and y contain the same number of odd terms. Merging is absorbing: once equal values and equal counts occur at some time t<=h they persist, so "balanced-merged by time h" is exactly x ~_h y. Let F_h(d) be the set of residues n mod 2^h with n not ~_h n+d, and f_h(d)=|F_h(d)|/2^h, as in GROWING_ODD_MODULUS_SYNCHRONIZATION.md §1. It is a residue predicate: replacing n by n+2^h shifts both endpoints by 3^j, where j is the common or separate odd count, so equality of counts and of endpoints is unchanged.

## Lemma (offset-one union bound)

For every h>=1 and every integer d, f_h(d) <= |d| f_h(1).

Proof. ~_h is an equivalence relation. Let d>0. If n is not ~_h n+d then, by transitivity along n, n+1, ..., n+d, some i<d has n+i not ~_h n+i+1, that is, n+i lies in F_h(1). So F_h(d) is contained in the union of the translates F_h(1)−i for 0<=i<d, each of size |F_h(1)|. For d<0, the pair (n, n+d) is the pair (m, m+|d|) with m=n+d, so F_h(d)=F_h(|d|)+d and f_h(d)=f_h(|d|). For d=0 both sides vanish.

## Corollary 1 (fixed modulus; premise D1-qualitative)

Premise D1-qualitative: f_h(1) -> 0 as h -> infinity. This is Said Duran, Theorem 3.1 (`MartasGao.martas`): his chain started at (0,1) is driven by the base parity, and by his Proposition 2.2 (`TejonasGao.transporte`) the residues fused at time t number 2^t P(sigma<=t), so P(sigma>h)=f_h(1). The author reports a Lean 4.32.2 / Mathlib 905b95818eb3 build with axioms propext, Classical.choice and Quot.sound and a leanchecker replay. That build was not reproduced here.

Insert the lemma into the total variation bound of GROWING_ODD_MODULUS §1. With g=gcd(q,2^h):
(1/q) sum_{d<q} min(1, g f_h(d)) <= g (q−1)/2 · f_h(1).
For fixed q (odd or even, so g<=q is bounded), fixed relative width delta>0, fixed R0 and h=floor(log2(X)/2), every label invariant under C above R0 satisfies
sup_b TV(empirical label on I∩(b mod q), empirical label on I) -> 0 as X -> infinity, for I=[X, X+floor(delta X)).
Uniformity holds over b and over all such labels. No density of the label is assumed.

## Corollary 2 (slowly growing modulus; premise D1-rate)

Premise D1-rate: f_h(1) <= A h^(−1/2) for an absolute A. This is the D=1 case of Leen's Theorem 1.5. The Gao note (Leen, *Gao's Dyadic Density-One Coalescence Conjecture*, October 2026, §4) says its square-root tail is kernel-checked as `Collatz.ShortcutPair.square_root_tail`, in a development that is not public. The same note's exact asymptotic 1−d_k ~ beta k^(−1/2) cites Exact Rates, Theorem A, which was not read here.

Under D1-rate, TV <= A' g q (log X)^(−1/2) + O_delta(q X^(−1/2)). Hence odd q = o(sqrt(log X)) suffices. Uniform S allows q <= exp((log X)^beta) for every beta<1. The offset-one premise buys a weaker hypothesis at the cost of range. The power-modulus statement of §2 (q <= X^epsilon, relative density >= d_A/2) still needs uniform S, and the density corollary still needs D and P.

## Finite checks

`python3 PYTHON/d1_union_check.py` (Python 3, standard library, about 2 s; source SHA-256 316a300c668d498bd2320a0c5d37d7ffdb5a8c89e9377ea771ab852ece79c831):

- integer orbits from X+r, X=7·2^40, against the pair kernel: exact equality of failure counts for h<=12 and d in {1,2,3,5,8,13,−1,−4,27}, 108 cases. The union bound holds in each case.
- kernel union bound for 1<=|d|<=64, h<=20: no violation. The ratio f_h(d)/(|d| f_h(1)) peaks at 1 only at |d|=1; for d=27, f_20(27)/f_20(1)=1.58 against the bound 27.
- negative control: a sign flip in the s>0 odd-odd kernel row is detected by the integer count in 13 of 18 cases.
- f_h(1) = 0.8125, 0.6797, 0.6396, 0.6149, 0.5979 at h = 4, 8, 12, 16, 20. Said Duran reports 1−a(32)/2^32 ≈ 0.564. Slow decay; no rate is inferred.

These are finite controls of the definitions and of the kernel; the lemma is the transitivity argument above.

## Relation to PAIR_KERNEL_LEAN

Said Duran's Lemma 2.1 (`TejonasGao.canon_paso`) already proves in Lean that his transition table is exact for counted pairs. He uses a canonical anchor, so offsets at level 0 are kept nonnegative and his row (1,c), c odd, b=1 reads (0,|c−1|/2). LEAN/PairKernel.lean proves the same exactness for the signed, base-tracking form used by Leen and by PYTHON/pair_absorption_check.py, in core Lean 4.19.0. It is an independent re-proof of a published formal lemma, not a new result.

## Scores and next test

L=0.9, P=0.1, G=0.5, V=0.6 (formative, not probabilities). Next: build Said Duran's archived Lean project, if it can be obtained lawfully, to turn D1-qualitative from an author-reported result into a locally replayed kernel receipt. Then check that `MartasGao.martas` states P(sigma>h) -> 0 for the chain that the residue transport uses. Neither step touches the two OPEN obligations.
