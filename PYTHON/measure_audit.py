"""Compare reverse-ballot words, Haar, and Syracuse endpoint law; independent recurrence."""
from fractions import Fraction

def syrac(prev,t,exact=False):
    M=3**t; L=2*M//3
    units=[pow(2,j,M) for j in range(L)]
    idx={u:j for j,u in enumerate(units)}
    zero=Fraction(0) if exact else 0.0
    p=[zero]*L
    for x,v in enumerate(prev):p[idx[3*x+1]]+=v
    if exact:
        v=sum(p[a%L]*Fraction(1,2**a) for a in range(1,L+1))/(1-Fraction(1,2**L))
    else:
        v=sum(p[a%L]*2.0**(-a) for a in range(1,L+1))/(1-2.0**(-L))
    out=[zero]*M;out[1]=v
    for j in range(L-1,0,-1):
        v=(v+p[(j+1)%L])/2
        out[units[j]]=v
    assert abs(sum(out)-1)<1e-12
    return out

def run(depth=8):
    e=syrac([Fraction(1)],1,True);e=syrac(e,2,True)
    assert e==[Fraction(x,63) for x in (0,8,16,0,11,4,0,2,22)]
    prev=[1.0]; words=[(0,0)]
    print('t,residues,haar_full,haar_units,syrac_mass,ballot_word_probability')
    for t in range(1,depth+1):
        M=3**t;prev=syrac(prev,t)
        cap=M.bit_length()-1
        words=[(A+a,2**a*D+3**(t-1)) for A,D in words for a in range(1,cap-A+1)]
        residues={D*pow(2,-A,M)%M for A,D in words}
        prob=sum(Fraction(1,2**A) for A,D in words)
        mass=sum(prev[r] for r in residues)
        assert float(prob)<=mass+1e-12
        print(t,len(residues),len(residues)/M,len(residues)/(2*M/3),mass,float(prob),sep=',')
if __name__=='__main__':run()
