"""Exact affine residue-class descent sieve; standard library only."""
from math import gcd
import argparse


def sieve(depth):
    if not 1 <= depth <= 10:
        raise ValueError('depth must be 1..10 (memory grows as 6**depth)')
    M = 6**depth
    forward, both = bytearray(M), bytearray(M)
    layer = [(0, 1, 0, 1, 'start')]
    for d in range(1, depth+1):
        nxt = []
        for r,m,q,p,last in layer:
            # Input r+m*t; current endpoint q+p*t.
            moves = []
            if last not in ('E','O'):
                moves += [(2,0,1,0,2,'f0'),(2,1,3,1,2,'f1')]
            if last != 'f0':
                moves.append((1,0,2,0,1,'E'))
            if last != 'f1':
                moves.append((3,2,2,-1,3,'O'))
            for mod,c,A,B,C,L in moves:
                g = gcd(p,mod)
                if (c-q)%g:
                    continue
                m1=mod//g
                t0=0 if m1==1 else ((c-q)//g*pow(p//g,-1,m1))%m1
                R,K=r+m*t0,m*m1
                u,v=A*(q+p*t0)+B,A*p*m1
                assert u%C==v%C==M%K==0
                Q,P=u//C,v//C
                nxt.append((R,K,Q,P,L))
                # Certify affine tail starting at n=R+M.
                if P<=K and 0<Q+P*(M//K)<R+M:
                    size=(M-1-R)//K+1
                    both[R::K]=b'\x01'*size
                    if L in ('f0','f1'):
                        forward[R::K]=b'\x01'*size
        layer=nxt
        scale=6**d
        factor=M//scale
        F,B=sum(forward),sum(both)
        assert F%factor==B%factor==0
        yield d,scale,F//factor,B//factor,len(layer)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--depth',type=int,default=9)
    for row in sieve(parser.parse_args().depth):
        print(*row,sep=',')
