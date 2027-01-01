#!/usr/bin/env python3
"""E112: E111 candidates A and B at unbounded horizon (exact finite scan).
T_e(x)=x/2 (even), (3x+e)/2 (odd), e in {+1,-1}. Eligible q: odd q>=1, 3 does not
divide q, and 1 lies on orbit(5q) and orbit(7q). A: hA(q)=least t>=0 with
T^t(q)=T^t(5q)=T^t(7q) (mod 8), or None. B: hB(q)=(H,x), least H with x in all
three prefixes and largest index H.
"""
import sys
from collections import Counter
CAP = 200000

def step(x, s):
    return x // 2 if x % 2 == 0 else (3 * x + s) // 2

def hit_one(x, s):
    """Least t >= 0 with T^t(x) = 1, or None if a repeat occurs first."""
    seen = set()
    for t in range(CAP):
        if x == 1:
            return t
        if x in seen:
            return None
        seen.add(x); x = step(x, s)
    return None

def hA(q, s):
    a, b, c, seen = q, 5 * q, 7 * q, set()
    for t in range(CAP):
        if a % 8 == b % 8 == c % 8:
            return t
        if (a, b, c) in seen:
            return None
        seen.add((a, b, c))
        a, b, c = step(a, s), step(b, s), step(c, s)
    return None

def prefix(x, s):
    seen, out = set(), []
    while x not in seen:
        seen.add(x); out.append(x); x = step(x, s)
    return out

def hB(q, s):
    pos = [{v: i for i, v in enumerate(prefix(k * q, s))} for k in (1, 5, 7)]
    cand = [(max(i, pos[1][x], pos[2][x]), x) for x, i in pos[0].items()
            if x in pos[1] and x in pos[2]]
    return min(cand) if cand else None

def scan(limit):
    res = {}
    for s in (1, -1):
        st, phase, hb = Counter(), Counter(), Counter()
        max_fin, maxB, firstB, detail = (0, None), None, None, {}
        for q in range(1, limit + 1, 2):
            if q % 3 == 0:
                continue
            t5, t7 = hit_one(5 * q, s), hit_one(7 * q, s)
            if t5 is None or t7 is None:
                continue
            st['eligible'] += 1
            ha, tq = hA(q, s), hit_one(q, s)
            st['hA_inf' if ha is None else ('hA_le32' if ha <= 32 else 'hA_gt32')] += 1
            if ha is not None and ha > max_fin[0]:
                max_fin = (ha, q)
            if tq is None:
                st['q_no_one'] += 1
            else:
                par = (tq % 2, t5 % 2, t7 % 2)
                phase[(par[0] == par[1] == par[2], ha is None)] += 1
            if s == 1:
                B = hB(q, s)
                hb[min(B[0], 201)] += 1
                if B[0] > 32 and firstB is None:
                    firstB = (q, B)
                if maxB is None or B[0] > maxB[0]:
                    maxB = (B[0], q, B)
            if q in (1, 7, 11, 17, 31, 215):
                detail[q] = (ha, (tq, t5, t7), hB(q, 1) if s == 1 else None)
        res[s] = (st, phase, hb, max_fin, maxB, firstB, detail)
    return res

def self_test():
    assert (hit_one(1, 1), hit_one(7, 1), hit_one(35, 1), hit_one(49, 1)) == (0, 11, 10, 17)
    assert hit_one(3, -1) == 3 and hit_one(31, -1) is None and hit_one(5, -1) is None
    assert hA(7, 1) is None and hA(11, 1) == 22 and hA(31, 1) == 62
    assert hA(31, -1) == 3 and hA(215, -1) is None
    assert hB(1, 1) == (10, 2) and hB(7, 1) == (11, 20) and hB(11, 1) == (65, 20)
    assert step(1, 1) == 2 and step(2, 1) == 1 and step(3, -1) == 4
    print('self-test PASS: E112 controls (hA(7)=None, hA(11)=22, hB(11)=(65,20))')

def main(argv):
    if argv[:1] == ['--self-test']:
        self_test(); return 0
    limit = int(argv[0]) if argv else 10000
    res = scan(limit)
    for s in (1, -1):
        st, phase, hb, max_fin, maxB, firstB, detail = res[s]
        print(f'sign={s:+d} limit={limit} eligible={st["eligible"]} hA_le32={st["hA_le32"]} '
              f'hA_gt32={st["hA_gt32"]} hA_inf={st["hA_inf"]} q_no_one={st["q_no_one"]}')
        print(f'  hA_max_finite={max_fin} phase_same_fin={phase[(True, False)]} '
              f'phase_same_inf={phase[(True, True)]} phase_mix_fin={phase[(False, False)]} '
              f'phase_mix_inf={phase[(False, True)]}')
        if s == 1:
            print(f'  hB_le32={sum(v for k, v in hb.items() if k <= 32)} hB_max={maxB} '
                  f'first_gt32={firstB}')
        for q in sorted(detail):
            print(f'  detail q={q} hA={detail[q][0]} hit1={detail[q][1]} hB={detail[q][2]}')
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
