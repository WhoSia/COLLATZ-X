"""Exact diagnostic of equal-clock valuation collisions; not a proof of convergence."""
from collections import defaultdict
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import json
import sys


def words(d, s):
    for cuts in combinations(range(1, s), d - 1):
        yield (0, *cuts, s)


def numerator(p):
    d = len(p) - 1
    return sum(3 ** (d - 1 - j) * 2 ** p[j] for j in range(d))


def survivor(p):
    return all(2 ** e < 3 ** j for j, e in enumerate(p[1:], 1))


def valuation(n, p):
    assert n != 0
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def replay(p, x):
    for i in range(len(p)-1):
        e = p[i+1]-p[i]
        z = 3*x+1
        assert x > 0 and x % 2 and z % 2**e == 0
        x = z // 2**e
        assert x % 2 == 1
    return x


def run():
    rows = []
    example = None
    for d in range(2, 13):
        counts = dict(words=0, pairs=0, both_survive=0, survivor_words=0,
                      mixed_pairs=0, single_mismatch=0)
        M = 3**d
        for s in range(d, M.bit_length()):
            if 2**s >= M:
                continue
            fibres = defaultdict(list)
            for p in words(d,s):
                B = numerator(p)
                ok = survivor(p)
                counts['words'] += 1
                counts['survivor_words'] += ok
                for C,q,other in fibres[B % M]:
                    D = B-C
                    diff = [j for j in range(1,d) if p[j]!=q[j]]
                    assert diff and D != 0 and D%M==0
                    u = min(p[diff[0]],q[diff[0]])
                    delta = D//M
                    assert valuation(abs(delta),2)==u
                    j = diff[-1]
                    prev = diff[-2] if len(diff)>1 else -1
                    g = j-prev
                    assert (p[j]-q[j])%(2*3**(g-1))==0
                    counts['pairs']+=1
                    if len(diff)==1: counts['single_mismatch']+=1
                    if ok and other:
                        counts['both_survive']+=1
                        assert len(diff)>3*2**u
                    if ok != other:
                        counts['mixed_pairs']+=1
                        if example is None:
                            # Construct actual odd positive starts for both words.
                            y = B*pow(2**s,-1,M)%M
                            if y%2==0: y+=M
                            while 2**s*y <= max(B,C): y+=2*M
                            x,z=(2**s*y-B)//M,(2**s*y-C)//M
                            assert replay(p,x)==replay(q,z)==y
                            example=dict(depth=d, total=s, p=p,q=q, x=x,z=z,y=y,
                                         survivor_p=ok,survivor_q=other, first_exponent=u,
                                         mismatches=len(diff),delta=delta)
                fibres[B % M].append((B,p,ok))
        rows.append(dict(depth=d,**counts))
    # Nonvacuous direct check of the packing inequality without requiring a collision.
    tested=0
    for d in range(2,8):
        for s in range(d,(3**d).bit_length()):
            if 2**s>=3**d: continue
            ps=[p for p in words(d,s) if survivor(p)]
            for p,q in combinations(ps,2):
                h=sum(a!=b for a,b in zip(p,q))
                assert 3*abs(numerator(p)-numerator(q)) < 3**d*h
                tested+=1
    return dict(scope='finite exact diagnostics, not proof of Collatz',rows=rows,
                first_mixed_example=example,packing_pairs_without_collision=tested,
                python=sys.version.split()[0], source_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
