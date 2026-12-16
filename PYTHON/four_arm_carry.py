"""Exact controls for the four-arm common inverse lift; no global proof."""
from fractions import Fraction
from itertools import combinations
from hashlib import sha256
from pathlib import Path

M = (1, 5, 7, 35)
B = 73
WORDS = ((1, 1, 2), (1, 5, 1), (2, 4, 2), (5, 1, 5))


def carry(w):
    b, r = 1, 1
    for a in reversed(w):
        b = 3**r + (b << a)
        r += 1
    return b


def decode(c, r):
    w = []
    while r > 1:
        d = c - 3**(r-1)
        if d <= 0 or d % 2:
            return None
        a = (d & -d).bit_length() - 1
        w.append(a)
        c, r = d >> a, r-1
    return tuple(w) if c == 1 else None


def step(x):
    n = 3*x + 1
    a = (n & -n).bit_length() - 1
    return n >> a, a


def lift(y, s):
    assert y > 0 and y % 2 and y % 3 and s >= 12
    n, rem = divmod((y << s)-B, 81)
    assert rem == 0 and n > 2*y and n % 2
    return n


def check(y, s):
    n = lift(y, s)
    for m, w in zip(M, WORDS):
        x, expected = m*n, (*w, s-sum(w))
        for a in expected:
            x, actual = step(x)
            assert a == actual
        assert x == m*y
    return n


def children(y):
    s0 = next(s for s in range(12, 66) if ((y << s)-B) % 81 == 0)
    return [(s, lift(y, s)) for s in range(s0, s0+6*54, 54)
            if ((y << s)-B) % 243 != 0]


def clock(y, mod, target, low=12):
    p = 3**mod
    z = target * pow(y, -1, p) % p
    v = pow(2, low, p)
    for s in range(low, low+2*3**(mod-1)):
        if v == z:
            return s
        v = 2*v % p
    raise AssertionError('unit discrete logarithm not found')


def run():
    assert tuple(carry(w) for w in WORDS) == tuple(B*m for m in M)
    assert tuple(decode(B*m, 4) for m in M) == WORDS
    # Independently search the 4-odd-step carry space of proper clock <= 13.
    matches = []
    for a,b,c in combinations(range(1,14),3):
        k = 27 + 9*2**a + 3*2**b + 2**c
        w = [decode(m*k,4) for m in M]
        if all(x is not None and sum(x)<=13 for x in w):
            matches.append(k)
    assert matches == [73], matches
    # Each unit class mod 243 must support four branches, even for the worst class.
    bounds = (119,173,281,335)
    weights = (45,31,14,10)
    assert sum(weights) == 100
    assert all(w**100 * 2**(s-6) < 100**100 for w,s in zip(weights,bounds))
    roots = [y for y in range(1,486,2) if y%3]
    replays = 0
    for y in roots:
        ch=children(y)
        assert len(ch)==4 and len({n for s,n in ch})==4
        for (s,n),limit in zip(ch,bounds):
            assert s<=limit and n%3 and n<=y*2**(limit-6)
            assert check(y,s)==n
            replays += 4
    # Independent full inverse tree (first three levels), rooted at 5 (nonperiodic).
    # Each vertex has depth exactly four under S; root 5 reaches 1 in one step.
    prev={5}; all_nodes=set(prev)
    for depth in range(1,4):
        layer=[n for y in prev for _,n in children(y)]
        assert len(layer)==4**depth and len(set(layer))==len(layer)
        assert not (set(layer)&all_nodes)
        prev=set(layer);all_nodes.update(prev)
    # Anchor phase: all preparation clocks are multiples of H.
    anchor_checks=0
    for s in (1,2):
        u=B*pow(1-81,-1,3**(4+s)) % 3**(4+s)
        H=2*3**(3+s)
        for y in (1,5,17,101):
            a=clock(y,8+s,B+81*u)
            z=check(y,a); assert z%3**(4+s)==u
            anchor_checks+=4
            a=clock(z,8+s,B+81*u)
            assert a%H==0
            z=check(z,a); assert z%3**(4+s)==u
            anchor_checks+=4
            for r in range(3**s):
                a=clock(z,4+s,B+81*r,low=20)
                n=check(z,a)
                assert n%3**s==r and (81*n+B)%2**20==0
                anchor_checks+=4
    print(f'unit classes: {len(roots)}; four-arm path replays: {replays}')
    print(f'nonperiodic tree vertices through depth 3: {len(all_nodes)}')
    print(f'anchor/final residue path replays: {anchor_checks}')
    print('strict reciprocal weight certificate: 4/4; sum of rational lower weights = 1')
    print('carry search: 286 base words, one simultaneous 4-arm solution at cap 13')
    print('PASS: exact integer controls only')
    print('SHA256:',sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    run()
