# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2026-12-13

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md). The latest independently reviewed local transport construction places predecessors in any fixed relative interval and joint residue class. Its linear counting strengthening is conditional on Mazur's predecessor-density theorem; exact supporting source builds remain outstanding. Neither divergence nor nontrivial cycles has been excluded. The next task is an actual integer implication, not another equivalent criterion.

## Research map

- [DOCTRINE.md](DOCTRINE.md): continuous commits, evidence and independent verification.
- [BARRIERS/INDEX.md](BARRIERS/INDEX.md): permanent E01–E71 research/error notebook and subsequent entries.
- THEORY/: lemmas and proof obligations.
- PYTHON/: exact arithmetic experiments.
- RUST/: independent computation and performance.
- LEAN/: formal proofs (only accepted after checking).
- EVIDENCE/: reproducible results; RESEARCH/: research decisions; LITERATURE/: citations and provenance.

No release numbering or version-driven milestones. E identifiers designate individual mathematical questions, not research rounds. Only Python, Rust and Lean are implementation languages. Markdown and data/configuration formats are permitted.

The repository distinguishes established results, local derivations, computational evidence, open conjectures and refuted hypotheses. Historical notes reconstructed from conversation are not peer-reviewed, and literature citations and prior computational claims require independent audit. AI assistance is disclosed; no author or reviewer credentials are implied.

## Earlier result: E33

[E33 — CRT obstruction to fixed-depth bidirectional descent](BARRIERS/E33.md): local proof and 60 exact BFS checks; independent formalization and novelty audit pending. Reproduce the finite experiments with [PYTHON/README.md](PYTHON/README.md).

## Further constraint on a least counterexample

[E34](BARRIERS/E34.md) and [E35](BARRIERS/E35.md) derive a maximal-numerator condition in equal-length, equal-odd-count affine fibres, with a shift bound in terms of the number of even steps. Exact experiment: 7,495 coefficient survivors at depth 18 reduce to 6,104; independent implementations agree through depth 12. This is finite tail coverage, not a proof of Collatz. Novelty is not a research-selection criterion. See [DOCTRINE](DOCTRINE.md).

## Variable-length descent

[E36](BARRIERS/E36.md): allowing arbitrary odd counts at equal depth gave zero additional coverage through depth 18. [E37](BARRIERS/E37.md): allowing shorter comparator paths removes 24.64% of the E34 survivors at depth 18. Example: 287 and 273 reach 410 in nine and one steps respectively; 287 is the smallest nine-step predecessor. Reproduction and exact residue counts are under PYTHON/ and EVIDENCE/. The global proof remains open.

## Inverse cost and its obstruction

[E38](BARRIERS/E38.md)–[E41](BARRIERS/E41.md): exact finite residue recurrence for minimum inverse length at prescribed odd count; subadditive upper bound 29/12 on the asymptotic worst unit-preserving cost per odd step; counting lower bound approximately 1.641794 > log2(3). Uniform contraction at large prescribed odd counts cannot hold. For sufficiently large endpoints, shortest inverse length minimizes the actual predecessor at fixed odd count. All results have explicit hypotheses; the conjecture remains OPEN.

## Geodesic constraints on a least counterexample

[E42](BARRIERS/E42.md) proves a bound on the inverse-cost deficit of forward prefixes, forcing long exact geodesic prefixes in a divergent least counterexample. [E43](BARRIERS/E43.md)–[E44](BARRIERS/E44.md) isolate the moving-endpoint gap: cheap inverse classes recur at record endpoints, but cannot occur infinitely often at any one fixed positive endpoint. [E45](BARRIERS/E45.md) explicitly excludes any initial odd valuation run whose first non-1 valuation is greater than 2. Experiments and independent witness replay are in PYTHON/ and EVIDENCE/. The conjecture remains OPEN.

## Critical inverse frontier and joint prefix constraints

