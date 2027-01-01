# COLLATZ-X Architecture Map

Snapshot 2027-01-02 (base `f664db7c` plus E114–E117). Orientation only: this file moves or
deletes no artifact and changes no claim status. Both universal obligations (divergence and
nontrivial positive cycles) remain OPEN.

Snapshot counts: 12 top-level content folders, 7 workflows; `BARRIERS/` 119 files (E01–E117
plus INDEX and RHIN_GATE_DEPENDENCIES), `RESEARCH/` 65, `PYTHON/` 138, `EVIDENCE/` 107,
`LEAN/` 26 (22 `.lean`), `RUST/` 32 (27 `.rs`), `CPP/` 5, `ENGINE/` 4, `LITERATURE/` 2,
`STRATEGY/` 2, `THEORY/` 2, `docs/` 3.

## 1. Top-level layout

| Path | Role | Representative entry points | Evidence / gate status |
|---|---|---|---|
| `README.md` `AGENTS.md` `CLAUDE.md` `DOCTRINE.md` `.harness.json` | current status, research entry, co-researcher rules, binding doctrine, harness pointer | README "Active frontier"; AGENTS 4-step entry; DOCTRINE gates | narrative; not blob-pinned; `.harness.json` pins `verify_cmd` |
| `docs/` | session handoff, Lean coverage, this map | `HANDOFF_E111_2027-01-02.md`, `LEAN_COVERAGE_MAP.md`, `ARCHITECTURE_MAP.md` | orientation only; not in gate SCOPES |
| `BARRIERS/` | permanent E01–E117 research/error notebook | `INDEX.md`; `E108.md`, `E109.md`, `E110_...`, `E111_...`, `E112_...`, `E113_...`, `E114_...`, `E115_...`, `E116_...`, `E117_...`, `RHIN_GATE_DEPENDENCIES_2027-01-01.md` | in SCOPES: every E file is a claim artifact pinned by blob in `ACTIVE_FRONTIER.json`; `INDEX.md` is ROUTING |
| `RESEARCH/` | derivations, frontier state, attack cards, strategy map, router ranking inputs | `ACTIVE_FRONTIER.json`, `ATTACK_CARDS.md`, `STRATEGY_MAP.md`, `ROTATION_LOCALIZATION.md`, `REALITY_AUDIT_05.md` | in SCOPES: claim artifacts need blob pins; the 5 ROUTING files (`ACTIVE_FRONTIER.json`, `ATTACK_CARDS.md`, `STRATEGY_MAP.md`, `BARRIERS/INDEX.md`, `LEAN/README.md`) are exempt |
| `THEORY/` | cycle obligation and high-level lemmas | `CYCLES.md`, `README.md` | in SCOPES (claim-pinned or routing) |
| `PYTHON/` | reference exact-arithmetic experiments, oracles, gates | `research_gate.py`, `commit_attribution.py`, `e111_meeting_sensors.py`, `e112_variable_horizon_scan.py`, `pratiher_automaton_exact.py`, `pratiher_termination_check.py`, `sharma2_survivor_exact.py`, `sharma1_word_census.py`, `dhiman_definability_check.py`, `pratiher_collision_mixing_check.py`, `direction_router.py` | not blob-pinned; outputs recorded in `EVIDENCE/`; several `--self-test` run in CI |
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

## 2. Dependency and evidence flow

```mermaid
flowchart TD
    GOV["README / AGENTS / CLAUDE / DOCTRINE"] --> FR["RESEARCH/ACTIVE_FRONTIER.json"]
    FR --> ROUTE["RESEARCH/ATTACK_CARDS.md + STRATEGY_MAP.md"]
    ROUTE --> Q["BARRIERS/E###.md + RESEARCH/*.md claim artifacts"]
    STR["STRATEGY/*.json"] --> DIR["PYTHON/direction_router.py"]
    DIR --> EV["EVIDENCE/* receipts"]
    Q --> PY["PYTHON/* exact experiments"]
    PY --> EV
    PY --> RS["RUST/* independent replay"]
    RS --> EV
    Q --> LN["LEAN/*.lean kernel proofs"]
    LN --> EV
    Q -.->|"blob pin + status"| FR
    EV -.->|"quoted hashes"| Q
    LN -.->|"kernel_receipt"| FR
    CI[".github/workflows"] --> GATE["PYTHON/research_gate.py --self-test / --links"]
    CI --> ATTR["PYTHON/commit_attribution.py --check"]
    CI --> VER["verify-lemmas / research-engine / dedicated E111-K3 workflows"]
    GATE -.->|"reads"| FR
```

Direction: questions and obligations live in `RESEARCH/` and `BARRIERS/`; exact checks live in
`PYTHON/` (reference) and are independently replayed in `RUST/`; kernel statements live in
`LEAN/`; every number quoted in a claim has a receipt in `EVIDENCE/`. `ACTIVE_FRONTIER.json`
pins claim artifacts by git blob and records the single external review target (`MAZUR_P`).

## 3. Gate rules that shape the layout

- `PYTHON/research_gate.py` SCOPES = `RESEARCH`, `BARRIERS`, `THEORY`, `LEAN`. Any file added or
  changed there since `reviewed_head` must be a registered claim path with a matching blob pin,
  or a ROUTING file, or listed in `custody`. Editing a pinned artifact requires refreshing its
  `blob` pin in the same final HEAD; `EVIDENCE/`, `PYTHON/`, `RUST/`, `docs/`, `README.md` are
  outside SCOPES but their receipts are cited in claim review text.
- `research_gate.py --links` rejects private Drive and Notion URLs in tracked
  `.md/.json/.txt/.py` files (public arXiv/GitHub links are allowed).
