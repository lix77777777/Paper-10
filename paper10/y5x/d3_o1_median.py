"""Disclosed cheap supplement: d=3, nu=3/2, kap=3 exact c^T Mc risk at n<1000,
plus a reproduction of official n=1000 seed 0. nice-19, one thread.
Does not modify official frozen main.jsonl cells.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'
os.environ['OPENBLAS_NUM_THREADS'] = '1'
import time, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
from exact_risk import risk_float64, TWO_PI
from pred import pred

OUT = Path(__file__).resolve().parent / 'd3_o1_median.jsonl'

def one(n, seed, nu=1.5, kap=3.0, d=3, design='random'):
    rng = np.random.default_rng(seed)
    X = rng.uniform(0, TWO_PI, size=(n, d))
    y = rng.normal(size=n)
    t0 = time.perf_counter()
    risk, relres, meta, c, K, M = risk_float64(X, y, nu, kap)
    dt = time.perf_counter() - t0
    rec = dict(
        d=d, n=n, kap=kap, nu=nu, seed=seed, design=design,
        meas=float(risk), relres=float(relres),
        cmax=float(np.max(np.abs(c))), sec=float(dt),
        n_images=int(meta['n_images']),
        pred=float(pred(d, n, kap, nu)[0]),
    )
    rec['ratio'] = rec['meas'] / rec['pred'] if rec['pred'] else None
    return rec

def main():
    jobs = []
    # official reproduction
    jobs.append((1000, 0, 'repro_official'))
    # new smaller n, seeds disjoint from official 0-3
    for n in (125, 250, 500, 750):
        for seed in range(8000, 8008):
            jobs.append((n, seed, 'supplement'))
    with OUT.open('w') as f:
        for n, seed, tag in jobs:
            rec = one(n, seed)
            rec['tag'] = tag
            f.write(json.dumps(rec) + '\n')
            f.flush()
            print(json.dumps({k: rec[k] for k in ('n','seed','tag','meas','relres','pred','ratio','sec')}), flush=True)

if __name__ == '__main__':
    main()
