#!/usr/bin/env python3
"""Exact controls for Chang arXiv:2603.11066v7 Theorem 6.1."""
def syracuse(x):
    v = 3*x+1
    return v // (v & -v)

def main():
    for t in range(10000):
        x = 7 + 16*t
        y = syracuse(x)
        z = syracuse(y)
        assert y == 11 + 24*t
        assert z == 17 + 36*t
        assert y % 8 == 3 and z % 4 == 1
    assert (syracuse(7),syracuse(23)) == (11,35)
    assert (syracuse(11),syracuse(35)) == (17,53)
    assert (11-35)%16 != 0 and (17-53)%8 != 0
    classes = 0
    for m in range(2, 11):
        for a in range(1, 1 << m, 2):
            z = 3*a+1
            v = (z & -z).bit_length()-1
            if v >= m:
                continue
            delta = syracuse(a + (1 << m)) - syracuse(a)
            assert delta == 3*(1 << (m-v))
            assert (abs(delta) & -abs(delta)) == 1 << (m-v)
            classes += 1
    print("PASS: 10000 representatives, exact one-step classes", classes)

if __name__ == "__main__":
    main()
