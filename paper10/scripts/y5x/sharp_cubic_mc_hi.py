#!/usr/bin/env python3
"""Higher-seed cubic MC at a few n, to tighten the heavy-tailed median."""
import json, time, sys
sys.path.insert(0, '/workspace/paper10/y5x')
from sharp_cubic_mc import one_sample, median, quant
import numpy as np
from scipy.stats import spearmanr

schedule = [
    (400, 2000, 40),
    (800, 2000, 41),
    (1600, 1500, 42),
]
out_path = '/workspace/paper10/y5x/sharp_cubic_mc_hi.jsonl'
t0=time.time()
with open(out_path,'w') as f:
    for n,nseed,stream in schedule:
        t1=time.time()
        rng=np.random.default_rng(20261116+stream)
        rows=[]
        for s in range(nseed):
            r=np.random.default_rng(rng.integers(0,2**63-1))
            row=one_sample(n,r)
            row['n']=n; row['seed_idx']=s
            f.write(json.dumps(row)+'\n')
            rows.append(row)
        f.flush()
        ron=np.array([r['risk_over_n'] for r in rows])
        # bootstrap median CI
        B=2000
        br=np.empty(B)
        rr=np.random.default_rng(0)
        for i in range(B):
            samp=rr.choice(ron, size=nseed, replace=True)
            br[i]=median(samp)
        lo,hi=np.quantile(br,[0.025,0.975])
        print(f"n={n} k={nseed} median={median(ron):.4f} boot95=({lo:.4f},{hi:.4f}) "
              f"q10={quant(ron,0.10):.4f} q25={quant(ron,0.25):.4f} q75={quant(ron,0.75):.4f} "
              f"q90={quant(ron,0.90):.4f} q95={quant(ron,0.95):.4f} "
              f"Pgt1={(ron>1).mean():.3f} Pgt10={(ron>10).mean():.3f} Pgt100={(ron>100).mean():.3f} "
              f"dt={time.time()-t1:.1f}s", flush=True)
print('total', time.time()-t0, 'wrote', out_path, flush=True)
