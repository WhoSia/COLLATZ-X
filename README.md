# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2026-12-28

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md) · [Strategy map](RESEARCH/STRATEGY_MAP.md). Both obligations — divergent positive orbits and nontrivial positive cycles — remain OPEN. The latest step (2026-12-28, E103) closes the cycle-branch exponential-sum route CYCLE_BW_MOD_D. By Parseval, every family of N residues mod D = 2^n - 3^u has max_{a≠0}|S(a)| ≥ √(N(D−N)/(D−1)), so completion with any bound on the coefficients never gets below one solution. The registered n = 2003 estimate |S(a)| ≤ N·D^(−0.35) is false. The Lean core is kernel-checked in [LEAN/FourierCompletion.lean](LEAN/FourierCompletion.lean); Parseval is taken as a hypothesis there. E101's saving statement is corrected. The router now ranks DIVERGENCE_Q_UPPER and DIVERGENCE_SAME_ORBIT_COUPLING at Tier 1; no cycle-only card remains above Tier 4. See [E103](BARRIERS/E103.md).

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

## Research engine
[ENGINE](ENGINE/README.md) contains a bounded exact certificate-synthesis and counterexample runner, verifier, tests and decision gates. It stops the fixed-weight modulus refinement via an all-lift paper argument and constructs arbitrarily long finite increasing first-return sequences. No autonomous proof, no scheduled writes, both universal obligations OPEN.

## Map

[`BARRIERS/`](BARRIERS) · [`CPP/`](CPP) · [`ENGINE/`](ENGINE) · [`EVIDENCE/`](EVIDENCE) · [`LEAN/`](LEAN) · [`LITERATURE/`](LITERATURE) · [`PYTHON/`](PYTHON) · [`RESEARCH/`](RESEARCH) · [`RUST/`](RUST) · [`THEORY/`](THEORY)

## Start here

[AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [DOCTRINE.md](DOCTRINE.md)

## Earlier README

The full chronology that used to be on this page is unchanged in [README at 9af473a2](https://github.com/WhoSia/COLLATZ-X/blob/9af473a2fc61bbb7bc0202651d87f7d6591135c0/README.md). "Current" labels there describe their own dates.
