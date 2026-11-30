"""E45: verify the explicit paired prefix coalescence for odd starts."""
from geodesic import odd_step

def verify(limit=1000001):
    excluded=kept=0
    for n in range(3,limit+1,4):
        r=((n+1)&-(n+1)).bit_length()-1
        q=(n+1)>>r
        x=n; k=0
        for j in range(r):
            x,a=odd_step(x);k+=a
            if j<r-1:assert a==1
        if pow(3,r-1,4)*q%4==3:
            m=(n-1)//2; l=0
            for _ in range(r):m,b=odd_step(m);l+=b
            assert a>=3 and x==m and k==l+1,(n,r,x,m,k,l)
            excluded+=1
        else:
            assert a==2,(n,r,a)
            kept+=1
    print(f'Excluded {excluded}; permitted {kept}; {excluded+kept} exact checks')
if __name__=='__main__':verify()
