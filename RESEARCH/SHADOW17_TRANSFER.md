# A simultaneous marked-arm descent with no shallower competitor

Status: PROVED (unrefereed derivation). No external analytic premises. Motivated by 343v1 and the negative-cycle exit method in FIRST_DEEPER_EXIT_COMPETITOR.md. This tests transfer to an ordinary smaller relative. It makes no assertion that any start fails. Both universal goals OPEN.

Let T be the shortcut, r_i(x) the count of odd inputs in i steps. Take k>=25, u>=1 integral and Q=2^k u-17. One may restrict to units by excluding one class of u mod 3.

1. T^19(5Q)=5*3^8*(Q+17)/2^19-1 < Q and T^25(7Q)=7*3^13*(Q+17)/2^25-5 < Q.
2. For every 0<=i<=k and every j>=0, if T^j(z)=T^i(Q) with positive integer z<Q, then r_j(z)>r_i(Q). In particular Q does not descend in this window. The window can be arbitrarily long while both arm clocks stay fixed.

## Proof

Put M(v)=-T(-v), using the same parity formula on signed inputs. M has cycle
17,25,37,55,82,41,61,91,136,68,34.
Two inputs congruent modulo 2^k use the same first k parity decisions. Tracking -85 and -119 for 19 and 25 steps gives the two formulas (terminal magnitudes 1 and 5, odd counts 8 and 13). For Q, set y=M^i(17), r=r_i(Q). Then
    T^i(Q) = 3^r 2^(k-i) u - y.

Assume a meeting with b=r_j(z)<=r. Subtract 2^(j+k-i) 3^(r-b) u from z. The new start is congruent modulo 2^j, so the same j steps end at -y. It must be negative, say -v, and M^j(v)=y. This is where both positive-integer divisibility and the depth restriction enter.

Let P be the product of (1-1/(3x)) over odd inputs on the magnitude path from v to y, and C the corresponding product on the cycle segment from 17 to y. Telescoping M gives y=v 3^b P/2^j=17 3^r C/2^i. Hence
    z = v ((Q+17) P/(17 C) - 1).

Cancel the common final cycle segment **in odd inputs**. More precisely, the odd inputs after the first entry of v into the cycle form the final s odd factors in C: the cycle has a unique predecessor within itself and s<=b<=r. This includes entry at an even state. The remaining numerator consists of l=b-s distinct off-cycle odd factors, since any earlier repetition would prevent entry. The remaining denominator has r-s>=l cycle factors.

If v lies on the cycle then P/C>=1 and v>=17, so z>=Q. Otherwise v>=21. Indeed 1..20 except 17 reach the 1 or 5 cycles under M, by direct iteration. Every off-cycle input obeys the same lower bound. For any block of at most 21 distinct off-cycle odd inputs the product is >=207/250. Take the smallest 21 possible odd magnitudes (21 through 71 excluding cycle members). The sum of ceilings of 10^6/(3x) is 171438. The product is at least 1 minus the sum of losses, hence >=0.828562. Each 21 consecutive odd cycle factors have product (2048/2187)^3 < 207/250 by three full turns. Pair full blocks of 21 in the two remaining products, and bound the residual numerator below by 207/250 and the residual denominator above by 1. So P/C>=207/250. For Q>=1000,
    z >= 21 ((Q+17) (207/250)/17 - 1) > Q.
This proves the assertion for arbitrary j, including zero.

## Boundary and next experiment

At Q=2^25*3^7-17=73383542767, z=2^36-17=68719476719 is smaller and T^11(z)=Q. Here b-r=7. In fact if 3^7 divides u the same previous period works for all k>=25. The smaller ancestor need not be a unit when 3^8 divides u. For a unit endpoint z this particular construction works when 3^7 exactly divides u. Do not promote the unrestricted z result into a unit-rank induction without checking this distinction.

For excess d=b-r>0, the would-be signed start is z-2^(j+k-i)u/3^d. Its denominator in lowest terms is exactly 3^max(0,d-v3(u)). If this is 1 and d>0, it is still an integer shadow, but the cycle suffix cancellation can now exceed the available r factors. If 3 does not divide u the very first deeper competitor necessarily uses a fractional shadow. Test that case by imposing the exact endpoint congruence, not by extending the same-depth search. No proof of the 5/7 implication follows. The obstruction concerns a specified transfer strategy only.

## Verification

LEAN/Shadow17.lean contains draft arithmetic lemmas only. RUST/shadow17.rs checks constants only. Neither toolchain was present locally. PYTHON/shadow17_reference.py uses stdlib Fraction and signed T for independent arithmetic checks. Run python -I PYTHON/shadow17_reference.py with assertions enabled. It passed 1332 unit cases k=25..89 and u=1..31 after filtering, and the excess-seven control. No finite test verifies the general meeting claim.
