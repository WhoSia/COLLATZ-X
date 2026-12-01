"""Finite replay plus a fail-closed local Lean/Rust gate. No proof from samples."""
import argparse
import subprocess
import shutil
from pathlib import Path


def u(n):
    return (3*n+1)//2 if n%2 else n//2


def run(n,k):
    for _ in range(k): n=u(n)
    return n


def finite_replay():
    checks=witnesses=0
    for n in range(3,1_000_004,4):
        r=((n+1)&-(n+1)).bit_length()-1
        q=(n+1)>>r
        x=run(n,r-1)
        a=((3*x+1)&-(3*x+1)).bit_length()-1
        trigger=pow(3,r-1,4)*q%4==3
        assert a>=2 and trigger==(a>=3)
        if trigger:
            m=(n-1)//2
            assert 0<m<n and run(n,r+2)==run(m,r+1)
            witnesses+=1
        checks+=1
    print(f'checked={checks}; witnesses={witnesses}',flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--lean-file',type=Path)
    p.add_argument('--rust-file',type=Path)
    p.add_argument('--mathlib-project',type=Path)
    args=p.parse_args()
    finite_replay()
    failures=[]
    if args.lean_file:
        if not shutil.which('lake') or not args.mathlib_project:
            failures.append('Lean: BLOCKED (lake or Mathlib project missing)')
        else:
            try:
                subprocess.run(['lake','env','lean',str(args.lean_file.resolve())],cwd=args.mathlib_project,check=True)
            except (OSError,subprocess.CalledProcessError) as e: failures.append(f'Lean: FAILED ({e})')
    if args.rust_file:
        if not shutil.which('rustc'):
            failures.append('Rust: BLOCKED (rustc missing)')
        else:
            import tempfile
            try:
                with tempfile.TemporaryDirectory() as d:
                    out=Path(d)/'e45'
                    subprocess.run(['rustc','--edition=2021','-O',str(args.rust_file.resolve()),'-o',str(out)],check=True)
                    subprocess.run([str(out)],check=True)
            except (OSError,subprocess.CalledProcessError) as e: failures.append(f'Rust: FAILED ({e})')
    for f in failures: print(f,flush=True)
    if failures: raise SystemExit(1)

if __name__=='__main__': main()