[E46](BARRIERS/E46.md) reduces all contracting variable-odd-count comparators to one exact critical length per odd count. [E47](BARRIERS/E47.md) reduces equal-count geodesicity to a single length-(k-1) residue test. [E48](BARRIERS/E48.md) combines these with E34 maximality; a depth-20 necessary sieve leaves 72,558 parity classes beginning 11, or 145,116 CRT classes after the mod-3 restriction. This is a finite diagnostic reduction in residue-class count, not a demonstrated reduction in proof difficulty; the surviving paths remain the target of the next search. See `PYTHON/necessary_tree.py` and `EVIDENCE/necessary_tree.csv`.

## Finite branch below 2^20

Every positive integer below 2^20 was checked by the memoized exact verifier in [finite_check.py](PYTHON/finite_check.py); all 1,048,575 starts reach 1. Any hypothetical least counterexample must therefore be at least 2^20 and satisfy the E48 depth-20 necessary sieve, leaving 145,116 CRT classes modulo 3*2^20. This is a computational finite-range result, not a global proof.

## 2026-12-01 — Claude audit and moving-endpoint bridge

[E49](BARRIERS/E49.md) independently reproduces the audited finite sieve and records the published Barina (2025) bound below 2^71 as external evidence. [E50](BARRIERS/E50.md) makes the rational/mixed-adic countermodel gate explicit. [E51](BARRIERS/E51.md) strengthens E44 to coherent reverse ballot paths at coefficient records. [E52](BARRIERS/E52.md) gives a conditional archimedean height obstruction to sufficiently fast 3-adic approximation to one fixed rational. [E53](BARRIERS/E53.md) proves nondecreasing inverse defect and identifies why local shortcut defects cannot simply be added. The missing link is to force a precision/height contradiction (or another globally compatible descent) for a single actual positive-integer orbit. The conjecture remains OPEN.

## Record gap rigidity

[E54](BARRIERS/E54.md) characterizes first coefficient-record blocks; [E55](BARRIERS/E55.md) proves their distinct rational fixed points and bounds repeated blocks by integer divisibility. [E56](BARRIERS/E56.md) proves a precision-versus-gap restriction: full record convergence with bounded gaps is impossible on an actual infinite orbit. [E57](BARRIERS/E57.md) constructs a split-coordinate countermodel to deriving full convergence from scalar growth and correction bounds alone. Neither a global contradiction nor a proof of Collatz has been obtained.

## Inverse-tree mass and the Tao gap

[E58](BARRIERS/E58.md) independently reproduces the Syracuse-vs-ballot measure audit. [E59](BARRIERS/E59.md) constructs disjoint escaping side trees of a hypothetical divergent orbit and applies Krasikov–Lagarias's published bounds to every fixed minimum cutoff. [E60](BARRIERS/E60.md) isolates the uniform logarithmic-mass condition needed to contradict Tao. Power-law lower bounds alone do not yield the required contradiction; the conjecture remains OPEN.

## Uniform reciprocal packing and global least-divergent geodesicity

[E61](BARRIERS/E61.md) gives a recursive interval packing bound for one injective orbit. [E62](BARRIERS/E62.md) certifies a reciprocal sum below 19/20 for distinct odd orbit values above 2^71. Combined with the published external verification floor, [E63](BARRIERS/E63.md) proves zero equal-odd-count inverse deficit at **every** prefix of a hypothetical least divergent orbit, maximality at every prefix, and H_s→+∞. [E64](BARRIERS/E64.md) shows why the relaxed mixed-adic constraints and relative linear side-tree mass alone still do not contradict divergence. The positive-integer diagonal constraint remains essential. No solution claimed.

## Canonical amplitude and global inverse-frontier rigidity

