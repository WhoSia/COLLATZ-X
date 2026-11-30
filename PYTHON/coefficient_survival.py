"""Exact coefficient-stopping survival counts (E04)."""
from collections import Counter

def survival(depth):
    counts=Counter({0:1})
    for k in range(1,depth+1):
        new=Counter()
        for s,c in counts.items():
            for t in (s,s+1):
                if 3**t>=2**k:
                    new[t]+=c
        counts=new
        yield k,sum(counts.values())
if __name__=="__main__":
    for k,c in survival(64):
        if k in (4,8,16,24,32,48,64):
            print(k,c)
