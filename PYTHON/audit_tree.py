"""Exact E48 re-audit; separate coefficient, maximality and geodesic flags."""
from fractions import Fraction
import argparse

def audit(depth):
    rows=[(0,0,True)]
    previous={(0,0)}
    worst=first_worst=Fraction(0)
    print('k,all_maximal,maximal_geodesic,begin11,coefficient,coefficient_joint,crt9,denominator,largest_descent_threshold,first_failure_threshold',flush=True)
    for k in range(1,depth+1):
        P=[3**s for s in range(k+1)]; two=1<<k
        nxt=[]
        for s,B,live in rows:
            for bit in (0,1):
                t=s+bit; C=3*B+(two>>1) if bit else B; den=two-P[t]
                if live and den>0 and C*first_worst.denominator>den*first_worst.numerator:
                    first_worst=Fraction(C,den)
                nxt.append((t,C,live and den<0))
        rows=nxt
        maxima={}
        for s,B,live in rows:
            key=(s,B%P[s]); maxima[key]=max(B,maxima.get(key,-1))
            if P[s]<two:
                den=two-P[s]
                if B*worst.denominator>den*worst.numerator:worst=Fraction(B,den)
        a=b=c=d=e=0
        for i,(s,B,live) in enumerate(rows):
            d+=live
            if B!=maxima[s,B%P[s]]:continue
            a+=1
            if (s,B%P[s]) in previous:continue
            b+=1
            c+=k>=2 and i>>(k-2)==3
            e+=live
        print(k,a,b,c,d,e,5*e,9*two,str(worst),str(first_worst),sep=',',flush=True)
        previous={(s,(2*B)%P[s]) for s,B,_ in rows}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--depth',type=int,default=20);audit(p.parse_args().depth)
