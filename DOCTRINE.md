# Research doctrine

- Goal: a proof or disproof of the Collatz conjecture. No releases, version numbers, or numbered research rounds; commit meaningful changes continuously on main.
- E identifiers are permanent mathematical questions/failure cases, never recycled. Reconstruct E01–E32 from the 2026-11-30 discussion; correct errors transparently rather than erasing them.
- Python for exploratory exact arithmetic, Rust for independent algorithms and scale, Lean 4 for machine-checked proofs. Markdown, JSON, TOML and other data/configuration formats are not implementation languages.
- Status vocabulary: PROVED (with explicit scope and argument), REFUTED (explicit counterexample), BARRIER (restricted proof method), CONDITIONAL, OPEN, COMPUTATIONAL, AUDIT-PENDING. No unverified claim of proof.
- Evidence gates: precise quantifiers; independent counterexample search; exact arithmetic; independent reproduction; Lean check when appropriate (no sorry or unreviewed axioms); literature/withdrawal/correction audit. Distinguish mathematical proofs from experiments.
- Evaluate independently L (logical soundness), P (contribution to proving or disproving Collatz), G (generalization), V (verification), each 0–1 or unknown. Do not aggregate or interpret as probability of solving. Novelty is NOT a selection gate or scoring axis: rediscovering or combining known results is welcome if it helps solve the conjecture. Check citations for correctness, not prestige.
- Public repository: cite published literature and identify preprints; do not publish private archives or copyrighted PDFs. GitHub is the research record; Google Drive holds literature and supporting bytes. Notion Research OS Labs is registration only, not a research workspace. Public bibliographic index here; document custody and missing literature in the existing private Drive ledger. Only actual documents, not bare GitHub repositories, belong in the missing-literature list.
- No GitHub Actions bot commits. Verify branch head, commit authorship and evidence. Do not add a release/tag merely to mark progress.

## Solve-first stop rule (2026-12-01)
- Do not count a reduction of finite residue density as progress toward proving the universal conjecture. Use sieves only for testing, calibration and certified finite reductions.
- A proposed complete bridge must preserve the positive-integer hypotheses; test periodic rational/2-adic and mixed 2/3-adic models before extrapolation. A model surviving an auxiliary condition disproves only an inference that the condition alone is sufficient.
- Distinguish externally published verification limits from computations reproduced here. E49 admits Barina (2025) below 2^71 as a cited premise, not an independently replayed distributed computation.
- Record known antecedents as rediscoveries or variants. Novelty remains irrelevant to research selection; focus on the missing universal implication.
