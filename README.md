# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2027-01-02

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md) · [Strategy map](RESEARCH/STRATEGY_MAP.md). Both obligations — divergent positive orbits and nontrivial positive cycles — remain OPEN. The latest steps are two sign-sensitive controls around FIVE_SEVEN_IMPLICATION. E108 (2026-12-31) shows 3x-1 breaks the 5/7 implication at q = 31 (224 of 3333 odd units at 10^4, 23549 of 333333 at 10^6) while 3x+1 gives 0, with the sign dictionary T_-(-n) = -T_+(n) checked in Lean. E109 (2027-01-01) censuses the 5q/7q merge for 3x+1 up to q <= 10^8: 0 counterexamples, every merge in the 1-basin (the gate is 8 with 99.62% of gm at 10^8), and m_pow2 <=> g5 != g7; but 3x-1 counterexamples also merge in the 1-basin (100%) with m_on_q = 0, so the 1-basin gate condition is vacuous and the discriminating statistic is the q-relative join (m_on_q 67.5% for 3x+1). Positivity enters only at Q > 0 (q = -31) and the sign of D = 2^n - 3^u (+1 for 3x+1, -1/-1/-139 for the three 3x-1 cycles). A universal forcing lemma for this first merge is false: q=1 converges, while the 5q/7q first merge is 5 and is not on the q orbit. Two revised first-descent meeting conditions also fail at q=17, as documented in [E110](BARRIERS/E110_NON_FIRST_MEETING_2027-01-01.md). Any remaining criterion needs a noncircular forcing mechanism. See [dependency audit](BARRIERS/RHIN_GATE_DEPENDENCIES_2027-01-01.md). See [E109](BARRIERS/E109.md) and [E108](BARRIERS/E108.md); earlier [E107](BARRIERS/E107.md).

E111 refutes two fixed-horizon meeting conditions at q=7 and q=11; a noncircular variable-horizon mechanism remains open. [Details](BARRIERS/E111_SIMULTANEOUS_RESIDUES_2027-01-01.md). E112 removes the 32-step bound: same-clock mod-8 agreement fails at every horizon for 1009 of 3333 eligible 3x+1 units q<=10^4 (first q=7; terminal 1<->2 phase parity), and the unbounded asynchronous meeting is equivalent to R(q)=1 under the arm premise. [Details](BARRIERS/E112_VARIABLE_HORIZON_2027-01-02.md). E113 independently rechecks finite claims of arXiv:1608.03600v9 (Markov counts k<=3, pi_2=(22,16,11,8,4,2)/63, characteristic polynomial k<=3, Table 5 terminal counts N<=10^6) with exact arithmetic; all match and no proof audit is claimed. [Details](BARRIERS/E113_PRATIHER_AUTOMATON_CHECK_2027-01-02.md). An exact-verification wave then rechecks the three December Collatz preprints: E114 reproduces Sharma Part II (Z_r to r=12, recursion (12) exactly to r=24, U*_r to r=3000, horizon-12000 Table 2 and Table 6 modular probabilities), E115 reproduces Sharma Part I (survivor sizes to 312455, Lemmas 2.4 and 5.2, Theorem 5.3 bound, pressure constants, Theorem 13.1 finite transfer), E116 evaluates Dhiman's first-order formulas over actual orbits up to its stated bounds, and E117 completes Pratiher's collision constants c_k and mixing-table checks for k<=5; all match printed values, with one second-digit rounding difference in a reported relative difference and no proof audit. E118 and E119 then check Chang arXiv:2603.11066v7: E118 gives an explicit counterexample to the stated per-odd-step known-zone decay (class x = 7 + 16t: Z_1 = 3, Z_2 = 2 against the stated Z_1 <= 2, Z_2 <= 0), and E119 shows the orbitwise equidistribution and mixing assumptions fail at n_0 = 1 under the printed universal domain (delta_3 = 3/4 > 0.557; the sum over K >= 3 diverges). Both refute quoted preprint statements, not Collatz; independent review is pending.

K3 near-Christoffel finite enumeration has Rust coverage through n=500 with zero nontrivial hits, including 50,092,806,756 words in n=311..500. Independent Rust/Python count and XOR agreement covers n<=310 and the isolated values 311, 350, 400, 450, 500. The n>300000 tail still depends on an unverified LMN citation; see [range evidence](EVIDENCE/near_christoffel_k3_range_311_500_2027-01-01.txt). Rhin's 1987 proposition was visually checked against the primary scan, while its proof remains unaudited.

