# Two-run transport, 3-adic cancellation and a finite-horizon obstruction

2026-12-07. Elementary paper proofs; not a proof of Collatz. Extends MIXED_LADDER.md specifically on its b=1 branch. No novelty claim.

## 1. Two-run transport

Assume the previous minimum rank m=rho(z)=8z-1=2^h*u-1, h=v2(z)+3>=3, z=2 mod3, u odd and 3 does not divide u. Set X=3^h*u-1 and assume v2(X)=1. Then v=X/2 is odd, j=v2(v+1)>=1, w=(v+1)/2^j, and Y=3^j*w-1 is the endpoint of the second odd run. For 0<=e<=v2(Y), y=Y/2^e. Exact transport:
    2^(j+1+e)*(y+1)=3^(h+j)*u+C(j,e),
    C(j,e)=3^j+2^(j+1)*(2^e-1).
The identity follows from 3^h*u+1=2^(j+1)*w and 2^e*y=3^j*w-1.
Let k=v3(y+1). If v3(C)<h+j, k=v3(C); if v3(C)>=h+j the starting unit u can matter, and no equality is asserted. For e>=1 odd, k=0. For e>=2 even, writing r=1+v3(e), LTE gives k=min(j,r) if j!=r, as min(j,r)<h+j. When j=r, cancellation can increase the valuation.

Let p=2^k*(y+1)/3^k-1. It is positive and its k odd shortcut steps give y, even if y is even. Since a least nonconvergent m has no smaller positive ancestor anywhere in its coalescence component, p>=m is necessary. Thus
    2^(j+1+e)*3^k*2^h*u <= 2^k*(3^(h+j)*u+C(j,e)).
No logarithmic approximation needed. This is a necessary condition only.

## 2. Cancellation matters

j=2,e=6 gives C=513=27*19, k=3 (rather than 2), for h>=3. With h=12,u=823,z=421376, m=3371007, first odd run length 12, first halving length 1, second odd run length 2 and second halving length 6, y=7688249. Two inverse odd steps give 3416999>m; three give 2277999<m, hence m cannot be the least nonconvergent integer. This statement does not assert that the starting value is a counterexample.

Exact independent local enumeration (not a new Python repository module): among 100000 admissible z<=300000, 50000 have b=1. Their second odd/even block has 16381 direct descents below rho(z); among the remaining 33619, the full second-run inverse ladder yields another 2509 smaller ancestors. For example z=110,h=4,j=2,d=2,m=879,y=1253,p=835. These are finite candidate exclusions only. They do not measure proof progress or natural density.

## 3. A genuine finite-horizon limitation

For any L>=1 choose a positive t with 2*8^(L+1)*t-9=54 mod81 (possible by CRT, since 8 is a unit modulo81), sufficiently large that u=(2*8^(L+1)*t-9)/27>0. Then u is odd, u=2 mod3, m=8u-1, and v0=(27u-1)/2=8^(L+1)*t-5. Initial odd run length h=3, halving length one. Define G(x)=(9x+5)/8, on x=3 mod8. For i=0,...,L,
    vi+5=9^i*8^(L+1-i)*t.
All vi are positive odd, vi=3 mod8 and vi=1 mod3. Thus each of the next L blocks consists of exactly two odd shortcuts and exactly one even shortcut, and vi+1>vi. Also v0>m. The maximal inverse odd run at the unhalved endpoint recovers the block start (the odd-run unit is prime to 3); at the singly halved endpoint the valuation v3(vi+1+1)=0. This also holds for the initial h=3 block. Consequently every maximal single-run inverse ladder on these L+1 blocks stays >=m. Every actual positive finite ancestor is NOT claimed to stay >=m. This excludes a uniform fixed-number extension of this specific local ladder as a universal proof strategy.

The same fixed positive v0 cannot realize G forever: G^L(v0)+5=(9/8)^L*(v0+5) integral forces 8^L to divide v0+5 for all L, impossible unless v0=-5. The family of initial integers changes with L; no divergent positive orbit was constructed. An attack on unbounded nonperiodic successive blocks must genuinely exploit the fixed integer, rather than simply enumerate finite patterns.

## 4. Formalization and verification

Previous MixedLadder proof CI run 47646743098 passed both jobs. Lean job 146073336600 logs show Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, SHA256 e61454c4221dd48baf87aece59731b30ca8f7c7c4e3be959a488e85babc16dff for the old MixedLadder.lean; all eight audited declarations use only propext, Quot.sound and/or Classical.choice, no sorryAx. Rust job 146073336429 passed existing replay (not a new Rust proof). https://github.com/WhoSia/COLLATZ-X/actions/runs/47646743098

Added twoRunTransport, twoRunPath, twoRunRank, doubleOddBlock and repeatedDoubleOdd to the same Lean module at ac7ff13bfe7ecf06354375cc6844cee43e2893b4. No intentional sorry or new axiom. Run 47670228906 was in progress at query time; do not count these five as checked before the actual result. The LTE specialization, CRT family construction and minimal rank theorem remain paper proofs. No engine expansion, no new Python module.

## 5. Decision

A second-run extension produces genuine additional inverse shortening, but a uniform finite block horizon is obstructed. Do not spend the next round on larger samples or more local fixed-horizon sieves. Pursue fixed-source cross-run rigidity and independent number-theoretic approaches; formalize the remaining connection to the least counterexample when useful. The generalized Collatz undecidability boundary from MIXED_LADDER.md remains in force, not an independence claim for the original map. Both universal obligations OPEN. No new literature cited; canonical missing-literature TXT not modified.
