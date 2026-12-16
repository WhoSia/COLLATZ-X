# Four-arm common inverse transport

2026-12-16. Both universal obligations OPEN. REUSES the three-arm carry construction of rStation 343/v1 §3 (12 Dec; indexed section excerpt, original download unavailable). EXTENDS the common construction to the multiplier 35. No novelty claim pending full source access. The following exact integer identities do not depend on the paper's separate affine-cover equivalence theorem.

Let S(x)=(3x+1)/2^v2(3x+1) for positive odd x; L(x) is any label constant on ordinary Collatz components (in particular R(x), the reach-one indicator). Use m in M={1,5,7,35}. For a length-four valuation word with proper prefix (a,b,c), its carry is
B(w)=27+9*2^a+3*2^(a+b)+2^(a+b+c).
For m=1,5,7,35 respectively, proper prefixes are (1,1,2),(1,5,1),(2,4,2),(5,1,5), with exact carries 73,365,511,2555=73*m. The largest proper clock is 11.

For any positive odd unit y (3 does not divide y) and total valuation A>=12 satisfying 81 | (2^A*y-73), put P_A(y)=(2^A*y-73)/81. This is a positive odd integer, greater than 2*y. For each m append the positive exponent A minus the corresponding proper clock. The identity 2^A*m*y=81*m*P_A(y)+73*m is exactly the four-step carry identity. Starting from odd m*y, inverse each exponent from last to first. Reducing the carry identity modulo 3 proves the first reversed numerator is divisible by 3, and dividing by 3 recovers the shorter carry identity; repeat. Each integral reverse value is positive odd, so all exponents are exact, not merely divisibility lower bounds. Consequently S^4(m*P_A(y))=m*y for all four m.

Thus the entire vector (L(y),L(5y),L(7y),L(35y)) is preserved. In particular the signed square R(y)-R(5y)-R(7y)+R(35y) is preserved, not merely a subset of its coordinates. No convergence or monotonicity assumption. For any fixed s>=1 and ternary residue r, 2 is primitive modulo 3^(4+s); choose A by 2^A*y=73+81*r mod3^(4+s), a unit right side. Arbitrarily large choices give P_A(y)=r mod3^s and 81*P_A(y)=-73 mod2^k for any fixed k with A>=k. This is an actual common inverse path; the full original paper's priority and coverage remain unaudited.
