# All-depth endpoint obstruction for high-floor common returns

2026-12-16. Both universal obligations OPEN. Builds on FOUR_ARM_COMMON_INVERSE and rStation 343/v1 §3. The new result concerns three arms 1,5,7 (hence also four arms), common time and equal odd count, and a specified high floor. It is a computer-assisted mathematical derivation, not Lean-checked or independently referee-audited.

## Precise scope

Let T(x)=(3x+1)/2 for odd x and x/2 for even x. A common return of a positive odd unit q at shortcut time t>=1 has odd unit endpoint y=T^t(q), T^t(5q)=5y, T^t(7q)=7y, and all three odd counts equal r. Unit means coprime to three. The base valuation word has r positive exponents summing to t, and the first r-1 cumulative clocks 0<s_1<...<s_(r-1)<t determine its carry B=3^(r-1)+sum_{j=1}^{r-1}3^(r-1-j)2^s_j. The endpoint equations require carries B,5B,7B. We seek a nonincreasing inverse step q<=y with all base odd inputs >=M=1000; this includes a possible smaller witness of the fivefold-sevenfold implication.

**Result.** There is a measurable subset of the 3-adic units with normalized unit-Haar mass greater than 3/8 whose members cannot belong to any endpoint cylinder of a common-return word capable of such a high-floor nonincreasing inverse step. The word depth and clock are unrestricted. In particular no finite collection of these endpoint cylinders covers every positive odd unit. This is NOT a claim that the complement contains a positive integer, has positive natural density, or rules out general asynchronous coalescence. A dense countable set can lie in an open set of small Haar measure.

## Short words: exhaustive, independent algorithms

For t<=24, every candidate forward slope 3^r/2^t>=1 is excluded. CPP/expanding_common_carries.cpp enumerates all 2^24-1 proper-clock subsets across t=1..24 and checks the 2,227,952 with 3^r>=2^t. Recursively subtract 3^(r-1), extract the exact 2-adic valuation of the positive even remainder, divide by that power of two, and decrease r; a legal carry ends at 1 and has proper clock <t. This uniquely decodes every possible prefix; no numerical trajectory assumption. None of the candidate base carries admits both 5B and 7B at the same r,t. All arithmetic fits uint64: with r<=t<=24 the carry is at most 3^r*2^(t-r), so even 7B is below 2^64.

An independent forward program CPP/contracting_common_returns.cpp enumerated all 16,777,216 odd residues modulo 2^25 and checked first returns through 24 for three and four arms. No first return had 3^r>2^t. In either enumeration endpoint parity is accounted for. In particular equality of slopes is impossible for positive t,r. The Python certificate verifies the 177 pairs with 3^r<2^t satisfy (3001)^r<2^t*1000^r throughout 1<=r<=t<=24.

Indeed along a positive base path,
y/q=(3^r/2^t)*product_{odd inputs x}(1+1/(3x)).
For x>=M, y>=q implies (3+1/M)^r>=2^t. Thus even a nonexpanding forward slope cannot permit high-floor growth through 24. No eligible short common return exists.

## Long words: a finite certificate for an infinite tail

For each word w of length r and total t, the condition q=(2^t*y-B)/3^r is a 3-adic unit is two residue classes modulo 3^(r+1), both lying in the unit group since B is a unit modulo 3. Their mass among unit Haar is 3^(-r). Ignore the restrictions from the other arms for an upper bound, and count all binom(t-1,r-1) compositions. By countable subadditivity the union of long candidate endpoint cylinders has mass at most

  S=sum_{t>=25} sum_{1<=r<=t, 3001^r>=2^t*1000^r} binom(t-1,r-1)*3^(-r).

The exact finite part t=25..256 is about 0.584305248304. For the tail observe 3001^5 < 2^8*1000^5, hence the summation condition implies r>5t/8. Put u=(11/9)^8>1 and b=(1+u/3)/(11/9)^5<1. Multiply each summand by u^(r-5t/8)>=1, then extend the r-sum to every 1<=r<=t. The binomial sum is exactly (u/(3+u))*b^t. The remaining tail t>=257 is bounded by (u/(3+u))*b^257/(1-b), about 0.040147745232. Python Fraction verifies the combined rational upper bound is strictly below 5/8, without floating-point comparisons. This proves the claimed mass bound. No 2/3-adic independence and no limit swap between Haar and natural density are used.

Every finite subfamily has a nonempty clopen complement, hence a unit residue cylinder containing arbitrarily large positive odd integers. This is an actual obstruction to universal finite residue covers based solely on these decreasing high-floor common inverses. For the full countable union one cannot conclude that a positive odd integer lies outside. Nor does the result forbid paths dipping below M, different clocks/counts, or non-proportional intermediate joins. Stop optimizing the tail bound; the next proof attempt must use a genuinely different arithmetic mechanism.

## Execution receipts

Executed locally 2026-12-16 using g++ -O3 -std=c++17 -Wall -Wextra -Werror and python -I. Sources read back from GitHub matched the exact executed source blob hashes.
- CPP/contracting_common_returns.cpp: Git blob 4de2396a73ecd2d1f0e0711cdfc5e463bf90c55a, SHA256 6545549c2837abc8486caef69440d7bde875c8fa9999f8d541c7ae3422f138c2.
- CPP/expanding_common_carries.cpp: Git blob 718d0626c99cb15badf52fdd05cbb1e30be737d0, SHA256 c899970787e6098b7ebea5f355f0af18a5cf541c00d4ea8a52cffe52f753358b.
- PYTHON/common_endpoint_tail.py: Git blob c232205fe4dd1d4708b0e86a687037b72819e008, SHA256 35f9c1a241e14127414ba483a42ef465b8d947a38d5a2447469fa93012c040b0. Output: short margins=177; finite=0.584305248304; tail=0.040147745232; total=0.624452993536; PASS: union bound < 5/8, complement > 3/8 (unit Haar only).

External context: rStation discussion post 178 (15 Dec 2026) reports joint odd-count diffusion for non-3-smooth affine arms; indexed excerpt only, not a dependency of this result. The primary 343 cover remains unreplayed by this project. No new publication priority assertion.
