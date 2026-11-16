import json, numpy as np, collections
from pred import pred
R=collections.defaultdict(list); RR={}
for l in open('main.jsonl'):
    r=json.loads(l); R[(r['d'],r['nu'],r['n'],r['design'])].append(r)
P={}
for k in sorted(R):
    d,nu,n,des=k; v=[x['meas'] for x in R[k]]
    if (d,nu,n) not in P: P[(d,nu,n)]=pred(d,n,3.0,nu)[0]
    p=P[(d,nu,n)]
    print(d,nu,n,des,'meas %.4f ± %.4f (k=%d)'%(np.mean(v),np.std(v)/np.sqrt(len(v)),len(v)),'pred %.4f ratio %.3f'%(p,np.mean(v)/p),'relres<=%.1e cmax<=%.1e'%(max(x['relres'] for x in R[k]),max(x['cmax'] for x in R[k])))
