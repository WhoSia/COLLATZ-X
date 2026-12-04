"""Exact diagnostics for a restricted directed-tripling induction.
A C edge is a hypothetical implication, NOT an ordinary Collatz step.
"""
def U(x):
    return (3*x+1)//2 if x%2 else x//2


def reduce(n):
    if n%2==0:return n//2,'E'
    if n%4==1:return (3*n+1)//4,'OE'
    if n%3==2:return (2*n-1)//3,'I'
    if n%3==0:return n//3,'C'
    if n%9==4:return (8*n-5)//9,'DII'
    if n%9==7:return (4*n-1)//9,'DIC'
    return (8*n+1)//9,'ODDIIC'


def replay(n,word):
    x=n
    for c in word:
        if c=='E':assert x%2==0; x//=2
        elif c=='O':assert x%2==1; x=U(x)
        elif c=='D':x*=2
        elif c=='I':
            assert x%3==2
            y=(2*x-1)//3
            assert y%2 and U(y)==x
            x=y
        elif c=='C':
            assert x%3==0
            x//=3
            assert x%4==1 or x%16==3
        else:raise AssertionError(c)
        assert x>0
    return x


def source_reduction(q):
    if q%4==1:return (3*q+1)//4,2
    assert q%16==3
    return (9*q+5)//16,4


def main():
    from collections import Counter
    counts=Counter(); tripling=0
    for n in range(2,200001):
        m,w=reduce(n)
        assert 0<m<n and replay(n,w)==m
        assert w.count('C')<=1
        counts[w]+=1
        if 'C' in w:
            tripling+=1
            q=m; y,k=source_reduction(q)
            z=q
            for _ in range(k):z=U(z)
            assert z==y and y<n
            # Exact relation to the original source by ordinary steps.
            if q%4==1:assert U(3*q)==6*y-1 and y%3==1
            else:assert U(U(3*q))==4*y-1 and U(4*y-1)==6*y-1 and y%9==2
            assert 3*y<=2*n+1
    # Negative controls: two disjoint full negative orbits, therefore disjoint
    # modulo 2^8 since their entire values lie in (-256,0).
    def neg_orbit(n):
        out=set()
        while n not in out:out.add(n);n=U(n)
        return out
    controls=0
    for a in (-3,-13):
        l=neg_orbit(a);r=neg_orbit(3*a)
        assert all(-256<x<0 for x in l|r) and l.isdisjoint(r)
        for D in range(10,129):
            q=2**D+a; x=q; y=3*q
            assert q%4==1 or q%16==3
            for k in range(D-7):
                assert x%256 in {z%256 for z in l}
                assert y%256 in {z%256 for z in r}
                x=U(x);y=U(y)
            controls+=1
    # Known-convergent source arms with Mersenne targets and forced high joins.
    high=[0,0]
    for h in range(3,257):
        for typ in (0,1):
            if typ==0 and h%2==0:q=(2**h-1)//3; delay=0
            elif typ==1 and h%6==3:q=(2**(h+2)-5)//9; delay=2
            else:continue
            assert q%4==1 if typ==0 else q%16==3
            source=set();x=q
            while x!=1:
                assert x not in source; source.add(x); x=U(x)
            source.update((1,2))
            y=3*q
            for _ in range(delay):
                assert y not in source; y=U(y)
            assert y==2**h-1
            for j in range(h):
                assert y not in source and y%2==1
                assert y+1==3**j*2**(h-j)
                y=U(y)
            assert y==3**h-1 and y not in source and y>max(source)
            high[typ]+=1
    print('forced_high_join_controls',high)
    print('ranks',sum(counts.values()),'routes',dict(sorted(counts.items())))
    print('conditional_tripling_edges',tripling,'negative_shadow_pairs',controls)
    print('All checks passed. No universal tripling implication established.')

if __name__=='__main__':main()
