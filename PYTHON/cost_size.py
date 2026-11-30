"""E41: enumerate actual positive inverse ancestors by exact cost."""
from functools import lru_cache
from inverse_cost import table


@lru_cache(maxsize=None)
def min_ancestor(y,t,length):
    if t==0:return y if length==0 else None
    if length<t or y%3==0:return None
    best=None
    for a in range(1,length-t+2):
        z=(2**a*y-1)
        if z%3:continue
        x=min_ancestor(z//3,t-1,length-a)
        if x is not None and (best is None or x<best):best=x
    return best


def verify():
    checks=0
    for t,arr in table(5):
        for y in range(1,151):
            if y%3==0 or y*2**t<2*(3**t-2**t):continue
            L=arr[y%len(arr)]
            m=min_ancestor(y,t,L)
            assert m is not None
            for l in range(L+1,L+4):
                x=min_ancestor(y,t,l)
                assert x is None or x>m,(y,t,L,l,m,x)
                checks+=1
        min_ancestor.cache_clear()
    print(f'{checks} finite comparisons passed')
    for t,arr in table(10):
        y=1;L=arr[1]
        m=min_ancestor(y,t,L)
        if L<2*t and m>1:
            assert min_ancestor(1,t,2*t)==1
            print('outside-threshold counterexample:',y,t,L,m,2*t,1)
            break
        min_ancestor.cache_clear()
    else:
        print('no counterexample in this limited search')


if __name__=='__main__':
    verify()
