"""Independent two-point affine checks for selected 343-style certificates."""


def forward(y):
    return y // 2 if y % 2 == 0 else (3*y+1)//2


def apply(pair, op):
    a, b = pair
    if op == 0:
        assert a % 2 == b % 2
        out = forward(a), forward(b)
    else:
        out = tuple(((x << op)-1)//3 for x in pair)
        for x, y in zip(pair, out):
            assert y % 2 and 3*y+1 == x << op
            for _ in range(op):
                y = forward(y)
            assert y == x
    assert 0 < out[0] < out[1] and out[0] % 3 == out[1] % 3 != 0
    return out


def descent(pair, rank):
    a, b = pair
    return a < rank[0] and b-a <= rank[1]-rank[0]


def tail(pair, rank):
    for f in range(64):
        trial = pair
        for d in range(64):
            if descent(trial, rank):
                return f, d, trial
            if (trial[1]-trial[0]) % 9 or trial[0] % 9 not in (2, 8):
                break
            trial = apply(trial, 1)
        if (pair[1]-pair[0]) % 2:
            break
        pair = apply(pair, 0)
    return None


def relatives(pair, clock):
    yield (), pair
    a, b = pair
    if (b-a) % 9 == 0:
        for e in range(1, clock+1):
            if (a << e) % 9 in (4, 7):
                for rest, q in relatives(apply(pair, e), clock-e):
                    yield (e,)+rest, q


def find(rank):
    pair = rank
    for f in range(15):
        for word, q in relatives(pair, 16):
            routes = []
            for multiplier in (7, 5):
                route = tail(tuple(multiplier*x for x in q), rank)
                if not route:
                    break
                routes.append(route)
            if len(routes) == 2:
                return f, word, q, routes
        if f < 14:
            pair = apply(pair, 0)
    raise ValueError(rank)


if __name__ == '__main__':
    assert __debug__
    h = 2**14 * 3**12
    for n in (4374296735, 1471920287, 7276673183, 5341755551):
        print(n, find((n, n+h)))
    # Collapse the four classes to a single, much wider progression.
    h = 2**10 * 3**6
    rank = 576671, 576671+h
    q = rank
    for e in (5, 1, 3, 3, 3):
        q = apply(q, e)
    assert all(243*y == 32768*x-3433 for x, y in zip(rank, q))
    for m, f, a, b, den in [(5,19,15,1,16), (7,25,567,41,1024)]:
        p = tuple(m*x for x in q)
        for _ in range(f):
            p = apply(p, 0)
        assert all(den*y == a*x-b for x, y in zip(rank, p))
        assert descent(p, rank)
    for p, op in [((5, 8), 1), ((5, 14), 1), ((1, 4), 0)]:
        try:
            apply(p, op)
        except AssertionError:
            continue
        raise ValueError('invalid transition accepted')
    print('wide progression and three rejection tests passed')
