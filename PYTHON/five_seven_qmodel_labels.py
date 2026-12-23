"""Transfer test of the 5/7 implication to the 3x+q models (Claude, 2026-12-23).

T_q(x) = x/2 (x even), (3x+q)/2 (x odd), on positive integers, q odd, 3 and 5,7 not dividing q.
Label L(x) = the cycle that the T_q orbit of x enters (orbits are followed until a repeat;
every tested start ends in a cycle, none diverged within the run).
The 5/7 analog for a cycle C:  L(5Q)=L(7Q)=C  =>  L(Q)=C,  on odd Q coprime to 3q.
The signed-square analog:      1_C(Q) - 1_C(5Q) - 1_C(7Q) + 1_C(35Q) >= 0.

Part A (exact, proof below): if H = <2,3> in (Z/q)^* has index > 1 and 5, 7 lie outside H,
every T_q orbit of an x coprime to q stays in the coset xH, since T_q(x) = x/2 or 3x/2 mod q.
So Q and 5Q never share a cycle, and the analog fails whenever 5Q, 7Q share one.
Part B (finite statistics, Q < X): for multi-cycle models with H the full group,
P(L(Q)=C | L(5Q)=L(7Q)=C) against the share P(L(Q)=C).

Usage: python3 -I PYTHON/five_seven_qmodel_labels.py [X]   (default X = 1000000)
"""

import sys
from collections import Counter
from math import gcd

QS = (11, 13, 17, 23, 29, 37, 47, 59, 61, 71, 73, 79, 83, 97, 101, 103, 121, 127)
CONTROLS = (1, 53, 67, 107)  # one cycle seen: analog trivially true


def subgroup(q):
    s, fr = {1}, [1]
    while fr:
        x = fr.pop()
        for g in (2, 3):
            y = x * g % q
            if y not in s:
                s.add(y)
                fr.append(y)
    return s


def labeller(q):
    memo, cycles = {}, []

    def label(x):
        path, seen = [], {}
        while x not in memo:
            if x in seen:
                cyc = path[seen[x]:]
                cycles.append(min(cyc))
                for y in cyc:
                    memo[y] = len(cycles) - 1
                break
            seen[x] = len(path)
            path.append(x)
            x = x // 2 if x % 2 == 0 else (3 * x + q) // 2
            if len(path) > 100000:
                raise RuntimeError("orbit too long: q=%d" % q)
        lab = memo[x]
        for y in path:
            memo[y] = lab
        return lab

    return label, cycles


def model(q, X):
    label, cycles = labeller(q)
    H = subgroup(q) if q > 1 else {0}
    index = (sum(1 for u in range(1, q) if gcd(u, q) == 1) // len(H)) if q > 1 else 1
    cnt = Counter()
    for Q in range(1, X, 2):
        if Q % 3 == 0 or gcd(Q, q) > 1:
            continue
        a, b, c, d = label(Q), label(5 * Q), label(7 * Q), label(35 * Q)
        cnt[a, b, c, d] += 1
    tot = sum(cnt.values())
    share = Counter()
    for (a, b, c, d), n in cnt.items():
        share[a] += n
    rows = []
    for C in sorted(share, key=lambda k: -share[k]):
        both = sum(n for (a, b, c, d), n in cnt.items() if b == c == C)
        hit = sum(n for (a, b, c, d), n in cnt.items() if a == b == c == C)
        sq = sum(n for (a, b, c, d), n in cnt.items()
                 if (a == C) - (b == C) - (c == C) + (d == C) < 0)
        rows.append((cycles[C], share[C] / tot, both, hit, sq / tot))
    coset_split = q > 1 and 5 % q not in H and 7 % q not in H
    return index, coset_split, tot, rows


def main():
    X = int(sys.argv[1]) if len(sys.argv) > 1 else 1000000
    fails = 0
    print("X", X)
    for q in CONTROLS + QS:
        index, split, tot, rows = model(q, X)
        multi = len(rows) > 1
        print("q=%d index=%d coset_split=%s starts=%d cycles=%d" % (q, index, split, tot, len(rows)))
        for cmin, sh, both, hit, sq in rows:
            if both >= 200:
                cond = hit / both
                print("   cycle_min %d share %.3f  P(L(Q)=C | L(5Q)=L(7Q)=C) %.3f  lift %.2f  support %d  signed-square violations %.4f"
                      % (cmin, sh, cond, cond / sh, both, sq))
        if split:  # Part A prediction: no start shares a cycle with its 5- or 7-multiple
            if any(hit for _, _, _, hit, _ in rows):
                print("   FAIL: coset invariant violated")
                fails += 1
        if q in CONTROLS and multi:
            print("   note: control has several cycles below X")
        if q in QS and not multi:
            print("   FAIL: expected several cycles")
            fails += 1
    print("ALL PASS" if fails == 0 else "FAIL %d" % fails)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
