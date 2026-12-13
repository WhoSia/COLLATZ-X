#!/usr/bin/env python3
"""Exact integer certificate for the shallow inverse-word exponent.

This verifies gamma(409/1000) < 1 without floating-point logarithms.
It does not verify the Collatz conjecture or the analytic counting proof.
"""
from fractions import Fraction


def main():
    c = Fraction(409, 1000)
    # gamma(c) < 1 iff
    # (3/2)^(1+8c/5) * (702/665)^c < 2.
    # Raising to the common denominator 25000 gives this integer inequality.
    lhs = 3**41360 * 702**10225
    rhs = 2**66360 * 665**10225
    assert lhs < rhs

    # A rational lower bound on the gap is not needed; report exact bit lengths.
    print("PASS: 3^41360 * 702^10225 < 2^66360 * 665^10225")
    print(f"bit_length(lhs)={lhs.bit_length()}")
    print(f"bit_length(rhs)={rhs.bit_length()}")
    print("This certifies gamma(409/1000) < 1 exactly.")


if __name__ == "__main__":
    main()
