"""Score FROZEN_Y5X_D2CLEAN Part A from d2clean_parta.jsonl. Does not invent a verdict if cells are incomplete."""
import json, math, sys, os
import numpy as np
from collections import defaultdict

path=sys.argv[1] if len(sys.argv)>1 else '/workspace/paper10/y5x/d2clean_parta.jsonl'
recs=[]
for i,l in enumerate(open(path),1):
    l=l.strip()
    if not l: continue
    try:
        recs.append(json.loads(l))
    except Exception as e:
        print(f'BAD line {i}: {e}')

def median(xs):
    xs=sorted(xs); m=len(xs)
    if m==0: return None
    return xs[m//2] if m%2 else 0.5*(xs[m//2-1]+xs[m//2])

g=defaultdict(list)
for r in recs:
    g[(r['nu'],r['n'])].append(r)

print(f'valid parse {len(recs)}')
for key in sorted(g, key=lambda k:(k[0],k[1])):
    nu,n=key
    rows=g[key]
    ok=[r for r in rows if r.get('status')=='ok' and r.get('relres',1)<1e-10]
    unr=[r for r in rows if r not in ok]
    risks=[r['risk'] for r in ok]
    secs=[r.get('sec',0) for r in rows]
    print(f"nu={nu} n={n} nrec={len(rows)} valid={len(ok)} unresolved={len(unr)} "
          f"median={median(risks)} min={min(risks) if risks else None} max={max(risks) if risks else None} "
          f"max_relres={max((r.get('relres') or 0) for r in rows):.3g} "
          f"max_sec={max(secs) if secs else None:.3g} seeds={sorted(r['seed'] for r in rows)}")
    if unr:
        print('  UNRESOLVED/ERR', [(r.get('seed'),r.get('status'),r.get('relres'),r.get('error')) for r in unr])

# Official Part A if complete enough
expected={1.5:{250:16,500:16,1000:16,2000:16,4000:8,8000:4}, 0.5:{500:4,8000:4}}
# determine included n
nu15_ns=sorted(n for n in expected[1.5] if len([r for r in g[(1.5,n)] if r.get('status')=='ok' and r.get('relres',1)<1e-10])>= (expected[1.5][n]+1)//2)
print('completed nu=1.5 n with at least half the planned valid seeds:', nu15_ns)

def ols_median_vs_ln(ns, meds):
    x=np.log(ns); y=np.array(meds,float)
    xbar=x.mean(); ybar=y.mean()
    sl=((x-xbar)@(y-ybar))/((x-xbar)@(x-xbar))
    b=ybar-sl*xbar
    yhat=sl*x+b
    ssr=((y-yhat)**2).sum(); sst=((y-ybar)**2).sum()
    r2=1-ssr/sst if sst else 1
    df=len(x)-2
    se=math.sqrt((ssr/df)/((x-xbar)@(x-xbar))) if df>0 else float('nan')
    return sl,se,r2,b

if 250 in nu15_ns and 1000 in nu15_ns:
    # use whatever completed n in {250,500,1000,2000,4000,8000}
    grid=[n for n in [250,500,1000,2000,4000,8000] if n in nu15_ns]
    meds=[]; okgrid=[]
    for n in grid:
        ok=[r['risk'] for r in g[(1.5,n)] if r.get('status')=='ok' and r.get('relres',1)<1e-10]
        if len(ok)>=expected[1.5][n]:  # require full planned seed count
            okgrid.append(n); meds.append(median(ok))
        else:
            print(f'  n={n} incomplete {len(ok)}/{expected[1.5][n]}')
    print('full cells', list(zip(okgrid,meds)))
    if len(okgrid)>=3:
        sl,se,r2,b=ols_median_vs_ln(np.array(okgrid,float), meds)
        print(f'OLS slope median vs ln n over {okgrid}: slope={sl:.6f} se={se:.6f} r2={r2:.4f} intercept={b:.4f}')
        # clauses
        if 8000 in okgrid and 1000 in okgrid:
            clause=meds[okgrid.index(8000)]>meds[okgrid.index(1000)]+0.2
            print('median(8000)>median(1000)+0.2', clause, 'diff', meds[okgrid.index(8000)]-meds[okgrid.index(1000)])
        elif 4000 in okgrid and 1000 in okgrid and 8000 not in okgrid:
            clause=meds[okgrid.index(4000)]>meds[okgrid.index(1000)]+0.15
            print('median(4000)>median(1000)+0.15 (n=8000 dropped)', clause, 'diff', meds[okgrid.index(4000)]-meds[okgrid.index(1000)])
        if sl>=0.15 and (('clause' in dir() and clause) if False else True):
            pass
        # official only if protocol grid complete or 8000 dropped per rule
        complete_full=okgrid==[250,500,1000,2000,4000,8000]
        complete_drop=okgrid==[250,500,1000,2000,4000]
        if complete_full or complete_drop:
            if complete_full:
                clause=meds[okgrid.index(8000)]>meds[okgrid.index(1000)]+0.2
            else:
                clause=meds[okgrid.index(4000)]>meds[okgrid.index(1000)]+0.15
            if sl>=0.15 and clause:
                verd='H-SUPPORTED'
            elif abs(sl)<0.08:
                verd='TEMPERED'
            else:
                verd='INCONCLUSIVE'
            print('OFFICIAL Part A (given this n-set):', verd)
        else:
            print('no official verdict yet (grid incomplete)')
# control
for n in (500,8000):
    ok=[r['risk'] for r in g[(0.5,n)] if r.get('status')=='ok' and r.get('relres',1)<1e-10]
    if ok:
        print(f'control nu=0.5 n={n} k={len(ok)} median={median(ok)} risks={sorted(ok)}')
if all(len([r for r in g[(0.5,n)] if r.get('status')=='ok' and r.get('relres',1)<1e-10])>=4 for n in (500,8000)):
    m500=median([r['risk'] for r in g[(0.5,500)] if r.get('status')=='ok'])
    m8000=median([r['risk'] for r in g[(0.5,8000)] if r.get('status')=='ok'])
    sl=(m8000-m500)/math.log(8000/500)
    print(f'control two-point slope vs ln n: {sl:.6f}  |sl|<0.08? {abs(sl)<0.08}')
