"""Exact diagnostics for normalized equal-clock block numerator bounds."""
from itertools import product
from math import gcd
from functools import reduce


def affine(w):
    A=B=0
    for a in w:
        B=3*B+2**A
        A+=a
    return A,B


def homogeneous(P,Q,digits):
    out=0
    for i,d in enumerate(digits):
        out=Q*out+P**i*d
    return out


def verify(P,Q,bs):
    m=len(bs); D=P**m-Q**m; S=D//(P-Q)
    B=homogeneous(P,Q,bs)
    q=D//gcd(B,D)
    nums=[]; z=B//gcd(B,D); first=z
    for b in bs:
        nums.append(z)
        assert (Q*z+q*b)%P==0
        z=(Q*z+q*b)//P
    assert z==first and all(n>0 for n in nums)
    lo=min(bs); g=reduce(gcd,(b-lo for b in bs)); assert g>0
    digits=[(b-lo)//g for b in bs]; K=max(digits)
    h=gcd(g,S); W=gcd(q*g,S)
    C=homogeneous(P,Q,digits)
    assert B==lo*S+g*C and (W*C)%S==0
    t=W*C//S
    assert 0<t<W*K
    es=[W*d-t for d in digits]
    assert homogeneous(P,Q,es)==0
    assert W*K>P
    if len(set(bs))==2:
        assert W>=P+Q
    # Exact carry decomposition of the centered numerator.
    carry=0
    for i,e in enumerate(es[:-1]):
        assert (Q*carry-e)%P==0
        carry=(Q*carry-e)//P
    assert es[-1]==Q*carry
    assert (P-Q)*(max(nums)-min(nums))<=q*(max(bs)-lo)
    g0=g//gcd(g,D//q)
    assert all((n-nums[0])%g0==0 for n in nums)
    distinct=len(set(nums))
    assert (distinct-1)*g0*(P-Q)<=q*(max(bs)-lo)
    return q, h, K, distinct, W


def main():
    clocks=cases=integer=improved=0; best=None
    for r in range(2,5):
        groups={}
        for w in product(range(1,5),repeat=r):
            A,B=affine(w)
            if 2**A>3**r:groups.setdefault(A,[]).append(B)
        for A,vals in groups.items():
            if len(vals)<2:continue
            P,Q=2**A,3**r; clocks+=1
            # Complete binary pairs and short ternary alphabets, deterministic cap.
            from itertools import combinations
            alphabets=list(combinations(vals,2))+list(combinations(vals[:min(7,len(vals))],3))
            for alphabet in alphabets:
                for m in (2,3,4):
                    for bs in product(alphabet,repeat=m):
                        if len(set(bs))<2:continue
                        q,h,K,k,W=verify(P,Q,bs)
                        cases+=1;integer+=q==1
                        improved+=W*K<q*(max(bs)-min(bs))
                        ratio= W*K/P
                        if best is None or ratio<best[0]:best=(ratio,P,Q,bs,q,h,K,W)
    print('clocks=',clocks,'mixed_words=',cases,'integer_words=',integer,'normalized_improves_raw=',improved)
    print('smallest observed ratio (display only)=',best)
    # Equal-cost words differing by an adjacent swap. Large suffix makes raw span exceed P.
    w=(20,1,2)+(1,)*10; u=(20,2,1)+(1,)*10
    A,B=affine(w); A2,B2=affine(u); P,Q=2**A,3**len(w)
    assert A==A2 and P>Q and abs(B-B2)>P
    assert abs(B-B2)==2**21*3**10
    for m in range(2,9):
        for b in product((B,B2),repeat=m):
            if len(set(b))<2:continue
            q,h,K,_,W=verify(P,Q,b)
            assert h==K==1 and q>=P+Q and W>=P+Q
    print(f'large_raw_span_control: P={P} Q={Q} delta={abs(B-B2)}; normalized_K=1; all 494 mixed words pass')
    print('All exact assertions passed.')


if __name__=='__main__':main()
