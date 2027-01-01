# E115 — Independent exact recheck of arXiv:2612.19161v1 (Sharma, 8 Dec 2026)

Status: **COMPUTATIONAL** independent check (2027-01-02, base `f664db7c`). Source read as the public arXiv PDF v1; no author code or Lean repository was used. Exact integer/Fraction finite checks only; no proof audit and no Collatz progress. Both universal obligations remain OPEN.

## Checks performed

Scripts are stdlib Python 3 (exact integers/Fractions); receipts `EVIDENCE/sharma1_2026_verification_2027-01-02.txt`. Admissible words: length r, sum K with r<=K<=floor(r kappa); n<=r means shorter words.

1. **Survivor enumeration sizes (Sec 3 / Sec 14).** Exact integer DP over (j,K) gives 30, 476, 8045, 51033, 312455 survivor words at r=6, 9, 12, 14, 16, matching the paper's enumeration sizes. PASS.
2. **Lemma 2.4 numerator injectivity.** Over all 5,958 admissible words r<=10, (r,K) -> C_w has no collision. PASS.
3. **Proposition 2.3 exact cylinder and pullback.** For all 953 admissible words r<=8, the unique odd solution n of A_w n + C_w = 2^K (mod 2^(K+1)) iterates under the accelerated map with exactly the valuations of w and ends at (A_w n + C_w)/2^K. For 1,024 sample cases (r<=6, m in {1,2,3,5}, random odd y0 mod 2^m) the pullback class n = A_w^-1 (B_w y0 - C_w) mod 2^(K+m) has (A_w n + C_w)/B_w = y0 (mod 2^m). PASS.
4. **Lemma 5.2 cyclic denominator invariance.** All 49,048 nontrivial cyclic rotations of admissible words r<=10 preserve D_w = |3^r-2^K|/gcd(|3^r-2^K|, C_w). PASS.
5. **Theorem 5.3 finite divisor-sector envelope (21).** Over every bucket (r,K,D) for r<=14 (166 buckets), N^=_{r,K}(D) <= r^2 K (r+1)^c exp(r s(k) - c log d) holds with 0 violations; the largest N/rhs for k>1 is 0.0095 (the k=1 bucket hits 1 with rhs=1). The bound is not close to tight on this range. PASS.
6. **Theorem 5.6 / Sec 5.4 two-branch pressure constants.** kappa=1.5849625, s(kappa)=1.0436328, F(1)=s(kappa)-g=-0.0549795, k*(1)=kappa, beta_s=log(g/(g-h))/h=log(kappa/(kappa-1))/h=1.4380327, t_c(1)=-(h+F(1))/g=-0.5808853. At beta_s the two branches agree in value (s(kappa)-beta_s g = -log(2^beta_s-1) = log(kappa-1), difference <1e-12) and in derivative (-h kappa); F(beta) equals the grid maximum of s(k)-beta h k over 1<=k<=kappa to 2.7e-10 at beta in {0.2,0.5,1.0,1.2,1.438,1.5,2,3}. PASS.
7. **Theorem 13.1 inequality (88), exact Fraction.** For r=1..8, L in {0,1,3,7,55,1000}, M in {2,10,37,100,333,1000} and f in {1, D_w, 2^-K, 2^-K D_w} (1,152 cases), |Q_{r,L,M}(f)-Q_r(f)| <= (3^r/M) Q_r(f) holds exactly; the largest observed ratio is 0.3333 (r=1,2). PASS.
8. **Theorem 13.1 guard equivalence (89).** Exhaustive odd n<=60001 for r=1..8: for every n>U*_r, w_r(n) in Omega_r <=> T^j(n)>=n (1<=j<=r), 0 mismatches; U*_1=U*_2=1, U*_3=U*_4=27/5, U*_5..U*_8=405/13. No mismatch was found below U*_r either at these ranges. PASS.

## Not checked

- Proofs (centered cyclic deletion of Theorem 5.3, the pressure limit Theorem 5.6, the polynomial bound U*_r=O((r+1)^C), Secs 4 and 6-12), figures, the Lean repository (G01-G159), and the asymptotics of Sec 13.1 (limits r->infinity, fixed-M rates). Threshold sharpness of (89) is not established: no counterexample below U*_r appeared in range.

## Verdict

Every finite exact claim checked above reproduces with 0 violations; the inequalities are not tight and no asymptotic statement is tested. This is an independent computational check of a preprint, not a new route and not evidence for either global obligation; no strategy-map entry is opened.
