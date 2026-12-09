"""Finite exact control for 108v1 and the nonperiodic-anchor extension.
No unbounded-depth optimum is inferred from these samples.
"""
from fractions import Fraction as F
from math import gcd
import json


def capped_words(root, q, d, sign):
    # sign=+1: inverse numerator of the negative map (2^e x+q)/3.
    # sign=-1 and q=1: actual positive inverse (2^e x-1)/3.
    cap=(2*3**d-1).bit_length()-1
    def walk(x,s,w):
        left=d-len(w)
        if not left:
            yield w,F(2**s,3**d),x
            return
        for e in range(1,cap-s-left+2):
            a=(x<<e)+sign*q
            if a>0 and a%3==0:
                v=a//3
                assert v%2
                yield from walk(v,s+e,w+(e,))
    yield from walk(root,0,())


def forward(x,q):
    a=3*x-q
    if a<=0:return None
    return a//(a&-a)


def nonperiodic(p,q):
    seen=set();x=p
    for _ in range(100):
        if x is None:return True
        if x in seen:return x!=p
        seen.add(x);x=forward(x,q)
    return False


def audit():
    controls=[];count=0;lifts=0
    for p,q in [(13,1),(19,1),(3,1),(7,5),(11,5),(5,7),(7,11)]:
        assert gcd(p,q)==gcd(q,6)==1 and nonperiodic(p,q)
        table=[]
        for R in range(1,13):
            if 3**R<2*p or 2**R<2*q:continue
            neg={w:(b,u) for d in range(R+1) for w,b,u in capped_words(p,q,d,1)}
            # Every negative endpoint is unique at a nonperiodic root.
            assert len(neg)==len({u for b,u in neg.values()})
            for w,(b,u) in neg.items():
                x=u
                for _ in w:x=forward(x,q)
                assert x==p
                # telescoping product
                x=u;P=F(1)
                for _ in w:
                    P*=F(3*x-q,3*x);x=forward(x,q)
                assert b==F(u,p)*P
            z=next(z for z in range(1,2*q+1,2) if (2*3**R*z-p)%q==0)
            for z in (z,z+2*q):
                X=F(2*3**R*z,q);x=X-F(p,q)
                assert x.denominator==1 and x>0 and x%2
                pos={w:(b,u) for d in range(R+1) for w,b,u in capped_words(int(x),1,d,-1)}
                assert pos.keys()==neg.keys()
                for w,(b,u) in neg.items():
                    assert pos[w]==(b,b*X-F(u,q))
                    assert pos[w][1]>=b*X/2
                a=min((b,-u) for b,u in neg.values());m=min(v for b,v in pos.values())
                table.append((R,z,str(a[0]),-a[1],m,len(neg)))
                count+=len(pos);lifts+=1
        controls.append(dict(p=p,q=q,last=table[-2:],first=table[:2]))
    return dict(lifts=lifts,word_comparisons=count,controls=controls)

if __name__=='__main__':print(json.dumps(audit(),indent=2))
