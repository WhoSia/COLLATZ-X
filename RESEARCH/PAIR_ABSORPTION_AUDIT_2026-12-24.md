# Pair absorption bound: hand audit and finite replay (2026-12-24, Claude)

Source read: Leen, *Quantitative Synchronization of Collatz Trajectories* (October 2026), Sections 2–4 for the audit, Sections 5–8 for reading only. Its Theorem 1.5 states a uniform pair absorption bound of the same form as external input S in GROWING_ODD_MODULUS_SYNCHRONIZATION.md, which cites a different paper (Exact Rates, Theorem 2.11). The two statements and proofs were not compared line by line.

## Statement audited

With τ the first time two shortcut orbits with offset D merge with equal odd-step counts, under Haar measure on the base:
P(τ > h) ≤ min(1, A · sqrt((1 + log(1 + |D|)) / h)), A absolute and not explicit.

## Reading result

No gap was found in Sections 2–4 by one reader. Steps checked:

1. The six-row kernel for (s, D), with other = 3^s · base + D, including the base swap at s = 0.
2. Drift: W = r^s |D/3^s|^α with α small enough that κ = (2^-α + (3/2)^α)/2 < 1, and r in (0,1) solving (2^-α r + (3/2)^α / r)/2 = 1.
3. Segment length: from an even offset at level j the expected wait, including the first odd-offset step, is at most v2(3^j − 1) + 2.
4. Half-line Green function bound G_s(j) = 2 min(s, j) and the resulting moment bound.
5. Boundary words 01, 11, 001, 101 and the geometric killed-moment recursion.
6. Exit-time and Laplace estimate O(s · sqrt(λ)), the recovery decomposition, and the final assembly with burn-in O(1 + log(1 + |D|)).

## Finite replay

`python3 PYTHON/pair_absorption_check.py` (Python 3, standard library, about 20 s):

- kernel against real orbits: 1,200,000 steps, no mismatch;
- boundary words: 20,000 odd offsets in [−20001, 20001], no failure;
- segment bound: j ≤ 16, offsets in [−200, 200]; the largest excess over v2(3^j−1)+2 is at floating-point zero, so the bound is attained;
- exact S_h(D) = P(τ > h) for h ≤ 30: for example S_30(1) = 0.5689, S_30(27) = 0.8969, S_30(1000) = 0.9863.

sqrt(h) · S_h(1) is 1.92, 2.46, 2.87, 3.12 at h = 8, 16, 24, 30 and still increasing. Horizons this small neither confirm nor contradict the h^(-1/2) rate or any value of A.

## Not checked

- No Lean or other kernel check of the bound; the paper's Lean files were not built.
- External results used in Sections 5–7 (Korec, Tao, Matomäki–Radziwiłł) were not re-proved.
- The minimum law in Section 8 depends on a companion paper that was not read.
- No independent second reader.

So input S stays OPEN in the frontier. Both global Collatz obligations remain OPEN.

## Next test

Compare the Exact Rates proof of its Theorem 2.11 with this argument. If they are the same argument, formalize the kernel and the drift inequality in Lean 4 as the first reusable piece.
