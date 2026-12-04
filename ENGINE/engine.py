"""Bounded, deterministic research search. No automatic theorem or CI claims."""
import argparse
import hashlib
import json
from pathlib import Path


def edge(m, r, b):
    return ((3*r+1 if b else r)*pow(2, -1, m)) % m


def weight(r, b, p, q):
    return 2*b-1-p*(r % 27 == 20)-q*(r % 27 == 26 and b == 1)


def graph(m):
    return [r for r in range(m) if r % 3]


def synthesize(m, p, q):
    """Max-plus relaxation: a potential or a strictly positive closed walk."""
    vs = graph(m)
    d = {r: 0 for r in vs}
    paths = {r: () for r in vs}
    for _ in vs:
        nd, np = d.copy(), paths.copy()
        changed = None
        for r in vs:
            for b in (0, 1):
                t = edge(m, r, b)
                v = d[r]+weight(r, b, p, q)
                if v > nd[t]:
                    nd[t], np[t], changed = v, paths[r]+((r, b),), t
        if changed is None:
            return {"kind": "potential", "values": [d.get(r, 0) for r in range(m)]}
        d, paths = nd, np
    path = paths[changed]
    states = [r for r, _ in path]+[changed]
    sums = [0]
    for r, b in path:
        sums.append(sums[-1]+weight(r, b, p, q))
    for j in range(1, len(states)):
        for i in range(j):
            if states[i] == states[j] and sums[j] > sums[i]:
                return {"kind": "relaxed_cycle", "walk": [list(x) for x in path[i:j]]}
    raise RuntimeError("positive-cycle extraction failed")


def verify_graph(m, p, q, proof):
    vs = graph(m)
    if proof["kind"] == "potential":
        v = proof["values"]
        return len(v) == m and all(type(x) is int for x in v) and all(
            weight(r,b,p,q) <= v[edge(m,r,b)]-v[r] for r in vs for b in (0,1))
    if proof["kind"] != "relaxed_cycle":
        return False
    w = proof["walk"]
    return bool(w) and all(r in vs and b in (0,1) and edge(m,r,b) == w[(i+1)%len(w)][0]
                           for i,(r,b) in enumerate(w)) and sum(weight(r,b,p,q) for r,b in w) > 0


def parity_residue(bits):
    """Unique start modulo 2^k for a prescribed shortcut parity word."""
    r, a, c = 0, 1, 0
    for i, b in enumerate(bits):
        if ((a*r+c)//(1<<i)) % 2 != b:
            r += 1<<i
        if b:
            a, c = 3*a, 3*c+(1<<i)
    return r


def return_witness(h, count):
    bits = [1]*h+[0,0]
    word = bits*count
    mod = 1<<len(word)
    r = parity_residue(word)
    n = r+mod*((20-r)*pow(mod,-1,27)%27)+27*mod
    return {"h": h, "count": count, "start": n}


def verify_return(w):
    h, count, x = w["h"], w["count"], w["start"]
    if h < 4 or count < 1 or x <= 0 or x%27 != 20:
        return False
    for _ in range(count):
        initial = x
        for j,b in enumerate([1]*h+[0,0],1):
            if x%2 != b:
                return False
            x = (3*x+1)//2 if b else x//2
            if x <= initial or (x%27 == 20) != (j == h+2):
                return False
    return True


def source_hash():
    return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()


def limits(power, charge, returns):
    if not (3 <= power <= 5 and 2 <= charge <= 8 and 1 <= returns <= 32):
        raise ValueError("budget: power 3..5, charge 2..8, returns 1..32")


def candidates(power, charge):
    return [(3**j,p,q) for j in range(3,power+1)
            for p in range(charge+1) for q in range(charge+1)]


def decide(rows):
    fronts = {}
    for m in sorted({r["m"] for r in rows}):
        valid = [(r["p"],r["q"]) for r in rows if r["m"]==m and r["proof"]["kind"]=="potential"]
        fronts[str(m)] = [list(a) for a in valid if not any(b!=a and b[0]<=a[0] and b[1]<=a[1] for b in valid)]
    stable = len(fronts)>1 and all(f==next(iter(fronts.values())) for f in fronts.values())
    return {"fronts": fronts, "gate": "STOP_SAME_FRONT_IN_TESTED_RANGE" if stable else "REVIEW_FRONT",
            "next": "fixed-source cross-return coupling" if stable else "audit changed finite certificate"}


def run(power, charge, returns):
    limits(power,charge,returns)
    rows = [{"m": m,"p": p,"q": q,"proof": synthesize(m,p,q)}
            for m,p,q in candidates(power,charge)]
    report = {"schema": 1,"source_sha256": source_hash(),
              "budget": {"power": power,"charge": charge,"returns": returns},
              "graph": rows,"actual": [return_witness(4,j) for j in range(1,returns+1)],
              "universal_status": "OPEN", "decision": decide(rows)}
    verify(report)
    return report


def verify(report):
    if report["schema"] != 1 or report["source_sha256"] != source_hash() or report["universal_status"] != "OPEN":
        raise ValueError("schema, source hash or status mismatch")
    power,charge,returns = (report["budget"][x] for x in ("power","charge","returns"))
    limits(power,charge,returns)
    rows = report["graph"]
    if [(r["m"],r["p"],r["q"]) for r in rows] != candidates(power,charge):
        raise ValueError("missing, extra or reordered graph candidates")
    if not all(verify_graph(r["m"],r["p"],r["q"],r["proof"]) for r in rows):
        raise ValueError("invalid graph certificate")
    if report["decision"] != decide(rows):
        raise ValueError("decision mismatch")
    if [(w["h"],w["count"]) for w in report["actual"]] != [(4,j) for j in range(1,returns+1)] or not all(verify_return(w) for w in report["actual"]):
        raise ValueError("invalid actual return witness")


def summary(report):
    rows = report["graph"]
    for m in sorted({r["m"] for r in rows}):
        valid = [(r["p"],r["q"]) for r in rows if r["m"]==m and r["proof"]["kind"]=="potential"]
        front = report["decision"]["fronts"][str(m)]
        print(f"mod={m}: valid={len(valid)}, Pareto-minimal charges={front}")
    print("gate="+report["decision"]["gate"]+"; next="+report["decision"]["next"])
    print(f"graph candidates={len(rows)}; verified actual return witnesses={len(report['actual'])}; universal status OPEN")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--power",type=int,default=5)
    ap.add_argument("--charge",type=int,default=4)
    ap.add_argument("--returns",type=int,default=8)
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--out",type=Path)
    mode.add_argument("--verify",type=Path)
    a = ap.parse_args()
    if a.verify:
        report = json.loads(a.verify.read_text(encoding="utf-8")); verify(report)
    else:
        report = run(a.power,a.charge,a.returns)
        # Exclusive creation: no silent overwrite of old evidence.
        with a.out.open("x",encoding="utf-8") as f:
            json.dump(report,f,sort_keys=True,separators=(",",":")); f.write("\n")
    summary(report)


if __name__ == "__main__":
    main()
