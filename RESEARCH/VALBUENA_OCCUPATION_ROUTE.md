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

## First-floor accounting: isolate the missing upper bound (2026-12-16)

Read held Valbuena 2026-10-07 manuscript, PDF pp. 3–4, 9–12, 16–17, 25–33, especially (69)–(80); title/date and 37-page edition identified, SHA-256 eba6e34319e3f42c0ca2748b81349d808abbbcacdcd3bf38d9f946936eab13d3. The following exact identity is independent of the analytic inputs. The clock assertion below is conditional on their validity; no source build or independent analytic proof is claimed.

Let x_i=S^i(q) for a positive odd q, H_N(q) its first index at N, and w_N(q)=0 if no such index. At an actual first visit k, write a_i=v_2(3x_i+1), A_k=sum_{i<k} a_i. Then
    w_{x_k}(q)=prod_{i<k} 3x_i/(3x_i+1)=q 3^k/(2^{A_k} x_k).
The equality follows by telescoping the actual integer recurrence, and is not a model of independent valuations.

For fixed integers R>M>=1, write tau=inf{i:x_i<=M}, with inf empty=+infinity. Let P_{R,M}(q) be the weighted sum of distinct first visits to odd N<=R strictly before tau. If tau is infinite, this is the whole O_R(q), including when a cycle stays above M. Otherwise let y=x_tau, U={x_i:i<tau}, and C_{R,M}(q)=w_y(q) sum_{N<=R, N in U} w_N(y). Exactly
    O_R(q)=P_{R,M}(q)+w_y(q) O_R(y)-C_{R,M}(q).
If no landing, both last terms are zero. Proof: targets seen before tau already have their first-visit weights. Every remaining future first-hit path concatenates at y, multiplying weights; subtract the duplicate suffix terms for targets already seen. This uses finite target sums even if the orbit is infinite. A nonperiodic y has C=0: a pre-landing visit to a future target of y would force y to lie on a cycle. For periodic y only its cycle can cause overlap, and C<=w_y(q) times its odd period. For fixed M the finitely many periodic landings have a finite maximum period L_M (zero if none), independent of R and source cutoff. No known numerical L_M or general cycle exclusion is assumed.

Define H_X(f)=2/log X sum_{q<=X, q odd} f(q)/q, X>1; b_{X,M}(y)=H_X(1_{tau<infinity,x_tau=y} w_y). By finite addition,
    H_X(O_R)=H_X(P_{R,M})+sum_{y odd<=M} b_{X,M}(y) O_R(y)-H_X(C_{R,M}).
