# Dyadic density rigidity: reduction to summable basin defects

2026-12-07. Mathematical target: full Collatz, not a novelty claim. Paper proof below is elementary apart from the explicitly isolated external positive-lower-density theorem. The latter is a reported Lean formalization by Mazur, not independently rebuilt here.

## Exact refinement identity

Let U be shortcut Collatz. b(n) is the indicator of reaching 1, so b(2n)=b(n) and b(2n+1)=b(3n+2). Put I_k=[2^k,2^(k+1)) intersect N, delta_k=2^(-k) times the number of n in I_k with b(2n+1) != b(n). On [1,2), let F_k(t)=b(floor(2^k t)). Each parent cell has two equal-length children: even inherits its label, odd contributes exactly the parent/child mismatch. Hence ||F_(k+1)-F_k||_1=delta_k/2.

## Elementary rigidity lemma

If sum delta_k < infinity, the F_k form an L1-Cauchy sequence; its limit F is binary a.e. (e.g. a.e. subsequential convergence). Extend to (0,infty) using F(2t)=F(t); the step functions converge locally in L1 on (0,infty), since F_k(2^j t)=F_(k+j)(t) for fixed integer j and sufficiently large k.

For t in the kth cell with parent n, set G_k(t)=b(2n+1)=b(3n+2). Then ||G_k-F_k||_1=delta_k ->0, so G_k->F locally on [1,2). On the last third of every parent cell, G_k(t)=F_k(3t). Denote the union of those last thirds by L_k. Since F_k(3t)->F(3t) in L1([1,2)), the integral over L_k of |F(t)-F(3t)| tends to zero. The indicators of L_k converge weak-* against L1 functions to 1/3: first prove on continuous functions by uniform continuity on each parent cell, then approximate any L1 function by continuous functions. Thus integral |F(t)-F(3t)|=0. Extend by dyadic invariance to all positive t.

Write H(s)=F(2^s), a measurable 1-periodic function invariant under translation by log_2 3, irrational by unique factorization. Fourier coefficients obey c_j=(exp(2 pi i j log_2 3))c_j, hence all nonzero-index coefficients vanish. Fourier uniqueness gives H constant a.e.; since it is binary, F=0 or F=1 a.e. The shell densities then tend to that same value. Summing shell defects using geometric weights proves ordinary natural density 0 or 1, including partial final shells.

External premise P: every fixed positive target not divisible by 3 has ordinary Collatz predecessors of positive lower natural density. Mazur, Positive Lower Density of Collatz Predecessors, 2026-09-06, https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/ ; precise consequence https://www.proofatlas.ai/proofs/artifact.collatz.nonconvergence_positive_lower_density.v001.html . The public package reports Lean verification; independent build, theorem-to-map alignment and assumptions audit are not yet complete. Ordinary and shortcut basins of 1 agree. P at a=1 excludes density 0. If any positive counterexample exists, its orbit has a unit target (strip factors of 2, take an odd step); ordinary predecessors of that target cannot reach 1, so P excludes density 1. Therefore under P, summability of delta_k is equivalent to full Collatz. Conversely if Collatz holds all delta_k=0.

## Existing coalescence and the real obstacle

Petojević & Tamura (2026), arXiv:2611.39424, introduction and Theorems 13.19/13.49, report fixed-shift balanced merging tails of sharp order m^(-1/2); standard-map results credited to Said Duran and Leen. Balanced failure is an upper bound on actual basin mismatch, not a lower bound on mismatch. At m=k+1, I_k contains exactly a full set of residues modulo 2^k (the first k shortcut branches), so the consecutive-pair balanced failure estimate yields delta_k=O(k^(-1/2)) by counting n in I_k for pair (2n,2n+1): the even starting residues modulo 2^(k+1) exhaust the even half; conditional proportion <= twice unconditional proportion. The upper bound is not summable, and the balanced tail itself cannot simply be improved to summable order, since sharp lower bounds hold. Need ordinary unbalanced/asynchronous joins, or sharper basin mismatch controls. delta_k=O(k^(-1-epsilon)) suffices, but not proved. Do not treat numerical all-zero delta values on tested convergent inputs as progress toward this target.

Leen's natural-density existence theorem for finite-defect invariant sets is reported in Petojević–Tamura introduction (Theorem 2 of Brownian motion in Collatz orbits, DOI 10.5281/zenodo.23269488). If independently accepted, b has density d. Then any strong L1-convergent subsequence of F_k is enough: interval integrals tend to d times length, so the binary limit must be constant d=0 or 1. Moreover for fixed k, ||F_l-F_k||_1 -> d+(1-2d) integral F_k as l->infinity; taking k->infinity gives 2d(1-d). A counterexample under P therefore forces lack of strong L1 compactness and definite long-scale movement, despite small consecutive-scale defects. This is an alternative conditional formulation, not a proof of density-one.

## Threshold amplification (optional refinement, separate from dyadic proof)

In THRESHOLD_ANCESTOR_AMPLIFICATION.md, choose H=a0(2K+1)^(10/3) instead of a0(K+1)^(10/3). There are >=2K+1 terminal antichain leaves, of which >=K+1 avoid all forward orbits from [1,K]. Their inverse basins are disjoint: if a common predecessor reached both leaves, one leaf would forward-reach the other. All paths to root have odd states >K and intermediate even states >= next odd state; excluding the small-start forward orbits then guarantees the entire predecessor sets avoid [1,K]. Sum uniform bounded-predecessor lower bounds c(X/a)^gamma over clean leaves, obtaining for a divergent orbit and sufficiently large K, X>=C K^(13/3):
E_K(X) >= c' K (X/K^(13/3))^gamma.
This gains factor K over previous single-leaf estimate. The fixed-target linear bound P is NOT uniform in a and cannot be substituted with gamma=1 for moving K. Existing fixed-barrier upper bounds still do not close the gap. No claim of unconditional proof or novelty.

## Verification and custody

Prior corrected exponentTable commit 6043c81ecef1363b3f82560f7f4136a1ace5dae8 passed Actions run 47691956596. This note is a paper-level argument; no new Lean theorem or computational experiment has been executed in this turn. Next meaningful formalization is finite dyadic refinement identity, followed by L1 and irrational-rotation rigidity. Lean proof of external P and coalescence must be independently audited before use as certified dependencies.

Canonical Drive 00_MISSING_LITERATURE.txt (ID 1NtFbOpy9Mcv_f-f_iIr6adDuZQTyWoy1) updated in place, 16 existing entries preserved, 26 added (12 recovered previously pending + 14 new), total 42. Raw readback SHA256 d961900dad9e499008a60302a7a465ccc80e54957fb71473ae253acf95054609, 18080 bytes, UTF-8 BOM, LF, contiguous numbers, no triple LF. Two July Mazur PDFs already present in 00_INTAKE and not added as missing. Some older bibliographic leads are unresolved and explicitly marked in ledger; source access/independent checks remain pending. No duplicate remote ledger created. 
