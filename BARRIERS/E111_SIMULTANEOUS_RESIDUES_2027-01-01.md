# E111 — Synchronous residues and finite-horizon meeting

Two falsifiable candidate conditions were formulated before this scan.
Let T_e(x)=x/2 when even and (3x+e)/2 when odd, with e=+1 or -1.
For each positive odd q with 3 not dividing q, retain only starts for
which both 5q and 7q actually reach 1. Neither condition assumes q
reaches 1. In all cases the time indices below include 0 and 32.

A. There is a common clock t<=32 at which T_e^t(q), T_e^t(5q) and
T_e^t(7q) have the same residue modulo 8.
B. There is a common integer reached by all three within 32 steps each,
with separate clocks permitted.

Both candidates are false for 3x+1. For A, q=7 has no such common
residue at any t=0..32, although both arms reach 1. For B, q=11 has
no common value in the three 33-point prefixes, although both arms
reach 1. The conditions are distinct: q=7 does have a common point
within the prefixes, and q=11 does have a simultaneous residue.

COMPUTED: python3 -I PYTHON/e111_meeting_sensors.py, exact integers,
q<=10000, cap 10000 orbit steps. No unresolved arm orbit.
+1: 3333 eligible, A fails 2262 (first q=7), B fails 3280 (first q=11).
-1: 371 eligible, A fails 261 (first q=215), B fails 363 (first q=31).
The excluded -1 units are 2962, whose arm condition is false.

A is necessary for a same-clock equality within the window; it is not
necessary for an asynchronous join. B is sufficient for q to reach 1
under the arm premise, but its fixed 32-step version is false. Testing
more finite starts cannot justify an unbounded forcing rule. A variable
horizon must be proved from positivity and reject the -1 control without
assuming convergence of q. No cycle or divergent orbit has been excluded.
