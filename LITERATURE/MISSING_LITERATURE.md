# COLLATZ-X missing literature (public staging for the Drive ledger)

This file is the COLLATZ-X queue of documents that are cited or needed here but not held in the Research OS Drive. The canonical lab-wide ledger is still `00_INTAKE/00_MISSING_LITERATURE.txt` in Drive. An assistant that cannot write that ledger (for example Claude, whose Drive connector cannot edit it) records items here. An assistant with ledger write access (for example GPT) transfers them, then sets `drive_ledger` to the ledger number and date.

Rules (checked by `PYTHON/research_gate.py`):
- Public bibliographic data only: title, authors, year, venue, DOI, arXiv, rStation or publisher link. No Drive or Notion links, no file IDs, no PDFs.
- An entry under "Missing" needs a verified title and at least one verified DOI or full-text link. An item without a verified title or link goes under "Needs identification", with no guessed URL.
- Numbering is consecutive (M001, M002, ...; P001, ...). When an item is acquired and verified in Drive, delete its entry here and renumber; record the removal in "Ledger corrections" if the Drive ledger lists it.
- One entry per document version. Check by title, DOI and arXiv identifier before adding.

## Missing

[M001] Ridout (1957) — Rational approximations to algebraic numbers
- venue: Mathematika 4(2), 125–131
- link: https://doi.org/10.1112/S0025579300001182
- tag: #COLLATZ-X / E86–E87 restricted numerator and denominator approximation
- consumer: BARRIERS/E86.md, BARRIERS/E87.md
- drive_ledger: pending
- note: publisher metadata checked 2026-12-03; Cambridge route gives an extract only; distinct from the 1958 paper

[M002] Ridout (1958) — The p-adic generalization of the Thue–Siegel–Roth theorem
- venue: Mathematika 5(1), 40–48
- link: https://doi.org/10.1112/S0025579300001339
- tag: #COLLATZ-X / E87 p-adic simultaneous approximation
- consumer: BARRIERS/E87.md
- drive_ledger: pending
- note: publisher metadata checked 2026-12-03; Wiley PDF inaccessible; supersedes the 2026-12-03 staging file RESEARCH/RIDOUT_MISSING_APPEND.txt

[M003] Rhin (1987) — Approximants de Padé et mesures effectives d'irrationalité
- venue: Séminaire de Théorie des Nombres, Paris 1985–86, Progress in Mathematics 71, Birkhäuser, Boston, 1987, 155–164
- link: https://doi.org/10.1007/978-1-4757-4267-1_11
- tag: #COLLATZ-X / effective lower bound for n ln 2 - u ln 3 (premise R of Corollary B')
- consumer: RESEARCH/ROTATION_LOCALIZATION.md
- drive_ledger: pending
- note: citation and DOI verified from the reference lists of the held Simons & de Weger (2005) and Sadeghi, Walker & Pasumarthi (2026); the Proposition on p.160 is used only as quoted by Simons & de Weger, Lemma 12

## Needs identification

[P001] Behajaina & Paran (2023) — title unknown
- consumer: RESEARCH/FIXED_SCALE_DYADIC_DECISION.md
- note: distinct from Alon, Behajaina & Paran (2024), arXiv 2401.03210, which is held

[P002] Knight (2026) — revision of "Collatz high cycles do not exist"
- consumer: RESEARCH/ATTACK_CARDS.md (card C), THEORY/CYCLES.md
- note: only HAL hal-04261183v1 (2023) is held; confirm whether a 2026 version exists before listing it as missing

[P003] rStation posts cited only by number
- consumer: RESEARCH/ATTACK_CARDS.md and linked notes
- numbers: 21v2, 21v3, 113v1, 137, 138, 148v1, 160, 163, 173, 178, 182, 196v1, 217, 235, 237, 248v1, 252, 253, 259, 270, 273
- note: none found by Drive title search on 2026-12-23; title, author and version must be read from rStation before listing under Missing

## Ledger corrections

Changes the next assistant with write access should make in the Drive ledger:
- Remove [007] Ellison (1971), "On a Theorem of S. Sivasankaranarayana Pillai": the Numdam PDF is now held in Drive.
- Do not add Waldschmidt (2009), "Perfect Powers: Pillai's works and their developments" (arXiv 0908.4031v1), or Fernández & Ibáñez (2026), arXiv 2607.24844v1: both are held.
- Add M001 and M002 above, then set their `drive_ledger` fields here.
