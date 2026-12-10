# Lean 4 formalization

E45.lean formalizes the parameterized shortcut coalescence identity, not a proof of the full least-counterexample theorem or Collatz. It imports Mathlib and has no intentional sorry or new axiom. The original local environment lacked lean/lake/elan and DNS prevented toolchain retrieval. That local block is superseded for E45 by the successful hosted receipt below.

In a compatible local Mathlib project, run `lake env lean /absolute/path/to/COLLATZ-X/LEAN/E45.lean`. The final `#print axioms e45` is intended for the dependency audit; capture the toolchain, mathlib revision, source hash, output and exit code. Use `python PYTHON/check_e45.py --lean-file LEAN/E45.lean --mathlib-project /path/to/mathlib/project --rust-file RUST/e45_independent.rs` from the repository root for the fail-closed combined gate. The Python replay alone does not prove the identity.

## Pinned executable environment

The `lean-toolchain` and `lakefile.toml` now pin Lean/Mathlib v4.19.0; `.github/workflows/verify-lemmas.yml` provides read-only Ubuntu runner verification and a separate Rust job. It has push/path and manual-dispatch triggers; no automatic commits or write credentials. The workflow now has the successful kernel-check receipt below.

On a network-connected WSL/Linux installation, install elan from the official Lean release, then from repository root run:

```sh
cd LEAN
lean --version
lake update
lake exe cache get
lake env lean E45.lean
```

Preserve `#print axioms` output, exit status, `git -C .lake/packages/mathlib rev-parse HEAD`, and `sha256sum E45.lean lean-toolchain lake-manifest.json`. The generated dependency lockfile is not yet present because local network access is unavailable. For hosted verification use Actions > Verify mathematical lemmas > Run workflow if an automatic run is not visible.


## Verification receipt (2026-12-02)
The parameterized shortcut coalescence theorem `CollatzX.e45` in LEAN/E45.lean (blob dc99098e89b61fc699942106ea010d0d2b946d3f) is kernel-checked, not the entire Collatz conjecture or every corollary in this note. GitHub Actions run 46684222676, tested commit 015292e0d5e9f28469472ad031e5c31859a1212c: https://github.com/WhoSia/COLLATZ-X/actions/runs/46684222676 . Lean job 142773605587: Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, full import, source SHA256 2b253ccf6e82f79291ef6362ee8d655aae76a842f813ff6bd6e9fcfafc953c14; `lake env lean E45.lean` passed, axioms propext, Classical.choice, Quot.sound, no sorryAx. Rust job 142773606306: pinned rustc 1.85.1, checked=250001; witnesses=125000. Comparison to e4ed48582741a899a64c10cc5fd5998eaf4bbe4a confirms neither proof nor Rust source changed. Independent external report 06 also reports minimal-import Lean 4.19.0 / same Mathlib, core-only variant (propext, Quot.sound), and Rust 1.97.0; those are additional reported evidence, not locally replayed here. Read-only CI; no bot commits.

