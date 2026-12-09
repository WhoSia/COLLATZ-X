# Two-sided extremal correction and finite stabilization in a divergent component
2026-12-09. Elementary conditional-on-divergence deductions, using E61/E93 uniform finite-path packing (PROVED, unrefereed derivation within the E95 use audited by Claude) and OPTIMAL_INVERSE_RAYS.md. Neither divergence nor nontrivial cycles are excluded. No priority claim.


Audit scope (2026-12-10): E61's coarse shell estimate and E93's finite-path extension as used by E95 are PROVED (unrefereed derivation; independent Claude hand-check within E95's scope). C0=249.0629...; the unfloored envelope is below 2n only for n>10^69.28; the log-separation lower bound becomes positive only for n>10^63.97. At n=10^5 the envelope ratio is about 3.35e25. The X=118098 diagnostic checks exact finite identities, not quantitative sharpness. This does not audit every downstream proof or establish a competing path's existence.

## Literature consumed
rStation 229v1, Worst-Root Inverse Cost and Smaller Visitors to Collatz Triples, §§1–3, https://rstation.ai/problems/collatz/papers/229/v1: distinguishes worst ternary inverse frequency from a small visitor to a fixed actual integer. Its stationary uniform Cesàro input yields worst-root cost M_d/d -> 1/Theta_infty and the first-visitor threshold is a distinct problem. The full external policy/mixing proofs and later-site certificates were not independently verified.
rStation 220v2, A Logarithmic Clock for Krasikov–Lagarias Inverse-Tree Cuts, §§1–2, https://rstation.ai/problems/collatz/papers/220/v2: feasible positive rows yield a height-stopped inverse antichain with a logarithmic deadline, uniform in a moving root. Counts of seeds above a root do not yield an ancestor below that root. The capacity argument and the two-arm mass decay are useful tools for localization, but the finite-row feasibility and numerical exponents are external inputs. See also rStation 195v1 reciprocal cuts (public abstract only) and Nikzad et al. Hexagon 2611.00033v1; no full priority audit.

## 1. Exact coupling
Work in one hypothetical divergent coalescence component, restricted to positive odd 3-units. This restriction is nonempty and forward invariant; all its finite and infinite paths are injective. Do not assume the E65 minimum over ALL shortcut integers is itself a 3-unit.
Let S be the accelerated odd map, f(x)=3/2^v2(3x+1), and Phi(x)=x product over future odd states (1+1/(3v)). By E65, Phi(Sx)=f(x)Phi(x)>0. Let L(x) be the inverse normalized minimum from FIXED_CLOCK_INVERSE_MINIMA.md, using only positive odd unit ancestors. E93 and OPTIMAL_INVERSE_RAYS give 0<L(x)<x and a minimizing infinite inverse ray. For any finite reverse word with source z and slope lambda, Phi(z)=lambda Phi(x). Thus
 D(x)=L(x)/Phi(x)=inf_{z ancestor of x} z/Phi(z).
The empty path is included. Ancestor inclusion under a forward step gives D(Sx)<=D(x). Equivalently R(x)=1/D(x)=Phi(x)/L(x) is nondecreasing.

## 2. Global maximum over two-sided paths is attained
Every x in this unit component admits a bi-infinite path through it: extend an infinite legal unit inverse ray and the actual forward orbit. There is no repeated vertex anywhere on such a path because repetition implies eventual periodicity. Write
 Q(P)=product_{j in Z}(1+1/(3x_j)).
By E93's uniform finite-injective-path shell bound, applied to arbitrary finite windows of P and then by monotone convergence, Q is finite. In particular if all vertices are >H, log Q(P)<=C H^(theta-1)/3, theta=.97, with C independent of the path and root. The split product at x is the correction on the backwards arm times Phi(x)/x. For a backward word ending at x the correction equals lambda*x/z; maximizing over infinite rays gives x/L(x) by the previously proved realization theorem. Thus max_{P through x} Q(P)=R(x).

Choose one unit n in the component, and H>=n so large that exp(C H^(theta-1)/3)<1+1/(3n). Every path through n has Q>=1+1/(3n). Every path with no vertex <=H has strictly smaller Q. A path meeting the finite nonempty set F={unit component vertices <=H} has Q<=max_{v in F} R(v). For each v this R(v) is attained by a bi-infinite path through v. Therefore
 Q*=sup_P Q(P)=max_{v in F} R(v)
is attained. The finite set F is existential; membership in the hypothetical component is not an effective decision procedure. No numeric cutoff is asserted.

## 3. Finite stabilization
Let P* be a maximizing path and v* a vertex of it. Every x in the component eventually meets the forward orbit of v*, since coalescence is the definition of the component. At that common vertex y, R(y)>=Q* because P* passes through y, and R(y)<=Q* by its definition as a maximum over paths. Thus R(y)=Q*, and R remains exactly Q* at all later vertices. Equivalently D is eventually exactly D*=1/Q* on each forward orbit. No computable stabilization time is claimed. This is strictly stronger than monotone convergence; no rate or termination test follows. A vertex belongs to some maximizing path iff R(x)=Q*, by the inverse-ray realization theorem.

The Bellman inequality L(Sx)<=f(x)L(x) becomes equality iff D(Sx)=D(x), since Phi(Sx)=f(x)Phi(x). At every vertex of P* it is equality. Every forward orbit has only finitely many strict changes of D. This does not assert that the E95 amplitude-minimal forward chain itself is globally correction-maximizing before its merger with P*.

## 4. Exact additive mass identity
For y=S(x),
 y/Phi(y) - x/Phi(x) = 1/(3 Phi(x)).
Along any bi-infinite path, x_j/Phi(x_j) tends to 1 as j->+infinity: the tail of the summable future correction tends to 1. Towards negative infinity the limit equals 1/Q(P) (the full future product tends to the product on the whole two-sided path). Telescoping finite windows and taking limits gives
 sum_{j in Z} 1/Phi(x_j)=3(1-1/Q(P)).
Consequently max over P of this additive mass is 3(1-D*), attained by P*. This is an exact variational correspondence, not a contradiction to existence of a divergent path. In particular along P*, Phi grows without bound in both time directions because Phi(x)>=x and the vertices are distinct positive integers. It attains a minimum somewhere along P*, which need not be the component-wide minimum.

## 5. Independent exact finite experiment: two optimizations need not agree
Use the finite odd-unit graph 5<=x<=100000, retaining only accelerated edges within that interval. Kahn's topological pass completed all 33,332 vertices and 27,771 edges (no cycles in this finite graph). For each endpoint y, compute the minimum inverse slope (lexicographic source tie-break) over paths within the cap, including empty, and independently the maximum product of odd correction factors (same tie-break). In 1,280 endpoints, the selected minimum-slope source does not lie on the selected maximum-correction path. Example endpoint 119: minimum slope 2/3 from source 79 (79 -> 119), maximum correction 561961611461487780429824/557027758337611306875417 from source 45817 on a 40-edge capped path, not containing 79. This is a finite constrained counterexample to automatic alignment of the two objectives, not a counterexample to global alignment in a hypothetical divergent component. Exact Fraction arithmetic; reproduction script PYTHON/two_sided_correction_audit.py. A separate local capped-tree test at fifteen roots verified anchored amplitude telescoping on every edge and ancestor-minimum monotonicity. No claim to have simulated a divergent orbit.

## 6. Next proof obligation
Finite stabilization means that late points on the E95 canonical forward chain admit an optimal-correction inverse ray, but not necessarily one through the canonical initial source. Need arithmetic conditions forcing a cheaper inverse slope, not merely greater correction or a new extremal formulation. The capped counterexample warns against identifying the two optimizers. Investigate whether the actual positive integer diagonal forces a conflict between their respective suffix constraints after merger. Both universal obligations OPEN. No new Lean verification. 
