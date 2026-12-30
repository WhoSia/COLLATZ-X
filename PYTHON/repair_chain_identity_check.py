"""E107: the repair identity census equals Leen's canonical pair chain from (h, -1).

Repair statements (RESEARCH/MODIFIED_MAP_REPAIR.md, section 2): q ~ 3^h q - 1 for
odd q (h = 1 with q = 5 mod 8; h = 4; h = 5).  The variable-depth identity census
(PYTHON/variable_depth_identity_census.py) counts residues n = 2^h q - 1 mod 2^d
whose orbits of n and (n+1)/2 share an affine form within d halvings.  Equal forms
lock the clocks, so this is the pair (q, 3^h q - 1) after t = d - h steps each.

Pair chain (BARRIERS/E105.md): u = 3^k v + D, v the free side (smaller coefficient),
absorbed at (k, D) = (0, 0).  The census fixes the first parity bits of q, so the
chain here also tracks which side carries q ("side" bit o: 0 when q is v).

Checks (BARRIERS/E107.md, registered before the run):
  T1  chain counts == census counts (recorded receipt rows, direct recompute d<=18)
  T2  chain shares beyond the census (descriptive)
  T3  unabsorbed weight >= sum_z w(z) B_k(t - p) over post-prefix states with k >= 1
  T4  q = -3 (h=1), q = -1 (h=4, h=5): disjoint integer cycles and a repeated full
      chain state without absorption (certificate of no absorption)
  T5  odd q < 2^15 per class: absorbed / certified never absorbed / undecided
Finite exact checks; the identity for every d is the derivation in E107.
"""
import argparse
import hashlib
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RECEIPT = os.path.join(ROOT, 'EVIDENCE', 'variable_depth_identity_census_2026-12-30.txt')
CLASSES = {'9': (1, (1, 0, 0)), 'h4': (4, (1,)), 'h5': (5, (1,))}


