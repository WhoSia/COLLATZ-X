# Dyadic subsequence rigidity — 2026-12-07

## Source study and dependency status
- Shared Research OS study note: https://app.notion.com/p/42eef561cf9281caa74eeb50e7be5596
- Mazur (2026), Positive Lower Density of Collatz Predecessors, preprint v1.0, pp. 1–8: https://drive.google.com/file/d/1XaS8II1dA2NT3N3g3O2ppexahnF3euLO/view
- SHA-256 a848cf459f814e753286a525e88af008734e1ca9dd9e3d10db46ed3ecb68883c.
- The claimed positive lower density for every fixed target coprime to 3 and the stronger annular estimate in the proof are external results. The preprint's reported formal verification is not an independently rebuilt dependency in this repository. Do not assume uniform constants in the target or infer the Collatz conjecture from this alone.
- The second external premise, adjacent synchronization yielding the dyadic defect tending to zero, requires checking the exact map, clock convention, and finite-level distribution in Petojevic/Tamura or Said Duran. This document proves a conditional implication, not the conjecture.

## Conditional theorem
Let T(n) = n/2 for even n, (3n+1)/2 otherwise, and b(n) be the indicator that n reaches 1, for positive integers. Then b(2n)=b(n) and b(2n+1)=b(3n+2). Define F_k(t)=b(floor(2^k t)) on [1,2), and delta_k=2^{-k} times the number of n in [2^k,2^{k+1}) with b(2n+1) != b(n).
The exact identity is ||F_{k+1}-F_k||_1=delta_k/2.

Assume:
(A) delta_k tends to zero.
(B) Every fixed positive target coprime to 3 has a predecessor set of positive lower natural density for the ordinary Collatz map.
(C) Some subsequence F_{k_j}, with k_j tending to infinity, converges strongly in L1([1,2)).

Then every positive integer reaches 1.

Proof: By (A), for each fixed integer r, F_{k_j+r} has the same strong limit F by finite telescoping. Extend F to (0,infty) with F(2t)=F(t) almost everywhere; extend F_k by the original floor formula locally away from zero for sufficiently large k. The scaling identity and neighboring-index convergence give strong local convergence on every fixed compact positive interval. F is binary almost everywhere (strong L1 convergence implies a further a.e. convergent subsequence).

For t in the cell [n/2^k,(n+1)/2^k), define G_k(t)=b(3n+2). Its L1 distance from F_k is delta_k, so G_{k_j}->F strongly. On the last third of every cell, G_k(t)=F_k(3t). Let E_k be the union of those last thirds in [1,2). The indicators 1_{E_k} converge weak-* in L-infinity to 1/3: this follows first for continuous test functions by uniform continuity and equal cell fractions, then for arbitrary L1 tests by approximation and boundedness. Hence
  (1/3) integral_[1,2) |F(t)-F(3t)| dt
  = lim_j integral_E_{k_j} |F(t)-F(3t)| dt = 0,
where the final equality follows by strong convergence of G_{k_j} and F_{k_j}(3t). Dyadic periodic extension yields F(3t)=F(t) almost everywhere on (0,infty). In log_2 coordinates the resulting bounded measurable function on the unit circle is invariant under rotation by log_2 3. This number is irrational by unique prime factorization. Fourier coefficients at nonzero integer frequencies therefore vanish, so F is constant a.e.; its binary values imply that the constant c is 0 or 1.

For every fixed R, all shells indexed k_j-R,...,k_j approach the same constant. Earlier shells have relative cardinality at most 2^{-R-1} in [1,2^{k_j+1}). Thus the cumulative basin fraction at those cutoffs tends to c, by first taking j to infinity and then R to infinity.
If c=0, (B) for target 1 contradicts the vanishing subsequential basin fraction. If c=1 and a counterexample exists, its forward orbit contains a target a coprime to 3 (remove factors of 2, then apply one odd step). Every ordinary predecessor of a fails to reach 1. This contradicts (B) and the subsequential basin fraction tending to 1. Ordinary and shortcut convergence basins agree. QED.

## What has changed
Summable defects imply full L1 convergence and hence (C), but are no longer required. Under (A),(B), proving the existence of any strongly convergent subsequence suffices. A practical target is a translation modulus giving relative compactness for an infinite subsequence (extend by zero off [1,2] and apply the L1 compactness criterion). Merely weak convergence does not suffice: binary oscillatory functions can converge weakly to 1/2. Such examples are not claimed to satisfy the Collatz basin identities.

## Independent arithmetic and source safety
Emerick source package, Zenodo 19371947, original bytes checked against four public MD5 values: https://drive.google.com/drive/folders/1kx697z4qpIxk9xZpCKNgu2wai9mOVZdF
Collatz.lean line 148 declares collatz_conjecture as an axiom. Do not import it as a proof dependency. CollatzNu2.lean is useful for reading arithmetic lemmas, but has not been rebuilt here.
Lean commit 1093ab734a6e0295a288d7e840392c667fbf2577 proves independent reachesStepIff, reachesEvenIff, reachesOddIff, oddRunPrefix and oddPrefixModFour in the existing module, plus stepOne and stepTwo. CI run 47696832714 completed successfully for Lean and Rust. The analytic conditional theorem above is a paper proof, not yet mechanized.

## Default research procedure
On every substantive research iteration: inspect 00_INTAKE and the single canonical 00_MISSING_LITERATURE.txt; reconcile concurrent lab changes, preserve existing file IDs, use the shared naming/custody standard, compare hashes, never delete originals automatically. Verify source versions and record missing full text, not merely web links. Learn one source deeply in the shared Paper Study Notes database before claiming STUDIED. Record source page spans, key derivations, assumptions, limits, and teach-back checks; link the study note to actual mathematical use. Use Python/R for exploratory exact arithmetic and statistics, Rust for throughput when useful, Lean for reusable proofs and audits. Keep conditional, empirically observed, and formally proved statements separate. Do not optimize publication novelty at the expense of solving the problem.
