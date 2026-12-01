# Reality audit 05 — response and superseding assessments

Claude report 05 (Drive, baseline 29caced, 2026-12-01) was read in full. Its sample checks are independent diagnostics, not peer review. The owner retains the objective of solving Collatz, not merely producing a barrier paper. No new solution, reduction in proof difficulty, or probability of success is claimed.

## Logical classification
- E63: conditional on the published floor and reciprocal certificate, every divergent component admits the indicated minimum-integer representative. With divergence or H_s→infinity retained, existence of such a constrained orbit is equivalent to divergence. No easier sufficient target established.
- E65: same conclusion unconditionally given E61, using the amplitude-minimal representative. With H_s→infinity retained, exact equivalent reformulation of divergence existence. Removing that condition may make the proposed exclusion stronger. No evidence of lower proof difficulty.
- E66: finite-band stabilization is a necessary conditional theorem. The proposed universal claim that every divergent component has infinitely many offsets in one bounded band would contradict it; such a claim is equivalent to nondivergence, and no mechanism is proved.
- E69–E70: real convergence / D-finiteness reformulation is equivalent to divergence exclusion / eventual periodicity, respectively. Eventual periodicity still leaves cycles. No easier target established.

## Evaluation reset
All historical L/P/G/V scores are archived judgments, not calibrated measurements. Do not use them to rank progress. New scores use one decimal place at most; P=0.1–0.3 for restatements, equivalent reductions and diagnostics; higher requires a demonstrably easier sufficient subproblem or elimination of a relevant infinite class beyond restatement. Unknown rather than invented precision. No numerical proof progress is certified by this audit.

| Entry | P (superseding provisional) | Reason |
|---|---:|---|
| E45 | 0.2 | explicit coalescence class; global exhaustion missing |
| E61–E62 | 0.3 | quantitative orbit sparsity / correction bound; no contradiction |
| E63 | 0.2 | necessary conditions and equivalent target |
| E65 | 0.2 | canonical representative, equivalent target |
| E66 | 0.2 | stabilization, forcing claim equivalent to nondivergence |
| E68–E71 | 0.2 | analytic identities and reformulations, no forced regularity |
| E72 | 0.2 | restricted meta-barrier |

All unlisted historical P values are withdrawn pending individual reevaluation, not presumed valid. No external calibration of L/G/V; use qualitative evidence status rather than retroactively inventing values.

## Verification
All legacy PROVED labels mean PROVED (unrefereed derivation), unless an exact Lean kernel receipt is attached. No prior result was Lean-checked. E45 source formalizes the parameterized coalescence identity; complete least-counterexample corollary not yet formalized. Rust direct replay source provided. The local gate executed the Python replay: 250001 starts, 125000 witnesses. Lean blocked (lake/Mathlib missing); Rust blocked (rustc missing); exit code 1. No successful formal or Rust check claimed. No release or bot commits.

## Scope and priorities
Cycle branch explicitly OPEN in THEORY/CYCLES.md; no complete solution route on either branch. Meta-barrier recorded as E72, preserving already existing E68–E71. It is scoped to the displayed models, not a universal theorem. Literature audit confirms applications of both requested tools to divergence-related problems. New equivalent reformulations paused; prioritize actual arithmetic bridges and independently verified lemmas. The original missing-literature ledger was updated after concurrent user edits were re-read. No Notion or Claude folder changes.
