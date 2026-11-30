"""E54-E56: exact ladder-word and common-target diagnostics."""
from fractions import Fraction
from collections import Counter
from itertools import groupby


def words(r):
    A=(3**r).bit_length()-1
    def rec(w,total):
        j=len(w)
        if j==r:
            if total==A: yield w
            return
        for a in range(1,A-total-(r-j-1)+1):
            new=total+a
            if j+1<r and 2**new<=3**(j+1):continue
            if j+1==r and 2**new>=3**r:continue
            yield from rec(w+(a,),new)
    yield from rec((),0)


def affine(w):
    A=B=0
    for a in w:B=3*B+2**A;A+=a
    return A,B


def step(n):
    z=3*n+1;a=(z&-z).bit_length()-1
    return z>>a,a


def odd_valuation(x):
    v=3*x+1
    assert v and v.denominator%2
    z=abs(v.numerator); a=(z&-z).bit_length()-1
    return v/2**a,a


def valuation(x,p):
    assert x and x.denominator%p
    z=abs(x.numerator);h=0
    while z%p==0:z//=p;h+=1
    return h


def audit(max_r=14):
    seen={}; total=0
    print('r,eligible,words')
    for r in range(1,max_r+1):
        A=(3**r).bit_length()-1
        eligible=2*3**r<=3*2**A
        count=0
        for w in words(r):
            a,B=affine(w);assert a==A and w[-1]==1
            assert 2*3**r<=3*2**a
            q=Fraction(B,2**a-3**r)
            assert q<0 and q.denominator%6 in (1,5)
            assert abs(q)>r or r==1
            y=q
            for b in w:y,c=odd_valuation(y);assert c==b
            assert y==q
            assert q not in seen,(q,w,seen[q]);seen[q]=w
            count+=1
        assert bool(count)==eligible
        total+=count
        print(r,int(eligible),count,sep=',')
    print('ladder words, distinct rational fixed points:',total,len(seen))


def records(limit=10001,depth=60):
    stats=Counter(); max_gap=0
    for n in range(3,limit+1,2):
        y=n;A=0;best_num=best_den=1;last_y=n;last_s=0;w=[];prev_word=None;run=0;run_start=n
        for s in range(1,depth+1):
            y,a=step(y);A+=a;w.append(a)
            if 3**s*best_den>2**A*best_num:
                r=s-last_s; aa,B=affine(w);d=3**r-2**aa
                assert d>0 and 2*3**r<=3*2**aa
                assert aa==(3**r).bit_length()-1
                assert 2**aa*y==3**r*last_y+B
                assert 3*(y-last_y)>r
                q=Fraction(-B,d)
                assert q<0 and abs(q)>=r
                assert valuation(y-q,3)==r+valuation(last_y-q,3)
                if tuple(w)==prev_word:run+=1
                else:run=1;run_start=last_y
                assert ((d*run_start+B) % (2**(aa*run)))==0
                assert 2**(aa*run)<=d*run_start+B
                if run>1:stats['repeated_record_blocks']+=1
                stats['record_blocks']+=1;max_gap=max(max_gap,r)
                prev_word=tuple(w);w=[];last_y=y;last_s=s;best_num=3**s;best_den=2**A
            if y==1:break
    print(dict(stats),'max gap:',max_gap)


def mixed(blocks=128):
    # Separate positive real/3-adic coordinate and a 2-adic coordinate.
    N=9*2**20+3
    y=Fraction(N);last_res=[];word=[];s=0;A=0
    for i in range(blocks):
        w=(1,) if i.bit_count()%2==0 else (2,1)
        word.extend(w)
        prev=y
        for a in w:
            y=(3*y+1)/2**a;s+=1;A+=a
            assert y>=N
            if s<=42:
                P=y*2**A/(N*3**s)
                assert P**6<=Fraction(N-2+2*s,N-2)
        assert y>prev and y.denominator%3
        r=y.numerator*pow(y.denominator,-1,9)%9
        if i:assert r==(8 if w==(1,) else 2)
        last_res.append(r)
    # The sum of reciprocal inputs is <=21/N over the infinite model.
    # log P <=7/N <= (1/6)*log(1+84/(N-2)) for N>=82.
    assert N>=82
    # 2-adic coordinate: unique odd residue with prescribed exponents, including terminal oddness.
    A,B=affine(word);mod=2**(A+1)
    x=(2**A-B)*pow(3**len(word),-1,mod)%mod
    assert x!=N%mod
    z=x
    for a in word:z,c=step(z);assert c==a
    print('mixed model blocks:',blocks,'odd steps:',len(word),'record residues mod9:',dict(Counter(last_res[1:])))
    print('first 16 record residues:',last_res[:16])
    print('mixed correction bound: exact first 42 steps; analytic tail bound; 2-adic prefix replay passed')

if __name__=='__main__':
    audit();records();mixed()
