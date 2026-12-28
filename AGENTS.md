# COLLATZ-X research entry

Goal: prove or disprove Collatz. Divergence and nontrivial cycles remain OPEN. Read [DOCTRINE.md](DOCTRINE.md) for binding project policy; consult the authorized Research OS bootstrap, existing literature and independent audit receipts. Do not duplicate the global policy here.

1. Resolve current HEAD and [active frontier](RESEARCH/ACTIVE_FRONTIER.json); reconcile new audits (OPEN `incoming_audits` first) and changed dependencies.
2. Run the read-only structural gate and its self-test when a checkout is available (see DOCTRINE); otherwise use the documented connector fallback. A pass does not establish any theorem.
3. Select a direct proof bottleneck from [attack cards](RESEARCH/ATTACK_CARDS.md), run its falsifiable test, and apply its stop rule. Place any new route on the [strategy map](RESEARCH/STRATEGY_MAP.md) first (line, limit, escape step, model test, prior work). No invented proof status, finite-to-infinite extrapolation or novelty-driven detour.
4. Commit meaningful human-directed research changes; pin revised evidence, record actual checks and unresolved blockers, and preserve the single authorized literature ledger. No bot commits or automatic release.

## Before implementation

Apply [Language selection](DOCTRINE.md#language-selection) before creating a script. Identify the Lean proof obligation, Rust computation or existing Python library that best serves this task. Use only the parts needed.

## Short-command execution

Treat "continue/ㄱㄱ/계속/solve Collatz" as authorization for the current research track under DOCTRINE, not a request for a plan. Read the fresh frontier; use original literature and earlier failures to choose a falsifiable positive-integer proof task, execute and independently check it, save small meaningful changes promptly, pivot when the stop rule fires. If asked to improve guidance, amend the existing native doctrine rather than adding another framework. Exact source and execution receipts, honest blockers and both OPEN obligations are mandatory. Aim for frequent small commits (roughly 30 on a sufficiently substantial research pass), not artificial commit counts.

## Scope and upkeep (owner, 2026-12-25)

- After each commit run `git log -1 --format='%an <%ae> | %cn <%ce>%n%B'` and check identity and trailers. Fetch before pushing, push fast-forward only, and never rewrite history without the owner's approval.
- `README.md` holds the current state only. Replace the status text instead of stacking dated entries on top; history lives in Git, Drive and Notion.
- Extend an existing experiment or document before adding one. Actively work at most three lines at once; park one with a one-line reason before opening another.
- Handing work to another model: in the lab's Notion page, newest at the bottom, write sender, receiver, time, base commit and numbered requests. Re-read the page and fetch before saying what the other side did or did not do.

## Knowledge inbox

Shared by every AI working here (GPT and Claude). Chat memory does not carry over between sessions or providers; these pages do.

- Before substantive research: read the open list (「미처리 목록」) at the top of the Notion page "Research Telegram — Cross-Lab Knowledge Dispatch & Inbox". For each entry addressed to COLLATZ-X, read its source, record ACK, APPLIED (with an evidence link), DEFERRED or REJECTED (with a reason) under the telegram, and remove its line from the list. Also read this project's rows in the Paper Study Notes view 「연결 대기」 (view-mode query), judge each, record a one-line judgment in its 「연결 메모」 (if it changes the next step, apply it and add this project to 「관련 연구」), then remove this project's name from 「연결 대기」.
- Before reading a paper: search "Research OS — Paper Study Library" for an existing note and extend it instead of starting a new one.
- When finishing: if a result, counterexample, correction or method would change another project's next step, append a telegram (`RT-YYYYMMDD-NNN`, following the rules on that page) and add its line to the open list. Otherwise send no telegram: if a study note or result touches another project without changing its next step, set 「연결 대기」 to that project on the study note with a one-line 「연결 메모」. Never leave a cross-project link only in a chat report.
- Without Notion access, write "Inbox unchecked" in the report.

## Anti-Drift & Lean Context (H33)
- Pin at start (immutable across compactions): write 3–5 lines once — `GOAL` (exact user outcome), `KEEP/BAN` (hard constraints & exact IDs/terms), `VERIFY` (done criteria) — never paraphrase from summary memory; re-read the pinned block after any compaction/long gap.
- Log short, pointer-first: ≤1 line per step (`fact + ID/path/commit/hash + delta`); no prose recaps, pasted outputs, or stacked history (details live in Git/Drive/receipt).
- Read lean, preserve essence: load JSON/TOC/targeted diffs before full files; never trim hard constraints, exact numbers, or user prohibitions to save tokens.
