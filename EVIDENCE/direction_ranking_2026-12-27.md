# COLLATZ-X direction ranking - 2026-12-27

Base commit `a2d6638682e2a393801b3fcd438fe524bbc0183d`; dataset `COLLATZ-X_DIRECTION_CANDIDATES`; rubric `COLLATZ-X_DIRECTION_RUBRIC` with sha256 `745e40172fe3fc0c`.

Aggregation is Pareto non-dominated sorting on five ordinal axes (integrality, escape, falsifiability, model_test, leverage; scale 0, 0.5, 1), with no weighted sum and no proof status changed.

Frontier goals after routing remain unchanged at divergence=OPEN, nontrivial_cycles=OPEN.

Summary: Tier 1 RUN_NOW: 3 | Tier 2 NEAR_FRONTIER: 2 | Tier 3 WEAK_OR_EQUIVALENT: 3 | Tier 4 BLOCKED: 14 | total: 22

| Rank | Tier | ID | Obligation | Gates | Vector | Layer | Why this tier |
|---:|---:|---|---|---|---|---:|---|
| 1 | 1 | `CYCLE_BW_MOD_D` | nontrivial_cycles | PASS | 1/1/1/1/1 | 1 | Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated). Direct arithmetic use of D \| B(w), equivalent to the missing integer-only lower bound on m. |
| 2 | 1 | `CYCLE_INTEGER_M_LOWER` | nontrivial_cycles | PASS | 1/1/1/1/1 | 1 | Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated). Direct cycle bottleneck after E99: an integer-only lower bound on m above the integer-free upper bound m <= u/(3 Lambda). |
| 3 | 1 | `DIVERGENCE_Q_UPPER` | divergence | PASS | 1/1/1/1/1 | 1 | Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated). Direct divergence bottleneck: integrality plus archimedean size, uniform in q, past the 2-adic barrier. |
| 4 | 2 | `DENSITY_FOURIER_THRESHOLD` | divergence | PASS | 0.5/0/1/0.5/0.5 | 2 | Tier 2: all hard gates PASS; Pareto layer 2 with leverage 0.5 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER). Live density-line threshold with a measurable exponent, but equidistribution only: no exceptional-set removal and no escape step. |
| 5 | 2 | `DIVERGENCE_SAME_ORBIT_COUPLING` | divergence | PASS | 1/1/0.5/1/1 | 2 | Tier 2: all hard gates PASS; Pareto layer 2 with leverage 1 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER). The coupling left by LADDER_NESTING_BARRIER as the only possible divergence gain; the next test is not yet a quantitative pre-registerable falsifier. |
| 6 | 3 | `FIVE_SEVEN_IMPLICATION` | both | PASS | 1/0.5/1/0.5/0 | 2 | Tier 3: all hard gates PASS; Pareto layer 2 but leverage 0 < 0.5 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER). Equivalent single-basin criterion (P about 0.2): needs a step that fails for 3x-1; an equivalent reformulation is not progress. |
| 7 | 3 | `MODIFIED_MAP_REPAIR` | both | PASS | 1/0/0.5/0.5/0.5 | 3 | Tier 3: all hard gates PASS; Pareto layer 3 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER, DIVERGENCE_SAME_ORBIT_COUPLING). Alternative direct attack on both obligations via repair, but fixed-depth expansion is closed and no escape step is named yet. |
| 8 | 3 | `TRIPLING_PROPAGATION` | both | PASS | 1/0/0.5/0.5/0 | 4 | Tier 3: all hard gates PASS; Pareto layer 4 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER, DIVERGENCE_SAME_ORBIT_COUPLING, FIVE_SEVEN_IMPLICATION, MODIFIED_MAP_REPAIR). Reduction of the unresolved propagation obligation; previous fixed-clock and fixed-height routes are barred. |
| 9 | 4 | `ALL_SHIFT_COPRIME_ROUTE` | nontrivial_cycles | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Route stopped 2026-12-23: unit shift needs an upper bound m = O(log n) on local minima, coprime shifts have no balance bound. |
| 10 | 4 | `CARD_A_INTEGER_WINDOWS` | divergence | FAIL: NO_FALSIFIABLE_NEXT_TEST | 0.5/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): NO_FALSIFIABLE_NEXT_TEST Active card, but its next column is an open question without a falsifier or stop rule; blocked pending a sharpened test. |
| 11 | 4 | `CARD_B_PRIME_REUSE` | divergence | FAIL: NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): NO_FALSIFIABLE_NEXT_TEST Active card, but the fixed-rank assumption has neither a falsifier nor a named forcing step; blocked pending a sharpened test. |
| 12 | 4 | `CARD_C_RESTRICTED_CYCLES` | nontrivial_cycles | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/1/0.5 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Restricted family extensions (E77-E82, Christoffel k <= n/(29 log2 n)) are retired by the stop rule: reject further restricted-family exclusions unless they change the integer mechanism. |
| 13 | 4 | `CARD_D_DISTRIBUTION_INVERSE` | divergence | FAIL: NO_FALSIFIABLE_NEXT_TEST | 0.5/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): NO_FALSIFIABLE_NEXT_TEST Active card, but blocked pending a sharpened falsifiable next test; its live quantitative descendant is DENSITY_FOURIER_THRESHOLD. |
| 14 | 4 | `CARD_E_AUTOMATA` | divergence | FAIL: BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST | 0/0/0/0/0.5 | - | BLOCKED by non-compensating hard gate(s): BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST Word-regularity card with no integrality use named and no falsifiable next test. |
| 15 | 4 | `CARD_F_DIOPHANTINE` | divergence | FAIL: NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): NO_FALSIFIABLE_NEXT_TEST Active card with height and valuation constraints, but blocked pending a concrete falsifiable next test. |
| 16 | 4 | `CARD_G_MODEL_CONTROLS` | control | FAIL: OBLIGATION_TARGET_MISSING, BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST | 0/0/0/0.5/0 | - | BLOCKED by non-compensating hard gate(s): OBLIGATION_TARGET_MISSING, BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST Methodology card (countermodels) with no direct obligation target and no falsifiable next test. |
| 17 | 4 | `DISCREPANCY_TEST` | nontrivial_cycles | FAIL: BARRIER_REAL_MAP_AGNOSTIC, EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 0/0/0/0/0 | - | BLOCKED by non-compensating hard gate(s): BARRIER_REAL_MAP_AGNOSTIC, EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Stopped: the discrepancy restriction is integer-free and the 3x+q model shows random-walk scale; an integrality mechanism was never named. |
| 18 | 4 | `ENGINE_FIXED_WEIGHT_REFINEMENT` | both | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Paper proof: no refinement in this fixed projected weight family can improve the bound at any 3^j; stop rule. |
| 19 | 4 | `FIXED_SCALE_DYADIC_CATALOGUE` | both | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Stop treating fixed-rate integer periodic rescaling and its finite catalogue as a universal solution. |
| 20 | 4 | `OCCUPATION_DECOMPOSITION_Q` | divergence | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0.5 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Stops the decomposition branch: an equivalence with the target, and 2-adic superlinear-occupation words defeat residue-only bounds. |
| 21 | 4 | `PINNING_RATIO_2_3D_REFUTED` | nontrivial_cycles | FAIL: BARRIER_REAL_MAP_AGNOSTIC, REFUTED, NO_FALSIFIABLE_NEXT_TEST | 0/0/0/0/0 | - | BLOCKED by non-compensating hard gate(s): BARRIER_REAL_MAP_AGNOSTIC, REFUTED, NO_FALSIFIABLE_NEXT_TEST Refuted by E99 (w = 0001; 56,318 of 112,892 words with n <= 16 violate it); rational real-map statement with no integer-only content. |
| 22 | 4 | `SHADOW17_BOUNDED_EXCESS_TRANSFER` | both | FAIL: EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | 1/0/0/0.5/0 | - | BLOCKED by non-compensating hard gate(s): EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST Retire bounded-excess or fixed-phase transfer and the d <= 13 cover table enlargement. |

