# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

Two independent obligations remain open: exclude divergent positive orbits, and exclude nontrivial positive cycles. Neither has a complete proof route here. [Cycle track](THEORY/CYCLES.md). [Reality audit and superseding evaluations](RESEARCH/REALITY_AUDIT_05.md). Legacy PROVED labels designate unrefereed derivations, not kernel-checked proofs; see DOCTRINE.

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Active frontier — 2026-12-27

[Active state and dependency pins](RESEARCH/ACTIVE_FRONTIER.json) · [Research entry](AGENTS.md) · [Attack cards](RESEARCH/ATTACK_CARDS.md) · [Strategy map](RESEARCH/STRATEGY_MAP.md). Both obligations — divergent positive orbits and nontrivial positive cycles — remain OPEN. The latest step (2026-12-27, gate PINNING-SCOPE, E99) corrects the cycle-branch pinning proposition: its integer-free ratio clause M/m <= 2*3^d is refuted on rational real-map cycles by w = 0001 (cycle (8,4,2,1)/13, d = 3/4, M/m = 8 > 2*3^(3/4) = 4.559), and the proved replacement is log2(M/m) <= d log2 3 + 2 Lambda/ln 2, which holds on all 112,892 words with n <= 16; on integer cycles E49 restores log2(M/m) <= d log2 3 + 1 for u <= 3*2^71 ln 2/2. The density line stands at OFFSET_ONE_REDUCTION Corollary 5: under a level-one pair tail F_h <= A h^(-gamma), every frequency x >= omega(N)/N is controlled exactly when gamma > 1, the boundary x ~ c/N is not reached at any exponent, and the measured level-one tails decay far slower than h^(-1/2). The density line's known limit is unchanged: a density statement leaves an exceptional set that can hold a divergent orbit or a cycle. The next task is an actual integer implication with a named escape step, not another equivalent criterion.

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
