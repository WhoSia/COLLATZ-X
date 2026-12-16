"""Exact finite controls for first-return cylinder renewal; no asymptotic inference."""
from hashlib import sha256
from pathlib import Path
from fractions import Fraction
from importlib.util import spec_from_file_location, module_from_spec

spec=spec_from_file_location('words',Path(__file__).with_name('four_arm_return_words.py'))
words=module_from_spec(spec)
spec.loader.exec_module(words)

M=(1,5,7,35)


def first(q, horizon):
    x=[m*q for m in M]; c=[0]*4
    for t in range(1,horizon+1):
        for j in range(4):
            p=x[j]&1; c[j]+=p; x[j]=(3*x[j]+1)//2 if p else x[j]//2
        if x[0]&1 and all(c[j]==c[0] and x[j]==M[j]*x[0] for j in range(1,4)):
            return t,c[0],x[0]
    return None


def run():
    cells=[(q,t) for t,qs in words.enumerate_first(18).items() for q in sorted(qs)]
    assert len(cells)==12
    for q,t in cells:
        assert first(q,t)[0]==t
        for v in (1,2,17,101):
            r,k,y=first(q+v*2**(t+1),t)
            assert r==t and y==first(q,t)[2]+v*2*3**k
    joins=0
    for q,t in cells:
        _,k,y=first(q,t)
        for b,s in cells:
            j=((b-y)//2 * pow(3**k,-1,2**s)) % 2**s
            n=q+j*2**(t+1)
            assert first(n,t)==(t,k,y+j*2*3**k)
            z=first(n,t)[2]
            assert z%2**(s+1)==b and first(z,s)[0]==s
            joins+=1
    # A positive-mass all-valuation-one cylinder rules out <=R odd returns.
    for R in range(1,101):
        q=2**(R+1)-1
        assert first(q,R) is None
        x=q
        for _ in range(R):
            z=3*x+1; assert z%4==2; x=z//2
    # Bound low-odd-count event by (2^(1/4)*3/4)^h under odd Haar.
    assert 2*3**4<4**4
    for h in range(4,21):
        from math import comb
        p=Fraction(sum(comb(h-1,k) for k in range(h//4)),2**(h-1))
        assert p**4<=Fraction(2*3**4,4**4)**h
    # All-clock single-carry upper certificate.
    assert 2*841**4>1000**4 and 2**27*154**10>1000**10
    print(f'first-return cells={len(cells)}; shifted cylinders={len(cells)*4}; composed returns={joins}')
    print('100 all-one obstruction controls; 17 low-count bounds; 2 exact upper-weight inequalities')
    print('PASS: finite controls, not a proof of infinite nonreturn mass')
    print('SHA256:',sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    run()
