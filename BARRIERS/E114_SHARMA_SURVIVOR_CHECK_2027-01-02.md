# E114 — Independent exact recheck of arXiv:2612.47507v1 (Sharma, 30 Dec 2026)

Status: **COMPUTATIONAL** independent check (2027-01-02, base `f664db7c`). Source read as the public arXiv PDF v1; no author code or Lean repository was used. Exact finite results and a double-precision horizon-12000 replay only; no proof audit and no Collatz progress. Both universal obligations remain OPEN.

## Checks performed

Scripts are stdlib Python 3 with exact integers/Fractions (numpy only in the horizon recursion); receipts `EVIDENCE/sharma2_2026_verification_2027-01-02.txt`.

1. **Example 3.6 / Sec 7.1 (exact).** Forward DP over survivor words reproduces Z_r(1,0) for r=0..8 as 1, 1/2, 3/8, 1/4, 13/64, 19/128, 1/8, 113/1024, 367/4096 and Z_12=427/8192=0.0521240234375; survivor counts are 30, 476, 8045 at r=6,9,12. PASS.
2. **Recursion (12).** With P(H_j>0)=P(Bin(floor(j*kappa),1/2)>=j), the exact Fraction recursion reproduces the DP Z_r identically for every r<=24 (stronger than the paper's double-precision r<=12000 comparison). PASS.
3. **Prop 4.1 tilt.** theta*=log2(kappa/(kappa-1))-1=0.4380327 (printed 0.43803), 2^(1+theta*)=kappa/(kappa-1), rho=(kappa-1)e^(theta*g)=e^(s(kappa)-g)=0.9465046, sigma^2=g(g-h)=0.445449, lambda0=beta_s=1.4380327, s(kappa)=1.0436328, F(1)=-0.0549795. PASS.
4. **Worked example n=7 (Sec 10.1).** Heights H_j=0.4055, 0.8109, 0.5232, -0.4576, -2.1316 (sigma_c(7)=4); C_j=1,5,19,73,347; (243*7+347)/2048=1; G=1805, d=1, D=1805; U*_4=max{1,6/7,27/5,108/47}=27/5. PASS.
5. **Prop 8.1 identity.** For all 12,447 survivor words r<=12, hK_r-log D_w and -H_r-log(1-e^-H_r)+log d_w agree (max |diff| 2.3e-14; the identity is exact algebra). PASS.
6. **Lemma 10.1 / Remark 10.4 (exact).** Rational U*_r to r=3000 equals the printed 3-significant-digit values at r=50,100,200,300,500,1000,3000: 1.19e3, 3.33e3, 1.28e4, 2.71e4, 9.97e4, 3.31e5, 1.17e6; largest r with e^(r/A)<=U*_r is 121,160,176,255 for A=15,18.2,20,25. PASS.
7. **Sec 7.1 horizon-12000 replay (double DP, independent code).** q_r=r^(3/2)rho^(-r)Z_r = 10.0373, 10.1888, 10.3771, 10.4866 at r=500,1000,2000,4000 (Table 2: 10.04,10.19,10.38,10.49). Relative differences q(r+665) vs q(r) at r=600,1000,2000,5000,11000 = 2.363e-2, 1.095e-2, 3.449e-3, 6.390e-4, 1.254e-4 (printed 2.4e-2,1.1e-2,3.5e-3,6.4e-4,1.3e-4; r=2000 differs in the second digit). The ten-bin theta_r-profile over 6000<=r<12000 reproduces the printed list 10.752,10.721,10.723,10.668,10.584,10.541,10.614,10.567,10.511,10.441 exactly. PASS.
8. **Recursion (14) to r=12000.** With p_j=rho^(-j)P(H_j>0) from a lgamma-based binomial tail, r b_r=sum_j p_j b_(r-j) agrees with rho^(-r)Z_r from the DP up to max relative error 1.2e-11 at r=9605 (paper reports 4.4e-13; our lgamma subtraction carries about 1e-11). b_r<=1 throughout. PASS.
9. **Prop 9.3 selection rule and Table 6 (exact modular DP).** Exact counts over (K, C mod m) give the printed Table 6 values at r=100,101,102,103,200,201 for m=5,7,17,49 (e.g. m=5: 0.0511, 0.0519, 0.0435, 0.0509, 0.0541, 0.0452; m=49: 0.0003,0,0.0028,0,0.0025,0). All odd-r zeros for m=7,17,49 are exact zeros, and 3^r is not in <2>_m for every odd r<=2000. Partial sums sum_{m<=100} Lambda(m)P(m|d_w)=0.256, 0.155, 0.307, 0.157 at the four printed columns r=100,101,200,201 (our r=102,103 values 0.284, 0.157 are not printed). PASS.

## Not checked

- Integer sieve Table 4 and records Table 5 (M=2^34 sweep), Figure 4 Phi(u) evaluation with b_m and tail, Table 3 conditioned moments / Bessel-3, Table 7 Monte Carlo; the Lean repository collatz-paper2-lean; no proof (Theorems 3.5, 5.1, 5.4, 6.3, 8.2, 10.3) is audited. Conjecture 9.5 remains a conjecture.
- The U*_r guard was not shown sharp: exhaustive checks r<=8, odd n<=60001 (and odd n<=U*_r for r<=40) found no n where w_r(n) in Omega_r differs from T^j(n)>=n.

## Verdict

Every finite exact or printed numerical claim checked above reproduces; the only mismatch is the second digit of one printed relative difference (3.4e-3 vs 3.5e-3). This is an independent computational check of a preprint, not a new route and not evidence for either global obligation; no strategy-map entry is opened.
