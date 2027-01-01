#!/usr/bin/env python3
"""E113: independent check of arXiv:1608.03600v9 Sec 6 (terminal forms, Table 5).

For shortcut map T(n)=n/2 (even), (3n+1)/2 (odd), tau(n) is the first power of 2
on the T-trajectory of n. Form = tau(n) mod 9 in {1,2,4,5,7,8}. Theorem 6.2 says
N_b, N_d, N_f are powers of 2 (exponents 2, 0, 4 mod 6), N_e has an explicit
count, and N_a holds the rest. Table 5 values are compared exactly.
"""
import sys
from collections import Counter
from fractions import Fraction

FORMS = {8: 'a', 4: 'b', 2: 'c', 1: 'd', 5: 'e', 7: 'f'}
PAPER = {  # Table 5: (N, Freq_a, Freq_c, |b|, |d|, |e|, |f|)
    10 ** 4: ('0.97390', '0.02400', 2, 3, 14, 2),
    10 ** 5: ('0.97478', '0.02490', 3, 3, 23, 3),
    10 ** 6: ('0.976082', '0.023875', 3, 4, 33, 3),
}

def tstep(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def is_pow2(n):
    return n > 0 and (n & (n - 1)) == 0

def classify(limit):
    """dict n -> (form_res, last_odd) for n <= limit; paths memoised."""
    memo, out = {1: (1, 0), 2: (2, 0), 4: (4, 0), 8: (8, 0)}, {}
    for n in range(1, limit + 1):
        if n not in memo:
            path, x = [], n
            while x not in memo:
                if is_pow2(x):
                    memo[x] = (x % 9, 0); break
                path.append(x); x = tstep(x)
            form, last = memo[x]
            while path:
                y = path.pop()
                if is_pow2(tstep(y)):
                    last = y if y % 2 else 0
                memo[y] = (form, last)
        out[n] = memo[n]
    return out

def e_formula(limit):
    """Theorem 6.2(ii) count of N_e <= limit."""
    cnt = sum(1 for j in range(40) if 2 ** (6 * j + 5) <= limit)
    j = 1
    while True:
        q = (4 ** (3 * j) - 1) // 3
        if q > limit:
            break
        x, c = limit // q, 0
        while x:
            c += 1; x //= 2
        cnt += c; j += 1
    return cnt

def self_test():
    assert tstep(3) == 5 and tstep(5) == 8 and is_pow2(8) and not is_pow2(6)
    cls = classify(10)
    assert sum(1 for n in range(1, 11) if cls[n][0] == 8) == 7
    assert cls[3] == (8, 5) and cls[1] == (1, 0) and cls[4] == (4, 0)
    assert e_formula(10 ** 6) == 33 and e_formula(10 ** 4) == 14
    assert all(((4 ** k - 1) // 3) % 3 == k % 3 for k in range(2, 15))
    print('self-test PASS: E113 termination controls (Freq_a(10)=0.7, N_e=14/33)')

def main(argv):
    if argv[:1] == ['--self-test']:
        self_test(); return 0
    limit = int(argv[0]) if argv else 10 ** 6
    cls = classify(limit)
    cnt = Counter(FORMS[cls[n][0]] for n in range(1, limit + 1) if cls[n][0] in FORMS)
    fails = sum(1 for n in range(1, limit + 1) if cls[n][0] not in FORMS)
    last = Counter(cls[n][1] for n in range(1, limit + 1) if cls[n][1])
    bad_q = [q for q in last if not is_pow2(3 * q + 1) or (3 * q + 1).bit_length() % 2 == 0]
    print(f'limit={limit} counts={dict(cnt)} non_unit_tau={fails} bad_last_odd={len(bad_q)}')
    print(f'Freq_a={cnt["a"] / limit:.6f} Freq_c={cnt["c"] / limit:.6f} '
          f'N_e_formula={e_formula(limit)} observed_e={cnt["e"]}')
    if limit in PAPER:
        pa, pc, b, d, e, f = PAPER[limit]
        ok = (Fraction(pa) == Fraction(cnt['a'], limit) and Fraction(pc) == Fraction(cnt['c'], limit)
              and (b, d, e, f) == (cnt['b'], cnt['d'], cnt['e'], cnt['f']))
        print(f'paper_table5=({pa},{pc},{b},{d},{e},{f}) exact_match={ok}')
        assert ok
    for qk in (5, 85, 341):
        print(f'last_odd q={qk} share={last[qk] / limit:.6f}')
    assert fails == 0 and not bad_q
    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
