"""Memoized exact Collatz verification for every positive n below a limit."""
import argparse


def verify(limit):
    stopping={1:0}
    peak={1:1}
    for n in range(2,limit):
        x=n
        path=[]
        while x not in stopping:
            path.append(x)
            x=3*x+1 if x&1 else x//2
        steps=stopping[x]
        maximum=peak[x]
        for v in reversed(path):
            steps+=1
            maximum=max(maximum,v)
            stopping[v]=steps
            peak[v]=maximum
    max_steps=max((stopping[n],n) for n in range(1,limit))
    max_peak=max((peak[n],n) for n in range(1,limit))
    return len(stopping),max_steps,max_peak


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--limit",type=int,default=1<<20)
    a=p.parse_args()
    count,steps,peak=verify(a.limit)
    print(f"checked={a.limit-1}")
    print(f"memoized_values={count}")
    print(f"max_total_stopping_time={steps[0]} at n={steps[1]}")
    print(f"max_excursion={peak[0]} at n={peak[1]}")
