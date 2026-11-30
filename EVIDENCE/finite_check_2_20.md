# Finite Collatz check below 2^20

Command: `python PYTHON/finite_check.py --limit 1048576`

- Positive starts checked: 1,048,575 (all n from 1 through 1,048,575).
- Every start reached 1 under the standard map n -> 3n+1 for odd n, n/2 for even n.
- Memoized stopping-time/peak values: 2,274,481 integers.
- Maximum total stopping time: 524, attained at n=837,799.
- Maximum excursion: 90,239,155,648, attained at n=1,042,431.
- Python arbitrary-precision integer arithmetic; no overflow.

This closes only the finite branch n<2^20. It is not evidence that all larger starts converge. The remaining hypothetical least counterexample must satisfy the depth-20 necessary sieve in E48: 72,558 residues mod 2^20 beginning 11, and n mod 3 in {0,1}, i.e. 145,116 CRT classes mod 3*2^20.
