# E113 — Independent exact recheck of arXiv:1608.03600v9 (Pratiher, 17 Dec 2026)

Status: **COMPUTATIONAL** independent check (2027-01-02, base `aad0eba7`). Source read as the public arXiv HTML v9 (`https://arxiv.org/html/1608.03600v9`, CC BY 4.0); no author code or repository was used. Exact finite results only; no proof audit and no Collatz progress. Both universal obligations remain OPEN.

## Checks performed

All scripts are stdlib-only Python 3 with exact integers/Fractions; receipts in `EVIDENCE/pratiher_2026_verification_2027-01-02.txt`.

1. **Theorem 4.1 (exact Markov property).** For `P_k` sending `r` to `r/2` or `(3r+1)/2` mod `3^k` with probability 1/2 each and `M_k = 2P_k`, enumerate `n = 1..2^j 3^k` and tally `(T^0(n),...,T^j(n)) mod 3^k`. For `(k,j)` in `(1,1..3), (2,1..3), (3,1..2)` every observed pattern count equals the product of the corresponding `M_k` entries (worst difference 0 over all 8 cases; e.g. k=2, j=3: 72 residues, 62 patterns). PASS.
2. **Proposition 4.2 (stationary law).** Exact Fraction Gaussian solver: k=1 gives `pi_1 = (0, 1/3, 2/3)` on residues `(0,1,2)`; k=2 gives `(pi(8), pi(2), pi(4), pi(1), pi(5), pi(7)) = (22, 16, 11, 8, 4, 2)/63`, matching eq. (8), with zero mass on multiples of 3. The recursion (7) (summed exactly over `g`, period `2*3^(k-1)`) produces a stationary law with sum 1 supported on units for k=2,3,4. PASS.
3. **Theorem 5.1 (spectrum).** Bareiss integer determinants at `y = 0..3^k` verify `det(yI - M_k) = (y-2) prod_{i<k} (y^(2*3^i) - 1)` for k=1,2,3 (n = 3, 9, 27); after `y = 2x` this is `det(xI - P_k) = (x-1) prod_{i<k} (x^(2*3^i) - 4^(-3^i))`, so every nontrivial eigenvalue has modulus 1/2 for k<=3. PASS.
4. **Theorem 6.2 and Table 5 (terminal forms).** Under shortcut `T`, `tau(n)` = first power of 2 reached; form = `tau(n) mod 9`. Exact counts for `N = 10^4, 10^5, 10^6` match Table 5 exactly: `Freq_a = 0.97390, 0.97478, 0.976082`, `Freq_c = 0.02400, 0.02490, 0.023875`, `(|b|,|d|,|e|,|f|) = (2,3,14,2), (3,3,23,3), (3,4,33,3)`. The `N_e` count formula of Theorem 6.2(ii) equals the observed `|e|` at all three N (14, 23, 33); every last odd term satisfies `3q+1 = 4^k` with `q = k mod 3` (0 failures); branch shares at `10^6` are q=5: 93.7711%, q=85: 2.3737%, q=341: 3.7911% (paper Table 6 at 4e9: 93.77%, 2.38%, 3.80%). PASS.

## Not checked

Mixing-time lower bounds and collision constants `c_k` (Thm 5.6, Cor 5.9); Winkler atoms and `qx+1` analogues (Sections 4.1, 8); octave law theorems (Section 7); Krasikov-Lagarias certificates (Thm 7.6). Statements were taken from the arXiv HTML; no proof of any theorem is audited here, and the paper's own Section 9 says residue/density methods cannot by themselves prove the conjecture.

## Verdict

The finite exact claims checked above reproduce with no discrepancy. This is an independent computational check of a preprint, not a new route and not evidence for either global obligation; no strategy-map entry is opened.
