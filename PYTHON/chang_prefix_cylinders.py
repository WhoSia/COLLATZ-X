#!/usr/bin/env python3
"""Check valuation-prefix cylinders for the odd Syracuse map."""
def v2(x):
    return (x & -x).bit_length()-1

def advance(x):
    n = 3*x+1
    return n >> v2(n)

def run():
    count = boundary = 0
    for m in range(3, 11):
        for a in range(1, 1 << m, 2):
            x = a
            y = a + (1 << m)
            total = 0
            for k in range(1, 13):
                v = v2(3*x+1)
                if total + v >= m:
                    boundary += 1
                    break
                assert v2(3*y+1) == v
                total += v
                x, y = advance(x), advance(y)
                assert y-x == (3**k)*(1 << (m-total))
                count += 1
    print(f"PASS cylinders={count} boundary={boundary}")

if __name__ == "__main__":
    run()
