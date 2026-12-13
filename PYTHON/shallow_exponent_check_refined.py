#!/usr/bin/env python3
"""Exact integer certificate for the sharpened shallow inverse-word exponent."""
def main():
    # 3^200 < 2^317 gives log_2(3) < 317/200.
    assert 3**200 < 2**317

    # For c=103/250, gamma_upper(c)<1 is equivalent to
    # (3/2)^(82651/50000) * (702/665)^(20600/50000) < 2.
    lhs = 3**82651 * 702**20600
    rhs = 2**132651 * 665**20600
    assert lhs < rhs
    print("PASS: 3^200 < 2^317")
    print("PASS: 3^82651 * 702^20600 < 2^132651 * 665^20600")
    print(f"bit_length(lhs)={lhs.bit_length()}")
    print(f"bit_length(rhs)={rhs.bit_length()}")
    print("Certified: gamma_upper(103/250) < 1; no floating-point logarithms.")


if __name__ == "__main__":
    main()
