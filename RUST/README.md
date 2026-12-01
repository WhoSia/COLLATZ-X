# Rust verification

`e45_independent.rs` is a bounded direct shortcut replay, using checked u128 multiplication in the shortcut step. Run `rustc --edition=2021 -O RUST/e45_independent.rs -o /tmp/e45 && /tmp/e45` or use the Python combined gate described under LEAN/. Rust was not compiled or executed in the current environment because rustc is absent. No independent Rust result is claimed.

## Pinned compiler

`rust-toolchain.toml` selects Rust 1.85.1. From repository root on a network-connected Rustup installation, `cd RUST`, `rustup toolchain install 1.85.1 --profile minimal`, `rustc --version`, `rustc --edition=2021 -O e45_independent.rs -o /tmp/collatz-e45`, `/tmp/collatz-e45`. The read-only GitHub verification workflow includes these commands. No successful Rust run receipt was available in the current session.


## Verification receipt (2026-12-02)
The parameterized shortcut coalescence theorem `CollatzX.e45` in LEAN/E45.lean (blob dc99098e89b61fc699942106ea010d0d2b946d3f) is kernel-checked, not the entire Collatz conjecture or every corollary in this note. GitHub Actions run 46684222676, tested commit 015292e0d5e9f28469472ad031e5c31859a1212c: https://github.com/WhoSia/COLLATZ-X/actions/runs/46684222676 . Lean job 142773605587: Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, full import, source SHA256 2b253ccf6e82f79291ef6362ee8d655aae76a842f813ff6bd6e9fcfafc953c14; `lake env lean E45.lean` passed, axioms propext, Classical.choice, Quot.sound, no sorryAx. Rust job 142773606306: pinned rustc 1.85.1, checked=250001; witnesses=125000. Comparison to e4ed48582741a899a64c10cc5fd5998eaf4bbe4a confirms neither proof nor Rust source changed. Independent external report 06 also reports minimal-import Lean 4.19.0 / same Mathlib, core-only variant (propext, Quot.sound), and Rust 1.97.0; those are additional reported evidence, not locally replayed here. Read-only CI; no bot commits.