[E65](BARRIERS/E65.md) defines a finite asymptotic amplitude on a hypothetical divergent component and minimizes it to obtain exact global noncontracting comparator slopes without the external numerical verification floor. [E66](BARRIERS/E66.md) proves eventual stabilization of each bounded relative-slope band and coercivity of the limiting inverse-cost profile. [E67](BARRIERS/E67.md) shows why the split-coordinate model also survives this stronger finite-band pair condition for bands with known finite-shadow convergence. The resulting divergence-exclusion targets are equivalent reformulations when the full divergence conditions are retained. No easier sufficient problem has been established. No solution claimed.

## Valuation series and the integer height obstruction

[E68](BARRIERS/E68.md) gives an exact nonnegative penalty formula for the amplitude defect. [E69](BARRIERS/E69.md) evaluates the same valuation generating series at 1/3 in Q_2 and R: real convergence is equivalent to divergence of an actual positive integer orbit. [E70](BARRIERS/E70.md) uses the cited Bell–Smertnig theorem to characterize eventual periodicity by D-finiteness, rationality or algebraicity of the series. [E71](BARRIERS/E71.md) provides a sparse nonperiodic formal word with dual convergence but an irrational 2-adic start, and a height constraint for actual all-one runs. Forcing analytic regularity or an incompatible integer height bound remains open; nontrivial cycles remain separate. No solution claimed.

The current work is focused on arithmetic tools that couple integer height and local divisibility, and on auditable verification rather than additional equivalent reformulations. See [Diophantine literature audit](LITERATURE/DIOPHANTINE_AUDIT.md).

## 2026-12-02 — arithmetic work after reality audit
[E73](BARRIERS/E73.md) independently derives the previously noted fixed-prime-pool obstruction without a wave-height hypothesis (Verger-Gaugry v1 Conjecture 3.2). [E74](BARRIERS/E74.md) proves an integer LCM divisor bound and a linear lower bound on distinct prime factors inside a long wave. Related prior work identified; no novelty claim. Neither supplies a conflicting upper bound on unrestricted prime growth. The cycle track includes a local audit of Hercher's corrigendum, not a new cycle-length bound. Both branches remain OPEN.

## DFS attack frontier and verification

[Attack cards](RESEARCH/ATTACK_CARDS.md) maintain broad mathematical candidates while selecting depth-first proof work. [E75](BARRIERS/E75.md) derives an exact two-sided integer window modulus; [E76](BARRIERS/E76.md) proves a restricted growth/complexity obstruction for a divergent orbit with a limiting valuation mean; [E77](BARRIERS/E77.md) excludes balanced positive integer cycles by rotation numerator differences (known related high-cycle results, independently derived). No universal exclusion is established. The [Lean](LEAN/README.md) and [Rust](RUST/README.md) environments are pinned, with a read-only hosted workflow; the exact E45 kernel and independent Rust compiler receipts are now verified (see below). Both divergence and nontrivial cycles are OPEN.

## 2026-12-02 — verified formal lemma and discrepancy defects

[E45](BARRIERS/E45.md)'s exact parameterized coalescence theorem now passes the hosted Lean 4.19.0 kernel with full Mathlib import and the independent pinned Rust 1.85.1 replay passes (250001 starts, 125000 witnesses). [E78](BARRIERS/E78.md) quantifies unbalanced-word deviation from the known Christoffel cycle extremum and records a rational obstruction to automatic extension of the E77 swap argument. Both universal branches remain OPEN.

## Literature-first defect capacity
[E79](BARRIERS/E79.md) improves the finite capacity calculation in rStation Paper 113 using a joint weighted count of terminal height and positive defect sites. The sufficient entropy range is stronger under the same polynomial clean-height premise. Exact diagnostics pass; neither universal branch is resolved.

## E80 — Comparison integrality does not imply cycle integrality
[E80](BARRIERS/E80.md) gives explicit primitive positive rational cycles of unbounded minimum satisfying the width-two resonant integer-comparison conditions, and a denominator-growth bound for the construction. It isolates why the complementary-factor cancellation of the recent signed-window method is not sufficient. Exact tests passed; no resolution of either branch is claimed.

