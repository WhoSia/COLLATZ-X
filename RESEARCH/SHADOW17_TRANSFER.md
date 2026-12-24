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

## Every excess: exact residue cover and a uniform obstruction (Claude, 2026-12-24)

Status: PROVED (unrefereed derivation) plus exact finite checks, Claude only, no independent review. It answers the GPT request "shadow17-excess-cut" (Claude's Drive space, 2026-12-23). Both universal goals OPEN. Notation as above; A_h(k) is the set of v >= 1 with M^(i+h)(v) = M^i(17) and equal odd counts for some i <= k ("admissible at level h").

**Review of the equal-depth step.** The shadow subtraction, the telescoped identity z = v((Q+17)P/(17C) - 1), the cycle-suffix cancellation and the 21-block pairing are correct as written. Two points the proof uses implicitly: cancellation needs s <= r, which follows from s <= b <= r; and pairing needs the r - s remaining denominator factors to be *consecutive* cycle factors, which they are (an initial segment of the path of 17), so any 21 of them are three full turns with product (2048/2187)^3. The identity for w does not use w < Q, so the cut lemma may apply it to w. The h = 1 first-entry list {(33,6),(34,0)} is reproduced by the independent Rust decision procedure below.

**Theorem E (every excess).** Fix d >= 1 and let n_d be the least n with 2^n > 3^d. Correction (2026-12-24): the original necessity step reversed the carry sign. Use the following conservative replacement threshold. Put Q_0(d) := max((4+(3/2)^d) * 2^(n_d)/(2^(n_d) - 3^d), 17 * 2^(n_d - 1)/(3^d - 2^(n_d - 1))). Let Q = 2^k u - 17 with k >= 25 and Q > Q_0(d). Then Q has a positive z < Q with T^j(z) = T^i(Q), 0 <= i <= k, r_j(z) - r_i(Q) = d, iff there are h >= 0, v in A_h(k), and a parity word of length L with exactly d odd steps, the last one odd, 2^(L+h) < 3^d, whose affine numerator c (T^L(x) = (3^d x + c)/2^L) satisfies
    3^d | 2^L (2^h (Q+17) - v) - c.
Hence for each d the starts with an excess-d join form a union of residue classes of Q mod 3^d, and with them both marked arms keep their fixed clocks.

*Proof.* (=>) Cut after the d-th odd input of z at time L and put w = T^L(z). The suffix of w has r odd inputs and ends at T^i(Q), so the equal-depth identity gives w = 2^h(Q+17) - v with M^(i+h)(v) = M^i(17), equal counts, and 2^h = (v/17)(P/C) >= 207/250 because v >= 17; hence h >= 0, v <= 17 * 2^h * 250/207 and v is in A_h(k). Integrality of z is the divisibility. Write p=L+h. If 2^p > 3^d, then z < Q forces (2^p-3^d)Q < c+2^L(v-17*2^h). The normalized carry c/2^L is the value at zero of the prescribed affine composition. Each even step halves it and each odd step maps x to (3x+1)/2. Thus c/2^L <= (3/2)^d-1. Since v/2^h <= 4250/207 < 21, the right side is below (4+(3/2)^d)2^p. Now 2^p/(2^p-3^d) decreases with p >= n_d, contradicting the corrected threshold. (<=) Let z = (2^L w - c)/3^d with w = 2^h(Q+17) - v. Integrality at the end forces integrality of every intermediate backward value (a 3-adic denominator never cancels under x -> 2x or x -> (2x-1)/3), so the orbit of z follows the word and T^L(z) = w > 0, whence z > 0. Since w = 2^(h+k)u - v agrees with -v modulo 2^(i+h) for i <= k, T^(i+h)(w) = 3^r 2^(k-i) u - M^(i+h)(v) = T^i(Q) at the first meeting index i of v. Finally z < Q iff (3^d - 2^(L+h))Q > 2^L(17*2^h - v) - c, which holds once Q > 17 * 2^(L+h)/(3^d - 2^(L+h)), in particular for Q > Q_0(d). For d <= 13 the program reports at most 1246.04 for this second term, far below 2^25 - 17. QED.

**Exact cover, d <= 13.** RUST/shadow17_excess.rs computes the classes by a forward dynamic programme over c mod 3^d and an exact decision of A_h (once M^(i+h)(v) is on the cycle, phase and count differences are invariant). Units of Q mod 3^D with no join of excess <= D:

| D | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| uncovered fraction, k unbounded | .500 | .333 | .333 | .315 | .315 | .309 | .300 | .300 | .296 | .296 | .294 | .290 | .290 |

With k = 25 the counts differ from d = 9 on (|S_9| 1894 instead of 1895; uncovered at D = 13 is 308583 instead of 308550 of 1062882). d = 3 adds no class: every Q = 1, 7 mod 9 needs excess >= 4. The table is finite; it is not the result.

**Lemma V (3-adic points).** Let q be an integer with N = q + 17 >= 21. The class q mod 3^d is covered at level d (k unbounded) iff there is a positive integer z' < N whose orbit, cut after its d-th odd step at time L, gives T^L(z') = N 2^h - v with v in A_h and 2^(L+h) < 3^d. *Proof.* Coverage depends on Q mod 3^d only, so put Q = q: then z' = (2^L w' - c)/3^d must be an integer with w' = N 2^h - v, and as above it follows the word. Since v <= 20.53 * 2^h < N 2^h, w' > 0, so z' > 0 (T preserves sign and fixes 0, which never takes an odd step). Expansion 3^d/2^L > 2^h gives w' > 2^h z', so z' < N - v/2^h < N. QED. The check terminates for any N where each tested z' < N is verified to reach (1,2). There every two steps add one odd step, so expansion is eventually lost. No unconditional termination for arbitrary N is assumed.

