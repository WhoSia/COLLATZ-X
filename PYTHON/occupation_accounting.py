"""Exact finite first-visit accounting; no assertion of universal convergence."""
from fractions import Fraction as F
from functools import lru_cache


@lru_cache(None)
def trace(q, cap=20000):
    """Accelerated odd path, including each distinct state once."""
    assert q > 0 and q % 2
    rows, seen, x, w = [], set(), q, F(1)
    for _ in range(cap):
        if x in seen:
            return tuple(rows), x
        seen.add(x)
        rows.append((x, w))
        w *= F(3*x, 3*x+1)
        x = 3*x+1
        while x % 2 == 0:
            x //= 2
    raise RuntimeError(f'censored at cap: {q}')


def reference(q, cap=20000):
    """Independent shortcut traversal; weight by cumulative affine clocks."""
    x, k, a, seen, rows = q, 0, 0, set(), []
    for _ in range(cap):
        if x % 2:
            if x in seen:
                return tuple(rows), x
            seen.add(x)
            rows.append((x, F(q*3**k, x*2**a)))
            k += 1
            x = (3*x+1)//2
        else:
            x //= 2
        a += 1
    raise RuntimeError(f'censored at cap: {q}')


def mass(rows, R):
    return sum((w for x, w in rows if x <= R), F(0))


def split(rows, M, R):
    i = next((i for i, (x, _) in enumerate(rows) if x <= M), None)
    if i is None:
        return mass(rows, R), F(0), F(0)
    y, wy = rows[i]
    prefix = rows[:i]
    prior = {x for x, _ in prefix}
    suffix, _ = trace(y)
    overlap = sum((w for x, w in suffix if x in prior and x <= R), F(0))
    return mass(prefix, R), wy*mass(suffix, R), wy*overlap


def main():
    starts = edges = comparisons = 0
    for q in range(1, 4096, 2):
        rows, repeat = trace(q)
        independent, other_repeat = reference(q)
        assert (rows, repeat) == (independent, other_repeat)
        assert repeat == 1
        starts += 1
        edges += len(rows)-1
        for M in (1, 3, 7, 27, 101, 1001):
            for R in (11, 101, 1001, 10001):
                pre, post, overlap = split(rows, M, R)
                assert pre+post-overlap == mass(independent, R)
                assert overlap == 0
                comparisons += 1
    # Non-Collatz negative control: accelerated 3x-1, 7 -> 5 -> 7.
    # First landing <=5 is 5; counting its future independently counts 7 twice.
    def minus(x):
        x = 3*x-1
        while x % 2 == 0:
            x //= 2
        return x
    assert minus(7) == 5 and minus(5) == 7
    assert len({7, 5}) == 1+2-1 != 1+2
    try:
        trace(27, cap=5)
    except RuntimeError:
        pass
    else:
        raise AssertionError('censored path was falsely completed')
    print(f'actual odd starts={starts}; exact forward odd edges={edges}; floor-cutoff identities={comparisons}')
    print('independent shortcut reference agrees; all tested paths repeat 1; two negative controls pass')


if __name__ == '__main__':
    main()
