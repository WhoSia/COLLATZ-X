"""Finite replay of the pair-offset kernel behind the pair absorption bound.

State (s, D): one orbit equals 3^s * X + D, X the other (base) orbit, s the
odd-step count difference. Which orbit is the base swaps when s leaves 0 downward.
Finite controls only; they do not prove any uniform bound.
"""
import math
import random


def step(n):
    return (3 * n + 1) // 2 if n & 1 else n // 2


def kernel(s, d, bit):
    """Next (s, D, swapped) when the base has parity `bit`."""
    if d % 2 == 0:
        return (s, d // 2 if not bit else (3 * d + 1 - 3 ** s) // 2, False)
    if s:
        if not bit:
            return (s + 1, (3 * d + 1) // 2, False)
        return (s - 1, (d - 3 ** (s - 1)) // 2, False)
    return (1, (3 * d + 1) // 2 if not bit else (1 - 3 * d) // 2, bool(bit))


def check_orbits(trials=20000, steps=60, seed=1):
    rng = random.Random(seed)
    for _ in range(trials):
        x = rng.randrange(10 ** 29, 10 ** 30)
        d = rng.randint(-60, 60)
        y, s, base, other = x + d, 0, x, x + d
        for _ in range(steps):
            bit = base & 1
            s, d, swapped = kernel(s, d, bit)
            base, other = step(base), step(other)
            if swapped:
                base, other = other, base
            assert other == 3 ** s * base + d, (x, y, s, d)
    return trials * steps


def run(d, word):
    s = 0
    for bit in word:
        s, d, _ = kernel(s, d, bit)
    return s, d


def check_boundary_words(limit=20001):
    count = 0
    for d in range(-limit, limit + 1, 2):
        if abs(d) == 1:
            continue
        word, target = ((0, 1), (3 * d - 1) // 4) if d % 4 == 3 else ((1, 1), -(3 * d + 1) // 4)
        assert run(d, word) == (0, target), d
        count += 1
    assert run(1, (0, 0, 1)) == (0, 0) and run(-1, (1, 0, 1)) == (0, 0)
    return count


def check_segments(depth=16, offsets=range(-200, 201)):
    """Largest E[steps up to and including the first odd offset] - (v2(3^j-1)+2)."""
    worst = -math.inf
    for j in range(1, depth + 1):
        e = ((3 ** j - 1) & -(3 ** j - 1)).bit_length() - 1
        for start in offsets:
            live, expected, t = {start: 1.0}, 0.0, 0
            while live and sum(live.values()) > 1e-15:
                t += 1
                nxt = {}
                for d, p in live.items():
                    if d % 2:
                        expected += p * t
                        continue
                    for bit in (0, 1):
                        d2 = kernel(j, d, bit)[1]
                        nxt[d2] = nxt.get(d2, 0.0) + p / 2
                live = nxt
            worst = max(worst, expected - (e + 2))
    return worst


def survival(d, horizon):
    """Exact S_h(d) = P(no balanced merge by time h) for h = 1..horizon."""
    live, dead, out = {(0, d): 1}, 0, []
    for h in range(1, horizon + 1):
        nxt = {}
        dead *= 2
        for (s, x), n in live.items():
            for bit in (0, 1):
                s2, x2, _ = kernel(s, x, bit)
                if s2 == 0 and x2 == 0:
                    dead += n
                else:
                    nxt[s2, x2] = nxt.get((s2, x2), 0) + n
        live = nxt
        out.append((2 ** h - dead) / 2 ** h)
    return out


if __name__ == '__main__':
    print('orbit steps checked', check_orbits())
    print('boundary offsets checked', check_boundary_words())
    print('segment max excess over e_j+2', check_segments())
    H = 30
    print('d h=10 h=20 h=30 ratio_at_30')
    for d in (1, -1, 3, 9, 27, -27, 81, 243, 1000, -1000):
        v = survival(d, H)
        ratio = v[-1] * math.sqrt(H / (1 + math.log(1 + abs(d))))
        print(d, f'{v[9]:.4f} {v[19]:.4f} {v[29]:.4f} {ratio:.3f}')
    v = survival(1, H)
    print('sqrt(h)*S_h(1)', ' '.join(f'{h}:{math.sqrt(h) * v[h - 1]:.3f}' for h in (8, 16, 24, 30)))
