# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2026-12-30

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md) · [Strategy map](RESEARCH/STRATEGY_MAP.md). Both obligations — divergent positive orbits and nontrivial positive cycles — remain OPEN. The latest step (2026-12-30, E107) shows that the variable-depth identity census of the modified-map repair statements q ~ 3^h q - 1 is exactly Leen's canonical pair chain started at (h, -1): all 48 census rows agree, and the chain extends the census to depths 34–38 (shares 0.157, 0.057, 0.036). Conditionally on Leen's Theorems 7.2–7.3 the coverage tends to 1 with deficit of order t^(-1/2), but that is a Haar statement: it holds on the 2-adic integers, where q = -3 and q = -1 violate the repair statements, and 84–93% of positive odd q < 2^15 are never merged in this balanced way although the statements hold for them. MODIFIED_MAP_REPAIR therefore moves to Tier 4, and the router keeps FIVE_SEVEN_IMPLICATION alone at Tier 1; it needs a step that uses the sign of the additive constant and fails for 3x-1. See [E107](BARRIERS/E107.md); the previous step is [E106](BARRIERS/E106.md).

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

[`BARRIERS/`](BARRIERS) · [`CPP/`](CPP) · [`ENGINE/`](ENGINE) · [`EVIDENCE/`](EVIDENCE) · [`LEAN/`](LEAN) · [`LITERATURE/`](LITERATURE) · [`PYTHON/`](PYTHON) · [`RESEARCH/`](RESEARCH) · [`RUST/`](RUST) · [`THEORY/`](THEORY)

## Start here

[AGENTS.md](AGENTS.md) · [CLAUDE.md](CLAUDE.md) · [DOCTRINE.md](DOCTRINE.md)

## Earlier README

The full chronology that used to be on this page is unchanged in [README at 9af473a2](https://github.com/WhoSia/COLLATZ-X/blob/9af473a2fc61bbb7bc0202651d87f7d6591135c0/README.md). "Current" labels there describe their own dates.