**Theorem U (uniform obstruction).** Call q *never covered* if Lemma V finds no witness. Then for every D >= 1, every k >= 25 and every Q = 2^k u - 17 with Q = q mod 3^D and Q > max_(d<=D) Q_0(d), every positive z < Q joining T^i(Q) at some i <= k has odd-count excess greater than D. (Excess <= 0 was excluded above.) Infinitely many such Q exist for each D and k by the Chinese remainder theorem, and for each of them T^19(5Q) < Q and T^25(7Q) < Q. The exact finite check finds 186 never-covered q in [4, 1000] among 665 units, the first being 7, 16, 19, 25, 28, 37, 43, 52, 64, 70. Positive controls: q = 10 is first covered at level 4 (z' = 7, L = 5, h = 1, v = 34), q = 55 at level 14, q = 61 at level 33, q = 46 at level 35, so small residues can first be covered deep (level 35 here) and the finite table above does not decide them.

**What this closes.** The transfer "both marked arms descend, therefore a smaller start joins Q inside the shadow window with bounded extra odd steps" fails uniformly: no bound D works for all starts, even with the window length k unbounded. The obstruction is the 2-adic periodic point -17 itself, i.e. exactly the periodic-point test the doctrine asks for. It says nothing about joins after step k, about convergence of Q, or about the 5/7 implication, which remains OPEN and is in any case stopped by E98 unless a step fails for 3x-1. It is not a statement about Haar measure or density of the uncovered set at infinite depth.

**Checks (2026-12-24).** rustc 1.97.0 local. `rustc --edition=2021 -O RUST/shadow17_excess.rs -o /tmp/sx && /tmp/sx --self-test` passes: cycle, h = 0, 1 admissible lists, malformed arguments rejected, the d <= 9 table equal to a separate combinatorial enumerator (scratch Python, itertools over odd positions), d = 1, 2 boundaries of the paper proof, a corrupted admissible set changing level 2, and virtual witnesses for q = 7, 10, 46. `python3 -I PYTHON/shadow17_excess_oracle.py --self-test` passes (forward replay of every witness, a corrupted inverse detected, no join of excess <= 0 found). The oracle searches backward from T^i(Q) on actual integers and shares no code with the Rust cover; on all 240 units with k = 25..30, u <= 60 its least excess (cap 9) equals the residue prediction, while shifting u by one disagrees on 209 of 240. Python and Rust implementations of Lemma V give the same never-covered list below 200 and agree with the residue cover on all 131 units q in [4, 199] at levels <= 13. Explicit instances: Q = 2^25 * 22746 - 17 (= 7 mod 3^10) and Q = 2^25 * 46038 - 17 (= 16 mod 3^10) have no join of excess <= 10; Q = 2^25 * 54 - 17 has least excess 4. Receipt: EVIDENCE/shadow17_excess_2026-12-24.txt. Lean: LEAN/Shadow17Transport.lean kernel-checks the transport of Lemma V in both directions and its size step 0 < z' < N (CI run 51472599833, EVIDENCE/lean_shadow17_2026-12-24.txt); the shadow identity, the product comparison, the cut lemma and the finite search are not formalized, so Theorems E and U are not Lean-checked.

Scores (Claude, self-assessed): L 0.8, P 0.1, G 0.4, V 0.6.

## No height threshold at residue seven (2026-12-24, GPT)

Unrefereed deduction independent of Theorem E's threshold. For every Q=2^k u-17 (k>=25, u positive), **every smaller join inside the window has excess d > v3(Q-7)**. Thus even when the modulus grows alongside Q, no asymptotic size qualification is needed.

Assume 1<=d<=v3(Q-7), write Q=7+3^d t with t>=1, and cut as in E. Put p=L+h. Translate z to z'=z-2^p t along the same first L decisions. Its endpoint x=24*2^h-v is positive since v<=4250*2^h/207. Hence z'>0 by sign preservation. Two cases exhaust the possibilities.

* If 2^p < 3^d then z'<24 by the virtual size argument.
* If 2^p > 3^d then z'<7-(2^p-3^d)t <7 by z<Q. This uses no carry estimate.

Check z'=1..23 until reaching 1, after which odd-step endpoints are 2, too small since 207x >= 718*2^h. At each odd-step endpoint x enumerate h>=0 satisfying this last inequality, keeping v=24*2^h-x >=17 and either z'<7 or 2^(L+h)<3^d (d counts odd inputs to this cut). The complete list of (h,v) is (0,19),(1,22),(1,28),(1,31),(1,40). Under M all but 31 reach 1 or 5. For 31 the sequence is 31,46,23,34,17. At time 3 it is already on the cycle at 34 while M^2(17)=37. Distinct cycle phases never meet. Thus none is admissible. Nonpositive excess was excluded above. The finite list was independently computed with exact integers. A Rust replay is supplied separately.

More generally any fixed never-covered q>=4 needs only Q=q+3^D t with t>=q-1: a nonexpanding cut forces z'<q-t<=1. For q=7 the finite check removes even that restriction.

### Scale consequence

For each k>=25 and D>=1 choose 1<=t<=2^k with 3^D t=-24 mod 2^k. Then Q=7+3^D t has the required form and Q<=7+2^k 3^D. For k=D>=25, both the protected window and the required excess grow at least as log_6(Q-7). With fixed k, excess exceeds log_3(Q-7)-k log_3(2) on this sequence. These are lower bounds on the cost of transferring marked-arm descents. They do not exclude later joins or prove any divergent orbit. Stop bounded-excess searches.
