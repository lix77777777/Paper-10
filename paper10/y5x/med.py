import json, numpy as np, collections
R=collections.defaultdict(list)
for f in ['main.jsonl','hp1d.jsonl']:
    for l in open(f):
        r=json.loads(l); R[(r['d'],r['nu'],r['n'],r.get('design','random'))].append(r['meas'])
for k in sorted(R): v=np.array(R[k]); print(k,'k=%d median %.4g mean %.4g min %.4g max %.4g'%(len(v),np.median(v),v.mean(),v.min(),v.max()))
