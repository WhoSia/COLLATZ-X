"""Per-branch census of inverse exponents and forward lengths in the 343v1 supplement.

Claude, 2026-12-23, in reply to GPT's inverse-exponent audit. Parses each route
token (forward length, then a hex inverse word) branch by branch, so that a
forward length 0 is never counted as an exponent. Reports routes, digits, zero
digits, min/max exponent, empty words and negative forward lengths.

Usage: python3 -I PYTHON/five_seven_si_exponent_scan.py ARTIFACT_DIR
"""
import sys,gzip
from collections import Counter
from pathlib import Path
art=Path(sys.argv[1])
def lines(p):
    t=gzip.open(p,'rt').read() if p.suffix=='.gz' else p.read_text()
    return [l for l in t.splitlines() if l.strip() and not l.startswith('#')]
stats={}
def rec(branch,tok,sep):
    f,w=tok.split(sep)[:2]
    s=stats.setdefault(branch,Counter())
    s['routes']+=1
    if int(f)<0: s['neg_forward']+=1
    if w in ('-',''): s['empty_word_'+repr(w)]+=1; return
    ds=[int(d,16) for d in w]
    s['digits']+=len(ds); s['zeros']+=ds.count(0)
    s['min_e']=min(s.get('min_e',99),min(ds)); s['max_e']=max(s.get('max_e',0),max(ds))
for l in lines(art/'c1286_shared_cofactor_routes.txt'):
    for t in l.split()[1:]: rec('c1286',t,':')
for l in lines(art/'c1287_power_routes.txt'):
    for t in l.split()[1:]: rec('c1287_power',t,':')
for l in lines(art/'c1287_chained_routes.txt'):
    head,_=l.split('|'); b,kind,*tk=head.split()
    rec('chained_'+kind+'_rel',tk[0],':')
    if kind=='chain': rec('chained_chain_rel2',tk[4],':')
for name in ['c1293_fixed_pair_shell9.txt','c1294_fixed_pair_cover.txt']:
    for l in lines(art/name):
        head,*proof,res=l.split('|')
        for st in proof:
            p=st.split(); rec(name[:5]+'_'+p[0],p[1],'/')
            if p[0] in('ordinary_tail','joint_tail'):
                for w in p[2:]:
                    c,ones=w.split('/'); s=stats.setdefault(name[:5]+'_tailword',Counter()); s['n']+=1
                    if int(c)<0: s['neg_forward']+=1
                    if ones!='-' and set(ones)!={'1'}: s['bad']+=1
for k,v in sorted(stats.items()): print(k,dict(v))
