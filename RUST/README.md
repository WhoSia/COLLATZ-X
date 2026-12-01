# Rust verification

`e45_independent.rs` is a bounded direct shortcut replay, using checked u128 multiplication in the shortcut step. Run `rustc --edition=2021 -O RUST/e45_independent.rs -o /tmp/e45 && /tmp/e45` or use the Python combined gate described under LEAN/. Rust was not compiled or executed in the current environment because rustc is absent. No independent Rust result is claimed.

## Pinned compiler

`rust-toolchain.toml` selects Rust 1.85.1. From repository root on a network-connected Rustup installation, `cd RUST`, `rustup toolchain install 1.85.1 --profile minimal`, `rustc --version`, `rustc --edition=2021 -O e45_independent.rs -o /tmp/collatz-e45`, `/tmp/collatz-e45`. The read-only GitHub verification workflow includes these commands. No successful Rust run receipt was available in the current session.
