# Rust verification

`e45_independent.rs` is a bounded direct shortcut replay, using checked u128 multiplication in the shortcut step. Run `rustc --edition=2021 -O RUST/e45_independent.rs -o /tmp/e45 && /tmp/e45` or use the Python combined gate described under LEAN/. The original local environment lacked rustc; the hosted independent replay subsequently succeeded, as documented below.

## Pinned compiler

`rust-toolchain.toml` selects Rust 1.85.1. From repository root on a network-connected Rustup installation, `cd RUST`, `rustup toolchain install 1.85.1 --profile minimal`, `rustc --version`, `rustc --edition=2021 -O e45_independent.rs -o /tmp/collatz-e45`, `/tmp/collatz-e45`. The read-only GitHub verification workflow includes these commands. The successful pinned Rust receipt is recorded below.

## Cargo manifest and independent-check rule (2026-12-31)

`Cargo.toml` registers every standalone program in this directory as a binary target (`autobins = false`; sources stay at the RUST/ root, so every `rustc --edition=2021 -O` command below and in CI still works). Standard library only, no external dependencies, toolchain pinned to 1.85.1 by `rust-toolchain.toml`. From `RUST/`: `cargo build --release`, `cargo test --release`, `cargo clippy --release --all-targets`.

Rust here is independent cross-verification beside the Python originals, never a replacement: no `PYTHON/` file is deleted or retired, and the Python scripts remain the reference authority.


## Verification receipt (2026-12-02)
The parameterized shortcut coalescence theorem `CollatzX.e45` in LEAN/E45.lean (blob dc99098e89b61fc699942106ea010d0d2b946d3f) is kernel-checked, not the entire Collatz conjecture or every corollary in this note. GitHub Actions run 46684222676, tested commit 015292e0d5e9f28469472ad031e5c31859a1212c: https://github.com/WhoSia/COLLATZ-X/actions/runs/46684222676 . Lean job 142773605587: Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, full import, source SHA256 2b253ccf6e82f79291ef6362ee8d655aae76a842f813ff6bd6e9fcfafc953c14; `lake env lean E45.lean` passed, axioms propext, Classical.choice, Quot.sound, no sorryAx. Rust job 142773606306: pinned rustc 1.85.1, checked=250001; witnesses=125000. Comparison to e4ed48582741a899a64c10cc5fd5998eaf4bbe4a confirms neither proof nor Rust source changed. Independent external report 06 also reports minimal-import Lean 4.19.0 / same Mathlib, core-only variant (propext, Quot.sound), and Rust 1.97.0; those are additional reported evidence, not locally replayed here. Read-only CI; no bot commits.

## 343v1 supplement replay (2026-12-23)

`five_seven_si_replay.rs` replays the rStation 343v1 supporting-information cover for the elementary 5,7 implication. It tests every coarse unit cell by direct family replay and every leaf certificate, and requires that no unit cell modulo 2^8 3^11 is left uncovered. The supplement bytes are kept in project custody, not here. Run `rustc --edition=2021 -O RUST/five_seven_si_replay.rs -o /tmp/si && /tmp/si ARTIFACT_DIR` after gunzipping `c1294_fixed_pair_cover.txt.gz` there. Receipt: EVIDENCE/five_seven_si_replay_2026-12-23.txt.

## E106 chain DP accelerator (2026-12-30)

`level_one_chain_dp.rs` is the exact integer-weight DP of `chain_dp` in `PYTHON/level_one_constant_calibration_check.py` (E106 level-one pair chain), std only. The Python script runs the binary only when `COLLATZ_X_CHAIN_DP_BIN` names it, and otherwise keeps its own dict DP; no default path is searched. Build with `rustc --edition=2021 -O RUST/level_one_chain_dp.rs -o /tmp/collatz-level-one-chain-dp`, then run the check with `COLLATZ_X_CHAIN_DP_BIN=/tmp/collatz-level-one-chain-dp`. Rebuild after changing the source. Usage: `level_one_chain_dp K0 D0 H_MAX [--toward-zero]` prints `h w_h n_states odd_h` for h = 0..=H_MAX. Local receipt: every row for c = 0, 1, 2 to h = 33, the boundary states and the toward-zero control equal the Python DP; `--self-test` passes with and without the binary; the full check is 3.7 s instead of 28.5 s.

## Fourier threshold independent check (2026-12-31)

`fourier_threshold_check/` is a std-only Rust independent check of `PYTHON/fourier_threshold_check.py` (threshold controls E1-E6; RESEARCH/OFFSET_ONE_REDUCTION.md Corollary 5, BARRIERS/E105.md). It recomputes the same fixed inputs: residue tails over n mod 2^h, the E2 unrolled dilation bound with CPython-style `fsum`, the E3 threshold sums, the E4 mixed dilates, the E5 negative control, and the E6 canonical pair chain DP in packed i128 states with the ballot walk bound. The Python original is not modified. Build from `RUST/` with `cargo build --release --locked --bin fourier_threshold_check`, then run `target/release/fourier_threshold_check [--self-test]`; it prints the same 43-line receipt as the Python script.

Local receipt (2026-12-31, x86_64, rustc 1.85.1 release binary, Python 3.12.16, 7 interleaved runs): Python median 3495.3 ms (min 3453.6 ms) against Rust median 238.6 ms (min 226.9 ms), 14.65x median (15.22x min). Receipt parity: 43 lines, 202 integer tokens identical, 219 floating tokens with maximum absolute difference 1.0e-13 (two E2 `resid` values differ in the last printed digit; every residual stays below the shared 1e-8 bound), all pass/fail decisions identical, TOTAL PASS on both; `--self-test` stdout is byte-identical. Python remains authoritative and unchanged (sha256 f0085c4df4fc09846385f4b851f8d8025aae3b7b99e627816b38c308fe7264b8).

