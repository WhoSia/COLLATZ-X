"""Exact diagnostics for the amplitude-minimum and mixed-shadow finite-band lemmas."""
from fractions import Fraction as F
from collections import Counter


def U(n):
    return (3*n+1)//2 if n%2 else n//2


def max_prefix(R):
    """Max p with 2**p/3**j <= R on any actual U-orbit m in [0,R-1].
    Terminates here because all tested m reach 0 or 1; stop proof uses 1->2->1.
    """
    best=0
    for m in range(R):
        x=m; p=j=0; visited=set()
        while x not in (0,1):
            assert x not in visited
            visited.add(x)
            if 2**p<=R*3**j: best=max(best,p)
            j+=x%2; x=U(x); p+=1
        while True:
            if 2**p<=R*3**j: best=max(best,p)
            if x in (0,1) and 2*2**p>3*R*3**j:break
            j+=x%2; x=U(x); p+=1
    return best


def inverse(y):
    yield 2*y,0
    z=(2*y-1)/3
    if z.denominator%3:yield z,1


def audit():
    windows=(2,3,4,8,16,32)
    caps={R:max_prefix(R) for R in windows}
    print('R,max_actual_prefix_p')
    for R,p in caps.items():print(R,p,sep=',')
    hits=Counter(); pairs={R:set() for R in windows}; nodes=0
    for s in range(1,10):
        y=F(3,2)**s-1
        layer={(y,0)}
        for l in range(s+10):
            for m,t in layer:
                nodes+=1
                rho=F(3)**(s-t)*F(2)**(l-s)
                assert m+1<=rho
                if l>=s:assert m.denominator==1 and m>=0
                for R in windows:
                    if rho>R:continue
                    hits[R]+=1;pairs[R].add((l-s,t-s))
                    if l<s:
                        assert F(3,2)**(s-l)<=rho
                    else:
                        assert 0<=m<=R-1
                        p=l-s
                        assert p<=caps[R]
                        z=int(m);j=0
                        for _ in range(p):j+=z%2;z=U(z)
                        assert t-s<=j
                        assert F(2**p,3**j)<=rho
            layer={(z,t+b) for m,t in layer for z,b in inverse(m)}
    print('visited distinct layer states:',nodes)
    for R in windows:print('R, hits, distinct offset pairs:',R,hits[R],len(pairs[R]))

if __name__=='__main__':audit()
