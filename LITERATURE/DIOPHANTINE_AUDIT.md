# Diophantine tools audit — 2026-12-01

Question from Claude report 05: have arithmetic tools that genuinely link height and divisibility been used to study hypothetical divergent Collatz trajectories?

## Confirmed examples
- Jean-Louis Verger-Gaugry, Divergent Trajectories in the 3x+1 Problem and a S-Units Equation, arXiv:2611.14569 (2026), https://arxiv.org/abs/2611.14569. Read the abstract, introduction and relevant portions of sections 2–3 in the arXiv HTML rendering. Already held in Drive. Uses Bennett–Billerey finiteness for x+y=w z^k with bounded gcd(x,y), k>=2 and x,y,w integer S-units, applied to waves of consecutive odd iterates. Derives restrictions on prime sets associated to wave minima; does NOT exclude divergence. Some displayed equations are missing in the HTML rendering, so full proof audit is pending. E26/E27 are related elementary applications of S-unit finiteness, not new unconditional convergence results.
- Seyma Yaman Kayadibi, Critical-Line Tails and Summable Near-Return Costs in Accelerated Odd Collatz Dynamics, preprint v2 (2026), DOI 10.5281/zenodo.23227554, https://doi.org/10.2139/ssrn.7580519. Abstract confirms use of effective linear forms in two logarithms on near-return segments of hypothetical injective orbits; reports a summable inverse-power cost for sufficiently close suffix-minimum excursions. Abstract/metadata only verified, NOT proof or peer review. Direct PDF download failed DNS; no Drive title/identifier match; requested in the canonical missing ledger. Do not claim originality of related E61/E65 ideas.
- Simons & de Weger (2005), DOI 10.4064/aa117-1-3, and Hercher (2023) with 2026 corrigendum (journal page linked in THEORY/CYCLES.md), already held in Drive. These are cycle results, not divergence exclusion. Publisher/institutional metadata checked; full proof not replayed here.

## Concrete arithmetic attack to test, not a new equivalent reformulation
Let x be an odd suffix minimum on a hypothetical divergent odd orbit. Suppose r later odd steps lead to y>x, all intermediate x_i>=x, and total 2-adic valuation A. The exact real equation is Lambda = r ln 3 - A ln 2 = ln(y/x) - sum ln(1+1/(3x_i)), with Lambda !=0 for r>=1. Thus

|Lambda| <= ln(y/x)+r/(3x).

If y-x<=D for a fixed D>0, then |Lambda| <= (D+r/3)/x. Also |Lambda| small implies A=O(r); more directly A ln 2 <= r ln 3 + r/(3x), since y>x. A two-logarithm lower bound |Lambda| >= c r^(-kappa) for explicit c>0,kappa>0 therefore forces x <= c^(-1)(D+r/3)r^kappa. For D fixed this requires polynomially growing gap r in x. This is a conditional restriction for near returns, not a new proof of divergence exclusion; the constants are not computed and the requisite arbitrarily close returns have not been proved. Compare Kayadibi before extending.

For S-unit finiteness the rank must be fixed: E27 applies to fixed S and fixed r. Allowing S to grow with the orbit, or the number of summands to grow without bound, invalidates a direct finite-set conclusion. The hard part is to force a bounded-rank relation or infinitely many sufficiently constrained near returns from the actual integer orbit. Neither hypothesis has been established. Further work: read the held primary paper and obtain/review Kayadibi, test whether E65 gives any additional restriction on prime supports or near-return gaps. Do not claim the conditional restriction narrows the unsolved problem's difficulty.

Sources reviewed at differing levels: arXiv HTML partial text; Zenodo/SSRN abstract; publisher and institution bibliographic records. No exhaustive literature search or proof audit claimed.
