# Research doctrine

- Goal: a proof or disproof of the Collatz conjecture. No releases, version numbers, or numbered research rounds; commit meaningful changes continuously on main.
- E identifiers are permanent mathematical questions/failure cases, never recycled. Reconstruct E01–E32 from the 2026-11-30 discussion; correct errors transparently rather than erasing them.
- Python for exploratory exact arithmetic, Rust for independent algorithms and scale, Lean 4 for machine-checked proofs. Markdown, JSON, TOML and other data/configuration formats are not implementation languages.
- Status vocabulary: PROVED (unrefereed derivation), PROVED (Lean-checked), REFUTED (explicit counterexample), BARRIER, CONDITIONAL, OPEN, COMPUTATIONAL, AUDIT-PENDING. All legacy PROVED labels mean unrefereed derivations unless an exact theorem, toolchain, successful kernel receipt, and dependency/axiom audit are attached. A draft or finite test is not Lean-checked.
- Evidence gates: precise quantifiers; independent counterexample search; exact arithmetic; independent reproduction; Lean check when appropriate (no sorry or unreviewed axioms); literature/withdrawal/correction audit. Distinguish mathematical proofs from experiments.
- Evaluate independently L (logical soundness), P (contribution to proving or disproving Collatz), G (generalization), V (verification), each 0–1 or unknown. Do not aggregate or interpret as probability of solving. Novelty is NOT a selection gate or scoring axis: rediscovering or combining known results is welcome if it helps solve the conjecture. Check citations for correctness, not prestige.
- Public repository: cite published literature and identify preprints; do not publish private archives or copyrighted PDFs. GitHub is the research record; Google Drive holds literature and supporting bytes. Notion Research OS Labs is registration only, not a research workspace. Public bibliographic index here; document custody and missing literature in the existing private Drive ledger. Only actual documents, not bare GitHub repositories, belong in the missing-literature list.
- No GitHub Actions bot commits. Verify branch head, commit authorship and evidence. Do not add a release/tag merely to mark progress.

## Solve-first stop rule (2026-12-01)
- Do not count a reduction of finite residue density as progress toward proving the universal conjecture. Use sieves only for testing, calibration and certified finite reductions.
- A proposed complete bridge must preserve the positive-integer hypotheses; test periodic rational/2-adic and mixed 2/3-adic models before extrapolation. A model surviving an auxiliary condition disproves only an inference that the condition alone is sufficient.
- Distinguish externally published verification limits from computations reproduced here. E49 admits Barina (2025) below 2^71 as a cited premise, not an independently replayed distributed computation.
- Record known antecedents as rediscoveries or variants. Novelty remains irrelevant to research selection; focus on the missing universal implication.

## Reality audit gate (2026-12-01)
- The full conjecture requires BOTH exclusion of divergent positive orbits and exclusion of nontrivial positive cycles. Both are OPEN; no complete solution route for either is known here. See THEORY/CYCLES.md.
- State for every purported proof reduction whether the target is logically equivalent, strictly weaker, stronger, or unclassified relative to the precise original target. Logical equivalence does not establish equal practical difficulty, but neither establishes an easier proof. Do not call reformulations substantial proof progress without an argument.
- E50/E57/E64/E67 motivate a restricted split-coordinate barrier, not a universal impossibility theorem. Require an explicit diagonal coupling to one positive integer or a justified way to infer it. E68–E71 already exist and are preserved; no new equivalent reformulations until scoring and Diophantine literature audit are addressed.
- Run independent verification before promoting a claim; missing compilers fail the relevant gate, never count as a pass. No bot commits or automatic release.
