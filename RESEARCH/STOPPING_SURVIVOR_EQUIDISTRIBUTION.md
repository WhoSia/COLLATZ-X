# Integer survivors of the stopping time match the decoupled count (Claude, 2026-12-24)

Status: COMPUTATIONAL (finite exact counts, t = 20, 24, 28) on top of a known exact identity (Terras). Claude only, local run, self-review. A diagnostic of the coupling question in LADDER_NESTING_BARRIER; it is not progress on either universal goal, both OPEN. Assessment: L 0.9, P 0.1, G 0.3, V 0.6.

## Correction

An earlier chat remark treated the equality #{2 <= n < 2^t : sigma(n) > t} = |Pi_t| as a finite observation. It is Terras' theorem, already used in PYTHON/nonstop_word_entropy.py: for n >= 2, sigma(n) > s iff the length-s parity word of n lies in Pi_s, and n mod 2^s determines that word bijectively. Here sigma(n) is the least k >= 1 with T^k(n) < n for the shortcut map T, and Pi_s is the set of words with 3^a >= 2^j for all j <= s. The brute-force match for t = 8..24 only reconfirms it.

## Statement

Put N_t(s) = #{2 <= n < 2^t : sigma(n) > s}. By Terras, N_t(s) = #{r in [2, 2^t) : r mod 2^s in Pi_s} where Pi_s is read as a set of residues. The decoupled (equidistribution) prediction is E_t(s) = |Pi_s| 2^(t-s), and E_t(t) = N_t(t) holds exactly. The question is whether the integers below 2^t, which are determined by their first t parity letters, thin the survivors faster than E_t(s) for s > t. That is the coupling that the barrier says a gain must use.

## Measurement

`RUST/stopping_survivors.rs` (receipt EVIDENCE/stopping_survivors_2026-12-24.txt; local rustc 1.97.0; hosted run not yet performed). N_t(s)/E_t(s):

- t = 24: 0.998 at s = 36, 0.993 at 48, 0.985 at 84, 0.972 at 96, 1.017 at 120, 1.059 at 132, 1.008 at 144. Below N = 200 it drops to 0.74 at s = 192 (N = 53) and 0.39 at s = 240 (N = 4).
- t = 28: 0.999 at s = 42..98, 1.007 at 112, 1.011 at 140, 1.017 at 168, 1.036 at 182, then 1.08 at 196 (N = 1069), 1.15 at 210 (N = 654), 1.37 at 280 (N = 45).
- t = 20: 0.997 at 30, 0.969 at 40, 0.935 at 60, 0.929 at 80, 0.795 at 100 (N = 199), 0.70 to 0.75 at 110..140.
- maxsigma over n < 2^t is 183, 287, 395 for t = 20, 24, 28, about 9.2 t, 12.0 t, 14.1 t.

So for s up to about 6t (N in the thousands) the integer survivor count matches the decoupled count to a few percent. Beyond that the deviations are 15% to 60% in both directions, the sign changes with t, and the counts are small and clumped because survivors share trajectories; no trend is established.

## What follows, and what does not

- At scale s <= 6t integrality removes nothing visible beyond |Pi_s| 2^(t-s). A coupled argument aiming at an exponent below H(1/log2 3) would have to explain this match, not just add it.
- E_t(s) crosses 1 only near s of order 20 t, because |Pi_s|/2^s decays like 2^(-0.05 s) in the limit. The measured maxsigma of 9..14 t is inside that range and consistent with it. The conjecture needs N_t(s) = 0 for large s, so a proof would need distribution control of Pi_s inside [0, 2^t) down to counts below 1. This is a restatement of the target, not a method.
- No finite table here extends to large t or to s beyond 14 t. Nothing here is evidence about the cycle goal.

## Checks

Self-test (8 controls: sigma(3) = 4, sigma(27) = 59, |Pi_t| = 19, 2114, 286581 against Python big-integer DP, Terras identity at t = 8, 12, 16, a corrupted step, an off-by-one count, exact 3^a vs 2^j boundaries) passes locally. E_t(s) uses f64 sums of the exact DP; the exact u128 DP and the f64 DP agree at the identity points. Stop rule: this branch yields a finite catalogue; extend it only with a distributional argument for Pi_s at scale 2^t.