## Tier 1 - RUN_NOW

### CYCLE_BW_MOD_D - Cancellation estimate for B(w) mod D over bounded-discrepancy families
- Line: Cycle exclusion
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=1, falsifiability=1, model_test=1, leverage=1 -> Pareto layer 1
- Why this tier: Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated).
- Why: Direct arithmetic use of D | B(w), equivalent to the missing integer-only lower bound on m.
- Falsifier: An exact integer cycle word (B(w) = 0 mod D) inside a bounded-discrepancy family, or an exact finite-n count showing the claimed cancellation inequality fails over the named family.
- Stop rule: Stop if the estimate is only a heuristic equidistribution claim without a quantitative saving over the family size, or if it also fits rational cycle points.
- Next command: `python3 -I PYTHON/rotation_localization.py`

### CYCLE_INTEGER_M_LOWER - Integer-only lower bound on the least cycle member m (superpolynomial in n)
- Line: Cycle exclusion
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=1, falsifiability=1, model_test=1, leverage=1 -> Pareto layer 1
- Why this tier: Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated).
- Why: Direct cycle bottleneck after E99: an integer-only lower bound on m above the integer-free upper bound m <= u/(3 Lambda).
- Falsifier: A positive integer cycle word family with bounded discrepancy whose least member m lies below the proposed integer-only bound, or an exact 3x+q / 3x-1 control on which the claimed integrality step fails, refutes the bound; an inequality that also holds on rational cycle points is not integer-only (E99).
- Stop rule: Stop if the bound also holds on rational cycle points, or if it only improves constants without narrowing the gap to the integer-free upper bound m <= u/(3 Lambda).
- Next command: `python3 -I PYTHON/pinning_scope_check.py --self-test`

