# COLLATZ-X research engine

This is a bounded, deterministic experiment runner, not an automated proof of Collatz and not an autonomous AI research agent. It uses only Python standard library and exact integer arithmetic. It never writes to the proof notes, changes the conjecture status, or commits automatically.

## Run locally (Python 3.8+)

From repository root:
```powershell
cd ENGINE
python -m unittest -v
python engine.py --out run.json
python engine.py --verify run.json
python engine.py --power 5 --charge 8 --returns 32 --out extended.json
python engine.py --verify extended.json
```

Use a new output filename for each run; existing evidence is never overwritten. A partially written or malformed file must fail verification. Output is deterministic for a fixed source and budget, with source SHA256, full candidate list, all graph certificates, actual integer witnesses, and decision gate. Verification replays the certificates without calling the search routine. It shares the exact transition and weight definitions; it is not an independently implemented verifier or Lean proof.

## Search and evidence contracts

- Inputs: modulus 3^j (3 <= j <= 5), nonnegative integer charges p,q in a bounded square (2 <= max charge <= 8), and 1..32 finite return witnesses. No unbounded loops or external calls.
- Synthesis: max-plus relaxation on the unit residue graph. Each candidate has either a potential proving all edge inequalities or a strictly positive closed walk refuting such a potential in the relaxed graph. After |V| rounds, an improvement implies a positive closed subwalk: if every closed subwalk were nonpositive, removing loops from the improving walk would yield an at least as heavy shorter walk, contradicting the improvement. Independent certificate checks verify every edge or the complete closed walk.
- Actual integer witness: lift a prescribed finite parity word to its unique residue modulo 2^k and use CRT with 20 mod 27. Replay every exact parity and first-return event. This refutes a fixed finite-return descent claim, not Collatz.
- Decision: componentwise nondominated charge pairs, not invented scores. The same frontier on at least two tested moduli yields STOP_SAME_FRONT_IN_TESTED_RANGE. This is a work-budget decision only. The separate proof below gives the stronger all-lift obstruction for this particular family.
- Verification: verify rejects missing/reordered candidates, malformed proofs, altered source hashes, altered decisions, and incorrect actual return witnesses. The unittest suite exercises all parity words through length 8, 72 independent return controls, tampering, and budget enforcement.
- CI: read-only workflow research-engine.yml runs the default bounded round and replay; no write tokens, no auto commits, no scheduled task. Do not label a CI run successful without its actual result.

## Mathematical stop certificate: all powers of 3, not just the tested range

Fix the same charges and the same residue-27 events for all moduli:
w(r,b)=2b-1-p*[r mod 27=20]-q*[r mod 27=26 and b=1].

For any j>=3 the projection from unit residues mod 3^j to unit residues mod 27 commutes with both labeled shortcut transitions. A potential on the base graph lifts by composition, proving feasibility upstairs. Conversely, a positive closed walk in the base graph lifts as follows. Repeat its finite label word on any unit residue above the initial residue; each application returns to the same finite fiber. Iteration of this deterministic finite map eventually cycles, giving a closed walk upstairs consisting of a positive number of repetitions of the base walk. Its weight is strictly positive because each lifted edge has its base weight. Hence no potential upstairs can exist. This proves identical feasibility for every j>=3, provided the weights only depend on the projected edges. It does NOT rule out refined weights or actual digit-height constraints.

For p,q>=0, q>=1 is necessary by the odd self-loop at 26. The base walk 20 --odd--> 17 --odd--> 26 --even--> 13 --odd--> 20 has weight 2-p, hence p>=2 is necessary independently of q. E96's verified potential at (2,1) establishes sufficiency. Thus (2,1) is the unique componentwise minimum even for real nonnegative charges and every higher power of 3 in this fixed weight family. This is an elementary paper proof; not a new Lean verification. Stop this refinement branch, rather than increase j.

## Actual finite-return obstruction

For any L>=1 prescribe w=(111100)^L. The unique parity cylinder modulo 2^(6L) intersects n=20 mod27 by CRT; choose a positive representative. Each six-step block returns for the first time to 20: residues 20,17,26,26,26,13,20. Its affine transformation is (81n+65)/64, and all six intermediate states exceed the block start (four odd increases, then two halvings; the final value is >n). Consequently all L returns increase strictly. This is an exact construction for arbitrary finite L, not merely the 32 tested witnesses. The sources vary with L. It does not assert any fixed source realizes infinitely many such blocks; indeed the repeated-block divisibility 64^L | (17n+65) forbids that for a fixed positive n. No Collatz counterexample is constructed.

## Next engineering gates

1. Separate the exact verifier into a language-independent JSON contract, with Rust replay and generated Lean certificate adapters. Only promote to kernel-checked after actual hosted Lean receipts.
2. Add a bounded candidate registry for cross-return arithmetic, with premises, proof obligation, reference, counterexample class, stop reason and resource budget. Treat paper proofs, abstract countermodels and actual counterexamples as different statuses.
3. Add literature retrieval/indexing and deduplication against Drive holdings; preserve primary source URLs, exact sections and missing-literature entries. Never auto-mark a paper verified.
4. Add fixed-source research plugins only when a genuinely new invariant or pointwise forcing candidate is specified; no automatic expansion of failed modulus/depth searches. Keep both universal obligations OPEN until complete independently reviewed proofs.

Python controls search and reporting; Rust is intended for high-throughput exact replay, Lean for universal claims. No background service, self-modifying agent, or recurring scheduled research has been enabled.
