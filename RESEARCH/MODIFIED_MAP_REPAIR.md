# Modified-map repair: a direct convergence reduction and its obstruction

## Research priority

The user explicitly directs that the engine must not become the object of research. Mathematical forcing mechanisms and complete proof obligations take priority; automation is a bounded supporting tool. No engine expansion in this round. Both universal obligations remain OPEN.

## Literature and scope

Oleg Vasilyev, Up or down at every integer: Collatz-type maps of arbitrary sets and the up-down graph, arXiv:2611.20344 (Nov 2026), https://arxiv.org/abs/2611.20344. Indexed excerpts of the abstract and section 6 report convergence after removing odd residues 9 and 15 mod16 from the set of up steps, and related smaller hitting sets. Direct HTML v2 open failed. The proof below independently verifies the particular modified map, rather than claiming the paper's theorem as ours. Related tripling implications: rStation Papers 227, 228, 232 (indexed excerpts, no full proof audit). Monks 2006 arithmetic progression sufficiency is merging sufficiency, not forward hitting. A related Lean formalization exists at https://github.com/tcosmo/Monks2006_lean (Mathlib v4.28.0 per indexed summary); no kernel check of it here. No new priority claim.

## 1. A convergent modified map

Let U be shortcut Collatz. Define V(x)=U(x) except at odd x=9 or15 mod16, where V(x)=(x+1)/2. Thus the down branch is ceil(x/2) for all down steps. A 16-state integer potential, indexed by residue r=0..15, is
  (6,4,6,2,6,4,3,0,6,4,6,2,6,4,3,0).
Let b=1 for an up step, else 0. For each r the two possible next residues are V(r) and V(r)+8 modulo16 (the actual affine slope numerator is odd). All 32 transitions satisfy
  5b-3 <= p(next)-p(r).
Consequently over k steps with s up steps, 5s-3k<=6.
If all states stay >=100, each step's actual multiplicative factor is at most (3^b/2)*(101/100). At k=100 the fifth power of the total factor is at most
  3^306 * 101^500 / (2^500 * 100^500) < 1.
The rational inequality and all potential edges were checked exactly. Thus for any start >=100 either the path drops below 100 or its 100th state is strictly smaller than the start. Direct computation for starts 1..99 reaches 1 in at most 21 steps. Strong induction proves every positive V orbit reaches 1. This is a rederivation of a reported prior result, not convergence of U.

## 2. Exact repair obligations

Write x~y iff the original positive U orbits meet (not necessarily at equal times). This is an equivalence relation by determinism. The Collatz conjecture holds iff each changed edge satisfies n~(n+1)/2 for n=9 or15 mod16: necessity is immediate, sufficiency follows by replacing the finite V path to 1 by equivalence steps under U.

For n odd let h=v2(n+1), n=2^h q-1 with q positive odd. The first h shortcut steps are odd and end at 3^h q-1. Meanwhile (n+1)/2=2^(h-1) q merges with q. Therefore the repair obligation is exactly
  q ~ 3^h q-1.
For n=9 mod16, h=1 and q=5 mod8. For n=15 mod16, h>=4 and all positive odd q occur.

All h>=4 can be reduced to h=4 and h=5. Indeed assuming q~81q-1 and q~243q-1 for every odd q, the h=4 assertion applied to 3q gives 3q~243q-1. Transitivity gives q~3q, hence q~3^j q for any j>=0. Apply h=4 to 3^(h-4)q to obtain the required h assertion. Thus the following three statements together are equivalent to the whole Collatz conjecture:
  A. q~3q-1 for odd q=5 mod8.
  B. q~81q-1 for all positive odd q.
  C. q~243q-1 for all positive odd q.
No proof of A,B,C is supplied. Do not assume tripling or replace coalescence by a one-way implication without a proof. This reduction may overlap existing tripling formulations.

## 3. Finite-depth repair obstruction on both classes

Extend U to integers for a modular comparison only. The negative orbit of -7 follows the cycle -7,-10,-5; the orbit of -3 is -3,-4,-2,-1,-1,... . Their residues mod16 are disjoint. For D>=6 set n=2^D-7, m=(n+1)/2=2^(D-1)-3. They are positive, n=9 mod16, and each follows the corresponding negative shadow modulo16 through D-5 steps: congruence modulo 2^e implies next-step congruence modulo 2^(e-1). Thus no meeting U^i(n)=U^j(m) is possible for 0<=i,j<=D-5. Similarly n=2^D-1 and m=2^(D-1) shadow the disjoint fixed points -1 and 0, for n=15 mod16. This proves that a fixed finite bound on both repair clocks is impossible, even for actual positive sources and even allowing unequal clocks. These are not counterexamples to eventual coalescence.

## 4. Exact affine identities and limited scan

For t>=0, exact symbolic paths give
  U^10(1024t+473)=U^9(512t+237)=81t+38;
  U^16(65536t+943)=U^15(32768t+472)=729t+11.
Both are valid on entire positive cylinders; the latter is n=15 mod16. The exact finite scan at modulus 65536 verifies identical affine expressions on 300/4096 cylinders in class 9 and 2/4096 in class 15 within the chosen clocks (D and D-1). This only counts affine identity matches, NOT actual merges by those clocks, eventual merges, or an asymptotic density of repairable integers. Both repairs were replayed at t=0..99, and 246 negative-shadow controls through D=128 passed.

## 5. Decision

The convergent modified map is useful because repairing its changed edges would settle BOTH cycles and divergence, not just a necessary condition on one branch. But fixed-depth repair is provably inadequate in both residue classes. Do not merely increase the modulus. Focus a subsequent mathematical investigation on variable-depth identities for the three explicit families and audit the existing tripling literature before attributing novelty. If no new forcing lemma results, switch to an independent approach rather than optimize this scan. No engine development, new Lean theorem or Rust check in this round; no claim of kernel verification or full literature audit.

Local exact checks: PYTHON/modified_repair.py, SHA256 6d12e99d08d1f4080469a04e1da14394324d8f16c662a6866a92820663b97505, blob 6ad18ce7da36778aab64151e6c2d9d6f95518c0f. Evidence in EVIDENCE/modified_repair.txt.
