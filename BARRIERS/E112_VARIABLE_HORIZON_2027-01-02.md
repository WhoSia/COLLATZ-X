# E112 — E111 candidates at unbounded horizon: terminal-phase obstruction and a circular join

Status: **BARRIER-type exact finite control** (2027-01-02, base `aad0eba7`). Continuation of [E111](E111_SIMULTANEOUS_RESIDUES_2027-01-01.md). Self-reviewed finite computation only. Both universal obligations remain OPEN.

## Why this card

E111 refuted two fixed 32-step conditions A and B at q=7 and q=11. The E111 handoff (`docs/HANDOFF_E111_2027-01-02.md`) requires any variable-horizon condition to state its hypotheses and explain why it does not also hold for the 3x-1 counterexamples. This note removes the 32-step bound from both conditions and records what survives.

## Definitions

`T_e(x)=x/2` (even), `(3x+e)/2` (odd), `e=+1` or `-1`. Eligible `q`: odd `q>=1`, `3` does not divide `q`, and `1` lies on both `orbit(5q)` and `orbit(7q)`.

- `hA(q)`: least `t>=0` with `T_e^t(q) = T_e^t(5q) = T_e^t(7q) (mod 8)`, or infinity if no such `t`.
- `hB(q)`: least `H` such that some `x` lies in all three orbit prefixes (through first repeat) with largest index `H`.
- `tau(x)`: first hitting time of `1` (where defined).

## Results

COMPUTED: `python3 -I PYTHON/e112_variable_horizon_scan.py 10000`; self-test PASS; receipt `EVIDENCE/e112_variable_horizon_scan_2027-01-02.txt`. E111 counts reproduced: A passes within 32 steps for 1071 of 3333 (E111: 2262 fail); B passes within 32 for 53 (E111: 3280 fail).

**1. Condition A fails at unbounded horizon, not only at 32 steps.** For 3x+1, `hA = infinity` for **1009 of 3333** eligible units (30.27%) at `q <= 10^4`; the first is **q=7** (`tau(7)=11`, `tau(35)=10`, `tau(49)=17`; no common residue at any `t>=0`). Finite hA: 1071 pass by `t<=32`, 1253 first pass at `t=33..133` (max 133 at q=9853).

Mechanism: under `T_+`, once `T^tau(x)=1`, the orbit cycles `1<->2`, so `T^t(x) mod 8` is `1` for `t = tau (mod 2)` and `2` otherwise. If the three `tau` parities are not all equal, the three residues can never agree in the tail; only an early coincidence can give a finite hA. Data: same-parity 793/793 finite (0 infinite; max hA 133); mixed-parity 2540: 1531 finite (early coincidence), 1009 infinite. For 3x-1: `hA = infinity` for 53 of 371 eligible (first q=215); all 147 units with `R_-(q)=1` have finite hA (T_- fixes 1), and the 53 infinite cases lie among the 224 E108 counterexamples (`R_-(q)=0`).

**2. Condition B at unbounded horizon is finite here, but becomes the conclusion.** For every eligible 3x+1 unit `q <= 10^4`, hB is finite because all three orbits contain 1. It is `<=32` for 53 units; the first over 32 is **q=11 with hB=65** (common value 20), and the max is **hB=194 at q=8857** (value 20). Given the arm premise `R(5q)=R(7q)=1`, existence of a common value on all three orbits is equivalent to `R(q)=1`: if `orbit(q)` reaches a common `x`, then `x` reaches 1 through the arm orbit; conversely `R(q)=1` makes `x=1` common. So the unbounded-horizon form of B is circular and supplies no forcing step. For the 3x-1 counterexamples no common value exists (e.g. q=31, `hB=infinity`), which restates that the arms' 1-basin is disjoint from `orbit(q)`.

## Verdict

BARRIER-type control. The single exact case q=7 refutes E111 condition A for every horizon; the remaining finite-hA cases do not define a positivity-sensitive rule because the eventual agreement is decided by hitting-time parities that presuppose convergence. Condition B at unbounded horizon is equivalent to the target implication. No proof step toward FIVE_SEVEN_IMPLICATION and no exclusion of any cycle or divergent orbit is obtained.