### DIVERGENCE_Q_UPPER - q-uniform coupling of integrality with archimedean size (target Q: O(log x) visits)
- Line: 2-adic dynamics
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=1, falsifiability=1, model_test=1, leverage=1 -> Pareto layer 1
- Why this tier: Tier 1: all hard gates PASS and the five-axis vector is on the Pareto frontier (nondominated).
- Why: Direct divergence bottleneck: integrality plus archimedean size, uniform in q, past the 2-adic barrier.
- Falsifier: The 2-adic superlinear-occupation word (OCC_POST_UPPER) and the decoupled multiplicative model (LADDER_NESTING_BARRIER) satisfy parity and multiplicative hypotheses while violating the bound; a proposed step that survives those models without coupling the integer value to its own prefix is refuted; an actual positive orbit violating a proposed O(log x) bound refutes that bound.
- Stop rule: Stop if the step uses only parity residues, multiplicative size and one-orbit nesting, or if it only restates the equivalence OCC_PER_ORBIT_EQUIV.
- Next command: `python3 -I PYTHON/occupation_per_orbit.py`

## Tier 2 - NEAR_FRONTIER

### DENSITY_FOURIER_THRESHOLD - Level-one absorption rate gamma > 1 for the unrolled 3-dilation Fourier threshold
- Line: Density / almost all
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=0.5, escape=0, falsifiability=1, model_test=0.5, leverage=0.5 -> Pareto layer 2
- Why this tier: Tier 2: all hard gates PASS; Pareto layer 2 with leverage 0.5 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER).
- Why: Live density-line threshold with a measurable exponent, but equidistribution only: no exceptional-set removal and no escape step.
- Falsifier: The measured level-one tail f_h(0) decays with local exponent about 0.17 between h = 8 and 16 (far slower than h^(-1/2)), so a gamma > 1 rate claim is refuted by measurement if the exponent stays below 1; the boundary x ~ c/N is not reached at any exponent; the dilation route is verbatim for 3x-1 and 3x+q.
- Stop rule: Stop if the step is equidistribution only (a density statement leaves an exceptional set that can hold a divergent orbit or a cycle) or if a rate is assumed without proof.
- Next command: `python3 -I PYTHON/fourier_threshold_check.py --self-test`

