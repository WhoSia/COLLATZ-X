"""Independent concrete BFS for E33. Python 3.8+; no third-party packages."""
def neighbors(x):
    yield x//2 if x%2==0 else (3*x+1)//2
    yield 2*x
    if x%3==2:
        yield (2*x-1)//3

def crt(d):
    p=3**d
    return p*((-pow(p,-1,2**d))%(2**d))

def verify():
    checks=0
    max_nodes=0
    for d in range(1,21):
        r=crt(d)
        M=6**d
        for n in (r,r+M,r+17*M):
            assert n>0 and (n+1)%2**d==0 and n%3**d==0
            seen={n}
            front={n}
            for _ in range(d):
                nxt={y for x in front for y in neighbors(x)}
                assert all(y>=n for y in nxt),(d,n,min(nxt))
                front=nxt-seen
                seen.update(front)
            checks+=1
            max_nodes=max(max_nodes,len(seen))
    print(f"{checks} tests passed; max visited {max_nodes}")
if __name__=="__main__":
    verify()
