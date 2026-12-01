from itertools import product
from fractions import Fraction


def numerator(word):
    b = s = 0
    for a in word:
        b = 3*b + (1 << s)
        s += a
    return b


def check(word):
    p, A = len(word), sum(word)
    D = (1 << A) - 3**p
    if D <= 0:
        return None
    h = [0]
    for a in word:
        h.append(h[-1]+p*a-A)
    i = max(range(p), key=h.__getitem__)
    rotated = word[i:]+word[:i]
    C = [0]
    for a in rotated:
        C.append(C[-1]+a)
    f = [j*A//p for j in range(p)]
    delta = [f[j]-C[j] for j in range(p)]
    assert min(delta) >= 0
    assert delta == [(h[i]-h[(i+j)%p])//p for j in range(p)]
    K = sum(d>0 for d in delta)
    Bstar = sum(3**(p-1-j)*(1<<f[j]) for j in range(p))
    B = numerator(rotated)
    gap = sum(3**(p-1-j)*((1<<f[j])-(1<<C[j])) for j in range(p))
    assert Bstar-B == gap
    bmin = min(numerator(word[j:]+word[:j]) for j in range(p))
    assert bmin <= Bstar-gap
    assert (4*gap > K*3**(p-1)) if K else gap == 0
    R = Fraction(max(h[:-1])-min(h[:-1]),p)
    assert (K == 0) == (R < 1)
    if K:
        assert R < 1+K*Fraction(A-p,p)
    return K, Bstar, bmin, D, gap


if __name__ == '__main__':
    total=positive=balanced=unbalanced=integer=0
    for p in range(1,9):
        for w in product(range(1,5),repeat=p):
            total+=1
            result=check(w)
            if result is None: continue
            positive+=1
            K,Bstar,bmin,D,gap=result
            balanced += K==0
            unbalanced += K>0
            integer += bmin%D==0
    print(f'words={total}; positive_denominator={positive}; balanced={balanced}; unbalanced={unbalanced}; integer_words={integer}')
    w=(1,1,3,2)
    K,Bstar,bmin,D,gap=check(w)
    prefixes=[]
    for j in range(len(w)):
        v=w[j:]+w[:j]
        prefixes.append(tuple(sum(v[:k]) for k in range(1,len(v))))
    assert K==1 and all(sum(a!=b for a,b in zip(x,y))!=1 for i,x in enumerate(prefixes) for y in prefixes[:i])
    print(f'one-defect control: w={w}; D={D}; K={K}; Bstar={Bstar}; Bmin={bmin}; gap={gap}; rotation_prefixes={prefixes}')