### DIVERGENCE_SAME_ORBIT_COUPLING - Distribution of surviving prefixes Pi_s in [0, 2^t) via integer prefix coupling
- Line: 2-adic dynamics
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=1, falsifiability=0.5, model_test=1, leverage=1 -> Pareto layer 2
- Why this tier: Tier 2: all hard gates PASS; Pareto layer 2 with leverage 1 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER).
- Why: The coupling left by LADDER_NESTING_BARRIER as the only possible divergence gain; the next test is not yet a quantitative pre-registerable falsifier.
- Falsifier: Exact survivor counts at t = 20, 24, 28 match the decoupled count \|Pi_s\| 2^(t-s) to a few percent for s <= 6t; a distributional bound that is also satisfied by the decoupled model (which reaches H(theta)) does not use integrality and is refuted as a step; an actual integer orbit contradicting the proposed bound refutes it.
- Stop rule: Stop if the argument only adds a finite table or single-point coupling without the integer value-prefix coupling along the orbit.
- Next command: `python3 -I PYTHON/ladder_nesting_barrier.py --self-test`

## Tier 3 - WEAK_OR_EQUIVALENT

### FIVE_SEVEN_IMPLICATION - Proof step for the 5/7 implication R(5Q)=R(7Q)=1 => R(Q)=1
- Line: unlisted (equivalent single-basin criterion)
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=0.5, falsifiability=1, model_test=0.5, leverage=0 -> Pareto layer 2
- Why this tier: Tier 3: all hard gates PASS; Pareto layer 2 but leverage 0 < 0.5 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER).
- Why: Equivalent single-basin criterion (P about 0.2): needs a step that fails for 3x-1; an equivalent reformulation is not progress.
- Falsifier: If the proposed step is also valid in 3x-1 or in a 3x+q model where the conclusion is false (E98: q = 23, 73, 97 coset invariant; near-independent labels in 3x-1), the step is refuted; the cover itself is certificate-level and already replayed (503,738 leaves).
- Stop rule: Do not extend FIVE_SEVEN_ADAPTIVE or FIVE_SEVEN_DIRECT; stop if the step is only another equivalent reformulation without a 3x-1-failing ingredient.
- Next command: `python3 -I PYTHON/five_seven_si_check.py --self-test`

### MODIFIED_MAP_REPAIR - Variable-depth repair identities for the Vasilyev modified map (three joint families)
- Line: unlisted (modified-map reduction)
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=0, falsifiability=0.5, model_test=0.5, leverage=0.5 -> Pareto layer 3
- Why this tier: Tier 3: all hard gates PASS; Pareto layer 3 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER, DIVERGENCE_SAME_ORBIT_COUPLING).
- Why: Alternative direct attack on both obligations via repair, but fixed-depth expansion is closed and no escape step is named yet.
- Falsifier: Fixed-depth expansion is refuted by the negative-shadow obstruction (no meeting in D-5 steps for n = 2^D-7 and related classes); exact affine matches at modulus 65536 (300/4096 and 2/4096 cylinders) are not actual merges; a family with no variable-depth forcing lemma refutes the scan.
- Stop rule: Stop if no new forcing lemma results; do not increase the modulus or optimize the fixed-depth scan.
- Next command: `python3 -I PYTHON/modified_repair.py`

### TRIPLING_PROPAGATION - Actual orbit-specific propagation R(y) => R(6y-1) (equivalently R(z) => R(12z-1), z = 2 mod 3)
- Line: unlisted (reduction, TRIPLING_DESCENT)
- Gates: OBLIGATION_TARGET=PASS, USES_INTEGRALITY=PASS, NOT_REFUTED=PASS, NOT_EXHAUSTED_BARRIER=PASS, HAS_FALSIFIABLE_NEXT_TEST=PASS
- Axes: integrality=1, escape=0, falsifiability=0.5, model_test=0.5, leverage=0 -> Pareto layer 4
- Why this tier: Tier 3: all hard gates PASS; Pareto layer 4 (dominated by CYCLE_BW_MOD_D, CYCLE_INTEGER_M_LOWER, DIVERGENCE_Q_UPPER, DIVERGENCE_SAME_ORBIT_COUPLING, FIVE_SEVEN_IMPLICATION, MODIFIED_MAP_REPAIR).
- Why: Reduction of the unresolved propagation obligation; previous fixed-clock and fixed-height routes are barred.
- Falsifier: Fixed-clock and fixed-linear-height shortcuts are refuted by the high-join and clock-defect families (q = (2^h - 1)/3, even h >= 4); a proposed identity is checked by the exact 199999-rank replay and 27779 hypothetical edges in PYTHON/tripling_descent.py; a residue-density reduction alone does not discharge the propagation obligation.
- Stop rule: Stop if the step is only residue-density reduction, a fixed-depth search, or another equivalent reduction; do not build a new engine.
- Next command: `python3 -I PYTHON/single_class.py`