def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def step(k, D, vpar):
    """One step of u = 3^k v + D given the parity of v; returns (k', D', flip).

    flip = 1 when the free side changes (k = 0 with v odd and D odd, or a k = 0
    state whose offset turns negative and is stored as |D| with the sides swapped).
    """
    if vpar not in (0, 1) or k < 0:
        raise ValueError('bad step input')
    flip = 0
    if D % 2 == 0:
        k2, D2 = (k, D // 2) if vpar == 0 else (k, (3 * D + 1 - 3 ** k) // 2)
    elif k == 0:
        if vpar == 0:
            k2, D2 = 1, (3 * D + 1) // 2
        else:
            k2, D2, flip = 1, (1 - 3 * D) // 2, 1
    elif vpar == 0:
        k2, D2 = k + 1, (3 * D + 1) // 2
    else:
        k2, D2 = k - 1, (D - 3 ** (k - 1)) // 2
    if k2 == 0 and D2 < 0:
        D2, flip = -D2, flip ^ 1
    return k2, D2, flip


def pack(k, D, o):
    return (D << 9) | (k << 1) | o


def unpack(key):
    return (key >> 1) & 255, key >> 9, key & 1


def chain(h, prefix, tmax, start_D=-1, track_side=True, keep_post=False):
    """Absorbed counts a[t] (residues of q mod 2^t, prefix forced) for t = 1..tmax.

    Returns (a, unabsorbed, nstates, post) where post is the state dict after the
    prefix (only if keep_post).
    """
    if h < 1 or tmax < 0 or h > 200:
        raise ValueError('bad chain input')
    st = {pack(h, start_D, 0): 1}
    ab, a, un, ns, post = 0, [], [], [], None
    p = len(prefix)
    for t in range(tmax):
        if t >= p:
            ab *= 2
        new = {}
        for key, w in st.items():
            k, D, o = unpack(key)
            if t < p:
                b = prefix[t]
                pars = [b if (o == 0 or not track_side) else b ^ (D & 1)]
            else:
                pars = (0, 1)
            for vp in pars:
                k2, D2, f = step(k, D, vp)
                if k2 == 0 and D2 == 0:
                    ab += w
                else:
                    kk = pack(k2, D2, o ^ f if track_side else 0)
                    new[kk] = new.get(kk, 0) + w
        st = new
        a.append(ab)
        un.append(sum(st.values()))
        ns.append(len(st))
        if keep_post and t + 1 == p:
            post = dict(st)
    return a, un, ns, post


def census_from_chain(cls, d, cache):
    """Census count at depth d from the chain (class '63' = r = 63 mod 64, h >= 6)."""
    if cls in CLASSES:
        h, pre = CLASSES[cls]
        key = (h, pre)
        if key not in cache or len(cache[key]) < d - h:
            cache[key] = chain(h, pre, d - h)[0]
        return cache[key][d - h - 1]
    total = 0
    for h in range(6, d):
        key = (h, (1,))
        if key not in cache or len(cache[key]) < d - h:
            cache[key] = chain(h, (1,), d - h)[0]
        total += cache[key][d - h - 1]
    return total


def receipt_rows():
    rows = []
    with open(RECEIPT) as f:
        for line in f:
            m = re.match(r'cls=(\S+) d=(\d+) covered=(\d+) of (\d+)', line)
            if m:
                c = {'9': '9', 'h4': 'h4', 'h5': 'h5', 'h6': '63'}[m.group(1)]
                rows.append((c, int(m.group(2)), int(m.group(3)), int(m.group(4))))
    return rows


def check_t1(direct_dmax):
    rows = receipt_rows()
    if len(rows) != 48:
        raise AssertionError(('receipt rows', len(rows)))
    cache = {}
    for c, d, g, n in rows:
        got = census_from_chain(c, d, cache)
        if got != g:
            raise AssertionError(('T1 mismatch', c, d, g, got))
    sys.path.insert(0, HERE)
    from variable_depth_identity_census import census
    direct = 0
    for c, cc in (('9', '9'), ('h4', 'h4'), ('h5', 'h5'), ('63', 'h6')):
        for d in range(10, direct_dmax + 1):
            g, n = census(d, cc)
            if census_from_chain(c, d, cache) != g:
                raise AssertionError(('T1 direct mismatch', c, d))
            direct += 1
    return len(rows), direct


def negative_controls():
    """Wrong offset and untracked side must fail to reproduce the receipt; bad input rejected."""
    rows = [r for r in receipt_rows() if r[0] == '9' and r[1] <= 18]
    wrong = chain(1, (1, 0, 0), 17, start_D=-3)[0]
    untracked = chain(1, (1, 0, 0), 17, track_side=False)[0]
    if all(wrong[d - 2] == g for _, d, g, _ in rows):
        raise AssertionError('negative control: offset -3 reproduced the census')
    if all(untracked[d - 2] == g for _, d, g, _ in rows):
        raise AssertionError('negative control: untracked side reproduced the census')
    rejected = 0
    for bad in ((lambda: chain(0, (1,), 5)), (lambda: chain(4, (1,), -1)),
                (lambda: step(1, 1, 2)), (lambda: step(-1, 1, 0)),
                (lambda: path_certificate(4, 4, 10)), (lambda: path_certificate(1, 0, 10))):
        try:
            bad()
        except ValueError:
            rejected += 1
    if rejected != 6:
        raise AssertionError(('malformed inputs accepted', rejected))
    return wrong[14], untracked[14], rejected


def ballot_B(k, n):
    """#{±1 paths of length n from k > 0 that stay > 0} (E106 B_s), by DP."""
    dist = {k: 1}
    for _ in range(n):
        new = {}
        for pos, w in dist.items():
            for nx in (pos - 1, pos + 1):
                if nx > 0:
                    new[nx] = new.get(nx, 0) + w
        dist = new
    return sum(dist.values())


def check_t3(h, prefix, tmax):
    a, un, ns, post = chain(h, prefix, tmax, keep_post=True)
    p = len(prefix)
    least = None
    for t in range(p, tmax + 1):
        floor = sum(w * ballot_B(unpack(key)[0], t - p) for key, w in post.items()
                    if unpack(key)[0] >= 1)
        if un[t - 1] < floor:
            raise AssertionError(('T3 walk floor violated', h, t))
        r = un[t - 1] / floor if floor else None
        if r is not None and (least is None or r < least[0]):
            least = (r, t)
    return [(unpack(k), w) for k, w in post.items()], least


def cycle_of(x, limit=10000):
    """The eventual cycle of the integer orbit of x (set), or None."""
    seen = {}
    for i in range(limit):
        if x in seen:
            cyc, y = set(), x
            while True:
                cyc.add(y)
                y = T(y)
                if y == x:
                    return frozenset(cyc)
        seen[x] = i
        x = T(x)
    return None


def path_certificate(q, h, tmax):
    """Chain path driven by the integer q.

    Returns ('absorbed', t), ('never', t) or ('open', tmax).  Two certificates of
    'never': a repeated full state (k, D, side, x, y), after which the path is
    periodic; or a drift certificate.  The signed exponent is s_t = h + O_y(t) -
    O_x(t) (odd steps of 3^h q - 1 minus odd steps of q), |s_t| = k_t, and equal
    affine forms need s_t = 0.  Once both orbits are in their cycles, s moves by a
    fixed delta over each joint period L; if delta != 0 and s keeps the sign of
    delta, nonzero, on a whole period, then s_t != 0 for every later t.
    """
    if q % 2 == 0 or h < 1:
        raise ValueError('q must be odd, h >= 1')
    x, y = q, 3 ** h * q - 1
    cx, cy = cycle_of(x), cycle_of(y)
    L = None
    if cx is not None and cy is not None:
        L = len(cx) * len(cy) // __import__('math').gcd(len(cx), len(cy))
    k, D, o, s = h, -1, 0, h
    seen, window, t0 = set(), [], None
    for t in range(tmax):
        full = (k, D, o, x, y)
        if full in seen:
            return ('never', t)
        seen.add(full)
        if L is not None and x in cx and y in cy:
            if t0 is None:
                t0 = t
            window.append(s)
            if len(window) == L + 1:
                delta = window[-1] - window[0]
                if delta != 0 and all(v != 0 and (v > 0) == (delta > 0) for v in window[:L]):
                    return ('never', t)
                window = [window[-1]]
        v = x if o == 0 else y
        s += (y % 2) - (x % 2)
        k, D, f = step(k, D, v % 2)
        o ^= f
        x, y = T(x), T(y)
        if abs(s) != k:
            raise AssertionError(('signed exponent mismatch', q, h, t))
        if k == 0 and D == 0:
            if x != y:
                raise AssertionError(('absorbed without equal values', q, h, t))
            return ('absorbed', t + 1)
        u_, v_ = (y, x) if o == 0 else (x, y)
        if u_ != 3 ** k * v_ + D:
            raise AssertionError(('relation broken', q, h, t))
    return ('open', tmax)


def check_t4():
    out = []
    for q, h in ((-3, 1), (-1, 4), (-1, 5)):
        if h == 1 and q % 8 != 5:
            raise AssertionError('class')
        c1, c2 = cycle_of(q), cycle_of(3 ** h * q - 1)
        if c1 is None or c2 is None or c1 & c2:
            raise AssertionError(('T4 cycles not disjoint', q, h))
        cert = path_certificate(q, h, 5000)
        if cert[0] != 'never':
            raise AssertionError(('T4 no certificate', q, h, cert))
        out.append((q, h, sorted(c1), sorted(c2), cert))
    return out


def check_t5(qmax, tmax):
    res = {}
    for name, h, cond in (('h=1 (q=5 mod 8)', 1, lambda q: q % 8 == 5),
                          ('h=4', 4, lambda q: True), ('h=5', 5, lambda q: True)):
        cnt = {'absorbed': 0, 'never': 0, 'open': 0}
        tmaxabs, tot = 0, 0
        for q in range(1, qmax, 2):
            if not cond(q):
                continue
            tot += 1
            if cycle_of(q) != {1, 2} or cycle_of(3 ** h * q - 1) != {1, 2}:
                raise AssertionError(('T5 orbit does not reach 1', q, h))
            kind, t = path_certificate(q, h, tmax)
            cnt[kind] += 1
            if kind == 'absorbed':
                tmaxabs = max(tmaxabs, t)
        res[name] = (tot, cnt, tmaxabs)
    return res


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def self_test():
    rows, direct = check_t1(16)
    w, u, rej = negative_controls()
    check_t3(4, (1,), 18)
    check_t4()
    r = check_t5(1 << 10, 3000)
    assert all(v[1]['absorbed'] + v[1]['never'] + v[1]['open'] == v[0] for v in r.values())
    # Every absorbed residue is an exact equality of integers along the real orbits.
    a = chain(4, (1,), 13)[0]
    hits = [q for q in range(1, 1 << 13, 2) if path_certificate(q, 4, 13)[0] == 'absorbed']
    assert len(hits) == a[12] == 8, (len(hits), a[12])
    print('self-test PASS: %d receipt rows, %d direct census rows, negative controls %d/%d '
          'differ, %d malformed inputs rejected, 8 absorbed residues replayed' % (rows, direct, w, u, rej))


def main(tmax, qmax):
    t0 = time.time()
    print('# repair_chain_identity_check.py (E107)')
    print('sha256 %s' % sha(os.path.abspath(__file__)))
    print('python %s' % sys.version.split()[0])
    rows, direct = check_t1(18)
    print('T1 PASS: chain == census on all %d receipt rows and %d direct census rows (d <= 18)'
          % (rows, direct))
    w, u, rej = negative_controls()
    print('controls PASS: offset -3 gives %d, untracked side gives %d, census 300 (class 9, d=16); '
          '%d malformed inputs rejected' % (w, u, rej))
    print('T2 chain beyond the census (count / 2^(t-p), deficit*sqrt(t)):')
    for cls, (h, pre) in CLASSES.items():
        a, un, ns, _ = chain(h, pre, tmax)
        p = len(pre)
        for t in (10, 15, 20, 25, 30, tmax):
            if t <= tmax:
                tot = a[t - 1] + un[t - 1]
                assert tot == 1 << (t - p)
                sh = a[t - 1] / tot
                print('  class %-2s h=%d t=%2d (census d=%2d) share=%.5f deficit*sqrt(t)=%.4f states=%d'
                      % (cls, h, t, t + h, sh, (1 - sh) * t ** 0.5, ns[t - 1]))
    for cls, (h, pre) in CLASSES.items():
        post, least = check_t3(h, pre, min(tmax, 26))
        print('T3 PASS class %s: post-prefix states %s; least ratio unabsorbed/floor %.3f at t=%d'
              % (cls, post, least[0], least[1]))
    for q, h, c1, c2, cert in check_t4():
        print('T4 PASS q=%d h=%d: cycle(q)=%s, cycle(3^h q-1)=%s disjoint; chain path repeats a full '
              'state at t=%d without absorption' % (q, h, c1, c2, cert[1]))
    for name, (tot, cnt, tmaxabs) in check_t5(qmax, 5000).items():
        print('T5 %s odd q < %d: %d values, all reach 1 with 3^h q - 1; absorbed %d (latest t=%d), '
              'certified never absorbed %d (%.3f), undecided by t=5000 %d'
              % (name, qmax, tot, cnt['absorbed'], tmaxabs, cnt['never'], cnt['never'] / tot, cnt['open']))
    print('wall %.1f s' % (time.time() - t0))


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--self-test', action='store_true')
    ap.add_argument('--tmax', type=int, default=33)
    ap.add_argument('--qmax', type=int, default=1 << 15)
    args = ap.parse_args()
    if args.self_test:
        self_test()
    else:
        main(args.tmax, args.qmax)
