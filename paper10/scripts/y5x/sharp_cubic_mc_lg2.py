#!/usr/bin/env python3
"""Additional high-seed cubic MC at n=3200 and 6400 (new streams; do not overwrite lg.jsonl)."""
import json, time, sys, os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('NUMEXPR_NUM_THREADS', '1')
sys.path.insert(0, '/workspace/paper10/y5x')
from sharp_cubic_mc import one_sample, median, quant
import numpy as np

# New streams, disjoint from 60/61 used in sharp_cubic_mc_lg.py
schedule = [
    (3200, 6000, 62),
    (6400, 6500, 63),
]
out_path = '/workspace/paper10/y5x/sharp_cubic_mc_lg2.jsonl'
t0 = time.time()
with open(out_path, 'w') as f:
    for n, nseed, stream in schedule:
        t1 = time.time()
        rng = np.random.default_rng(20261116 + stream)
        rows = []
        for s in range(nseed):
            r = np.random.default_rng(rng.integers(0, 2**63 - 1))
            row = one_sample(n, r)
            row['n'] = n
            row['seed_idx'] = s
            row['stream'] = stream
            f.write(json.dumps(row) + '\n')
            rows.append(row)
            if (s + 1) % 500 == 0:
                ron = np.array([x['risk_over_n'] for x in rows])
                print(f"  ... n={n} {s+1}/{nseed} running_median={median(ron):.4f} dt={time.time()-t1:.1f}s", flush=True)
        f.flush()
        ron = np.array([r['risk_over_n'] for r in rows])
        B = 2000
        br = np.empty(B)
        rr = np.random.default_rng(0)
        for i in range(B):
            samp = rr.choice(ron, size=nseed, replace=True)
            br[i] = median(samp)
        lo, hi = np.quantile(br, [0.025, 0.975])
        print(f"n={n} k={nseed} stream={stream} median={median(ron):.4f} boot95=({lo:.4f},{hi:.4f}) "
              f"q10={quant(ron,0.10):.4f} q25={quant(ron,0.25):.4f} q75={quant(ron,0.75):.4f} "
              f"q90={quant(ron,0.90):.4f} q95={quant(ron,0.95):.4f} "
              f"Pgt1={(ron>1).mean():.3f} Pgt10={(ron>10).mean():.3f} Pgt100={(ron>100).mean():.3f} "
              f"dt={time.time()-t1:.1f}s", flush=True)
print('total', time.time() - t0, 'wrote', out_path, flush=True)