## Tier 4 - BLOCKED (auto-demoted, non-compensating)

| ID | Obligation | Failed hard gates | Why |
|---|---|---|---|
| `ALL_SHIFT_COPRIME_ROUTE` | nontrivial_cycles | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Route stopped 2026-12-23: unit shift needs an upper bound m = O(log n) on local minima, coprime shifts have no balance bound. |
| `CARD_A_INTEGER_WINDOWS` | divergence | NO_FALSIFIABLE_NEXT_TEST | Active card, but its next column is an open question without a falsifier or stop rule; blocked pending a sharpened test. |
| `CARD_B_PRIME_REUSE` | divergence | NO_FALSIFIABLE_NEXT_TEST | Active card, but the fixed-rank assumption has neither a falsifier nor a named forcing step; blocked pending a sharpened test. |
| `CARD_C_RESTRICTED_CYCLES` | nontrivial_cycles | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Restricted family extensions (E77-E82, Christoffel k <= n/(29 log2 n)) are retired by the stop rule: reject further restricted-family exclusions unless they change the integer mechanism. |
| `CARD_D_DISTRIBUTION_INVERSE` | divergence | NO_FALSIFIABLE_NEXT_TEST | Active card, but blocked pending a sharpened falsifiable next test; its live quantitative descendant is DENSITY_FOURIER_THRESHOLD. |
| `CARD_E_AUTOMATA` | divergence | BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST | Word-regularity card with no integrality use named and no falsifiable next test. |
| `CARD_F_DIOPHANTINE` | divergence | NO_FALSIFIABLE_NEXT_TEST | Active card with height and valuation constraints, but blocked pending a concrete falsifiable next test. |
| `CARD_G_MODEL_CONTROLS` | control | OBLIGATION_TARGET_MISSING, BARRIER_REAL_MAP_AGNOSTIC, NO_FALSIFIABLE_NEXT_TEST | Methodology card (countermodels) with no direct obligation target and no falsifiable next test. |
| `DISCREPANCY_TEST` | nontrivial_cycles | BARRIER_REAL_MAP_AGNOSTIC, EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Stopped: the discrepancy restriction is integer-free and the 3x+q model shows random-walk scale; an integrality mechanism was never named. |
| `ENGINE_FIXED_WEIGHT_REFINEMENT` | both | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Paper proof: no refinement in this fixed projected weight family can improve the bound at any 3^j; stop rule. |
| `FIXED_SCALE_DYADIC_CATALOGUE` | both | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Stop treating fixed-rate integer periodic rescaling and its finite catalogue as a universal solution. |
| `OCCUPATION_DECOMPOSITION_Q` | divergence | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Stops the decomposition branch: an equivalence with the target, and 2-adic superlinear-occupation words defeat residue-only bounds. |
| `PINNING_RATIO_2_3D_REFUTED` | nontrivial_cycles | BARRIER_REAL_MAP_AGNOSTIC, REFUTED, NO_FALSIFIABLE_NEXT_TEST | Refuted by E99 (w = 0001; 56,318 of 112,892 words with n <= 16 violate it); rational real-map statement with no integer-only content. |
| `SHADOW17_BOUNDED_EXCESS_TRANSFER` | both | EXHAUSTED_BARRIER, NO_FALSIFIABLE_NEXT_TEST | Retire bounded-excess or fixed-phase transfer and the d <= 13 cover table enlargement. |

This ranking is guidance only; it changes no proof status and both universal obligations remain OPEN.
