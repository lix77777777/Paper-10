import json, numpy as np, collections
from scipy.stats import spearmanr, rankdata
R=collections.defaultdict(list)
for l in open('spacing.jsonl'):
    r=json.loads(l); R[(r['nu'],r['n'])].append(r)
for k in sorted(R):
    v=np.array([x['risk'] for x in R[k]]); print(k,'k=%d median %.4g mean %.4g max/med %.3g max rad %.1e'%(len(v),np.median(v),v.mean(),v.max()/np.median(v),max(x['risk_rad'] for x in R[k])))
ns=[100,200,400,800]; med=[np.median([x['risk'] for x in R[(1.5,n)]]) for n in ns if (1.5,n) in R]
nn=[n for n in ns if (1.5,n) in R]
if len(nn)>=2: print('nu=1.5 slope log med vs log n (100..800):',np.polyfit(np.log(nn),np.log(med),1)[0])
a=[];b=[]
for n in ns+[50]:
    if (1.5,n) in R:
        a+=list(rankdata([x['risk'] for x in R[(1.5,n)]])/len(R[(1.5,n)])); b+=list(rankdata([1/x['mingap']**2 for x in R[(1.5,n)]])/len(R[(1.5,n)]))
print('pooled within-n Spearman(risk,1/mingap^2):',spearmanr(a,b).correlation)
m5=[(n,np.median([x['risk'] for x in R[(2.5,n)]])) for n in [50,100,200,400] if (2.5,n) in R]; print('nu=2.5 medians',m5)
if len(m5)>=2: print('nu=2.5 slope',np.polyfit(np.log([a for a,_ in m5]),np.log([b for _,b in m5]),1)[0])
