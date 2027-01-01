#!/usr/bin/env python3
"""E110 finite first-drop controls, using the existing exact orbit library."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location('e109_oracle', Path(__file__).with_name('five_seven_gate_oracle.py'))
oracle = importlib.util.module_from_spec(spec)
spec.loader.exec_module(oracle)
orbit, step = oracle.orbit, oracle.step

def inspect(sign, q):
    oq, o5, o7 = (orbit(k*q, sign) for k in (1, 5, 7))
    assert all(step(o[-1], sign) in o for o in (oq, o5, o7)), 'unresolved'
    if 1 not in o5 or 1 not in o7:
        return None
    drop = next((i for i, x in enumerate(oq[1:], 1) if x < q), None)
    before = oq[:drop] if drop is not None else oq
    common = set(o5) & set(o7)
    a = any(x in common for x in before)
    b = drop is not None and oq[drop] in common
    return a, b, None if drop is None else oq[drop]

def main():
    for sign in (1, -1):
        total = fail_a = fail_b = 0
        first_a = first_b = None
        for q in range(5, 1001, 2):
            if q % 3 == 0:
                continue
            row = inspect(sign, q)
            if row is None:
                continue
            a, b, drop = row
            total += 1
            if not a:
                fail_a += 1
                if first_a is None:
                    first_a = q, drop
            if not b:
                fail_b += 1
                if first_b is None:
                    first_b = q, drop
        print(f"sign={sign} total={total} fail_a={fail_a} first_a={first_a}"
              f" fail_b={fail_b} first_b={first_b}")
    assert inspect(1, 17) == (False, False, 13)
    assert inspect(1, 23) == (False, True, 20)
    assert inspect(-1, 31) == (False, False, 23)
    print("CONTROLS PASS")

if __name__ == "__main__":
    main()
