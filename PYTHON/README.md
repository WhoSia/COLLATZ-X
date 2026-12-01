# Reproduction

Python 3.8+ (no external packages).

```text
python PYTHON/coefficient_survival.py
python PYTHON/verify_crt_barrier.py
python PYTHON/affine_descent.py --depth 9
```

The sieve enumerates affine branch domains, applies congruence guards, and marks classes with strict descent for sufficiently large positive inputs. It does not prove universal convergence. It is memory-exponential in depth. The standard-library port reproduced all nine historical rows on 2026-11-30.

## Counted coalescence

`python PYTHON/counted_coalescence.py --depth 18` reproduces E34/E35. Independent actual-orbit checks run through depth 12; symbolic enumeration through the requested depth. Memory grows exponentially. See `EVIDENCE/counted_coalescence.csv`.

## Cross-count and variable-length coalescence

`python PYTHON/cross_count.py --depth 18 --direct 7` and `python PYTHON/variable_length.py --depth 18 --direct 7` reproduce E36/E37. The symbolic ternary residue-tree union avoids enumerating all 6^k classes. Direct checks enumerate an entire lifted residue interval through depth 7.

## Inverse odd-count cost

`python PYTHON/inverse_cost.py --depth 12 --check 5` generates `EVIDENCE/inverse_cost.csv`; `python PYTHON/reverse_cover.py` independently checks all costs through depth 10 (236192 matches). `python PYTHON/cost_size.py` runs 1440 finite ordering comparisons. For contraction-class counts, iterate `table(12)` from inverse_cost and count finite costs <= `(3**t).bit_length()-1`; compare to `math.comb(K,t)`. The starred mode requires the last ancestor to be coprime to 3. All computations are exact integers except the displayed mean, and no Rust or Lean execution is claimed.

## Geodesic and paired-prefix certificates

`python PYTHON/geodesic.py --limit 100001 --depth 10` reproduces the finite E42 comparison; the first line and ten data rows are in `EVIDENCE/geodesic.csv`. All 1,788 recovered smaller ancestors were replayed with the forward odd map. `python PYTHON/paired_prefix.py` verifies E45 over 250,000 starts n=3 mod 4 through 1,000,001: 124,999 excluded by the explicit identity, 125,001 permitted by this condition. Exact integer arithmetic. The mathematical arguments are separate from the finite checks.

## Critical frontier and necessary prefix tree

`python PYTHON/necessary_tree.py --depth 20` reproduces the E48 maximal/geodesic tree counts and independently checks the final depth against all length-19 comparator words. Add `--survivors path.csv` to export the surviving n mod 2^depth classes. The depth-20 result is 72,558 classes beginning 11. `python PYTHON/variable_length.py --depth 18 --direct 7` now uses E46's exact `bit_length` critical-gap test; the integer condition is equivalent to the affine slope inequality. All implementation code remains Python; Rust and Lean have not yet been run in this environment.

## Finite branch check

`python PYTHON/finite_check.py --limit 1048576` memoizes exact standard-Collatz stopping times and maximum excursions for every start below 2^20. The recorded result is 1,048,575 starts reaching 1; max stopping time 524 at 837799; max excursion 90,239,155,648 at 1,042,431. This is a finite verification only.

## 2026-12-01: independent audit and bridge diagnostics

Run `python PYTHON/audit_tree.py --depth 20` to reproduce `EVIDENCE/audit_tree.csv` (full parity-word enumeration, not prefix-pruned enumeration). Run `python PYTHON/record_bridge.py` to reproduce `EVIDENCE/record_bridge.txt` (rational periodic words, affine transport, actual coefficient records, coherent reverse residue classes). The output counts periodic WORDS, not distinct cycles. These tests are diagnostics, not a global proof.

## Record gap and precision diagnostics

Run `python PYTHON/record_gaps.py` to reproduce `EVIDENCE/record_gaps.txt`: exact rational fixed points of 14,764 ladder words, 13,031 actual coefficient-record blocks, and the split-coordinate model. SHA-256 of executed script: fed41f1a61316fbc2edf2c9e9f583e3f4cf121880c956a1f40a07e578a489086. Remote source and output blob hashes match locally executed bytes. Independent cut-position enumeration checked lengths 1–10 separately.

## Syracuse measure audit

Run `python PYTHON/measure_audit.py` for the independently reproduced Claude report 03 table, stored in `EVIDENCE/measure_audit.csv`. The mod-9 distribution and ballot word weights are exact rationals; the distribution through depth 8 uses floating-point arithmetic. Haar normalization on the full ring and on units is reported separately. This is a distribution diagnostic, not a trajectory-wise convergence result.

## Uniform orbit packing certificate

Run `python PYTHON/packing_bound.py` (standard library only, exact integer and Fraction arithmetic). The two implementations agree on all 1,202 recurrence entries through k=600; 16,380 finite affine shift replay checks pass. The finite rational subtotal plus the analytic geometric tail is strictly below 19/20. This is an upper bound on the reciprocal sum of distinct odd orbit values above 2^71, not a simulation of a divergent trajectory. Exact output: `EVIDENCE/packing_bound.txt`. Source blob SHA 0f1bd054d09a16231f68a60e96307f4f3f6fe9ad; output blob SHA d806f55b5cf92d13b3ea5d720613f438751dd2ce; both match local execution.

## Normalized inverse frontier diagnostic

Run `python PYTHON/frontier.py` to reproduce `EVIDENCE/frontier.txt`. Exact rational inverse shadow arithmetic checks 5,487 distinct layer states across s=1..9 and l<=s+9. Small nonnegative integer forward trajectories independently bound the integral-prefix lengths for bands R=2,3,4,8,16,32. This is a mixed-coordinate model diagnostic, not a test of a divergent positive integer. Source blob SHA e2534ff01f8da1254f7e865dc1ea6d70bf17150a and output blob SHA e74694a9586d50882383354784df263b2bf5b5e4 match locally executed bytes.

## Amplitude and valuation-series diagnostics

Run `python PYTHON/amplitude_series.py`. The finite identities are checked on 5,001 odd starts through 10,001 (153,400 nontrivial prefix checks), 9,840 periodic valuation words over {1,2,3}, and 1,024 terms of a sparse nonperiodic valuation word. The 819 expanding periodic words have negative rational fixed points. Rational continuation at z=1/3 equals -3n on each tested convergent orbit; the real series does not converge there. Source blob 94f010cdebd3cc57b174f7de53a1b1f705981443 and output blob 8fd0af5710a7723e0e94370b4501e94ff73b638c match the locally executed bytes. No divergent positive integer was simulated.

## Wave prime reuse
Run `python PYTHON/wave_lcm.py` for E74. Exact output in EVIDENCE/wave_lcm.txt: 889 LCM checks and 650 small prime-factor checks. Uses only Python standard library, no floating point. This is a diagnostic of a general integer divisibility lemma, not a proof of Collatz or a test of a divergent orbit.

## DFS arithmetic diagnostics

Run `python PYTHON/window_coupling.py` and `python PYTHON/cycle_swaps.py`. Exact integer/rational arithmetic only. E75 output includes 207,963 integer anchor checks and 21,324 rational anchor checks; E77 output includes 11,790 mechanical rotation pairs and 244 independently enumerated primitive balanced words. The four source/output blobs match the locally executed files. These finite diagnostics are not proofs of unrestricted convergence or exclusion of nontrivial cycles.
