"""Exact conditional descent with only q=5 mod 8. No convergence assumption in replay."""
from collections import Counter


def U(x):
    return (3*x+1)//2 if x&1 else x//2


def run(x,k):
    for _ in range(k):
        x=U(x)
    return x


def odd_run(n):
    assert n%4==3
    h=((n+1)&-(n+1)).bit_length()-1
    u=(n+1)>>h
    assert h>=2 and u&1
    x=3**h*u-1
    assert run(n,h)==x and x%2==0
    if x%4==0:
        m=(3*n-1)//4
        assert run(n,h+2)==run(m,h)==x//4
        return m,'lower',h
    w=2*n+1
    assert run(n,h+2)==run(w,h+3)==(3*x+2)//4
    return w,'upper',h


def rank(n):
    """Return smaller rank, number of hypothetical edges, branch label."""
    if n%2==0:
        return U(n),0,'even'
    if n%4==1:
        return run(n,2),0,'one_mod4'
    if n%3==2:
        m=(2*n-1)//3
        assert m&1 and U(m)==n
        return m,0,'inverse'
    w,kind,h=odd_run(n)
    if kind=='lower':
        return w,0,'run_lower'
    if n%3==1:
        assert w==2*n+1 and w%3==0
        return w//3,1,'run_upper_tripling'
    assert n%3==0
    if h>=3:
        return n//3,1,'multiple3_long_run'
    # n=3 mod8, h=2, terminal x=2 mod4.
    z=run(n,3)
    assert 8*z==9*n+5 and z%3==1 and z%2==1
    if z%4==1:
        return run(z,2),0,'multiple3_short_run_OE'
    w,kind,j=odd_run(z)
    if kind=='lower':
        return w,0,'multiple3_short_run_lower'
    assert w==2*z+1 and w%3==0
    return w//3,1,'multiple3_short_run_tripling'


def check(n):
    m,c,label=rank(n)
    assert 0<m<n and 32*m<=27*n+23
    if c:
        assert m%8==5 and 4*m<=3*n+3
    return label


def main():
    counts=Counter(check(n) for n in range(2,1000001))
    print('rank_checks',sum(counts.values()),dict(sorted(counts.items())))
    # Independent high-bit controls: all first odd-run lengths 2..512,
    # each terminal mod4 branch, and several mod3 values of the start.
    cases=Counter()
    for h in range(2,513):
        for u in range(1,48,2):
            n=2**h*u-1
            m,kind,j=odd_run(n)
            assert j==h
            cases[kind]+=1
            check(n)
    print('long_run_controls',dict(sorted(cases.items())))
    print('All exact checks passed. Hypothetical tripling implications are unproved.')


if __name__=='__main__':
    main()