- [E111](BARRIERS/E111_SIMULTANEOUS_RESIDUES_2027-01-01.md): first failures q=7 and 11 for 3x+1; q=215 and 31 for 3x-1.
- [E112](BARRIERS/E112_VARIABLE_HORIZON_2027-01-02.md): unbounded-horizon follow-up of E111; q=7 has no common mod-8 clock at any t.
- [E113](BARRIERS/E113_PRATIHER_AUTOMATON_CHECK_2027-01-02.md): independent exact recheck of arXiv:1608.03600v9 finite claims.
- [E114](BARRIERS/E114_SHARMA_SURVIVOR_CHECK_2027-01-02.md): independent exact recheck of arXiv:2612.47507v1 (Sharma Part II).
- [E115](BARRIERS/E115_SHARMA_DENOMINATOR_CHECK_2027-01-02.md): independent exact recheck of arXiv:2612.19161v1 (Sharma Part I).
- [E116](BARRIERS/E116_DHIMAN_DEFINABILITY_CHECK_2027-01-02.md): finite semantic check of arXiv:2612.47247v1 (Dhiman).
- [E117](BARRIERS/E117_PRATIHER_COLLISION_MIXING_CHECK_2027-01-02.md): residual collision-constant and mixing checks of arXiv:1608.03600v9, k<=5.
- [E118](BARRIERS/E118_CHANG_KNOWN_ZONE_2027-01-02.md): explicit counterexample to Chang's stated per-odd-step known-zone bound (x = 7 + 16t; exact fixed-bit counts 3 then 2).
- [E119](BARRIERS/E119_CHANG_FIXED_ORBIT_2027-01-02.md): orbitwise equidistribution and weak-mixing assumptions fail at n_0 = 1 (delta_3 = 3/4; sum over K >= 3 diverges).
- [K3 independent checks](EVIDENCE/near_christoffel_k3_spot_checks_2027-01-01.txt): Rust/Python counts and XOR match at n=311, 350, 400, 450, 500; other n in 311..500 are Rust-only.
- [FutureMeeting.lean](LEAN/FutureMeeting.lean): Lean 4.19.0 compiled, no sorry or axioms; meeting existence remains open.

## Research map

- [DOCTRINE.md](DOCTRINE.md): continuous commits, evidence and independent verification.
- [BARRIERS/INDEX.md](BARRIERS/INDEX.md): permanent E01–E71 research/error notebook and subsequent entries.
- THEORY/: lemmas and proof obligations.
- PYTHON/: exact arithmetic experiments.
- RUST/: independent computation and performance (independent cross-verification beside the preserved Python originals; `Cargo.toml` registers the binaries).
- LEAN/: formal proofs (only accepted after checking).
- EVIDENCE/: reproducible results; RESEARCH/: research decisions; LITERATURE/: citations and provenance.

No release numbering or version-driven milestones. E identifiers designate individual mathematical questions, not research rounds. Only Python, Rust and Lean are implementation languages. Markdown and data/configuration formats are permitted.

The repository distinguishes established results, local derivations, computational evidence, open conjectures and refuted hypotheses. Historical notes reconstructed from conversation are not peer-reviewed, and literature citations and prior computational claims require independent audit. AI assistance is disclosed; no author or reviewer credentials are implied.

## Research engine
[ENGINE](ENGINE/README.md) contains a bounded exact certificate-synthesis and counterexample runner, verifier, tests and decision gates. It stops the fixed-weight modulus refinement via an all-lift paper argument and constructs arbitrarily long finite increasing first-return sequences. No autonomous proof, no scheduled writes, both universal obligations OPEN.

## Map

[`BARRIERS/`](BARRIERS) · [`CPP/`](CPP) · [`ENGINE/`](ENGINE) · [`EVIDENCE/`](EVIDENCE) · [`LEAN/`](LEAN) · [`LITERATURE/`](LITERATURE) · [`PYTHON/`](PYTHON) · [`RESEARCH/`](RESEARCH) · [`RUST/`](RUST) · [`STRATEGY/`](STRATEGY) · [`THEORY/`](THEORY) · [`docs/`](docs) — see the [architecture map](docs/ARCHITECTURE_MAP.md) for folder roles, dependencies, gates and CI wiring.

## Start here

[AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [DOCTRINE.md](DOCTRINE.md) · [Architecture map](docs/ARCHITECTURE_MAP.md)

## Earlier README

The full chronology that used to be on this page is unchanged in [README at 9af473a2](https://github.com/WhoSia/COLLATZ-X/blob/9af473a2fc61bbb7bc0202651d87f7d6591135c0/README.md). "Current" labels there describe their own dates.
