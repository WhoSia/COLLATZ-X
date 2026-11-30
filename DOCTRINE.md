# Research doctrine

- Goal: a proof or disproof of the Collatz conjecture. No releases, version numbers, or numbered research rounds; commit meaningful changes continuously on main.
- E identifiers are permanent mathematical questions/failure cases, never recycled. Reconstruct E01–E32 from the 2026-11-30 discussion; correct errors transparently rather than erasing them.
- Python for exploratory exact arithmetic, Rust for independent algorithms and scale, Lean 4 for machine-checked proofs. Markdown, JSON, TOML and other data/configuration formats are not implementation languages.
- Status vocabulary: PROVED (with explicit scope and argument), REFUTED (explicit counterexample), BARRIER (restricted proof method), CONDITIONAL, OPEN, COMPUTATIONAL, AUDIT-PENDING. No unverified claim of novelty or proof.
- Evidence gates: precise quantifiers; independent counterexample search; exact arithmetic; independent reproduction; Lean check when appropriate (no sorry or unreviewed axioms); literature/withdrawal/correction audit. Distinguish mathematical proofs from experiments.
- Evaluate independently L (logical soundness), P (proof contribution), G (generalization), V (verification), N (novelty), each 0–1 or unknown; do not aggregate or interpret as probability of solving. Unknown novelty stays unknown.
- Public repository: cite published literature and identify preprints; do not publish private archives or copyrighted PDFs. Public bibliographic index here; document custody and missing literature in the existing private Drive ledger. Only actual documents, not bare GitHub repositories, belong in the missing-literature list.
- No GitHub Actions bot commits. Verify branch head, commit authorship and evidence. Do not add a release/tag merely to mark progress.
