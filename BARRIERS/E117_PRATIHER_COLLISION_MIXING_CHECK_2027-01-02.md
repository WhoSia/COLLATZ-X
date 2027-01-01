# E117 — Residual Section 5 checks of arXiv:1608.03600v9 (Pratiher, v9)

Status: **COMPUTATIONAL** independent check (2027-01-02, base `f664db7c`), following E113. Covers the items E113 left as "not checked": collision constants c_k, s_k, and the mixing-time lower bound / Table 3. Source is the public arXiv PDF v9; no author code used. Finite k<=5 only; no proof audit and no Collatz progress. Both universal obligations remain OPEN.

## Checks performed

Script `PYTHON/pratiher_collision_mixing_check.py` reuses `PYTHON/pratiher_automaton_exact.py`; receipts `EVIDENCE/pratiher_collision_mixing_2027-01-02.txt`.

1. **Exact stationary laws pi_k, k=1..5.** pi_1=(0,1/3,2/3) by the exact solver; pi_k for k=2..5 by the paper recursion (7) in exact Fractions, each verified to satisfy pi_k P_k = pi_k and sum pi_k = 1 exactly (states 9, 27, 81, 243). PASS.
2. **Collision constants (Theorem 5.6(i), Table 4).** Exact c_k = 3^k sum_x pi_k(x)^2 gives c_1=5/3, c_2=15/7, c_3=2.604432, c_4=3.068646, c_5=3.534161, matching Table 4 to all printed digits; s_k=c_k-c_{k-1} matches 0.66667, 0.47619, 0.46157, 0.46421, 0.46551; the alternative exact form s_k=3^k sum_y sum_{lifts x}(pi_k(x)-pi_{k-1}(y)/3)^2 equals c_k-c_{k-1} and is >=0 for k=2..5; (1/k) log2 c_k = 0.7370, 0.5498, 0.4603, 0.4044, 0.3643 and 2^k pi_k(-1) = 1.3333, 1.3968, 1.4212, 1.4358, 1.4456 match Table 4. PASS.
3. **Submultiplicativity (Theorem 5.6(ii)).** c_{a+b} <= c_a c_b holds exactly for all 10 pairs with a+b<=5 (e.g. c_3<=c_1 c_2: 2.604432 <= 3.571429). PASS.
4. **Corollary 5.9 constants.** (a) log2(9/5)=0.847997 (printed 0.8480); (b) with exact c_5, log2 3 - (1/5) log2 c_5 = 1.220689 (printed "at least 1.2206"; the printed value truncates the 4th decimal); (c) from the printed bound c_16<=8.6850: lower bound 1.390055 (printed 1.3900) and gamma<=1.144651 (printed 1.1447). PASS.
5. **Mixing lower bound and Table 3 (Theorem 5.3).** For k=1..5 (all 3^k states), float matrix powers give the same first crossing times of d_k(t) through 1/2, 1/4, 0.05 as Table 3: (1,2,5), (3,4,5), (4,5,8), (6,7,9), (7,8,11); the coupling column (first t with P(Bin(t,1/2)<k)<=1/4) is 2, 5, 7, 10, 12 as printed; and d_k(t) >= 1 - sqrt(2^t c_k 3^-k) holds for all t<=25. PASS.

## Not checked

- Tables 3 rows k>=6, Table 4 rows k>=6 (c_k there is computer-assisted to 10^-23 in the paper), Conjecture 5.4 (cutoff), Conjecture 5.7 (s_k -> sigma), Theorem 5.8 proof, and all earlier E113 scopes (Markov counts, spectrum, terminal forms). No proof is audited.

## Verdict

All exact k<=5 collision values, the submultiplicativity instances, the Corollary 5.9 explicit constants and the Table 3 k<=5 entries reproduce with no discrepancy; two printed constants (1.2206, 1.3900) are truncations rather than roundings. This is an independent computational check of a preprint, not a new route and not evidence for either global obligation; no strategy-map entry is opened.
