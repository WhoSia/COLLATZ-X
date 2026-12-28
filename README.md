# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2026-12-28

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md) · [Strategy map](RESEARCH/STRATEGY_MAP.md). Both obligations — divergent positive orbits and nontrivial positive cycles — remain OPEN. The latest step (2026-12-28, E104) closes the two divergence cards that E103 left at Tier 1. A multi-prefix coupling of forward records along one orbit is a condition on one residue, the length-L word of the first record, lying in the bottom window [0, 2^t), so it is no separate mechanism. Any bound that holds for every translate of that window is at least the largest translate count, hence at least 1; this covers completion through Fourier moduli and every discrepancy statement uniform over windows. For L = 8..22 the bottom window [0, 16) of the Pi_L residues is empty while a translate of the same length holds 3 points. The averaging step is kernel-checked in [LEAN/TranslationWindow.lean](LEAN/TranslationWindow.lean). The bottom-specific statement that remains, tau(n) <= C log2 n for the coefficient stopping time, is at least as strong as the conjecture. The router now ranks DENSITY_FOURIER_THRESHOLD, FIVE_SEVEN_IMPLICATION and MODIFIED_MAP_REPAIR at Tier 1. See [E104](BARRIERS/E104.md).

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
