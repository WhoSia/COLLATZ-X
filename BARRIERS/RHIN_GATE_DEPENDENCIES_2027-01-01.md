# Rhin And Gate Dependency Audit (2027-01-01)

## Unconditional within stated hypotheses

ROTATION_LOCALIZATION Lemma A is an unrefereed derivation, assuming a primitive
positive integer cycle parity word with D | B(w) and the stated discrepancy.
It uses neither Rhin nor E49. It is not a proof excluding all cycles.

E109's first common element m of the 5q and 7q orbits lies in the 1-basin
whenever both orbits reach 1: determinism makes the common tail reach 1.
This applies to either sign and therefore cannot distinguish the conjecture.

The condition m_on_q is sufficient for R(q)=1 when m reaches 1, but is
not necessary. E109 reports 22,512,344 of 33,333,333 positive units q <=
10^8 satisfy m_on_q, while all 33,333,333 reach 1 in that finite census.
An explicit counterexample is q=1: the first common element of the 5 and\n7 orbits is m=5, while orbit(1)={1,2}. Both arms reach 1.\nThus any proposed universal forcing of this particular first merge fails
on that recorded finite range. A forcing lemma must allow a later common
point or restrict and prove its domain. Those later points include 1
when all three orbits converge, so a noncircular mechanism is needed.

## External premises and unresolved checks

Corollary B' in RESEARCH/ROTATION_LOCALIZATION.md uses premise R with
the numerical exponent 13.3 and its stated constants, cited via Simons
and de Weger Lemma 12. Direct visual check of the held Rhin 1987 scan, printed p.160, proposition\n(7): for integers u0,u1,u2 and H=max(|u1|,|u2|)>=2, it states\n|u0+u1 log 2+u2 log 3| >= H^(-13.3). Taking u0=0, u1=n,\nu2=-u gives H=n for a positive cycle with 0<u<n and n>=2. Since\nLambda>0, this implies the weaker premise R used in Corollary B'.\nThis checks the primary statement and the substitution, not the proof\nor the numerical computations cited by Rhin. The exponent 7.616 in\n(8) requires H>=H0 and is not substituted as a uniform bound. Corollary B's Ellison and E49 premises
are separate; Corollary C's stated E49 use includes the explicit upper
bound on u in the source. The K3 route through n=300000 uses a separate
exact fixed-point test and does not use Rhin. Its n>300000 argument
uses LMN constants only cited from a secondary source and remains
conditional on verifying that application.

## Single new finite computation

COMPUTED, not independently replayed: CPython 3, command
`python3 -I PYTHON/near_christoffel_k3_range_check.py 300 300`,
real 14.255 s, 30,124,338 enumerated words, XOR 9acda249bc01902e,
zero hits. The Rust compiler was unavailable in this environment.
No Rust comparison or K3 scan at n=301..500 was performed. Fold
agreement, when available, is a checksum rather than proof of identity.
Both cycle exclusion and divergence remain OPEN in general.
