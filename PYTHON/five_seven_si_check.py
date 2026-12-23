"""Independent replay of the rStation 343v1 supporting-information 5/7 cover.

Claude, 2026-12-23. Written from first principles for the claim
"no unit n >= 1000 is the least failing unit, given the elementary
implication R(5Q)=R(7Q)=1 => R(Q)=1". Only the data FORMAT was learned from
the supplement's own checkers; the family arithmetic, the admissibility
algebra for the coarse baseline, the partition accounting and the logic of
each certificate are implemented here separately (stdlib only, exact ints).

Usage: python3 -I PYTHON/five_seven_si_check.py ARTIFACT_DIR
ARTIFACT_DIR holds the six files produced by the supplement's unpacker
(the supplement itself is kept in project custody, not in this repository).
Exit code 0 only if every check passes.

Semantics (a family (a, s) is the progression a + s k, k >= 0):
  forward step  : s even; odd a -> ((3a+1)/2, 3s/2), even a -> (a/2, s/2)
  inverse I_e   : 3 | 2^e a - 1 and 3 | 2^e s; result unit (a%3, 3|s), a > 0.
                  Its members map forward to the input in e shortcuts.
  descends      : after the stated forward clock 0 < a' < rank_a, s' <= rank_s,
                  landing a unit family; then every member lands on a smaller
                  unit, which converges if rank is a least failing unit.
"""

import gzip
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

FIRST = 1000
BM, TM = 256, 3 ** 11
UNITS_PER_BINARY = 2 * TM // 3


class Bad(Exception):
    pass


def need(cond, msg):
    if not cond:
        raise Bad(msg)


def fwd(fam, steps):
    a, s = fam
    for _ in range(steps):
        need(s % 2 == 0, "parity precision exhausted")
        if a % 2:
            a, s = (3 * a + 1) // 2, 3 * s // 2
        else:
            a, s = a // 2, s // 2
    return a, s


def inv(fam, e):
    a, s = fam
    na, ns = (a << e) - 1, s << e
    need(na % 3 == 0 and ns % 3 == 0, "inverse not integral on family")
    a, s = na // 3, ns // 3
    need(a > 0 and a % 3 and s % 3 == 0, "inverse output not a unit family")
    return a, s


def route(fam, token, sep):
    moves, word = token.split(sep)
    fam = fwd(fam, int(moves))
    if word != "-":
        for d in word:
            fam = inv(fam, int(d, 16))
    return fam


def mul(fam, m):
    return fam[0] * m, fam[1] * m


def descends(fam, clock, rank):
    a, s = fwd(fam, int(clock))
    need(0 < a < rank[0] and 0 < s <= rank[1], "no descent")
    need(a % 3 and s % 3 == 0, "landing not a unit family")


def rank_family(b, t, bm=BM, tm=TM):
    # least n >= FIRST with n = b mod bm, n = t mod tm
    n = b + bm * ((t - b) * pow(bm, -1, tm) % tm)
    stride = bm * tm
    while n < FIRST:
        n += stride
    need(n % bm == b and n % tm == t and n % 3, "bad rank")
    return n, stride


def bmin(b):
    n = b
    while n < FIRST:
        n += BM
    return n


# ---------- coarse baseline on binary classes mod 256 (symbolic in k) ----------
# value (A + B k)/D with D a power of 3, n = bmin(b) + 256 k.

def sym_fwd(st):
    A, B, D = st
    need(B % 2 == 0, "symbolic parity precision exhausted")
    if A % 2:  # D odd, B even: parity of (A+Bk)/D is A mod 2
        return (3 * A + D) // 2, 3 * B // 2, D
    return A // 2, B // 2, D


def sym_arm_descends(st, p, n0):
    A, B, D = st[0] * p, st[1] * p, st[2]
    for _ in range(400):
        if 0 < A < D * n0 and B <= BM * D:
            return True
        if B % 2:
            return False
        A, B, D = sym_fwd((A, B, D))
    return False