## E81 — complete classification of the E80 control family
[E81](BARRIERS/E81.md) excludes every positive member of the E80 two-parameter family as an integer cycle using Matveev power separation and a certified finite rational calculation. The rational comparison barrier survives. No arbitrary width-two cycle or general divergence exclusion is claimed.

## E82 — Bounded-run comparison family
[E82](BARRIERS/E82.md) distributes the long E80 odd run among mechanical short blocks, preserving integer comparison conditions at arbitrarily high rational minima. A repeated-window denominator bound, uniform height cap and certified arithmetic exclude the entire mechanically distributed family as integer cycles. No arbitrary cycle or divergent orbit exclusion claimed.

## E83 — Actual high-floor near returns
[E83](BARRIERS/E83.md) gives an exact determinant-lattice certificate for additive near returns and a general nonresonant fixed rational ratio bound. Under the published 2^71 floor, displacement <=2^30 requires at least 114208327604 shortcut steps. The zero-displacement clock is known; this is an independent certificate and restricted extension, not a new best cycle bound or a universal exclusion. No forced recurrence theorem established.

## E84 — Local multiplicative rank
[E84](BARRIERS/E84.md) combines the known gcd-product independence criterion with a sliding-window excess-cost count. On a hypothetical divergent orbit almost all windows of growing length o(sqrt(log N)) have full multiplicative rank; the same holds along hypothetical primitive cycles of unbounded period. This is a local result, not an improvement claim over known global rank growth and not a convergence theorem.

## 2026-12-03 — E85 exact prime-collision cylinders
[E85](BARRIERS/E85.md) gives an exact finite CRT product for pairwise-coprime realizations of a valuation word, and proves that any finite word admits arbitrarily many private primes per state. Explicit all-one growing integer segments can be pairwise coprime at arbitrary length and height. Thus local high rank does not force excess valuation cost; a global fixed-start argument is required. Both universal branches remain OPEN.

## E86 — Fixed-place approximation of the real amplitude defect
[E86](BARRIERS/E86.md) applies Schlickewei's p-adic Subspace Theorem to the real amplitude of a hypothetical divergent orbit, conditionally on its algebraicity. It excludes exponentially accurate odd-denominator approximations of the tail defect and restricts repeated expanding words with controlled terminal defect. Ordinary truncations cannot activate the criterion. Algebraicity and required repetitions are not established; no divergence or cycle exclusion claimed.

## E87 — Unconditional joint repetition budget
[E87](BARRIERS/E87.md) uses fixed rational targets and the p-adic Subspace Theorem at a seam between two repeated words, giving a joint cost bound without assuming algebraicity of real amplitude. Exact CRT controls prove sharp leading coefficient for arbitrary finite segments. No proof that arbitrary divergent itineraries contain the required repetitions; both universal branches remain open.

## E88 — Repetition forcing gate
[E88](BARRIERS/E88.md) constructs a high-complexity, uniformly expanding symbolic valuation word with bounded powers and exact growing finite integer realizations. The word is not asserted to be an actual infinite integer orbit. After report 07 the E87 citation, constant-factor gain, and ineffective cutoff are explicit. E86/E87 extensions are retired until an independent actual-integer forcing result is obtained. Both universal proof obligations remain open.

