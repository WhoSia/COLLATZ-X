"""Direct integer oracle for smaller joins along the minus-seventeen shadow.

For Q = 2^k u - 17 it finds, by backward search from T^i(Q) (0 <= i <= k),
the least odd-count excess d = r_j(z) - r_i(Q) over positive z < Q with
T^j(z) = T^i(Q), up to a cap.  It uses only the definition of T, not the
residue theory of RESEARCH/SHADOW17_TRANSFER.md.  Run without -O:
    python3 -I PYTHON/shadow17_excess_oracle.py --self-test
    python3 -I PYTHON/shadow17_excess_oracle.py DMAX KMIN KMAX UMAX
Output lines: k u Q%3^9 least_excess(or >DMAX).
"""
import sys
if not __debug__:
    raise RuntimeError("assertions required")

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

ODD_INV = lambda x: (2 * x - 1) // 3

def check_join(z, j, y, b):
    x, c = z, 0
    for _ in range(j):
        c += x % 2
        x = T(x)
    assert x == y and c == b, "witness failed forward replay"

def least_excess(Q, k, dmax):
    best = None
    y, r = Q, 0
    for i in range(k + 1):
        if i:
            r += (y_prev % 2)
        # backward DFS from y with at most r + dmax odd inverses
        budget = r + dmax
        stack = [(y, 0, 0)]
        while stack:
            x, b, j = stack.pop()
            assert not (0 < x < Q and b - r <= 0), ("non-excess join", Q, i, x)
            if 0 < x < Q and b - r >= 1 and (best is None or b - r < best):
                check_join(x, j, y, b)
                best = b - r
            e = budget - b
            # lower bound of anything reachable backward: odd inverses shrink by about 2/3
            lo = x
            for _ in range(e):
                lo = (2 * lo - 1) / 3
            if lo >= Q:
                continue
            stack.append((2 * x, b, j + 1))
            if x % 3 == 2 and b < budget:
                stack.append((ODD_INV(x), b + 1, j + 1))
        y_prev = y
        y = T(y)
    return best

def self_test():
    # known boundary cases from the paper proof: d=1 iff Q=2 mod 3; Q=4 mod 9 has d=2
    for k in (25, 26):
        for u in range(1, 13):
            Q = (1 << k) * u - 17
            if Q % 3 == 0:
                continue
            d = least_excess(Q, k, 2)
            if Q % 3 == 2:
                assert d == 1, (k, u, d)
            elif Q % 9 == 4:
                assert d == 2, (k, u, d)
            else:
                assert d is None, (k, u, d)
    # negative control: a corrupted odd inverse must be caught by forward replay
    global ODD_INV
    good = ODD_INV
    ODD_INV = lambda x: (2 * x - 1) // 3 + 2
    try:
        least_excess((1 << 25) * 2 - 17, 25, 2)
    except AssertionError:
        pass
    else:
        raise AssertionError("corrupted inverse not detected")
    finally:
        ODD_INV = good
    try:
        main(["x"])
    except SystemExit as e:
        assert e.code == 2
    else:
        raise AssertionError("malformed input accepted")
    print("oracle self-test passed")

def main(argv):
    try:
        dmax, kmin, kmax, umax = map(int, argv)
        assert 0 < dmax <= 12 and 25 <= kmin <= kmax and umax >= 1
    except (ValueError, AssertionError):
        print(__doc__, file=sys.stderr)
        raise SystemExit(2)
    for k in range(kmin, kmax + 1):
        for u in range(1, umax + 1):
            Q = (1 << k) * u - 17
            if Q % 3 == 0:
                continue
            d = least_excess(Q, k, dmax)
            print(k, u, Q % 3**9, d if d is not None else f">{dmax}", flush=True)

if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    else:
        main(sys.argv[1:])