def v3(x):
    c = 0
    while x % 3 == 0:
        x //= 3
        c += 1
    return c


def admissible_cells(b, f, word):
    """Ternary cells t (mod 3^11) on which forward f then the inverse word is
    valid for EVERY member, together with the symbolic cofactor."""
    n0 = bmin(b)
    st = (n0, BM, 1)
    for _ in range(f):
        st = sym_fwd(st)
    for d in word:
        e = int(d, 16)
        A, B, D = st
        st = ((A << e) - D, B << e, 3 * D)
    A, B, D = st
    r, u = v3(D), v3(B)
    need(A > 0 and B > 0, "nonpositive cofactor")
    # numerator A + B k must be 0 mod 3^r and nonzero mod 3^(r+1).
    def sols(j):
        mod = 3 ** j
        if u >= j:
            return None if A % mod == 0 else ()      # None: all k
        if A % (3 ** u):
            return ()
        m = 3 ** (j - u)
        return ((-(A // 3 ** u) * pow(B // 3 ** u, -1, m)) % m, m)
    ok, bad = sols(r), sols(r + 1)
    if ok == ():
        return set(), st
    cells = set()
    inv256 = pow(BM, -1, TM)
    if ok is None:
        k0, m0 = 0, 1
    else:
        k0, m0 = ok
    if m0 > TM:
        return set(), st
    for k in range(k0, TM, m0):
        if bad is None:
            continue
        if bad != ():
            kb, mb = bad
            if mb <= TM:
                if k % mb == kb:
                    continue
            elif k == kb % TM:
                continue  # cell only partially admissible: do not count it
        t = (n0 + BM * k) % TM
        if t % 3:
            cells.add(t)
    # make sure inv256 consistent (k <-> t bijection mod 3^11)
    assert (n0 + BM * ((0 - n0) * inv256 % TM)) % TM == 0
    return cells, st


def native(b):
    a, s = bmin(b), BM
    while s % 2 == 0:
        a, s = fwd((a, s), 1)
        if a < bmin(b) and s <= BM:
            return True
    return False


def lines(path):
    if path.suffix == ".gz":
        text = gzip.open(path, "rt", encoding="ascii").read()
    else:
        text = path.read_text()
    return [l for l in text.splitlines() if l.strip() and not l.startswith("#")]


def admissibility_selftest(art, stats, samples=3000):
    """Cross-check admissible_cells against direct family replay on cells."""
    import random
    rng = random.Random(343)
    toks = []
    for l in lines(art / "c1286_shared_cofactor_routes.txt"):
        ref, *tk = l.split()
        toks += [(int(ref) % BM, t) for t in tk]
    agree = 0
    for _ in range(samples // 100):
        b, tok = rng.choice(toks)
        f, word = tok.split(":")
        cells, _ = admissible_cells(b, int(f), word)
        for _ in range(100):
            t = rng.randrange(1, TM)
            if t % 3 == 0:
                continue
            try:
                route(rank_family(b, t), tok, ":")
                ok = True
            except Bad:
                ok = False
            need(ok == (t in cells), "admissibility mismatch %d %s %d" % (b, tok, t))
            agree += 1
        for t in list(cells)[:20]:
            route(rank_family(b, t), tok, ":")
            agree += 1
    stats["admissibility_checks"] = agree


def baseline(art, stats):
    covered = defaultdict(set)
    natives = [b for b in range(3, BM, 4) if native(b)]
    stats["native"] = len(natives)
    tokens_used = 0
    for l in lines(art / "c1286_shared_cofactor_routes.txt"):
        ref, *toks = l.split()
        b = int(ref) % BM
        need(b not in natives, "route on native class")
        for tok in toks:
            f, word = tok.split(":")
            cells, st = admissible_cells(b, int(f), word)
            need(all(sym_arm_descends(st, p, bmin(b)) for p in (5, 7)), "c1286 arm")
            covered[b] |= cells
            tokens_used += 1
    for l in lines(art / "c1287_power_routes.txt"):
        ref, *toks = l.split()
        b = int(ref) % BM
        for tok in toks:
            f, word, five, seven = tok.split(":")
            if (five, seven) != ("5", "7"):
                continue
            cells, st = admissible_cells(b, int(f), word)
            need(all(sym_arm_descends(st, p, bmin(b)) for p in (5, 7)), "power arm")
            covered[b] |= cells
            tokens_used += 1
    stats["coarse_tokens"] = tokens_used
    chain_cells = 0
    for l in lines(art / "c1287_chained_routes.txt"):
        head, cells = l.split("|")
        b, kind, *tk = head.split()
        b = int(b)
        if kind == "direct":
            rel, five, c5, seven, c7 = tk
            if (five, seven) != ("5", "7"):
                continue
            for t in map(int, cells.split()):
                rank = rank_family(b, t)
                q = route(rank, rel, ":")
                descends(mul(q, 5), c5, rank)
                descends(mul(q, 7), c7, rank)
                covered[b].add(t)
                chain_cells += 1
        elif kind == "chain":
            rel, good, cg, forced, rel2, five, c5, seven, c7 = tk
            if {good, forced} != {"5", "7"} or (five, seven) != ("5", "7"):
                continue
            for t in map(int, cells.split()):
                rank = rank_family(b, t)
                q = route(rank, rel, ":")
                descends(mul(q, int(good)), cg, rank)       # good arm converges
                q2 = route(mul(q, int(forced)), rel2, ":")  # hence forced arm fails
                descends(mul(q2, 5), c5, rank)
                descends(mul(q2, 7), c7, rank)
                covered[b].add(t)
                chain_cells += 1
    stats["chain_cells"] = chain_cells
    missing = set()
    for b in range(3, BM, 4):
        if b in natives:
            continue
        for t in range(1, TM):
            if t % 3 and t not in covered[b]:
                missing.add((b, t))
    stats["baseline_covered"] = len(natives) * UNITS_PER_BINARY + sum(
        len(covered[b]) for b in range(3, BM, 4) if b not in natives)
    return missing


def close_grid(vs):
    known = set(vs)
    top = max(a + b for a, b in known)
    for lev in range(top - 1, -1, -1):
        for a in range(lev + 1):
            if (a + 1, lev - a) in known and (a, lev - a + 1) in known:
                known.add((a, lev - a))
    return known


def certificate(rank, steps, stats):
    """Return the terminal kind; raise Bad if the contradiction chain fails."""
    bad = rank  # assumed failing (least failing unit family)
    tri = []
    for st in steps[:-1]:
        kind, rel, good, clock, forced = st
        need(kind == "rise" and {good, forced} == {"5", "7"}, "bad rise")
        q = route(bad, rel, "/")
        descends(mul(q, int(good)), clock, rank)
        tri.append(q)
        bad = mul(q, int(forced))
    kind, rel, *args = steps[-1]
    q = route(bad, rel, "/")
    if kind == "lower":
        five, c5, seven, c7 = args
        need((five, seven) == ("5", "7"), "lower multipliers")
        descends(mul(q, 5), c5, rank)
        descends(mul(q, 7), c7, rank)
        tri.append(q)
    elif kind == "ordinary":
        descends(q, args[0], rank)
    elif kind == "grid":
        vs = set()
        for m in args:
            a, b, c = map(int, m.split(","))
            need(a >= 0 and b >= 0, "grid vertex")
            descends(mul(q, 5 ** a * 7 ** b), c, rank)
            vs.add((a, b))
        cl = close_grid(vs)
        need((0, 0) in cl, "grid does not close")
        tri.extend(mul(q, 5 ** a * 7 ** b) for a, b in cl - vs)
    elif kind in ("ordinary_tail", "joint_tail"):
        def tail(fam, w):
            c, ones = w.split("/")
            need(ones == "-" or set(ones) == {"1"}, "tail exponents")
            fam = fwd(fam, int(c))
            if ones != "-":
                for _ in ones:
                    fam = inv(fam, 1)  # predecessor in the same trajectory
            need(0 < fam[0] < rank[0] and 0 < fam[1] <= rank[1], "tail descent")
        if kind == "ordinary_tail":
            tail(q, args[0])
        else:
            tail(mul(q, 5), args[0])
            tail(mul(q, 7), args[1])
            tri.append(q)
    else:
        raise Bad("unknown kind " + kind)
    for a, s in tri:
        r = min(Fraction(a, rank[0]), Fraction(s, rank[1]))
        stats["tri_min"] = min(stats.get("tri_min", r), r)
        stats["tri_max"] = max(stats.get("tri_max", r), max(Fraction(a, rank[0]), Fraction(s, rank[1])))
    stats["max_tri"] = max(stats.get("max_tri", 0), len(tri))
    return kind


def partition(path, missing, parent_bm, shell, stats):
    children = defaultdict(list)
    count = defaultdict(int)
    rows = lines(path)
    for l in rows:
        head, *proof, res = l.split("|")
        bm, tm, b = map(int, head.split())
        need(bm % parent_bm == 0 and tm % TM == 0, "moduli")
        if shell is not None:
            in_shell = bm >= 1024 and b % 1024 == 511
            need(in_shell == (shell == "inside"), "shell placement")
            if shell == "outside":
                need(not (bm == 256 and b == 255), "coarse leaf over the shell")
        steps = [s.split() for s in proof]
        for t in map(int, res.split()):
            parent = (b % BM, t % TM)
            need(parent in missing, "leaf outside missing set")
            for pb, pt, qb, qt in children[parent]:
                need((b - qb) % min(bm, pb) or (t - qt) % min(tm, pt), "overlap")
            children[parent].append((bm, tm, b, t))
            rank = rank_family(b, t, bm, tm)
            count[certificate(rank, steps, stats)] += 1
    return children, count


def main():
    art = Path(sys.argv[1])
    stats = {}
    for n in range(1, FIRST):  # small starts reach 1
        x, c = n, 0
        while x != 1:
            x = x // 2 if x % 2 == 0 else (3 * x + 1) // 2
            c += 1
            need(c < 10000, "small start")
    admissibility_selftest(art, stats)
    missing = baseline(art, stats)
    stats["missing"] = len(missing)
    shell_missing = {m for m in missing if m[0] == 255}
    ch9, c9 = partition(art / "c1293_fixed_pair_shell9.txt", shell_missing, 1024, "inside", stats)
    need(set(ch9) == shell_missing, "shell parents not all closed")
    for p, rows in ch9.items():
        need(sum(Fraction(1024 * TM, bm * tm) for bm, tm, _, _ in rows) == 1, "shell mass")
    ch, c = partition(art / "c1294_fixed_pair_cover.txt.gz", missing, BM, "outside", stats)
    need(set(ch) == missing, "missing parents not all closed")
    for p, rows in ch.items():
        mass = sum(Fraction(BM * TM, bm * tm) for bm, tm, _, _ in rows)
        if p[0] == 255:
            mass += Fraction(1, 4)
        need(mass == 1, "parent mass %s %s" % (p, mass))
    total = defaultdict(int)
    for d in (c9, c):
        for k, v in d.items():
            total[k] += v
    print("native binary classes", stats["native"], "coarse tokens", stats["coarse_tokens"],
          "chain cells", stats["chain_cells"], "admissibility cross-checks", stats["admissibility_checks"])
    print("baseline covered", stats["baseline_covered"], "of", 64 * UNITS_PER_BINARY,
          "missing parents", stats["missing"])
    print("leaves", sum(total.values()), dict(sorted(total.items())))
    print("triangle ratio range", stats["tri_min"], float(stats["tri_min"]),
          float(stats["tri_max"]), "max triangles per leaf", stats["max_tri"])
    print("ALL PASS")


if __name__ == "__main__":
    try:
        main()
    except Bad as e:
        print("FAIL", e)
        sys.exit(1)
