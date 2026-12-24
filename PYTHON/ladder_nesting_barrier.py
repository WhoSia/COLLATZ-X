"""Exact construction for the one-orbit ladder barrier (RESEARCH/OCCUPATION_PER_ORBIT_REDUCTION.md).

Multiplicative model: one infinite parity word W, sizes y * 3^a / 2^j (a odd steps among the
first j).  For prefix length t the word is the concatenation, over every prefix pi of length t
whose walk never goes below its start (3^a >= 2^j for all j <= t), of a block pi + sigma, where
sigma keeps the walk at or above the block start and ends with ratio in (1, 1 + 1/N].  An
all-odd tail follows.  Every block start is a forward record (the future never goes below it),
the N block starts have pairwise distinct t-bit prefixes, and their sizes lie in [y, e*y).
All comparisons are exact integer inequalities.  Run without -O:
    python3 -I PYTHON/ladder_nesting_barrier.py --self-test
    python3 -I PYTHON/ladder_nesting_barrier.py T        (T <= 16)
"""
import sys
if not __debug__:
    raise RuntimeError("assertions required")


def nondescending(t):
    out = []

    def rec(w, a):
        j = len(w)
        if j == t:
            out.append(tuple(w))
            return
        for b in (0, 1):
            if 3 ** (a + b) >= 2 ** (j + 1):
                rec(w + [b], a + b)
    rec([], 0)
    return out


def suffix(a_pi, t, n):
    """Counts and an arrangement of a suffix after a prefix with a_pi odd steps of length t.
    Total ratio 3^A / 2^L must lie in (1, 1+1/n]; partial ratios of the whole block >= 1."""
    L = t + 1
    while True:
        A = 0
        while 3 ** A <= 2 ** L:
            A += 1
        # 3^A > 2^L >= 3^(A-1)
        if n * 3 ** A <= (n + 1) * 2 ** L and A >= a_pi and L - t >= A - a_pi:
            break
        L += 1
    odd, ln = A - a_pi, L - t
    seq = [1] * odd + [0] * (ln - odd)
    # rotate so the suffix ends at its global minimum (first occurrence of the minimum prefix)
    # height after j suffix steps compared as 3^o / 2^j; minimum over j = 0..ln
    best, bo, bj = 0, 0, 0
    o = 0
    for j in range(1, ln + 1):
        o += seq[j - 1]
        if 3 ** o * 2 ** bj < 3 ** bo * 2 ** j:  # strictly smaller
            best, bo, bj = j, o, j
    rot = seq[best:] + seq[:best]
    return rot


def build(t):
    P = nondescending(t)
    n = len(P)
    word, starts = [], []
    for pi in P:
        starts.append(len(word))
        word += list(pi)
        word += suffix(sum(pi), t, n)
    return P, n, word, starts


def check(t, word, starts, P, n):
    # exact prefix sums: o[j] = odd steps among the first j letters
    o = [0]
    for b in word:
        o.append(o[-1] + b)
    ends = starts[1:] + [len(word)]
    for s, e in zip(starts, ends):
        for j in range(s + 1, e + 1):
            # ratio relative to block start >= 1
            assert 3 ** (o[j] - o[s]) >= 2 ** (j - s), ("block dips", s, j)
        # end ratio in (1, 1 + 1/n]
        A, L = o[e] - o[s], e - s
        assert 3 ** A > 2 ** L and n * 3 ** A <= (n + 1) * 2 ** L
    # block starts are increasing; total ratio below (1+1/n)^n < e
    A, L = o[len(word)] - o[0], len(word)
    assert 3 ** A * n ** n < (n + 1) ** n * 2 ** L * 1  # (1+1/n)^n bound, exact
    assert (n + 1) ** n < 3 * n ** n  # (1+1/n)^n < e < 3
    prefixes = {tuple(word[s:s + t]) for s in starts}
    assert len(prefixes) == n and prefixes == set(P)
    return len(word)


def self_test():
    P, n, word, starts = build(8)
    check(8, word, starts, P, n)
    assert n == len(nondescending(8)) and n > 1
    # negative control: dropping the suffixes breaks the end-ratio condition
    bad = []
    bs = []
    for pi in P:
        bs.append(len(bad))
        bad += list(pi)
    try:
        check(8, bad, bs, P, n)
    except AssertionError:
        pass
    else:
        raise AssertionError("missing suffixes accepted")
    # negative control: a corrupted letter in a block must be caught
    w2 = list(word)
    w2[starts[3] + 8] ^= 1
    try:
        check(8, w2, starts, P, n)
    except AssertionError:
        pass
    else:
        raise AssertionError("corrupted word accepted")
    print("ladder barrier self-test passed")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        self_test()
        raise SystemExit
    try:
        t = int(sys.argv[1])
        assert 2 <= t <= 16
    except (IndexError, ValueError, AssertionError):
        print(__doc__, file=sys.stderr)
        raise SystemExit(2)
    P, n, word, starts = build(t)
    length = check(t, word, starts, P, n)
    import math
    print(f"t={t} forward_records={n} log2(N)/t={math.log2(n)/t:.4f} word_length={length}")
