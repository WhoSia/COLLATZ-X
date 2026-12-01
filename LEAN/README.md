# Lean 4 formalization

E45.lean is a draft of the parameterized shortcut coalescence identity, not a proof of the full least-counterexample theorem or Collatz. It imports Mathlib and has no intentional sorry or new axiom. The current environment has no lean/lake/elan and DNS prevents toolchain retrieval. No kernel verification is claimed.

In a compatible local Mathlib project, run `lake env lean /absolute/path/to/COLLATZ-X/LEAN/E45.lean`. The final `#print axioms e45` is intended for the dependency audit; capture the toolchain, mathlib revision, source hash, output and exit code. Use `python PYTHON/check_e45.py --lean-file LEAN/E45.lean --mathlib-project /path/to/mathlib/project --rust-file RUST/e45_independent.rs` from the repository root for the fail-closed combined gate. The Python replay alone does not prove the identity.