## Reusable E89 arithmetic kernel (2026-12-04 KST)
`BlockLattice.lean` provides `evalDigits`, Bézout cancellation, small multiples, homogeneous zero rigidity, the normalized-span theorem, affine divisibility transport and a cyclic-extrema span bound over integers. All are universally quantified in their explicit hypotheses. Full `import Mathlib` verification passed in run [47136889484](https://github.com/WhoSia/COLLATZ-X/actions/runs/47136889484), commit 8028e73578e831f4516c9de2d540174293ec1a30, Lean job 144361309744. The file blob is 5166cfa6e752f48f12964d854a8d7742cca09c20, SHA256 a100e8926cab378238ab14ca043970f21ddaf4253378f3939689a4e8df0fd6e7. See `../EVIDENCE/lean_block_lattice_2026-12-04.txt` for checked axioms and pinned versions. No sorryAx; all five printed declarations use only standard Lean axioms. Rust job also passed E45's existing 250001 checks, not a Rust test for E89. The CI workflow now checks both Lean files and guards against sorryAx. Local reproduction: `cd LEAN; lake env lean BlockLattice.lean` in the pinned Mathlib environment. The reduction from actual Collatz blocks to the weighted-mean hypotheses remains a paper proof; do not advertise full E89 as formalized. Next formalization priority: derive the cycle closure numerator and gcd-reduced mean from actual block recurrences inside Lean, rather than duplicating more scalar algebra.

## E90 affine-cycle closure bridge
`CycleClosure.lean` imports the reusable `BlockLattice` Lake target. The workflow builds that target before checking the new file. It derives closure evaluation, the geometric factor, integral weighted mean via `Int.gcd_eq_gcd_ab`, and `closedChainSpan` from a closed affine Chain. The local normalized-edge and binary residue lemmas are separated from the paper-level reduction of arbitrary valuation lists. First run [47140093251](https://github.com/WhoSia/COLLATZ-X/actions/runs/47140093251) failed in `binaryLowHeightEdge`: `simp` transformed an equation into a disjunction that `nlinarith` could not use. `chainEval`, `geometricEval`, `cycleMean`, `closedChainSpan`, `sameDigitLarge` printed no `sorryAx` in that run, but the file check was not successful. The revision replaced broad simplification and added `normalizedStep`, `normalizedResidues`, `repeatedBinaryEdge`; see the subsequent run [47140707631](https://github.com/WhoSia/COLLATZ-X/actions/runs/47140707631) and final receipt. Reproduce in the pinned environment with `lake build BlockLattice` followed by `lake env lean CycleClosure.lean`. No local compiler; all kernel status must be based on actual hosted logs.

Corrected E90 run 47140707631 passed both jobs. Nine printed CycleClosure declarations use only standard Lean axioms, with no sorryAx. Hosted source SHA256 3d4bf0cff2740a6810df7dd29a9fbadbbc7e7c6ea37a53a049c6b4bc07ccf2d8. Full details in `../EVIDENCE/lean_cycle_closure_2026-12-04.txt`. This supersedes the first failed file check, not the limitations of the mathematical argument.

## E91 — exact variable valuation chains
`VariableClock.lean` imports BlockLattice, defines `ValStep` with exact equation, positive exponent and odd endpoints, and proves uniqueness of the exponent and successor. `ValChain` and `valEval` cover arbitrary variable-cost words. Additional theorems check closure, modular phase transport, gcd cofactor divisibility, numerator congruence and local state-gap identity. Full pinned Mathlib CI [47311055954](https://github.com/WhoSia/COLLATZ-X/actions/runs/47311055954) passed on the first run. Eight printed E91 declarations have no sorryAx; exact hosted SHA256 e6562006cd2f1b746fc8cab3401975600b5fd3ac5d316b359498e38d9651461e. See `../EVIDENCE/lean_variable_clock_2026-12-04.txt`. Reproduce using `lake build BlockLattice` and `lake env lean VariableClock.lean`. Odd-endpoint step existence, positivity, complete cyclic order/gcd/packing arguments and unrestricted Collatz are not formalized here. Next reuse ValChain for actual inverse-path reasoning instead of more restricted cycle alphabets.

## E92 — inverse words
`InverseWords.lean` imports the `VariableClock` Lake target. It develops the exact inverse affine equation, sufficiency of terminal integrality for positive odd paths, conversion to forward ValChain, strict slope descent, and first contracting prefix. CI run [47314351593](https://github.com/WhoSia/COLLATZ-X/actions/runs/47314351593) checks the file at commit 50b4fc026806fcaff3b540d94a7627b7eb649d7d; see exact result before claiming a kernel pass. The infinite Haar union estimate and its exact Python certificate are outside the Lean formalization. Reproduce with `lake build VariableClock` and `lake env lean InverseWords.lean` in the pinned environment.

E92 run 47314351593 passed both jobs on first run. Six audited InverseWords declarations use standard Lean axioms only, no sorryAx. Hosted SHA256 4846a6fcb74ccc5c1f3bc6cb6cea1ff1c22094cd877629c20a6146c6757f3f59; exact receipt in `../EVIDENCE/lean_inverse_words_2026-12-04.txt`. The counting/Haar estimate is not kernel-checked.

## E93 — forward record arithmetic
`RecordFrontier.lean` formalizes comparison of a forward prefix ratio with a full word ratio, positive growth of earlier prefixes, the final exponent of a first inverse contraction, and growth from a positive affine correction. CI [47316990227](https://github.com/WhoSia/COLLATZ-X/actions/runs/47316990227) checks commit c4d3c05dcca93fa3e5381a71880967563f4410a8. The full forward enumeration completeness, finite segment packing and threshold localization are paper proofs; the Python finite classification is separate. Verify the actual run before claiming kernel success. Reproduce with `lake env lean RecordFrontier.lean`.

E93 hosted run 47316990227 passed on first attempt. All five audited declarations have standard axioms only, no sorryAx. Receipt: `../EVIDENCE/lean_record_frontier_2026-12-04.txt`. Packing and threshold localization are not formalized.

## E94 — finite packing and suffix-invariant optimality
`OptimalPrefix.lean` checks cardinality loss under an almost-injective map, iterated loss, suffix scaling of the slope difference, preference transport, valuation-chain concatenation and inherited optimality. The first run [47321440591](https://github.com/WhoSia/COLLATZ-X/actions/runs/47321440591) failed at the quantified Optimal predicate; five auxiliary declarations printed standard axioms only, while optimalPrefix printed sorryAx due to the parse failure. Corrected source commit 25d7ac4390f9ca8e9ab165f36006d67930f15628, [run 47321901228](https://github.com/WhoSia/COLLATZ-X/actions/runs/47321901228); inspect result before marking the whole file checked. The orbit decomposition, entropy tails, density transfer and positive lower density remain paper proofs, not Lean theorems. The formal optimality predicate uses accelerated odd chains; even shortcut endpoints are handled in the paper proof. Reproduce with the pinned workflow or `lake build VariableClock` then `lake env lean OptimalPrefix.lean`.

E94 corrected run 47321901228 passed both jobs. Six audited declarations have no sorryAx; receipt `../EVIDENCE/lean_optimal_prefix_2026-12-04.txt`.

## E95 — finite competitor arithmetic
`CompetitorEnvelope.lean` formalizes the scalar affine source envelope, strict inequality for a larger rival, cancellation of powers of 3 modulo a power of 2, and the common valuation-word residue. First run 47325592967 failed in two rewrites; `sourceEnvelope` and `cancelThreePowerTwo` printed standard axioms only, but the full file did not pass. Explicit arithmetic rewrites repaired at 2381b6283631649764037e5e65ce79fc8cb64a25; corrected run [47325986789](https://github.com/WhoSia/COLLATZ-X/actions/runs/47325986789) tracked separately. The infinite chain decomposition and asymptotic envelope from shell packing are paper proofs.

E95 corrected run 47325986789 passed; four audited declarations without sorryAx. Receipt `../EVIDENCE/lean_competitor_envelope_2026-12-04.txt`.

## E96 — finite residue occupation certificate
`Return27.lean` uses kernel `decide` on Fin 27 and Bool, proves actual residue transport and arbitrary finite walk weight telescoping, checks exact rational cutoffs. First run [47347276305](https://github.com/WhoSia/COLLATZ-X/actions/runs/47347276305) passed both jobs. Six audited declarations without sorryAx, exit26 axiom-free. Hosted source SHA256 6127e2595b6302f52a6f39364bbe5c480386cbd423c0756d30c25f90b23a14e0. Receipt `../EVIDENCE/lean_return27_2026-12-04.txt`. Height/return deadline, sharpness and infinite occupation argument are paper proofs.


## Equal-clock reverse suffix order (2026-12-07)

`InverseWords.lean`, commit `0d2851ee3705d10836b5ea7fd48f379f53e7df33`, blob `7b1397d0d04a163c0ce48600f61f6cb7e1775d6b`, hosted SHA-256 `39dd63364cfd9c1a954a9133b91fca11c5f3948c967a8fe6526b0aec955fd422`. [Run 47805634278](https://github.com/WhoSia/COLLATZ-X/actions/runs/47805634278), Lean job 146582756632 and Rust job 146582756892: success on first attempt. Five printed new declarations: `suffixLELength` (propext); `suffixLEOffset`, `suffixLEOffsetEq`, `suffixLESourceOrder`, `suffixLESourceStrict` (propext, Classical.choice, Quot.sound). No sorryAx. Rust checks the existing E45 regression, not the new theorem. See `RESEARCH/REVERSE_SUFFIX_ORDER_AND_PROPORTIONAL_WINDOWS.md` for the mathematical scope; the proportional-window theorem and amplitude-minimizer corollary are hand proofs, not Lean theorems.


## E97 and H-clock arithmetic (2026-12-11 receipt)
Hosted run [48379632492](https://github.com/WhoSia/COLLATZ-X/actions/runs/48379632492), commit `4ab1d8c779a48d54a12eda7c92dbe49607638017`, Lean job 148573772544, Rust job 148573772950: both success. Exact Lean log reports 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b, CompetitorEnvelope.lean SHA256 f0bc1d3972d902bcfc71dfe7391de919d4bc1335927d762b500d09b9678d425f (blob f5c80ea670966d501b754fd9fbfcd28f2e302ea5). `collisionGap`, `collisionPacking`, `hClockOvershoot`, `hClockShellUnique`, `hClockCountStep` each depend only on propext, Classical.choice, Quot.sound; no sorryAx. The receipt applies to these exact declarations at the tested commit, not all later edits or entire paper results. The H-word recurrence, reciprocal shell sum, LP transfer and E97 word-level hypotheses remain unrefereed derivations. Rust is the E45 replay, not verification of the new H results.


## Canonical shortcut endpoint interval (2026-12-11)
[Run 48583475305](https://github.com/WhoSia/COLLATZ-X/actions/runs/48583475305), tested commit `63a16152a8febcd589e37178ff14508306233b3e`, Lean job 149283308522, Rust job 149283309312: both success. Lean 4.19.0 (6caaee842e94), Mathlib c44e0c8ee63ca166450922a373c7409c5d26b00b; exact `CompetitorEnvelope.lean` SHA256 ee5d72acd845324be12571cc7e42caa8031b141b4d8955198561e47dd651c0bd, blob 42d172e152ce3c7331abdb89e2fa5155683416ad. `shortcutBox`: propext, Quot.sound; `shortcutShift` and `canonicalShortcutEndpoint`: propext, Classical.choice, Quot.sound. No sorryAx. These prove the arbitrary finite integer shortcut-word interval and affine shift, including the endpoint bound missing from the independent Hexagon audit. No parity legality theorem, full row packing, DP, or reciprocal bound is claimed Lean-checked. Existing Rust replay is separate. All six prior H/E97 declarations retain the exact proof body; this receipt covers the new declarations explicitly.
