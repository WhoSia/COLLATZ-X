# Attack frontier — DFS with a broad queue

Objective: prove or disprove ordinary Collatz, both divergent positive orbits and nontrivial positive cycles. Do not mistake a finite sieve or equivalent formulation for progress. E-numbers are stable references, not milestones or a goal. Claude's reports are independent reviews, not authority; reproduce claims, inspect primary literature, and preserve valid disagreement.

| Card | Current depth | Next concrete obstacle / stop test |
|---|---|---|
| A — Integer windows and word complexity | Dubickas Thm 5 -> E75 CRT -> E76 mean/complexity inequality | Can actual positive orbits force sufficiently long repeats or controlled-height rational approximations? Low-complexity assumption is not universal. |
| B — Prime reuse / S-units | E73 fixed pool exclusion, E74 within-wave LCM | Cross-wave gcd and multiplicative rank; fixed rank must be proved, not assumed. |
| C — Cycles / rotation numerators | E77 balanced subclass -> single-prefix swap criterion | Read Knight, Halbeisen-Hungerbuhler and Christoffel extremizers; then multiple defects, arbitrary rotations. |
| D — Distribution and inverse trees | Tao, Terras/Everett, E58–E64 | Pointwise vs density and quantified escape mass; do not trade all for almost all. |
| E — Automata / formal languages | Yolcu-Aaronson-Heule, E70, E76 | Can a useful regularity property be forced, not imposed? Seek actual automatic-word obstructions. |
| F — Rational base / Diophantine approximation | Eliahou-Verger-Gaugry, Andrieu et al.; Evertse-Ferretti | Use simultaneous height/valuation constraints with fixed dimension; avoid applying a theorem to a moving coefficient family without uniform hypotheses. |
| G — Generalized maps / barrier controls | Vasilyev 2026 preprint identified | Study countermodels to transferring proofs from nearby maps; do not infer ordinary Collatz from modified dynamics. |

Selection rule: breadth-first maintain and periodically refresh candidates; depth-first pursue one concrete mathematical chain until proof, explicit obstruction, or a precisely stated dependency. Revisit alternate paths when stuck, without requiring novelty or accepting any review uncritically. Always inspect held primary text where available, mark abstract-only reads, and request missing relevant papers in the ONE existing Drive ledger. No invented proof scores; use the audit rubric and qualitative evidence.

Current DFS: A -> C. E75–E77 actual derivations and finite diagnostics. Next C: examine high-cycle and beyond-balanced rotation exclusions, then A/F: controlled approximations and Subspace theorem. Both universal branches remain OPEN.

## 2026-12-02 continuation

- C: Halbeisen–Hungerbühler (1997), Lemmas 4–5 and Corollary 1, and Fernández–Ibáñez (2026), Theorem 7.3 and Section 8, give the extremal framework. E78 quantifies the discrepancy deficit; exact rational control shows E77 does not automatically extend even to one defect. Next: D-divisibility versus weighted defects, or a sharper primary high-cycle theorem. Knight full text unavailable in this session; only excerpts checked.
- A: literature-first follow-up to Dubickas. rStation paper 173 reports superlinear complexity for rational aperiodic trajectories; post 105 reports a slope improvement via Bugeaud–Kim. These are unrefereed claims, not verified bounds. Full primary arguments required before adoption. Continue independent search for proof and publication status.
- Verification: E45 hosted full-Mathlib kernel pass and pinned Rust 1.85.1 pass verified at Actions run 46684222676. E55/E75 cross-references and E77 external audit evidence recorded.

## Literature-first continuation
C: Paper 113/v1 gives positive defect density, stronger than E78 alone. E79 strengthens its counting step, not the imported logarithmic-form exponent. Next: use exact weighted profiles together with modular closure or denominator bounds; stop if only an entropy constant changes without a conflicting upper bound. Related Paper 237 and Paper 218/v2 address other defect/mismatch metrics; do not conflate them.
A: Paper 173/v1 claims qualitative finite descent and superlinear parity complexity using Rauzy decomposition, S-unit equations and two Subspace Theorem applications. Paper 235 supplies effective horizons only in restricted regimes and leaves many-switch cores. Read public abstract/selected proof extracts and review, not full proof audited; do not promote to established theorem. Next: check fixed forms, denominator clearing, and uniformity of short/long decomposition.

