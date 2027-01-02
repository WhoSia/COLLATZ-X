# E119 — Fixed orbit against orbitwise mixing

Status: an explicit counterexample to the universal quantifier as
printed; independent interpretation review pending. Source:
E. Y. Chang, arXiv:2603.11066v7,
https://arxiv.org/html/2603.11066v7, Definition 2.3, Conjecture 8.2,
and Hypothesis 8.3. The preprint's other claims are not audited.

The paper defines S(n)=(3n+1)/2^v2(3n+1) on odd n>=1 and
states both orbit-distribution assumptions for every odd n_0.
For n_0=1, S(1)=1, so the empirical orbit law is delta_1 at
every depth K and every time N. Against the uniform distribution
on odd residues modulo 2^K, its total variation distance is

    delta_K = 1 - 1/2^(K-1).

Already delta_3=3/4>0.557, and the sum over K>=3 diverges.
Likewise it does not approach zero if K=M(N) tends to infinity.
So the orbit-equidistribution conjecture and weak-mixing hypothesis,
with their printed universal domain including n_0=1, fail under the
standard uniform distribution on odd residue classes. If the intended
domain excludes the terminal orbit or conditions on nonconvergence,
that is a different statement and must be specified and rechecked.
Stopping the orbit at 1 also makes the paper's N->infinity empirical
average undefined without another convention.

This does not disprove a conditional implication from a false premise,
nor does it settle Collatz. For a contradiction proof it might suffice
to establish an appropriate property for every hypothetical
nonconvergent orbit, but no such property follows from this check.
The same issue applies to every orbit that eventually reaches 1.

PYTHON/chang_fixed_orbit_tv.py checks the exact fraction for K=3..16.
The fixed point and total-variation formula are elementary proofs;
the finite calculation is a control. No Lean or external review.
