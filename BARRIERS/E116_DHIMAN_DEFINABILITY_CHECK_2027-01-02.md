# E116 — Finite semantic check of arXiv:2612.47247v1 (Dhiman, 18 Dec 2026)

Status: **COMPUTATIONAL** independent check (2027-01-02, base `f664db7c`). Source read as the public arXiv PDF v1; no author code was used. The first-order formulas are evaluated literally over actual Collatz orbits (R(x,y) iff y occurs in orb(x)); all ranges are finite. No proof audit and no Collatz progress; both universal obligations remain OPEN.

## Checks performed

Script is stdlib Python 3 (exact ints); receipts `EVIDENCE/dhiman_definability_2026_verification_2027-01-02.txt`.

1. **Lemma 6.5 (OddCore on multiples of 3).** Evaluating OddCore(x,y) = IsOdd(y) & R(x,y) & forall z (R(x,z)&R(z,y)&z!=y -> IsEven(z)) over the orbit: for every x=3m, m<=2000, the only y with OddCore(3m,y) is y=odd(3m). PASS.
2. **Proposition 6.7.** Pow2*(p) = OddCore(3p,3) holds exactly for p a power of two (including p=1) for 0<=p<=300; p=0 fails. PASS.
3. **Proposition 6.11 (Val2*).** With witnesses M, M' searched over orbit(3x) and orbit(M+3), Val2*(x,p) holds exactly for p=V2(x) (V2(0)=1) for x=0..300 and p in {1,2,...,512}; the x=0 disjunct is the only true case at x=0. PASS.
4. **Lemma 6.8 (additive fingerprint).** For x=1..2000 and j=0..13: odd(x+2^j)=odd(m+1) iff j=v2(x). PASS.
5. **Lemma 7.1 (base-change identity).** For m=1..300, a_i=3^i 2^(m-i)-1 runs a_0 -> 2a_1 -> a_1 -> ... -> 2a_m -> a_m with a_i odd for i<m, a_m even, and T^(2m)(2^m-1)=3^m-1. PASS.
6. **Lemma 7.10 (forced transience).** For even m=2..40: z=(3^m-1)/2, b=(3^(m-1)-1)/2 is odd, T(2z)=z and T(b)=z; at least one of 3^m-1, 3^(m-1)-1 is not on a cycle (it ends in 1-4-2). PASS.
7. **Lemma 5.3.** Every positive multiple of 3 up to 100000 ends in the 1-4-2 cycle, so none lies on a cycle. PASS.
8. **Lemma 5.2 and the y=0 boundary.** T(0)=0 (even branch); for every odd m<=99999, T(m)=3m+1 = 1 (mod 3), so no odd predecessor of any multiple of 3 exists. At y=0 specifically: 0=3*0 is a multiple of 3 and its only predecessor in N is 0 (even), so the statement holds at 0 as well. The caution recorded in Q439 that including 0 gives a counterexample is not supported; the printed mod-3 proof simply does not need the y=0 case (no k in N solves 3k+1=0). PASS.
9. **Lemma 7.7 / Proposition 7.9 / Theorem 7.12.** For seeds u=2^m-1, m=0..16: Seed(u) holds; for m>=2, Target(u,t) with Transient(t) holds for exactly t=3^m-1, there is no earlier even Candidate on orb(u), and E holds exactly on {3^m: 2<=m<=16} (none for m=0,1). With this E, P3(y) over y<=729 is exactly {1,3,9,27,81,243,729}. PASS.

## Not checked

- No proof is verified: the Bès (1997), Ginsburg-Spanier and MRDP inputs, Theorem 8.2 and its Turing-equivalence argument are taken from the text. The formulas were evaluated only up to the stated bounds, with witnesses restricted to orbits; E(y) and P3(y) were only tested for seeds m<=16 and y<=729. The full first-order definitions were not machine-checked in a proof assistant.

## Verdict

The stated semantic characterisations of the printed formulas reproduce on every tested finite range with no mismatch; the only correction is the non-issue at y=0 for Lemma 5.2. This is an independent computational check of a preprint, not a new route and not evidence for either global obligation; no strategy-map entry is opened.
