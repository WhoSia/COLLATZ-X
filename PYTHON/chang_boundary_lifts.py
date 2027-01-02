#!/usr/bin/env python3
"""Exact tests of the next-valuation distribution at a cylinder boundary."""
def v2(n):
    return (n & -n).bit_length()-1

def syracuse(n):
    z = 3*n+1
    return z >> v2(z)

def main():
    tests = 0
    for m in range(3, 10):
        for a in range(1, 1 << m, 2):
            current, total = a, 0
            for k in range(9):
                remaining = m-total
                numerator = 3*current+1
                if numerator % (1 << remaining) == 0:
                    unit = 3**(k+1)
                    b = numerator >> remaining
                    for s in range(6):
                        # The unique lift class giving v_next >= remaining+s.
                        modulus = 1 << s
                        residue = (-b * pow(unit, -1, modulus)) % modulus
                        values = [v2(numerator + unit*(1 << remaining)*t)
                                  for t in range(1 << (s+1))]
                        assert sum(v >= remaining+s for v in values) == 2
                        assert sum(v == remaining+s for v in values) == 1
                        assert all((t-residue) % modulus == 0
                                   for t, v in enumerate(values)
                                   if v >= remaining+s)
                        tests += 1
                v = v2(numerator)
                if total+v >= m:
                    break
                total += v
                current = syracuse(current)
    print("PASS exact_boundary_distributions=", tests)

if __name__ == "__main__":
    main()
