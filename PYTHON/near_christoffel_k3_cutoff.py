"""k=3 (and k<=6) near-Christoffel cutoff: exact range + LMN tail (stdlib).

Program target: exclude k=3 transposition words for ALL n without Ellison (1971). Learner sentence: none.
Frozen before running: part A tests, for n in 2..NA and k in 1..8, whether
  D = 2^n - 3^u  >  27 s 2^s,  s = floor(2kn/(2k+1)) + 3,  u = floor(n log_3 2) = largest u with 3^u < 2^n
(Corollary B steps 4 and 6; the worst admissible u is u_max or u_max-1, because D jumps by a
factor >= 2/3 2^n at u_max-1).  With d = frac(n log_3 2) (so 3^u/2^n = 3^-d), D >= 2^n (2/3) d (concavity of 1-3^-d).
d is fixed-point (P bits, error n 2^-P); ambiguous rows are BAD.
Part B: tail n > NA from LMN 1995 Cor. 2 as quoted in arXiv 2611.29740 Thm B.8 (original NOT held,
[UNVERIFIED]): log|L| >= -24.34 M^2 h1 h2, h1 = 1, h2 = ln 3, D = 1,
M = max(ln b' + 0.14, 21, 1/2), b' = n/ln 3 + u <= 1.5413 n.  Needs
  log2|L| + (n - s) - log2(27 e s) > 0   (D >= 2^n |L|/e for |L| <= 1).
Decision rule: k is CUT for n > max BAD n when part B holds at NA with positive derivative; BAD n
go to the exhaustive Rust check (not here). Negative control: selfcheck().
"""
import os, sys
from decimal import Decimal, getcontext
from math import e, gcd, log, log2

NA = int(sys.argv[1]) if len(sys.argv) > 1 else 300000
P = int(os.environ.get('NCP', 64 * 1024))
getcontext().prec = int(P * 0.30103) + 60
L = int(Decimal(2).ln() / Decimal(3).ln() * (1 << P))      # floor(2^P log_3 2), error < 2^-P*few
MASK = (1 << P) - 1

def part_a(ks, na):
    bad = {k: [] for k in ks}
    for n in range(2, na + 1):
        x = n * L
        u, fn = x >> P, x & MASK
        for k in ks:
            s = (2 * k * n) // (2 * k + 1) + 3
            if n <= s:
                bad[k].append((n, u)); continue
            rhs = ((81 * s) << P) >> (n - s + 1)
            ok_max = (fn - n - 2) > rhs + 1                # certified D(u_max) > 27 s 2^s
            ok_jump = (2 ** (n - s)) * 2 > 81 * s          # D(u_max-1) >= 2/3 2^n > 27 s 2^s
            if not (ok_max or (gcd(u, n) != 1 and ok_jump)):
                bad[k].append((n, u))
    return bad

def lmn_ok(n, k):
    s = (2 * k * n) // (2 * k + 1) + 3
    m = max(log(1.5413 * n) + 0.14, 21.0, 0.5)
    return -24.34 * m * m * log(3) / log(2) + (n - s) - log2(27 * e * s) > 0

def lmn_deriv_positive(n, k):
    m = log(1.5413 * n) + 0.14
    d = 1 / (2 * k + 1) - 1 / (n * log(2)) - 2 * 24.34 * m * log(3) / (log(2) * n)
    return d > 0

def exact_bad(k, na, bump=0):
    """Big-integer oracle for part A (no fixed point): same decision rule, exact 3^u and 2^n."""
    bad = []
    for n in range(2, na + 1):
        s = (2 * k * n) // (2 * k + 1) + 3
        u = 0
        while 3 ** (u + 1) < 2 ** n: u += 1
        ok_max = n > s and 2 ** n - 3 ** u > 27 * s * 2 ** (s + bump)
        ok_jump = n > s and 2 ** n - 3 ** (u - 1) > 27 * s * 2 ** (s + bump)
        if not (ok_max or (gcd(u, n) != 1 and ok_jump)): bad.append((n, u))
    return bad

def selfcheck(na=500):
    fast = part_a(range(1, 9), na)
    for k in range(1, 9):
        ex = exact_bad(k, na)
        assert set(ex) <= set(fast[k]), k              # fixed point is conservative (BAD superset)
        extra = len(set(fast[k]) - set(ex))
        assert extra <= 12, (k, extra)
    assert len(exact_bad(3, na, bump=30)) > len(exact_bad(3, na))   # negative control: wrong rule differs
    print(f"SELFCHECK PASS na={na} (exact BAD subset of fixed-point BAD for k=1..8; mutant differs)")

def rhin_ok(n, k): return (2 * k + 1) * (14.3 * log2(n) + 17.04) < n        # premise R, doc Cor. B'

def ellison_ok(n, k):
    s = (2 * k * n) // (2 * k + 1) + 3
    return n >= 28 and n * (1 - 1 / (10 * log(2))) - s - log2(27 * s) > 0

def last_fail(ok, k, top=600000):
    return max((n for n in range(30, top) if not ok(n, k)), default=0)

def lmn_margin(n, k):
    s = (2 * k * n) // (2 * k + 1) + 3
    m = max(log(1.5413 * n) + 0.14, 21.0, 0.5)
    return -24.34 * m * m * log(3) / log(2) + (n - s) - log2(27 * e * s)

if __name__ == "__main__":
    selfcheck()
    print(f"NA={NA} P={P} Lbits={L.bit_length()}")
    ks = range(1, 9)
    allbad = part_a(ks, NA)
    for k in ks:
        bad = allbad[k]
        tail = lmn_ok(NA + 1, k) and lmn_deriv_positive(NA + 1, k)
        print(f"k={k} bad_n={len(bad)} max_bad={max((b[0] for b in bad), default=0)} "
              f"bad_above_100={[b[0] for b in bad if b[0] > 100]} lmn_tail_from_NA={tail}")
    for k in range(1, 7):
        print(f"THRESH k={k} last_failing_n: ellison={last_fail(ellison_ok, k)} rhin_R={last_fail(rhin_ok, k)} "
              f"lmn={last_fail(lmn_ok, k)} lmn_margin_bits_at_NA+1={lmn_margin(NA + 1, k):.0f}")
