# COLLATZ-X Architecture Map

Snapshot 2027-01-02 (base `aad0eba7` plus E112/E113). Orientation only: this file moves or
deletes no artifact and changes no claim status. Both universal obligations (divergence and
nontrivial positive cycles) remain OPEN.

Snapshot counts: 12 top-level content folders, 7 workflows; `BARRIERS/` 115 files (E01–E113
plus INDEX and RHIN_GATE_DEPENDENCIES), `RESEARCH/` 65, `PYTHON/` 131, `EVIDENCE/` 103,
`LEAN/` 26 (22 `.lean`), `RUST/` 32 (27 `.rs`), `CPP/` 5, `ENGINE/` 4, `LITERATURE/` 2,
`STRATEGY/` 2, `THEORY/` 2, `docs/` 3.

## 1. Top-level layout

| Path | Role | Representative entry points | Evidence / gate status |
|---|---|---|---|
| `README.md` `AGENTS.md` `CLAUDE.md` `DOCTRINE.md` `.harness.json` | current status, research entry, co-researcher rules, binding doctrine, harness pointer | README "Active frontier"; AGENTS 4-step entry; DOCTRINE gates | narrative; not blob-pinned; `.harness.json` pins `verify_cmd` |
| `docs/` | session handoff, Lean coverage, this map | `HANDOFF_E111_2027-01-02.md`, `LEAN_COVERAGE_MAP.md`, `ARCHITECTURE_MAP.md` | orientation only; not in gate SCOPES |
| `BARRIERS/` | permanent E01–E113 research/error notebook | `INDEX.md`; `E108.md`, `E109.md`, `E110_...`, `E111_...`, `E112_...`, `E113_...`, `RHIN_GATE_DEPENDENCIES_2027-01-01.md` | in SCOPES: every E file is a claim artifact pinned by blob in `ACTIVE_FRONTIER.json`; `INDEX.md` is ROUTING |
| `RESEARCH/` | derivations, frontier state, attack cards, strategy map, router ranking inputs | `ACTIVE_FRONTIER.json`, `ATTACK_CARDS.md`, `STRATEGY_MAP.md`, `ROTATION_LOCALIZATION.md`, `REALITY_AUDIT_05.md` | in SCOPES: claim artifacts need blob pins; the 5 ROUTING files (`ACTIVE_FRONTIER.json`, `ATTACK_CARDS.md`, `STRATEGY_MAP.md`, `BARRIERS/INDEX.md`, `LEAN/README.md`) are exempt |
| `THEORY/` | cycle obligation and high-level lemmas | `CYCLES.md`, `README.md` | in SCOPES (claim-pinned or routing) |
| `PYTHON/` | reference exact-arithmetic experiments, oracles, gates | `research_gate.py`, `commit_attribution.py`, `e111_meeting_sensors.py`, `e112_variable_horizon_scan.py`, `pratiher_automaton_exact.py`, `pratiher_termination_check.py`, `direction_router.py` | not blob-pinned; outputs recorded in `EVIDENCE/`; several `--self-test` run in CI |
| `RUST/` | independent replay/performance, std-only, pinned 1.85.1 | `Cargo.toml` (autobins), `near_christoffel_exhaustive.rs`, `five_seven_gate/`, `five_seven_sign/`, `shadow17*.rs`, `level_one_chain_dp.rs`, `fourier_threshold_check/` | CI `verify-lemmas.yml` rust job (subset); receipts in `EVIDENCE/`; Python remains reference |
| `LEAN/` | Lean 4.19.0 kernel proofs | `FutureMeeting.lean`, `NonFirstMeeting.lean`, `ParityClock.lean`, `AttractorAudit.lean`, `SignSensitive.lean`, plus 17 Mathlib files listed in `verify-lemmas.yml` | in SCOPES: claim artifact with `kernel_receipt`; CI subset is 18 files + `SignSensitive`; newer core files run in dedicated workflows or locally |
| `CPP/` | legacy finite-cover C++ programs | `five_seven_cover.cpp`, `five_seven_direct_cover.cpp`, `four_arm_returns.cpp` | receipt-backed historical; not compiled in CI |
| `ENGINE/` | bounded certificate synthesis and counterexample runner | `engine.py`, `test_engine.py`, `README.md` | CI `research-engine.yml` on `ENGINE/**` |
| `EVIDENCE/` | reproducible receipts, tables, compiler logs | `near_christoffel_k3_*`, `five_seven_*`, `lean_*`, `e112_*`, `pratiher_*` | not in SCOPES; append-only preferred; hashes quoted in claim reviews |
| `LITERATURE/` | public bibliography and provenance only | `README.md`, `DIOPHANTINE_AUDIT.md` | no private links or PDFs (gate `--links`) |
| `STRATEGY/` | routing rubric and candidate list | `direction_rubric.json`, `direction_candidates_2026-12-27.json` | consumed by `PYTHON/direction_router.py` into `EVIDENCE/direction_ranking_*` |
| `.github/workflows/` | 7 read-only verification workflows | see section 4 | push/dispatch triggers; `permissions: contents: read`; no bot commits |
| `.githooks/` | commit-msg hook | `commit-msg` -> `PYTHON/commit_attribution.py --strip` | strips automatic Claude attribution trailers |
| `.claude/` | local tool settings | `settings.json` | tooling only |