- `commit_attribution.py --check BEFORE..AFTER` rejects Claude/AI attribution trailers. Commits
  go directly to `main` as `WhoSia <71053804+WhoSia@users.noreply.github.com>`, one file per
  commit, at most 100 changed lines per commit, fast-forward push only.
- CI `repo-policy.yml` runs `research_gate.py --self-test` and `--links` (not the full gate);
  the full `python3 -I PYTHON/research_gate.py` is an entry/exit check on a local checkout.

## 4. Workflows (`.github/workflows/`, read-only)

| Workflow | Trigger | What it verifies |
|---|---|---|
| `repo-policy.yml` | every push to `main`, dispatch | attribution self-test and commit range; `research_gate --self-test` and `--links`; self-tests of five_seven_si_check, shadow17_excess_oracle, ladder_nesting_barrier, fourier_label_check |
| `verify-lemmas.yml` | push on `LEAN/**`, `RUST/**`, `PYTHON/check_e45.py`; dispatch | Lean 4.19.0 on 18 listed files with sorryAx guard (Mathlib cache) + pinned Rust 1.85.1 replays (e45, near_christoffel_exhaustive `nce 275 30`, shadow17, stopping_survivors, five_seven_sign) |
| `research-engine.yml` | push on `ENGINE/**`, dispatch | bounded engine replay/tests |
| `e111-k3-samples.yml` | dispatch or self-file push | Python K3 samples n=311,350,400,450,500 compared to recorded Rust; `NonFirstMeeting.lean` + `FutureMeeting.lean` core Lean compile with axiom grep |
| `future-meeting-lean.yml` | dispatch or self-file push | `FutureMeeting.lean` on `NonFirstMeeting.lean`, no axioms/sorry, source sha256 |
| `k3-range-replay.yml` | dispatch or self-file push | Rust vs Python exact range n=300..310 diff and hits=0 |
| `k3-shards-e110.yml` | dispatch or self-file push | 19 K3 shards n=311..500 (10 per shard) and `NonFirstMeeting.lean` standalone compile |

## 5. Current frontier entry points (E111–E117 wave)

- Handoff: `docs/HANDOFF_E111_2027-01-02.md` (variable-horizon condition must state hypotheses
  and must not hold for the 3x-1 counterexamples; K3 n=311..500 Rust-only except 5 spot checks).
- Claims pinned in `RESEARCH/ACTIVE_FRONTIER.json`: `E111_FINITE_MEETING_SENSORS`,
  `E111_SHARED_FUTURE`, `E112_VARIABLE_HORIZON`, `E113_PRATIHER_CHECK`,
  `E114_SHARMA_SURVIVOR_CHECK`, `E115_SHARMA_DENOMINATOR_CHECK`,
  `E116_DHIMAN_DEFINABILITY_CHECK`, `E117_PRATIHER_COLLISION_MIXING_CHECK`,
  `NEAR_CHRISTOFFEL_K3`, `FIVE_SEVEN_GATE_CENSUS`, `SIGN_SENSITIVE_FIVE_SEVEN_BARRIER`.
- E111: `BARRIERS/E111_SIMULTANEOUS_RESIDUES_2027-01-01.md`, `PYTHON/e111_meeting_sensors.py`.
- E112: `BARRIERS/E112_VARIABLE_HORIZON_2027-01-02.md`,
  `PYTHON/e112_variable_horizon_scan.py 10000` (hA terminal-phase obstruction; hB circular).
- E113: `BARRIERS/E113_PRATIHER_AUTOMATON_CHECK_2027-01-02.md`,
  `PYTHON/pratiher_automaton_exact.py`, `PYTHON/pratiher_termination_check.py 1000000`.
- E114: `BARRIERS/E114_SHARMA_SURVIVOR_CHECK_2027-01-02.md`, `PYTHON/sharma2_survivor_exact.py`,
  `PYTHON/sharma2_survivor_horizon.py`, `PYTHON/sharma2_modular_table.py`.
- E115: `BARRIERS/E115_SHARMA_DENOMINATOR_CHECK_2027-01-02.md`, `PYTHON/sharma1_word_census.py`,
  `PYTHON/sharma1_transfer_check.py`.
- E116: `BARRIERS/E116_DHIMAN_DEFINABILITY_CHECK_2027-01-02.md`,
  `PYTHON/dhiman_definability_check.py`.
- E117: `BARRIERS/E117_PRATIHER_COLLISION_MIXING_CHECK_2027-01-02.md`,
  `PYTHON/pratiher_collision_mixing_check.py`.
- K3: `RUST/near_christoffel_exhaustive.rs` (k=3 path, optional NMIN 4th arg),
  `PYTHON/near_christoffel_k3_range_check.py`, `EVIDENCE/near_christoffel_k3_*`.
- Lean core: `LEAN/NonFirstMeeting.lean` (Reach, join_transfers_target),
  `LEAN/FutureMeeting.lean` (shared_future, no axioms), `LEAN/ParityClock.lean`,
  `LEAN/AttractorAudit.lean`; mapping notes in `docs/LEAN_COVERAGE_MAP.md` (base 884e71f;
  newer modules are recorded in `LEAN/README.md`).

## 6. Local checks

```sh
python3 -I PYTHON/research_gate.py --self-test   # 22 structural controls
python3 -I PYTHON/research_gate.py               # pins, routing, changed-file gate
python3 -I PYTHON/research_gate.py --links       # private-link guard
python3 -I PYTHON/commit_attribution.py --check <BEFORE>..<HEAD>
```
