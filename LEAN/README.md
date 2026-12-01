# Lean 4 formalization

E45.lean is a draft of the parameterized shortcut coalescence identity, not a proof of the full least-counterexample theorem or Collatz. It imports Mathlib and has no intentional sorry or new axiom. The current environment has no lean/lake/elan and DNS prevents toolchain retrieval. No kernel verification is claimed.

In a compatible local Mathlib project, run `lake env lean /absolute/path/to/COLLATZ-X/LEAN/E45.lean`. The final `#print axioms e45` is intended for the dependency audit; capture the toolchain, mathlib revision, source hash, output and exit code. Use `python PYTHON/check_e45.py --lean-file LEAN/E45.lean --mathlib-project /path/to/mathlib/project --rust-file RUST/e45_independent.rs` from the repository root for the fail-closed combined gate. The Python replay alone does not prove the identity.

## Pinned executable environment

The `lean-toolchain` and `lakefile.toml` now pin Lean/Mathlib v4.19.0; `.github/workflows/verify-lemmas.yml` provides read-only Ubuntu runner verification and a separate Rust job. It has push/path and manual-dispatch triggers; no automatic commits or write credentials. The workflow file was created and read back, but no run receipt could be retrieved in this session. This is setup, not a kernel pass.

On a network-connected WSL/Linux installation, install elan from the official Lean release, then from repository root run:

```sh
cd LEAN
lean --version
lake update
lake exe cache get
lake env lean E45.lean
```

Preserve `#print axioms` output, exit status, `git -C .lake/packages/mathlib rev-parse HEAD`, and `sha256sum E45.lean lean-toolchain lake-manifest.json`. The generated dependency lockfile is not yet present because local network access is unavailable. For hosted verification use Actions > Verify mathematical lemmas > Run workflow if an automatic run is not visible.
