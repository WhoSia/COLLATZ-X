#!/usr/bin/env python3
"""Total variation of the fixed orbit 1 against uniform odd residues."""
from fractions import Fraction

def main():
    assert (3*1+1)//4 == 1
    for k in range(3, 17):
        size = 2**(k-1)
        mu = [Fraction(int(x == 1)) for x in range(1, 2**k, 2)]
        tv = sum((abs(p-Fraction(1,size)) for p in mu), Fraction())/2
        assert tv == 1-Fraction(1,size)
        print(f"K={k} odd_classes={size} TV={tv}")
    print("PASS")

if __name__ == "__main__":
    main()
