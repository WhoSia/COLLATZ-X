# Occupation excess and record growth on divergent components

Status: CONDITIONAL on Valbuena (2026), *Collatz Basin Densities and Canonical Traces from First-Passage Stabilization*, preprint 2026-10-07, §§13–15 (Theorems 28–30, especially proof of Theorem 30). Main text now held. Upstream inputs of Mazur, Duran and first-passage stabilization not independently audited. This is a strengthening of the occupation accounting in Theorem 30, not a proof of the conjecture or an originality claim.

Write S for the accelerated odd map. Let D_N denote the author's weighted first-visit density, A(R)=sum_{N odd<=R}D_N, lambda=log(4/3) with natural logs. For odd unit u on a divergent orbit let P_inf(u) be the finite correction product used in Theorem 30 and c_u=D_u/P_inf(u)>0. Define

    J_u(R)=#{j>=0:S^j(u)<=R}.

It is finite for a divergent orbit, since its states are distinct. For any finite selection of odd unit seeds u_i in distinct divergent components, the proof of Theorem 30 yields

    A(R) >= (1/lambda-o(1)) log R + sum_i c_(u_i) J_(u_i)(R).  (1)

Here the o(1) is for R→infty with the finite selection fixed; it is inherited from the pre-floor first-passage lower count. To see this, choose the same floor above all u_i. The first-passage ladder counts only visits before that floor. The proof of Theorem 30 adds the weighted density of visits after a fixed seed to a finite subset F of its future states <=R. For each R take F to be all such future odd states; this is finite. Each first-visit weight is at least 1/P_inf(u_i). Distinct components give disjoint starting-value basins, so these extra contributions can be added without double counting. The baseline error does not depend on the selected future subset, since it counts visits before the fixed floor. The first-passage limit and subsequent approximation of the baseline coefficient are taken in the order of the source proof. Equation (1) is equivalently a liminf lower bound for [A(R)-sum_i c_i J_i(R)]/log R.

## Quantitative consequence

Suppose an independent estimate establishes limsup A(R)/log R<=L<infty. For each divergent seed,

    limsup J_u(R)/log R <= (L-1/lambda)/c_u.

If L<1/lambda the baseline itself is contradicted. If L=1/lambda, Theorem 30 already excludes divergent components: S^j(u)+1 <= (3/2)^j (u+1) implies J_u(R) >= log R/log(3/2)-O_u(1).

For L>1/lambda let M_j=max_{0<=i<=j} S^i(u). Since J_u(M_j)>=j+1, M_j tends to infinity and

    liminf_{j→infty} log(M_j)/j >= c_u/(L-1/lambda).

Thus a finite log-scale occupation upper bound, even without its sharp coefficient, would force exponential RECORD growth of every divergent orbit. It does not imply exponential lower bounds for individual states: a large record may be followed by a lower visit. For a finite family, (1) constrains their combined low visits.

## Actual remaining work

No finite upper coefficient L is proved here. The quadratic cylinder energy estimate of Valbuena is a Haar L^p statement, not a bound on this raw integer occupation sum. Do not interchange the growing target cutoff and the first-passage source limit or assume the actual infinite valuation sequence is independent. The next constructive test is to obtain an upper bound on the *post-floor* contribution uniform in growing R, using first-visit disjointness or an exact mass accounting identity. An O(log R) upper bound alone would already rule out subexponential record growth under the stated external inputs; the matching coefficient would close divergence. The cycle obligation stays separate.
