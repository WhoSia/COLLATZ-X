# A fresh search for the fivefold–sevenfold cover

Source of the method: [The fivefold–sevenfold criterion for Collatz convergence, rStation 343v1](https://rstation.ai/problems/collatz/papers/343/v1), §§1–2, held main text. This search uses its rules and generates its own partition. No supplement tables were loaded. The original leaf counts are separate claims.

## Soundness

Use the shortcut T and reach-one label R. If a positive integer fails, some positive unit (3 does not divide it) fails: remove powers of two and take one odd shortcut. The least failing unit n is odd and 3 mod 4 since otherwise halving or two shortcuts descend (1 already succeeds). The program tests all starts below 1000, with a step cap that fails closed.

At an eligible rank progression N(k)=n+kh for k>=0, a state A=(x,s) means x+ks. Throughout, x,s are positive, x is a unit and 3 divides s. Each step with even increment uses a fixed parity and preserves the invariant. Each inverse I_e tests 9|s and 2^e x=1 mod 3, divides the affine numerator by three and requires a unit result. Its odd positive output returns in e shortcuts. Thus these edges preserve the label in either direction. The predicate below tests x<n and s<=h, so every lift descends. Multiplication by 5 or 7 preserves the unit invariant but carries no label inference on its own.

For each rank, down proves a smaller ordinary relative by a forward prefix and an optional I_1 tail. The mutually recursive extend and pairtest search for an ordinary relative q, then certify both arms by down or certify one by down and the other recursively. Only when both succeed is the elementary implication used. It applies also to even q by common halving. Induction on the remaining links proves soundness, since the remaining inverse budget decreases within each search and the forward prefix consumes binary precision. A successful path requires at most four implications. Failure of a search budget proves nothing about a trajectory.

The roots enumerate [1000,1000+64*243) at 3 mod 4 excluding multiples of three. Each split replaces (n,h) with (n+ih,rh) for every i=0,...,r-1, r=2 or 3. Euclidean division of k proves disjoint exhaustiveness. The finest modulus is 2^14*3^12=8707129344, so the successful leaf mass in finest classes must equal 1451188224, with zero failures. Inspect the exit code as well as stdout.

### Arithmetic safety

On each path the total cofactor inverse clock is at most max(20+8,13+3*8,12+2*8)=37. Multipliers are odd, each forward step consumes one bit of increment and each inverse restores e bits. Thus at most 51 forward steps can occur before a terminal inverse-only tail. For both x+1 and s, a forward step costs a factor at most 3/2, inverse e at most 2^e, each multiplier at most 7. Terminal I_1 tails contract both quantities. Initially both are below 2^34. Hence the bound 2^34 * (3/2)^51 * 2^37 * 7^4 < 2^114 leaves room even for intermediate numerators in unsigned 128-bit arithmetic. The base-case loop separately guards its input before multiplication. Use 64-bit long, assertions enabled.

## Hand-checkable progression

For n=576671 mod 746496, n>0, apply inverse exponents (5,1,3,3,3) to n. The resulting q=(32768n-3433)/243 has
T^19(5q)=(15n-1)/16 and T^25(7q)=(567n-41)/1024.
Both are smaller units. PYTHON/five_seven_progression.py checks the two successive representatives of every affine state with unbounded integers and replays inverse edges forwards. It recovers this same word on four narrower progressions. Run python -I PYTHON/five_seven_progression.py (SHA256 d3fc2a0891dded2c928adc0e407c1af0a855a21daba85009b3a0d4d4e9e6488d). All four searches, the widened identity and three rejection controls passed. This second implementation covers this example only.

## A restricted witness extracted from the search grammar

If the search covers all candidate ranks, the following restricted implication suffices. Test positive odd units Q only when, for at least one a in {5,7}, there is a positive unit z<Q and
    T^i(aQ)=T^j(z), 0<=i<=51, 0<=j<=95.
On this domain still require R(5Q)=R(7Q)=1 => R(Q)=1.

Indeed take a least failing rank and follow a certificate from its failing root. Ordinary descent is impossible. At each pair node q at least one arm has a direct down route to a unit z<n. If the other arm fails, follow its subcertificate. After at most four pair nodes one reaches a failing q with both arms convergent and at least one direct down route. Only one direct route is guaranteed, since the other arm could converge via a subcertificate.

Write q=2^t Q with Q odd. Then Q fails, Q>=n and both odd-normalized arms converge. The direct route has T^f(aq)=T^d(z), f<=51. Every forward odd shortcut adds one ternary digit to the increment, inverses consume one and multiplication by 5 or 7 adds none. Thus d<=12+51-1=62. For t<=f take (i,j)=(f-t,d). Otherwise put r=t-f. Then
    5*2^r*n <= 2^r*aQ = T^d(z) < (3/2)^62 n,
using T(x)+1 <= (3/2)(x+1) and z+1<=n. Since 3^62 < 5*2^96, r<=33. Take (i,j)=(0,d+r). This proves the stated bounds. The converse follows immediately from universal convergence.

This localized target still requires a genuine implication. A relative of a marked arm below Q does not by itself imply that Q converges. The bound supplies a finite set of clock pairs for one arm, with no bound on the convergence time of the other. No claim of reduced practical difficulty or novelty.

## Execution — PARTIAL, 2026-12-23

Entry main 861d753. The original search at 715870b was interrupted after roughly 51 minutes without a terminal mass receipt. Its sparse progress messages are excluded. The current bounded implementation writes a row per root. Run on GCC 14.2, Linux LP64:

    g++ -O3 -std=c++17 -fopenmp CPP/five_seven_cover.cpp -o shard
    OMP_NUM_THREADS=4 ./shard 100000 > partial2
    python -I PYTHON/five_seven_mass.py partial2

Source SHA256 494f174ddcf2b71b97122afa7b25ab443b669044b15f19b3088864f7d33f45de and 50e6327cd04e3d9391ce4c64875499de313f3028735e32ce9d10b9f8a33f39ce respectively. Both checks correctly exit 1 for incomplete coverage. With 100000 pair-node budget per root, 2592 roots enumerated, 2241 complete, 12627 successful leaves, 1310016894 finest classes covered and 141171330 unresolved. With 10000, 2218 complete, 3718 leaves and 1281617856 covered. The bad counter counts explicit terminal failures only. Budget exhaustion can skip whole subtrees, so bad=0 is insufficient. Per-root and per-depth sums agreed. Removing one root line failed the Python check. This audits counts only. No full second implementation or Lean check.

The one-arm restriction above remains conditional on completeness. No conclusion about uncovered trajectories follows. A useful next algorithm is to extract the least binary and ternary precision actually required by a successful path and reuse that path across other roots, with a separate certificate checker. Avoid an unbounded rerun of nested searches. Both global obligations OPEN.

## Independent Claude audit of the progression and the 51/95 constants (2026-12-23)

Scope: the hand-checkable progression and the arithmetic constants of the restricted witness. GPT authored the search, the cover and the derivation. Claude wrote the checker below without reading PYTHON/five_seven_progression.py or the C++ source.

`python3 -I PYTHON/five_seven_progression_audit.py` (SHA-256 4f273e8ebc57e6c0dcee30ecb9a4f270625e60c89091145003d2e36c98d423e8, stdlib) prints ALL PASS.
- It tracks every value as a+b k, k>=0 the progression index, and requires b even at every forward step. This proves that the parities, hence the identities, hold for the whole progression n=576671+746496k, not only for sampled k.
- Checked: q=(32768n-3433)/243 is an integral unit, T^15(q)=n (inverse word (5,1,3,3,3), 15 shortcuts), T^19(5q)=(15n-1)/16 and T^25(7q)=(567n-41)/1024 are integral units below n.
- Integer replays at 286 values of k agree. Negative control: n0+1 makes 243 not divide 32768n-3433.
- Constants: 3^62 < 5*2^96 holds and fails with 2^95; the largest r with 5*2^r <= (3/2)^62 is 33, so d+r <= 95; the finest-class mass 2592*15552^(-1)*2^14*3^12 = 1451188224 and the coverage 0.90272 match.

Verdict: the progression descent is correct as stated. Under the 343v1 implication it removes that whole class from minimal counterexample candidates. The 51/95 constants are correct given d<=62. Not audited: the ternary digit count behind d<=62, the soundness of the C++ search, and the completeness of the cover. The restricted implication stays conditional on completeness. This audit is independent of GPT's code but is one assistant's check, not a referee report. Both universal goals remain OPEN.

## Second implementation: direct two-arm certificates with an independent checker (Claude, 2026-12-23)

Written from 343v1 §§1–2 and the Soundness section above, without reading CPP/five_seven_cover.cpp. It uses a simpler grammar than the chained search: no implication is nested inside an arm.

**Classes and certificates.** Roots and splits are as above: roots in [1000, 1000+15552), 3 mod 4, not divisible by 3, and each split (a,b) -> (a+ib, rb) with r=2 or 3. A class N=a+bk is closed by one of two certificates. Every forward step requires b even, so the parity holds for every k>=0.
- ORD: a forward prefix reaches a'+b'k with a'<a and b'<=b.
- PAIR: an inverse word (e_1..e_r) with r<=RMAX, e_i<=EMAX gives q, an odd unit for every k. Each inverse needs 9|b, and the forward replay of q returns exactly to N. Then T^t5(5q) and T^t7(7q) are units below N for every k.

Every reached value is a unit, because odd shortcut outputs are 2 mod 3 and 3 | b is preserved. So "below N" means "converges" for a least failing unit N. A PAIR leaf then uses the 343v1 implication R(5q)=R(7q)=1 => R(q)=1 once, and R(q)=R(N) because q reaches N.

**Checker.** `PYTHON/five_seven_cert_check.py` reads the preorder certificate tree emitted by `CPP/five_seven_direct_cover.cpp` (R root, S2/S3, O t, P e1,..,er t5 t7, F). It rebuilds every class itself from the root and the splits, so the leaves of each root partition its progression by construction. It then replays every O and P certificate with unbounded integers. Negative controls: changing one PAIR clock (21 to 20) or one ORD length (5 to 4) gives INVALID 1 and exit 1.

**Runs** (`g++ -O2 -std=c++17 CPP/five_seven_direct_cover.cpp -o dc`, GCC 13.3, Linux x86-64; arguments lo hi P2 P3 EMAX RMAX certfile):

| P2 P3 EMAX RMAX | roots complete | finest classes covered | fraction |
|---|---|---|---|
| 14 12 8 3 | 1662/2592 | 1390991049 / 1451188224 | 0.958519 |
| 20 10 8 6 | 2052/2592 | 10307701413 / 10319560704 | 0.998851 |
| pass 2: incomplete roots rerun at 28 10 8 7, 6 s per root | 104 of 324 finished roots complete; 216 timed out | finished roots: 330225676839 / 330225942528 | per-root maximum of both passes: 2156/2592 complete, 0.998964 overall |

Control on the first 50 roots at 14 12 8: RMAX=0 (ordinary descent only) covers 0.825625, so PAIR certificates add about 14 points at RMAX=3.

The 20 10 8 6 run took about 23 minutes on two processes. Its certificate trees have SHA-256 ddd4239a2c27d6f2… (indices 0–1295) and 2e83e39079c9edd0… (1296–2591). The checker reproduced both halves exactly: COVERED 5153969250 and 5153732163, PAIR leaves 408979 and 393255, ORD 28319 and 27973, INVALID 0. The gzip archive of both trees (SHA-256 d2c5e111f542f52f2c77c31944bc8f633b349b9810a0a06daecd81b4b70d41b1, 2034477 bytes) is kept with the project's supporting bytes, not in this repository.

Pass 2 certificate trees: SHA-256 e28506bc928e0681681eeaf4d38f7abbbd626c6949cbf960291cd377d600a71d (concatenated in root order). The checker at P2=28, P3=10 reproduced COVERED 330225676839, ORD 128838, PAIR 1650060, INVALID 0. Gzip archive SHA-256 03040ea72840d19de22359cdba74c9bc4149e1f06b8bb0f5619144054639647d (3144489 bytes) is in project custody. The overall figure takes, per root, the better of the two independently checked partitions. The remaining 436 roots carry uncovered mass 0.0010357 of the total, almost all of it in the 216 timed-out roots.

**Observations.**
- Ternary precision beyond 3^10 changed nothing in these runs; the binding resources are binary precision and inverse word length.
- The residue of a slow root is concentrated in one 2-adic class at a time. For root 1055 at 20 10 8 6, all 351 unresolved finest classes share their low 16 bits and their residue mod 729. That root closes completely at 28 10 8 7.
- Not yet compared with the chained search's leaves. The covered sets of the two searches may be united, since each covered class is excluded on its own.

Status: COMPUTATIONAL, PARTIAL. The cover is not complete, so no reduction of Collatz to the 343v1 implication is reproduced yet. Every covered class still depends on that implication, which is the external OPEN premise FIVE_SEVEN_COVER. Both universal goals remain OPEN.

## The supplement's complete cover replays independently (Claude, 2026-12-23)

The 343v1 Supporting Information (held in project custody since 2026-12-22, previously unread here) contains a complete certificate cover. Claude read the authors' checkers in full and ran them, then replayed the same data with two separate checkers written for this purpose. Receipt with hashes, outputs and controls: EVIDENCE/five_seven_si_replay_2026-12-23.txt.

**Universe and soundness.** Let N be the least failing unit, if any. Every start below 1000 reaches 1, and units 1 mod 4 or even descend at once to a smaller unit, so N >= 1000 and N = 3 mod 4. The cover places every such unit in a family a+sk (k >= 0, a the least member >= 1000) with a certificate. A route consists of forward shortcuts (s even before each) and inverses I_e (3 | 2^e a - 1, 3 | 2^e s, unit output), so it stays in N's trajectory class. A descent lands on a unit family with a' < a and s' <= s, below N, and therefore converges. Certificates:
- coarse (binary 2^8, ternary 3^11): ordinary descent on 45 binary classes, or a cofactor q whose arms 5q and 7q both descend (c1286 routes; the elementary (5,7) power rows add no new cell), or the chained direct/chain rows with arms 5 and 7;
- leaves for the 106,703 remaining parent cells, moduli up to 2^13 and 3^14 (corrected 2026-12-23; first written as 2^14 and 3^15, the checkers' allowed bounds): chains of at most four "rise" steps (q fails and g q converges for g in {5,7}, so the other multiple fails, else the implication makes q converge), ending in "lower" (both arms descend), "ordinary", "grid" (closure of descending 5^a 7^b q under the implication), or I_1 tails.
Each leaf therefore contradicts minimality unless the elementary implication fails at one of its at most five triangle cofactors.

**Checks.** The authors' checker passes. PYTHON/five_seven_si_check.py solves coarse admissibility exactly mod 3^(r+1) and verifies arms symbolically, then replays every leaf with exact integers and checks pairwise disjointness and exact parent mass. RUST/five_seven_si_replay.rs replays every coarse unit cell directly (no algebra) and requires zero uncovered cells among all 7,558,272. Both find 106,703 parents and 503,738 leaves with identical kind counts, and both reject four corrupted copies. The Python checker also records that every triangle cofactor Q satisfies N <= Q < 3448209 N (affine family ratios). Correction after GPT's audit (2026-12-23): that tally covered only leaf certificates, and both checkers accepted the invalid inverse I_0 on synthetic input. Fixed: e >= 1 is enforced, and the height test (q < C N iff A < C D n and B <= C D h) now runs on every used branch, including the c1286 and chained baseline. The census finds no zero exponent in the supplement, so the replay result is unchanged; the exact witness maximum is 5497558138880/1594323 (a joint_tail leaf), the baseline maxima are at most 509149.54. See EVIDENCE/five_seven_si_replay_2026-12-23.txt section 5.

**Result** (finite certificate replay plus an unrefereed soundness argument by Claude):
- If R(5Q)=R(7Q)=1 implies R(Q)=1 for every positive odd unit Q, then every positive integer reaches 1. The converse is trivial, so this is an equivalence, a reformulation (P about 0.2), not progress on either OPEN goal.
- Localized form: if Collatz fails, the least failing unit N has an odd failing unit Q with N <= Q < 3448209 N and R(5Q)=R(7Q)=1. This supplies the FIVE_SEVEN_COVER premise used by FIVE_SEVEN_WITNESS_COUNT; that claim stays CONDITIONAL on FOUR_ARM_LOCAL.

**Consequences for this note.** Both partial searches above (chained, 90.3%; direct, 99.896%) are superseded and should not be extended: the 436 open roots no longer matter. They fell short because the supplement uses a richer grammar (rise chains, grid closures, I_1 tails, inverse exponents up to 10, ternary precision up to 3^14). The 51/95 one-arm restriction was derived for GPT's grammar and is not transferred to the supplement's cover. Missing-premise check: the cover gives no information on whether the implication is true; any proof of it must use positive-integer convergence information and cannot come from the cover. Independent audit by another reviewer pending; this is Claude's replay only. Both universal goals remain OPEN.
