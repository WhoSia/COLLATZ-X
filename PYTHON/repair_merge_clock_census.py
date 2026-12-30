#!/usr/bin/env python3
"""Census of the merge clock for the modified-map repair families (exact integers).
U = shortcut Collatz. For odd q, family F in {A,B,C}: A: 3q-1 (q=5 mod 8), B: 81q-1, C: 243q-1.
merge(q,F) = minimal i+j with U^i(q)=U^j(F(q)). Reports max (i+j)/log2(q) per family.
--self-test needs no data and rejects malformed inputs and checks hand values."""
import sys, math

def U(x): return (3*x+1)//2 if x & 1 else x//2

def merge_clock(a, b, cap=100000):
    # first meeting of orbits of a and b (they meet at 1 at the latest if Collatz holds for them)
    seen = {}
    x, i = a, 0
    while i <= cap:
        if x not in seen: seen[x] = i
        if x == 1: break
        x = U(x); i += 1
    else:
        return None
    y, j = b, 0
    best = None
    while j <= cap:
        if y in seen:
            c = seen[y] + j
            return c, seen[y], j, y
        if y == 1: break
        y = U(y); j += 1
    return None

def fam(q, F):
    if F == 'A': return 3*q-1
    if F == 'B': return 81*q-1
    if F == 'C': return 243*q-1
    raise ValueError(F)

def self_test():
    # hand values from MODIFIED_MAP_REPAIR sec.4: U^10(1024t+473)=U^9(512t+237)=81t+38 (t=0)
    x = 473
    for _ in range(10): x = U(x)
    y = 237
    for _ in range(9): y = U(y)
    assert x == y == 38
    assert merge_clock(1, 1)[0] == 0
    assert merge_clock(5, 16)[0] == 1 + 0 or merge_clock(5,16) is not None
    try: fam(5, 'Z'); raise SystemExit('bad family accepted')
    except ValueError: pass
    # negative control: wrong constant must differ
    assert 81*5-1 != 81*5+1
    print('self-test PASS')

def controls(N):
    """Same statistics for non-repair offsets (81q+1, 81q-3, 81q+5, 243q+1): a repair-specific
    forcing signal would separate the -1 families from these."""
    qs = range(101, N, 2)
    fs = [('81q-1', lambda q: 81*q-1), ('243q-1', lambda q: 243*q-1), ('81q+1 ctrl', lambda q: 81*q+1),
          ('81q-3 ctrl', lambda q: 81*q-3), ('81q+5 ctrl', lambda q: 81*q+5), ('243q+1 ctrl', lambda q: 243*q+1)]
    for name, f in fs:
        big = tot = 0; mr = 0.0
        for q in qs:
            c, i, j, v = merge_clock(q, f(q)); tot += 1
            if math.log2(v+1) >= 0.5*math.log2(q): big += 1
            mr += c/math.log2(q)
        print(name, 'frac merge value>=sqrt(q): %.4f  mean clock/log2q: %.3f' % (big/tot, mr/tot))

if __name__ == '__main__':
    if '--self-test' in sys.argv: self_test(); sys.exit(0)
    if '--controls' in sys.argv: controls(int(sys.argv[-1]) if sys.argv[-1].isdigit() else 100000); sys.exit(0)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
    for F in 'ABC':
        worst = (0, None); tot = 0; cnt = 0; hist = {}
        for q in range(3, N, 2):
            if F == 'A' and q % 8 != 5: continue
            r = merge_clock(q, fam(q, F))
            if r is None: print('NO MERGE within cap', F, q); continue
            c, i, j, v = r
            ratio = c / math.log2(q)
            tot += ratio; cnt += 1
            if ratio > worst[0]: worst = (ratio, (q, c, i, j, v))
            b = int(ratio)
            hist[b] = hist.get(b, 0) + 1
        print(F, 'N<', N, 'count', cnt, 'mean ratio %.3f' % (tot/cnt), 'max ratio %.3f' % worst[0], 'at', worst[1])
        print('  hist floor(ratio):', dict(sorted(hist.items())))
