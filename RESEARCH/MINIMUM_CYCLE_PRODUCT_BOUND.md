# Minimum-member bound for a hypothetical nontrivial cycle

2026-12-14. Status: PROVED (elementary derivation; independent audit pending). This is a necessary condition on cycles, not a cycle exclusion and not a divergence result. It is kept separate from the convergence/density branch.

Let x_0,...,x_{r-1} be the odd states in a hypothetical cycle of the accelerated odd map
S(x_i)=(3x_i+1)/2^{a_i}=x_{i+1}, with indices modulo r and a_i=v_2(3x_i+1). Put A=sum_i a_i and m=min_i x_i. Multiplying all r equations gives the exact identity
2^A = 3^r prod_{i=0}^{r-1}(1+1/(3x_i)).
Since every x_i>=m,
0 < A-r log_2(3)
 = sum_i log_2(1+1/(3x_i))
 <= r log_2(1+1/(3m))
 <= r/(3m ln 2).
The number r log_2(3) is irrational, so A is an integer strictly above it. Define
delta_r = ceil(r log_2(3))-r log_2(3) in (0,1).
Then necessarily
m <= r/(3 ln(2) delta_r).
This is an explicit cycle-minimum upper bound for each specified odd cycle length r. It uses no probabilistic model, no external density theorem, and no assumption about parity independence.

Interpretation and limitation:
- For a fixed r, any cycle whose every odd member exceeds this bound is impossible.
- This does not bound all cycle lengths uniformly: delta_r can be small, and the right-hand side can be large.
- It does not address a divergent nonperiodic orbit.
- A next step would need a uniform Diophantine lower bound for delta_r strong enough to combine with an independent lower bound on m in terms of r, or a second arithmetic constraint on the cycle states. Without that second ingredient, do not promote this to global progress.

The proof is a direct product identity plus log(1+t)<=t. No computational experiment is needed. Independent proof review and Lean formalization are pending.
