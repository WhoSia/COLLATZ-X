# COLLATZ-X missing literature (public staging for the Drive ledger)

> **Drive-ledger sync (2026-12-23):** the single canonical lab-wide missing-literature ledger is the Google Drive file `00_INTAKE/00_MISSING_LITERATURE.txt` (file name and ledger title only here: `PYTHON/research_gate.py` rejects Drive/Notion URLs in `LITERATURE/MISSING_LITERATURE.md`). Check that ledger before adding an entry here; entries transferred to the Drive ledger leave this queue.

This file is the COLLATZ-X queue of documents that are cited or needed here but not held in the Research OS Drive. The canonical lab-wide ledger is still `00_INTAKE/00_MISSING_LITERATURE.txt` in Drive. An assistant that cannot write that ledger (for example Claude, whose Drive connector cannot edit it) records items here. An assistant with ledger write access (for example GPT) transfers them, then sets `drive_ledger` to the ledger number and date.

Rules (checked by `PYTHON/research_gate.py`):
- Public bibliographic data only: title, authors, year, venue, DOI, arXiv, rStation or publisher link. No Drive or Notion links, no file IDs, no PDFs.
- An entry under "Missing" needs a verified title and at least one verified DOI or full-text link. An item without a verified title or link goes under "Needs identification", with no guessed URL.
- Numbering is consecutive (M001, M002, ...; P001, ...). When an item is acquired and verified in Drive, delete its entry here and renumber; record the removal in "Ledger corrections" if the Drive ledger lists it.
- One entry per document version. Check by title, DOI and arXiv identifier before adding.

## Missing

None pending. M001–M003 (Ridout 1957, Ridout 1958, Rhin 1987) were acquired into Drive on 2026-12-23 and removed here; the Drive ledger read on 2026-12-23 no longer lists them.

## Needs identification

[P001] Behajaina & Paran (2023) — title unknown
- consumer: RESEARCH/FIXED_SCALE_DYADIC_DECISION.md
- note: distinct from Alon, Behajaina & Paran (2024), arXiv 2401.03210, which is held
- candidate: unconfirmed as of 2026-12-23, Behajaina & Paran, "The Collatz map analogue in polynomial rings and in completions", arXiv 2312.00390, not held in Drive; confirm that this is the work cited in FIXED_SCALE_DYADIC_DECISION.md before moving it to Missing

[P002] Knight (2026) — revision of "Collatz high cycles do not exist"
- consumer: RESEARCH/ATTACK_CARDS.md (card C), THEORY/CYCLES.md
- note: only HAL hal-04261183v1 (2023) is held; confirm whether a 2026 version exists before listing it as missing

[P003] rStation posts cited only by number
- consumer: RESEARCH/ATTACK_CARDS.md and linked notes
- numbers: 21v2, 21v3, 113v1, 137, 138, 148v1, 160, 163, 173, 178, 182, 196v1, 217, 235, 237, 248v1, 252, 253, 259, 270, 273
- note: none found by Drive title search on 2026-12-23; title, author and version must be read from rStation before listing under Missing

## Ledger corrections

None pending. Drive ledger read-back on 2026-12-23 after the lab-wide numbering-closed sync (48 entries [001]–[048], 20,425 B; the three entries the user acquired were removed before renumbering): it lists no COLLATZ-X item, consistent with the acquisitions above. Not added: Mazur "Positive Lower Density of Collatz Predecessors" v1.1 is a source-code supplement (ZIP), not a manuscript, and Mazur "Explicit Positive-Density Collatz Convergence in Logarithmic Time" v2.0 is superseded by the held v2.1, which preserves its mathematical body (ProofAtlas release pages, checked 2026-12-23).