## 2026-12-02 — resonant comparisons
C (priority 1.0): Paper 252/253 transition proof and E80 exact rational control. Stop optimizing window/defect constants or sign-only rules: even the whole complementary factor can vanish with arbitrarily high positive rational floors. Attack the remaining d=2^L-3^K divisibility through recurring crossing-anchor affine relations and valuation cylinders. Coprime total period/weight cases remain separate. Paper 217 and 259 recent abstracts/excerpts identify union-of-cycles reciprocal bounds and small discrepancy/order classifications; full proof not audited.
A/F (priority 1.0): retain divergent-track proof obligation. Audit actual hypotheses and proof of Paper 173/235, rather than treating low complexity as universal. E65 canonical amplitude and integer-height coupling still open. No claimed resolution.

## E81 — complete restricted family; switch back to general obligations
C: E80 family fully excluded via published Matveev bound, rational CF certificate, and exact finite checks. Close this parameter family; do not infer width-two exclusion for arbitrary walks. General attack must force polynomial anchor height and long valuation/repetition constraints, or exploit a different integer obstruction. A/F: Paper 173/235/236/240 concern low-complexity/Subspace methods; indexed statements inspected, direct pages cache miss. Preserve full divergence obligation; no unrestricted low-complexity assumption. Priority: general integer-realizability C and A/F, high; E80 optimization retired.

## E82 — transfer of repetition obstruction
C: E82 closes a mechanically distributed bounded-run crossing family using factor complexity and uniform height, rather than E81's long run. Stop further optimization of these artificial families: actual integrality has not been shown to force mechanical placement, bounded discrepancy or low complexity. Next general work should establish a constraint on arbitrary crossing walks (or reject this route). A/F: E55/E65–E76 reviewed; no new divergent-orbit exclusion in this loop. Restore A/F as primary next attack rather than count more solved control families. Both universal obligations OPEN.

## E83 — temporal separation, not forced recurrence
A/F: exact lattice certificate for any actual high-floor segment, not a constructed word. At floor 2^71 and additive endpoint displacement <=2^30, odd count >=72057431991 and shortcut clock >=114208327604. The zero-displacement bound is already known; Paper 224 and Paper 181 are close prior art. General fixed rational ratios outside the 2,3 multiplicative group require power-size clock separation by Matveev. No assertion that divergence forces a near return; E83 does not close A/F. Stop optimizing this clock unless it produces a genuine contradiction with another established condition. C remains open; both obligations remain OPEN.

## E84 — local rank at growing window length
B: read indexed Paper 137/138/160/163/182 and Yang citation. The gcd-product criterion is known, global rank bounds are stronger than local sqrt-log rank alone. E84 combines it with chronological excess cost to certify every state in density-one growing windows as multiplicatively independent on any hypothetical divergent orbit, also cyclic windows of a sequence of primitive cycles. No opposing upper bound. Stop optimizing rank constants; a genuine next target is a coupling of prime reuse to division costs that forces an incompatible condition, not the mere presence of many prime factors. A/F and C universal obligations remain OPEN.

## 2026-12-03 — E85: local rank-to-cost route retired
B: exact root-fibre criterion and finite Euler product for pairwise coprimality in any valuation cylinder. Arbitrarily many private primes per state are compatible with ANY finite word, and arbitrarily long all-one increasing segments can be pairwise coprime. Cost-matched nine-edge words of cost 14 can force reuse of 5 or admit positive-density pairwise-coprime realizations. Therefore no universal finite local high-rank/low-reuse implication forces excess division; do not retry by improving rank constants. The fixed-start question remains open. Next primary attack A/F: exploit actual integer height relative to growing combined congruence modulus, or independently audit a genuinely global result; retain C residual denominator obligation. No universal proof.
