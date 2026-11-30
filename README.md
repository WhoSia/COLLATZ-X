# COLLATZ-X

Independent, AI-assisted mathematical research on the Collatz conjecture.

**Status: OPEN. No proof or disproof is claimed.**

For positive integers use the shortcut map `U(n) = n/2` for even n, `(3n+1)/2` for odd n. The objective is to prove that every positive integer reaches 1, or to produce a rigorously verified counterexample.

## Research map

- [DOCTRINE.md](DOCTRINE.md): continuous commits, evidence and independent verification.
- [BARRIERS/INDEX.md](BARRIERS/INDEX.md): permanent E01–E33 research/error notebook and subsequent entries.
- THEORY/: lemmas and proof obligations.
- PYTHON/: exact arithmetic experiments.
- RUST/: independent computation and performance.
- LEAN/: formal proofs (only accepted after checking).
- EVIDENCE/: reproducible results; RESEARCH/: research decisions; LITERATURE/: citations and provenance.

No release numbering or version-driven milestones. E identifiers designate individual mathematical questions, not research rounds. Only Python, Rust and Lean are implementation languages. Markdown and data/configuration formats are permitted.

The repository distinguishes established results, local derivations, computational evidence, open conjectures and refuted hypotheses. Historical notes reconstructed from conversation are not peer-reviewed, and literature citations and prior computational claims require independent audit. AI assistance is disclosed; no author or reviewer credentials are implied.

## Current result

[E33 — CRT obstruction to fixed-depth bidirectional descent](BARRIERS/E33.md): local proof and 60 exact BFS checks; independent formalization and novelty audit pending. Reproduce the finite experiments with [PYTHON/README.md](PYTHON/README.md).