## E89 — Normalized block-lattice obstruction and Lean kernel
[E89](BARRIERS/E89.md) gives a denominator constraint for mixed equal-clock blocks: gcd(qg,S)*K>P, with binary refinement >=P+Q. The general homogeneous-evaluation arithmetic kernel in [BlockLattice.lean](LEAN/BlockLattice.lean) passed the full Mathlib pinned CI [run 47136889484](https://github.com/WhoSia/COLLATZ-X/actions/runs/47136889484). Collatz-specific reduction and binary refinement are not yet formalized. Related recent literature overlaps; this is not an unrestricted cycle exclusion or proof of Collatz.

## E90 — Normalized cycle dynamics and formal bridge
[E90](BARRIERS/E90.md) derives integer normalized cycle states and two-sided residues from E89's equal-clock setting. Equal adjacent binary digits force H>PQ, independently recovering a related known exclusion of non-alternating mixed binary integer cycles. [CycleClosure.lean](LEAN/CycleClosure.lean) connects the closed integer affine recurrence to the normalized mean using Mathlib gcd identities; see verification receipt for exact checked scope. No arbitrary-cycle exclusion or Collatz proof.

## E91 — Variable-clock valuation arithmetic
[E91](BARRIERS/E91.md) derives modular phase transport, a cofactor condition and a shifted-state lattice without an equal-clock assumption. [VariableClock.lean](LEAN/VariableClock.lean) formally verifies exact valuation-step uniqueness, arbitrary valuation-chain evaluation, closure and modular arithmetic; [CI 47311055954](https://github.com/WhoSia/COLLATZ-X/actions/runs/47311055954) passed. Global order and lattice consequences remain paper proofs. No universal cycle or divergence exclusion.

## E92 — First contracting inverse words
[E92](BARRIERS/E92.md) certifies that more than 28.37% of 3-adic units by normalized Haar measure admit no inverse word of slope <1, even with unbounded depth. This is a paper/ exact Python proof, not an integer natural-density claim. [InverseWords.lean](LEAN/InverseWords.lean) verifies exact reverse-word legality, conversion to ValChain, descent and first contraction; [CI 47314351593](https://github.com/WhoSia/COLLATZ-X/actions/runs/47314351593) passed on first run. Global forward-endpoint optimality remains open.

## E93 — Actual integer first-hit records
[E93](BARRIERS/E93.md) characterizes first inverse contractions as positive forward low records and classifies all odd unit targets <=1,062,882 at unlimited reverse depth using verified finite coefficient stopping. A finite injective segment bound localizes any shortest threshold-crossing witness to the scale of the threshold times its target. Witness existence remains unproved, and the finite safe fraction is not an asymptotic density. [RecordFrontier.lean](LEAN/RecordFrontier.lean) is the scalar arithmetic formalization; consult actual CI receipt. Both universal obligations remain open.

## E94 — Actual integer density and finite optimal prefixes
[E94](BARRIERS/E94.md) transfers the all-time inverse-slope law from 3-adic Haar measure to actual natural density and proves positive lower density of globally slope-optimal finite paths of any prescribed minimum odd length. Alternative comparators have no depth restriction. The starts vary with length; no infinite optimal path or universal proof is obtained. Related Paper 177 overlaps the tail argument. [OptimalPrefix.lean](LEAN/OptimalPrefix.lean) formalizes auxiliary cardinality loss and suffix optimality; see exact CI status, not the paper theorem. Both universal obligations remain open.

## E95 — Canonical optimal chains and finite competitor envelope
[E95](BARRIERS/E95.md) partitions the actual integer graph into disjoint optimal chains; exactly one infinite chain would arise per divergent component. At the first loss of a fixed root n, a selected rival source is at most n+O(n^.97), independent of loss time. The finite candidate set does not guarantee any rival meets the path. [CompetitorEnvelope.lean](LEAN/CompetitorEnvelope.lean) formalizes scalar inequalities and same-word divisibility; see actual CI status. No unrestricted exclusion.

## E96 — Strongly sufficient section and actual return bounds
[E96](BARRIERS/E96.md) derives an exact mod-27 occupation inequality and logarithmic hit-or-descent deadline. [Return27.lean](LEAN/Return27.lean) passed hosted CI 47347276305; height and infinite-orbit conclusions remain paper proofs.

## Research engine
[ENGINE](ENGINE/README.md) contains a bounded exact certificate-synthesis and counterexample runner, verifier, tests and decision gates. It stops the fixed-weight modulus refinement via an all-lift paper argument and constructs arbitrarily long finite increasing first-return sequences. No autonomous proof, no scheduled writes, both universal obligations OPEN.
