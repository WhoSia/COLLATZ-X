#!/usr/bin/env python3
"""Independent E109 oracle from the definitions in BARRIERS/E109.md (no Rust code read).
T_e(n)=n/2 (even), (3n+e)/2 (odd); odd unit: odd q>0, 3 does not divide q. Usage:
python3 -I five_seven_gate_oracle.py --self-test | E N [E N ...]  (E=1 or -1; prints Rust-format rows)."""
import sys
from collections import Counter

CAP = 1_000_000

def step(n, e):
    return n // 2 if n % 2 == 0 else (3 * n + e) // 2


def pow2(v):
    return v > 0 and (v & (v - 1)) == 0


def orbit(n, e):
    out, seen = [], set()
    while n not in seen and len(out) <= CAP:
        seen.add(n); out.append(n); n = step(n, e)
    return out


def first_p2(o):
    return next((v for v in o if pow2(v)), 0)


def top(counter, k):
    items = sorted(counter.items(), key=lambda kv: (-kv[1], kv[0]))
    return ",".join(f"{a}:{b}" for a, b in items[:k])


def merge(o5, o7):
    pos7 = {v: j for j, v in enumerate(o7)}
    for i, v in enumerate(o5):
        if v in pos7:
            return v, i, pos7[v]
    return None, None, None


def run(e, n):
    if n < 1 or e not in (1, -1):
        raise ValueError("E must be 1 or -1 and N >= 1")
    units = [q for q in range(1, n + 1, 2) if q % 3]
    gate5, gate7, gatem, topm, cyc = Counter(), Counter(), Counter(), Counter(), Counter()
    r = dict(r1=0, r5=0, r7=0, r57=0, cex=0, c5=0, c17=0, unres=0, rows=0, m_in1=0, m_pow2=0, m_on_q=0,
             g5eqg7=0, m_lt_q=0, m_gt1=0, maxm=(0, 0), maxratio=(0, 0), maxsum=(0, 0, 0, 0, 0), maxlen=(0, 0))
    for q in units:
        oq, o5, o7 = orbit(q, e), orbit(5 * q, e), orbit(7 * q, e)
        reach_q, reach5, reach7 = 1 in oq, 1 in o5, 1 in o7
        r["r1"] += reach_q; r["r5"] += reach5; r["r7"] += reach7; r["r57"] += reach5 and reach7
        if not reach_q: cyc[min(oq)] += 1
        cex = reach5 and reach7 and not reach_q
        if cex:
            r["cex"] += 1; r["c5"] += min(oq) == 5; r["c17"] += min(oq) == 17
        if not ((e == 1 and reach5 and reach7) or (e == -1 and cex)): continue
        m, i, j = merge(o5, o7)
        if m is None: continue
        om = orbit(m, e)
        g5, g7, gm = first_p2(o5) or first_p2(om), first_p2(o7), first_p2(om)
        r["rows"] += 1; r["m_in1"] += 1 in om; r["m_pow2"] += pow2(m)
        r["m_on_q"] += m in set(oq); r["g5eqg7"] += g5 == g7; r["m_lt_q"] += m < q; r["m_gt1"] += m > 1
        gate5[g5] += 1; gate7[g7] += 1; gatem[gm] += 1; topm[m] += 1
        if m > r["maxm"][0]: r["maxm"] = (m, q)
        if r["maxratio"][1] == 0 or m * r["maxratio"][1] > r["maxratio"][0] * q: r["maxratio"] = (m, q)
        if i + j > r["maxsum"][0]: r["maxsum"] = (i + j, q, i, j, m)
        if len(oq) > r["maxlen"][0]: r["maxlen"] = (len(oq), q)
    g = "all" if e == 1 else "cex"
    print(f"CENSUS e={e} N={n} units={len(units)} r1={r['r1']} r5={r['r5']} r7={r['r7']} r57={r['r57']} "
          f"cex={r['cex']} c5={r['c5']} c17={r['c17']} unres={r['unres']}")
    print(f"GATE e={e} N={n} group={g} rows={r['rows']} m_in1={r['m_in1']} m_pow2={r['m_pow2']} "
          f"m_on_q={r['m_on_q']} g5eqg7={r['g5eqg7']} m_lt_q={r['m_lt_q']} m_gt1={r['m_gt1']}")
    print(f"GATES e={e} N={n} 5q={top(gate5, 12)} 7q={top(gate7, 12)} gm={top(gatem, 12)}")
    print(f"TOP e={e} N={n} {top(topm, 10)}")
    mx, mr, ms, ml = r["maxm"], r["maxratio"], r["maxsum"], r["maxlen"]
    print(f"EXTREME e={e} N={n} maxm={mx[0]}:{mx[1]} maxratio={mr[0]}:{mr[1]} "
          f"maxsum={ms[0]}:{ms[1]}:{ms[2]}:{ms[3]}:{ms[4]} maxlen={ml[0]}:{ml[1]}")
    return r


def self_test():
    m, i, j = merge(orbit(155, -1), orbit(217, -1))
    assert (m, i, j) == (43, 5, 15) and first_p2(orbit(155, -1)) == first_p2(orbit(217, -1)) == 64
    m, i, j = merge(orbit(155, 1), orbit(217, 1))
    assert (m, i, j) == (92, 42, 6) and first_p2(orbit(155, 1)) == 8
    assert run(-1, 100)["cex"] == 1 and run(1, 100)["cex"] == 0
    for bad in ((0, 100), (2, 100), (-1, 0)):
        try: run(*bad); raise AssertionError("bad input accepted")
        except ValueError: pass
    print("SELF-TEST PASS")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
    else:
        a = sys.argv[1:]
        for k in range(0, len(a), 2):
            run(int(a[k]), int(a[k + 1]))
