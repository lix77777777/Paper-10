"""Exact c^T M c at official d=3, nu=3/2, n=1000, seeds 0-3, for MC-vs-exact calibration.
Does not modify main.jsonl.
"""
import os
os.environ['OMP_NUM_THREADS']='1'
os.environ['MKL_NUM_THREADS']='1'
os.environ['OPENBLAS_NUM_THREADS']='1'
import time, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from exact_risk import risk_float64, TWO_PI
from pred import pred

OUT=Path(__file__).resolve().parent/'d3_o1_official_exact.jsonl'
# official MC meas from main.jsonl (copied, not recomputed)
OFFICIAL_MC={
    0:0.7061774472692428,
    1:0.6663963382043038,
    2:0.6761507759086623,
    3:0.6631029545996661,
}

def one(n, seed, nu=1.5, kap=3.0, d=3):
    rng=np.random.default_rng(seed)
    X=rng.uniform(0, TWO_PI, size=(n,d))
    y=rng.normal(size=n)
    t0=time.perf_counter()
    risk, relres, meta, c, K, M = risk_float64(X, y, nu, kap)
    dt=time.perf_counter()-t0
    p=float(pred(d,n,kap,nu)[0])
    rec=dict(d=d,n=n,kap=kap,nu=nu,seed=seed,design='random',
             meas=float(risk), relres=float(relres),
             cmax=float(np.max(np.abs(c))), sec=float(dt),
             n_images=int(meta['n_images']), pred=p,
             official_mc=OFFICIAL_MC[seed],
             exact_minus_mc=float(risk)-OFFICIAL_MC[seed])
    rec['ratio_exact']=rec['meas']/p
    rec['ratio_mc']=rec['official_mc']/p
    return rec

if __name__=='__main__':
    with OUT.open('w') as f:
        for seed in range(4):
            rec=one(1000, seed)
            f.write(json.dumps(rec)+'\n'); f.flush()
            print(json.dumps({k:rec[k] for k in ('n','seed','meas','official_mc','exact_minus_mc','relres','sec')}), flush=True)
