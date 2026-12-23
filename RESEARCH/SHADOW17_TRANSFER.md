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

## Cutting at the excess odd count

A sharper result avoids rational shadows entirely. For Q=1 or 7 mod 9, **every** smaller join at any i<=k needs at least three extra odd inputs. For unrestricted positive z this is the exact set of unit classes surviving excess at most two.

Suppose b=r+d with d=1 or 2. Cut the z path immediately after its d-th odd input, at time L, and write w=T^L(z). Then w=2 mod 3 and w+1 <= (3/2)^d Q since z+1<=Q. The suffix has exactly r odd inputs. Apply the preceding equal-depth comparison to w. For h=j-L-i one gets
    w+v=2^h(Q+17),   2^h=(v/17)P/C,   v>=17,   P/C>=207/250.
In particular h>=0 since 2^h>1/2. Also v<21*2^h, so w>2^h(Q-4). Hence h=0 for d=1 and h<=1 for d=2. At h=0, w>=Q forces v<=17, giving w=Q. For d=1 the forward slope is 3/2^L and L>=2 would give w< Q (one additive term 1/2 at the last step), so z=(2Q-1)/3. Conversely this works for Q=2 mod 3 at i=0.

It remains to consider Q=1 mod 3 and d=2. Then h=0 is impossible by w=2 mod 3. For h=1, v is in [17,41]. Compare M^(i+1)(v) with M^i(17) and their odd counts. At the first entry p of v into the cycle compare at i=max(0,p-1). A different phase persists by injectivity on the cycle, and an odd-count difference at equal phase persists too. A repeat before entry excludes a match. The exact 25-input first-entry check in PYTHON/shadow17_reference.py gives only (v,first i)=(33,6),(34,0). Thus w=2Q+1 or 2Q, respectively. The first is divisible by three and impossible here. For w=2Q, L>=3 would give w <= 9z/8+5/4 < 2Q (the last odd step contributes 1/2 and the previous one at most 3/4). Hence L=2 and z=(8Q-5)/9, requiring Q=4 mod 9. Conversely for this class z is odd, T(z)=(4Q-1)/3 is odd, and T^2(z)=2Q maps to Q in one more step. No unit condition on z is needed for exclusion.

Choose u=9 instead, any k>=25. Then Q=1 mod 9. Both marked arms still descend on the fixed clocks while the entire interval i<=k needs excess at least three.

The general cut gives 2^h < (3/2)^d Q/(Q-4). The next question is whether the admissible entry phases at unbounded h force a contradiction for an actual integer, rather than a longer finite catalogue. The finite first-entry check is unrefereed and awaits Rust replay.
