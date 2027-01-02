# E118 — Known-zone decay in Chang arXiv:2603.11066v7

Status: explicit counterexample to the stated per-odd-step bound;
independent review pending. Source: E. Y. Chang, *Exploring Collatz
Dynamics with Human-LLM Collaboration*, arXiv:2603.11066v7,
https://arxiv.org/html/2603.11066v7, §§5.2 and 6, Theorem 6.1.
The held Drive PDF is v6; the check below used the public v7 HTML.
The paper is a preprint. Its other claims have not been audited.

Theorem 6.1 defines Z_k as the number of low output bits determined
by an initial residue class modulo 2^M and states
Z_(k+1) <= max(0,Z_k-2) for each odd-to-odd step. Section 5.2
also applies the two-bit statement to n=7 mod 16.

Take M=4 and the full class x=7+16t, t>=0. The Syracuse map is
S(x)=(3x+1)/2^v2(3x+1). Every x in this class has valuation 1, as
does S(x). Direct calculation gives

    S(7+16t)   = 11+24t  = 3 mod 8,
    S^2(7+16t) = 17+36t  = 1 mod 4.

Thus the first image has at least 3 fixed low bits and the second at
least 2, whereas the stated bound demands Z_1<=2 and Z_2<=0.
The values t=0 and t=1 show those fixed-bit counts are exact: 11 and
35 differ by 24; 17 and 53 differ by 36. Both are in the paper's
n=7 mod 16 entry class and have the same first two valuations.

The algebraic affine bijection in Theorem 5.1 is consistent with this
example. This refutes the quoted per-odd-step decay as stated, not the
whole paper, the conditional theorem, or the Collatz conjecture.
A block-level definition or extra hypotheses would need a separate
statement and check. The transition from residue-class distributions to
a single orbit remains a separate open problem.

PYTHON/chang_known_zone_control.py checks 10,000 representatives and the
two witnesses using exact integers. Proof of the displayed identities
is direct; the computation is a control, not the proof.

## Correct one-step class statement (unrefereed derivation)

Let a be positive and odd, M>=2, and v=v2(3a+1)<M. On the full
class x=a+2^M t, t>=0, v2(3x+1)=v and
S(x)=S(a)+3*2^(M-v)t. Hence exactly M-v low bits are fixed:
t=0 and t=1 differ by 3*2^(M-v). The loss is v, which can be 1.
The restriction v<M is essential because an input residue class need
not determine the valuation when 3a+1 is divisible by 2^M. This
one-step identity is not an orbitwise mixing or convergence result.

## Fixed valuation prefix (unrefereed derivation)

This is a special case of the fixed-itinerary affine identity in
Chang's Theorem 5.1, not a claim of novelty.

Let S be the odd-to-odd map, a positive odd, and M>=1. Set
a_j=S^j(a), v_j=v2(3a_j+1), V_j=sum_(i<j) v_i. If V_k<M,
then every x=a+2^M t, t>=0, has the same first k valuations and

    S^k(x) = a_k + 3^k * 2^(M-V_k) * t.

Proof by induction: when V_(j+1)<M, the perturbation in
3*S^j(x)+1 is divisible by a higher power of 2 than v_j, so
the valuation is unchanged. Divide by 2^v_j. Since 3^k is odd,
t=0 and t=1 show exactly M-V_k fixed low output bits. The loss
is the sum of the actual valuations, not a uniform two bits per step.

When V_k>=M this cylinder formula cannot be applied without splitting
the input class; this is a boundary of the argument, not a claim that
all output bits are then unknown. For example, 7 and 23 have the same
first two valuations 1,1, but their third valuations are 2 and 5.
PYTHON/chang_prefix_cylinders.py checks the strict-prefix formula and
its boundary on all odd residue representatives for 3<=M<=10.

## Valuation-pattern determination at the third step

Chang v7 Proposition 5.3 states that fixing a g-step valuation pattern
from M known bits needs at most max(0,g-2) extra bits. For M=4, g=3
it would give M'<=5. But 23 and 55 agree mod 32 and follow

    23 -> 35 -> 53 -> 5     valuations 1,1,5
    55 -> 83 -> 125 -> 47   valuations 1,1,3.

They belong to the same n=7 mod 16 entry class and already agree in
the five low bits, yet their third valuations differ.

Indeed, for x=7+16t the first two valuations are 1 and
3*S^2(x)+1 = 4(13+27t). For every r>=2, choose
t = (2^(r-2)-13)*27^(-1) mod 2^(r-1); the third valuation is
exactly r. Thus there is no finite upper bound on its magnitude on
this original class. The interpretation here counts the terminal burst step in the length-3
valuation pattern, consistent with the generic case in Section 5.2.
If g is instead restricted to pure gap steps, this pair is not a
counterexample to that restricted formulation. The paper's block and
step conventions should be checked independently. This does not by
itself resolve the conditional results.
The script checks r=2..30 and the concrete pair. Self-review only.

## What happens at the splitting boundary

Under the fixed-prefix assumptions above, put r=M-V_k>=1,
b=(3*a_k+1)/2^r when this is an integer, and u=3^(k+1).
Then

    3*S^k(a+2^M*t)+1 = 2^r*(b+u*t).

If 2^r does not divide 3*a_k+1, the next valuation is fixed and
strictly less than r. Otherwise, u is odd, so for every s>=0,

    v2(3*S^k(a+2^M*t)+1) >= r+s
      iff t = -b*u^(-1) (mod 2^s).

There is exactly one lift class modulo 2^s. Among the 2^(s+1)
classes modulo 2^(s+1), exactly one has next valuation r+s and
exactly two have valuation at least r+s. This is an exact statement
over input lifts, not a claim about frequencies along one orbit.

For a=7, M=4, k=2, r=2, b=13, u=27. Thus the varying third
valuation in the earlier example is governed by the same inverse
congruence. This elementary geometric law is in the same
distributional setting as Chang's modular valuation analysis and
is not claimed as a new published result. It does not force a
particular positive integer's subsequent orbit to follow the
distribution. Self-reviewed derivation; no Lean or external review.
PYTHON/chang_boundary_lifts.py passed 3048 exact lift controls.
