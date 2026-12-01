# Nontrivial positive cycles — OPEN

The full Collatz conjecture is equivalent to the conjunction of two statements: no divergent positive orbit; no positive cycle other than the trivial 1,2 shortcut cycle. A repeated state forces eventual periodicity; a nonrepeating positive-integer orbit tends to infinity since every bounded interval is finite. Excluding divergence alone is not enough.

For a positive odd accelerated cycle x_0,...,x_(r-1), let a_i=v2(3x_i+1), A=sum a_i, A_j=sum_{i<j} a_i. Exact closure gives

(2^A-3^r)x_0 = B = sum_{j=0}^{r-1} 3^(r-1-j) 2^A_j > 0.

Also Lambda=A ln 2-r ln 3=sum_i ln(1+1/(3x_i))>0. With M=min x_i, Lambda < r/(3M). Effective lower bounds for nonzero linear forms in two logarithms restrict possible r,A; since A is O(r) for positive cycles, they yield bounds depending on the period. A lower bound on M alone does not give an upper bound on r or rule out all cycles. Do not substitute the number of odd terms for the number of local minima.

Published baseline: Simons & de Weger (2005), Acta Arithmetica 117, 51–70, DOI 10.4064/aa117-1-3, gives bounds for m-cycles by transcendence methods and computational Diophantine approximation. Hercher (2023), JIS 26, Article 23.3.5, https://cs.uwaterloo.ca/journals/JIS/VOL26/Hercher/hercher5.html, excludes m<=91 conditional on the specified finite verification through 3*2^69, covered by the cited 2^71 floor in E49. The author supplies a June 14, 2026 corrigendum linked on the journal page. We have not independently replayed Hercher's proof or its correction in this audit; no new best-bound claim. m denotes local minima, not total period.

Current status: both branches OPEN; there is no complete proof route in this repository. Immediate research question for cycles: can the exact numerator divisibility and variable prime support restrict large m beyond the existing finite bound? No affirmative answer yet. Compare LITERATURE/DIOPHANTINE_AUDIT.md. No claim that another equivalent reformulation reduces difficulty.
