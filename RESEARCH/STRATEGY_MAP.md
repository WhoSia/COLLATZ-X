# Strategy map — public proof lines and their known limits

2026-12-24. Research guidance, not a proof and not a claim. Both obligations (divergence, nontrivial positive cycles) remain OPEN. Every public result below proves a weakened form of one obligation (almost all starts, bounded number of local minima, a finite range). No public mechanism removes the weakening. Entries marked *abstract/README only* were not read in full. Use this file with [ATTACK_CARDS.md](ATTACK_CARDS.md): the cards hold live depth-first work; this map holds the landscape each new route must be placed on (see DOCTRINE, "Strategy map and new routes").

| Line | Established (public) | Known limit | Where the lab touches it |
|---|---|---|---|
| Density / almost all | Terras (1976) finite stopping time has natural density 1, Lean-formalized in `lechmazur/terras_density_one` (Lean 4.30.0-rc2; README read). Tao, arXiv 1909.03562 (Forum Math. Pi 2022): Col_min(N) < f(N) for almost all N in log density, any f -> infinity. Mazur (ProofAtlas, v2 2026-07-21, unrefereed) claims natural density and log time with a Lean formalization. Consecutive-pair coalescence (Gao 1993 conjecture): Said Duran, Zenodo 10.5281/zenodo.23003524 (v1 2026-09-27, unrefereed), qualitative proof in Lean 4.32.2 (paper read; build not replayed); Leen, *Gao's Dyadic Density-One Coalescence Conjecture* (Oct 2026, unrefereed), rate k^(-1/2) from the pair absorption bound. | Tao, Remark 1.4: a uniform bound C_0 for almost all N is "almost as hard" as the conjecture. A density-one statement leaves a measure-zero exceptional set, which can contain a divergent orbit or a cycle. OFFSET_ONE_REDUCTION Corollary 5: the dilation unrolling of invariant labels stops at x ~ c/N for every tail exponent. | Card D; `MAZUR_P` is the single external review target. `OFFSET_ONE_REDUCTION` Corollaries 3–5: Fourier uniformity off 0, and under a level-one pair tail F_h <= A h^{-gamma} the unrolling closes every frequency above N^{-1+o(1)} exactly when gamma > 1 (FOURIER_THRESHOLD). |
| Predecessor density | Krasikov–Lagarias (2003): at least x^0.84 integers below x reach 1. Tavares, arXiv 2608.27617 (unrefereed): Wirsching Conjectures 1 and 3, Conjecture 2 open. | Exponent 1 still would not give all integers. | E59, INTERVAL_RESIDUE_TRANSPORT, BOUNDED_RESIDUE_ROUTING. |
| Cycle exclusion | Simons–de Weger (2005); Hercher (2023, J. Integer Seq. 26, 23.3.5, corrigendum 2026): no m-cycles with m <= 91, using linear forms in logarithms and the verification bound. Public Lean: m <= 34 and Christoffel/balanced cycles for all m (`IgnatiusPang/collatz-lean4-verified`, README only). | Every exclusion is for a restricted family (bounded m, bounded discrepancy, Christoffel neighbours). Effective lower bounds for 2^n - 3^u lose a power of n, so families with m growing in proportion to n are out of reach. | Card C, THEORY/CYCLES.md, ROTATION_LOCALIZATION, E77–E81. The frontier stop rule already forbids extending restricted families. BOUNDED_DISC_SCALE_PINNING corrected 2026-12-27 (E99): M/m <= 2*3^d fails on rational real-map cycles (w=0001); the Lambda-term form log2(M/m) <= d log2 3 + 2 Lambda/ln 2 holds, and the integer-cycle +1 form needs the E49 small-Lambda range. E100 (2026-12-27): integer-only cycle-minimum bounds from residue classes and agreement runs cap at 16 n/(K-1) and 4096 n^6/(K-1) on d<2 words. E101: census of D | B(w) over band words (d<2, n<=36; d<1.214, n<=52) has zero primitive solutions; at n=2003 the band family is D^0.6475, so the saving below D is D^0.3522. |
| Computation | Barina, J. Supercomput. 81, 810 (2025): all starts below 2^71 converge. | A finite range proves nothing universal. | E49 (cited premise, not replayed); RUST exhaustive checks. |
| 2-adic dynamics | The map extends continuously to Z_2 and is conjugate to the shift on parity sequences (Lagarias; Bernstein–Lagarias; *survey only*). | Every parity sequence occurs in Z_2. A parity-only or 2-adic-only argument cannot exclude divergence. | DOCTRINE solve-first rule (periodic rational / 2-adic / mixed models); E72; OCCUPATION_PER_ORBIT_REDUCTION part (d). E102 (2026-12-27): the Terras residue census of Pi_t (t<=30) shows the one-point value-prefix coupling removes only a factor e from the ladder count; H(1/log2 3) = 0.94996 unchanged. |
| Rewriting / SAT | Yolcu–Aaronson–Heule, arXiv 2105.14697 (J. Autom. Reasoning 2023): a string rewriting system whose termination is equivalent to Collatz; automatic proofs of weakenings by matrix interpretations; the unary system has no natural matrix interpretation proof. | No interpretation is known for the equivalent system. | Card E. Cheap to reproduce as an independent check of a restricted family. |
| Generalized maps / undecidability | Conway (1972) encodes Minsky machines in generalized Collatz maps. Kurtz–Simon (TAMC 2007, LNCS 4484): the generalized Collatz problem is Pi^0_2-complete. | An argument that uses no property specific to 3x+1 also covers generalized maps, so it cannot settle the conjecture. | Card G; ATTACK_CARDS q-uniformity and sign-sensitivity notes (3x-1 and 3x+q have cycles; divergence is conjectured absent for every 3x+q). |
| Formal verification | Several public Lean Collatz libraries (below). July 2026: a "disproof" (CollatzLean, Lean 4.32.1) passed the Lean kernel and the independent checker nanoda through two distinct bugs; the kernel fix was issue #14576. Ordinary Lean code could not trigger it. | A kernel pass checks the stated theorem, not that the statement matches the claim. | LEAN/ (Lean 4.19.0 pin), CI sorryAx guard. |

