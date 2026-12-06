from collections import Counter


def vp(n, p):
    assert n > 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def U(n):
    return (3*n+1)//2 if n & 1 else n//2


def it(n, k):
    for _ in range(k):
        n = U(n)
    return n


def rank(z):
    a = vp(z, 2)
    h = a+3
    u = z >> a
    x = 3**h*u-1
    b = vp(x, 2)
    if b == 1:
        r = 8*z-1
    elif z % 27 == 8:
        r = (32*z-13)//9
    else:
        r = 4*z-1
    return a, h, x, b, r


def check(z):
    a, h, x, b, r = rank(z)
    assert U(8*z-1) == 12*z-1
    assert it(8*z-1, h) == x
    assert 8*r >= 27*z
    if b >= 2:
        assert it(4*z-1, h+1) == x//4
        assert it(8*z-1, h+2) == x//4
        if z % 27 == 8:
            assert it(r, 3) == 4*z-1
    v = x >> b
    c = vp(v+1, 3)
    p = v
    for _ in range(c):
        old = p
        p = (2*p-1)//3
        assert p > 0 and p % 2 and U(p) == old
    assert p+1 == 2**c*(v+1)//3**c
    if p >= r:
        assert b <= h
        assert c == (0 if b % 2 else 1+vp(b, 3))
        assert 2**(b+a)*3**c < 8*3**a*2**c
    return b >= 2, z % 27 == 8 and b >= 2, p < r


if __name__ == '__main__':
    C = Counter()
    N = 0
    for z in range(2, 300001, 3):
        A, B, D = check(z)
        N += 1
        C.update({'b_ge_2': A, 'special_rank': B, 'p_lt_rank': D})
    M = 0
    for a in range(513):
        for u in range(1, 96, 2):
            z = (1 << a)*u
            if z % 3 == 2:
                check(z)
                M += 1
    print('ordinary', N, dict(C), 'long controls', M)
    for a in range(13):
        vals = []
        for b in range(1, a+4):
            c = 0 if b % 2 else 1+vp(b, 3)
            if 2**(b+a)*3**c < 8*3**a*2**c:
                vals.append(b)
        print(a, vals)
