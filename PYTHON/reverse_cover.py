"""Independent push-forward residue coverage; compares all entries through t=10."""
from inverse_cost import table


def reverse_table(depth, unit):
    prev=[None,0,0] if unit else [0]
    for t in range(1,depth+1):
        M=3*len(prev)
        curr=[None]*M
        bound=4*t if unit else 4*t-2
        inv=pow(2,-1,M)
        powers=[pow(inv,a,M) for a in range(bound+1)]
        for z,c in enumerate(prev):
            if c is None:continue
            for a in range(1,bound-c+1):
                r=(3*z+1)*powers[a]%M
                v=a+c
                if curr[r] is None or v<curr[r]:curr[r]=v
        prev=curr
        yield t,curr


if __name__=='__main__':
    count=0
    for unit in (False,True):
        for (t,a),(s,b) in zip(table(10,unit),reverse_table(10,unit)):
            assert t==s and a==b,(unit,t)
            count+=sum(x is not None for x in a)
    print(f'{count} residue costs agree (both modes, depths 1..10)')