## Entry filters for a new route

A new route (attack card, E entry or frontier claim that aims at either obligation) records, before work starts:

1. **Line.** Which row above it belongs to, and the known limit in that row.
2. **Escape.** The specific step that is meant to get past that limit. If none is named, the route is a refinement of the row, and its expected value is a restricted result.
3. **Model test.** Whether the argument still runs on the periodic rational / 2-adic / mixed models (DOCTRINE) and on 3x+q, 3x-1 or 5x+1 where they apply (cycles must be sign-sensitive; divergence arguments must couple integrality with archimedean size). An argument that survives a model where the conclusion is false is rejected.
4. **Prior work.** A search of the public Lean libraries below and the cited literature for the same statement; overlap is recorded as a rediscovery or an import, not a new result.

## Public Lean Collatz libraries to check against

Check by theorem statement, not by name. README claims are the authors' own.

- `lechmazur/terras_density_one` — Terras density-one theorem (`TerrasDensity.finiteStoppingTime_natDensity_one`).
- `IgnatiusPang/collatz-lean4-verified` — cycle exclusion (m <= 34, balanced and Christoffel cycles), irrationality measure for log2 3, and a Barrier Ledger B-01–B-55 of machine-checked no-go statements. Compare with BARRIERS/ before adding an E entry about a strategy obstruction.
- `visvirial/collatz-conjecture-lean`, `Kino1994/collatz-terras-lean`, `marsgwar/collatz`, `moreisee/collatz-conjecture-lean` — not yet read.
- Said Duran, Zenodo 10.5281/zenodo.23003500 (Lean 4.32.2, Mathlib 905b95818eb3) — consecutive-pair chain exactness `TejonasGao.canon_paso`, almost sure absorption `MartasGao.martas`, Gao's conjecture `GaoEnunciado.conjetura_gao`. Compare before adding pair-process Lean lemmas (see OFFSET_ONE_REDUCTION).
- Mazur ProofAtlas archives (the `MAZUR_P` target).

## Automatic direction routing (2026-12-27)

The rubric in `STRATEGY/direction_rubric.json` turns the entry filters above into five non-compensating hard gates (OBLIGATION_TARGET, USES_INTEGRALITY, NOT_REFUTED, NOT_EXHAUSTED_BARRIER, HAS_FALSIFIABLE_NEXT_TEST) and a five-axis ordinal vector (integrality, escape, falsifiability, model_test, leverage, each 0, 0.5 or 1), after which `PYTHON/direction_router.py` assigns Pareto non-dominated layers and prints Tier 1-4 with no weighted sum. Running `python3 -I PYTHON/direction_router.py --candidates STRATEGY/direction_candidates_2026-12-27.json --format md` reproduces `EVIDENCE/direction_ranking_2026-12-27.md`, where the E99 pinning ratio clause enters as a refuted real-map-agnostic card and is blocked at Tier 4 automatically. After the Tier 1 assault of 2026-12-27 (E100-E102) the ranking has Tier 1 `CYCLE_BW_MOD_D` only, Tier 2 `DIVERGENCE_Q_UPPER` and `DIVERGENCE_SAME_ORBIT_COUPLING`, Tier 3 `DENSITY_FOURIER_THRESHOLD`, `FIVE_SEVEN_IMPLICATION`, `MODIFIED_MAP_REPAIR` and `TRIPLING_PROPAGATION`, and 15 blocked cards including `CYCLE_INTEGER_M_LOWER` (stopped by E100). The output is guidance only and changes no claim status: both universal obligations remain OPEN.

## Sources

- Tao: https://arxiv.org/abs/1909.03562
- Mazur v2: https://www.proofatlas.ai/papers/natural-density-log-time-collatz/Mazur_Natural_Density_Collatz_Orbits_in_Logarithmic_Time_v2.pdf
- Terras Lean: https://github.com/lechmazur/terras_density_one
- Krasikov–Lagarias: https://arxiv.org/abs/math/0205002
- Tavares: https://arxiv.org/abs/2608.27617
- Hercher: https://arxiv.org/abs/2201.00406
- Barina: https://doi.org/10.1007/s11227-025-07337-0
- Said Duran: https://doi.org/10.5281/zenodo.23003524 ; Lean sources https://doi.org/10.5281/zenodo.23003500
- Yolcu–Aaronson–Heule: https://arxiv.org/abs/2105.14697
- Kurtz–Simon: https://researchr.org/publication/KurtzS07 (summary: https://wiki.bbchallenge.org/wiki/Generalized_Collatz_Problem)
- Lagarias, annotated bibliography II: https://arxiv.org/abs/math/0608208
- Lean libraries: https://github.com/IgnatiusPang/collatz-lean4-verified , https://github.com/visvirial/collatz-conjecture-lean , https://github.com/Kino1994/collatz-terras-lean
- Lean kernel incident: https://aibacon.net/posts/lean-kernel-soundness-bug-ai-collatz-disproof-two-checkers.html ; Paulson, https://lawrencecpaulson.github.io/2026/07/30/Collatz.html