Moreover 0<=H_X(C)<=L_M H_X(1)=O_M(1). This identity does not need separate limits for b; do not assume them. At fixed R the left side tends to A(R) by Proposition 7. If every y<=M is eventually periodic, O_R(y) is bounded uniformly in R for each of these finitely many seeds, so all post-floor terms are O_M(1) in the source limit. This is a conditional statement about a fixed finite floor, not a proof that its seeds converge uniformly in M. Conversely, under P (Mazur's predecessor density, used by Valbuena Theorem 17 to get D_u>0 for 3 not dividing u) and the paper's packing input, a divergent odd unit u<=M contributes a positive mass: for q in B_u its first landing y is in u's component and w_y(q)>=w_u(q); all such y have at least log R/log(3/2)-O_M(1) distinct visits by the elementary forward growth bound and each visit weight >=1/P_0, with P_0 the global constant of Valbuena (17). Thus the liminf source-average post-floor contribution is at least D_u/P_0 times this lower count. This recovers the mechanism of Theorem 30, not a new unconditional divergence exclusion.

### Where the clock works and where it does not

On simultaneous successful ladder events in pp. 29–30, all counted pre-floor visits below R lie between first landings below R and M. Hence P_{R,M}(q)<=tau_M(q)-tau_R(q)<=log R/lambda+E_R for fixed M, by (71) on the ladder aligned to R. Include this one ladder in the finite union bound (73). The grid with x_0=R^p from Theorem 29 gives the matching lower on that good event:
    P_{R,M}(q)>=beta_M (p log R/lambda-E_R), truncated at zero.
Here E_R=o_M(log R), beta_M→1, good-event failure has upper odd-relative log density at most a constant depending on p and grid size times e(M)→0. First fix p<1 and M, then R, then take source X→infinity; subsequently R→infinity, M→infinity, and p→1. Consequently the normalized PRE-floor count concentrates near 1/lambda in this iterated probability sense. This is not an expectation limit. The exceptional contribution H_X(P_{R,M} 1_bad)/log R has no known vanishing upper bound. Multiplication by the deterministic distinct-path packing O(R^b) does not suffice with the stated probability control. Even if this rare pre-floor term were bounded sharply, the post-floor term still requires a separate argument.

Theorem 31 at a fixed nonperiodic root gives log Y_k/k→lambda almost surely for an actual inverse Markov law. It does not supply uniform integrability for N_R/log R, where N_R counts visits below R. A negative control shows that even monotone integer paths, the same clock, and uniform polynomial packing plus reciprocal-tail control do not imply this inference. Take B_j=2 floor(3(4/3)^j)+1. For large j0, B_j strictly increases and B_{j+1}-B_j>2 floor(sqrt(B_j)) for j>=j0. Choose one finite random J>=j0 with P(J=j)=j0/(j(j+1)). Insert floor(sqrt(B_J)) distinct odd integers immediately after B_J and before B_{J+1}, then resume the base sequence. Every path has log Y_k/k→lambda (one finite delay), satisfies Y_k+1<=(3/2)(Y_{k+1}+1), and has a common O(log X+sqrt X) packing bound for states <=X; dyadic summation gives a uniform O(M^(-1/2)) reciprocal tail above M (absorbing the logarithmic part). But at R=B_{j+1}, E[N_R]/log R >= j0 floor(sqrt(B_j))/(j(j+1) log B_{j+1})→infinity. These paths are NOT claimed to satisfy actual Collatz inverse edges or the Markov transition (75). They refute the implication from the listed coarse properties alone, not Theorem 31 or Collatz. A valid next mechanism needs the true transition/first-passage law to bound rare visits, not another use of almost-sure convergence.

### Exact computation and audit scope

Run python -I PYTHON/occupation_accounting.py on the source with SHA-256 08c903c3a275c48e3a55afbccb9ef8ba9850bb7f968c009794b4a3a3bbc4775f. Local execution: actual odd starts=2048 (1..4095); exact forward odd edges=56298; floor-cutoff identities=49152 (six floors 1,3,7,27,101,1001 and four cutoffs 11,101,1001,10001, including R<=M, for which the algebraic split remains valid). Independent shortcut traversal uses affine-clock rational weights instead of multiplying correction products. All tested paths repeated 1, and overlap was zero. Two negative controls: the different accelerated 3x-1 map has 7→5→7 and shows the double count if overlap is ignored; a deliberately censored Collatz run from 27 at cap 5 raises instead of passing. Exact fractions throughout. This checks arithmetic and finite path handling, not the asymptotic proof; no new kernel run.

URA trial receipt: pre-existing B0 at entry ref 3eb25c9d02535161af5840b1585d386fe9d6162d sought a uniform occupation upper bound using first-passage accounting. Baseline already exposed to URA and native audit; do not count as blinded or infer causal marginal benefit. A03/A09/A14/A15/A16: quantifier/clock distinction, first-visit source identity, independent replay, cycle overlap and uniform integrability. B1 executes exact split and rejects the shortcut from almost-sure clock to expectation using the countermodel; no change to external premise or universal claim status. Native proof gate already required such controls, so incremental value relative to native audit is not established. Result is a scoped algebraic clarification and rejected inference; not a demonstrated reduction in global proof difficulty. Stop repeated clock-only reformulations. Next direct test, if pursuing occupation: derive a summable bound for the bad-event pre-floor visit contribution using the actual transition law, and independently exclude divergent post-floor contributions (or pivot to actual fixed-integer descent); both universal goals OPEN.

Classification (2026-12-22). Under P, "independently exclude divergent post-floor contributions" is the divergence branch itself. The weaker post-floor O(log R) target is equivalent to the per-orbit statement that every odd u has O_u(log R) orbit states below R; 2-adic valuation data alone cannot prove it. See RESEARCH/OCCUPATION_PER_ORBIT_REDUCTION.md. The decomposition branch is stopped.
