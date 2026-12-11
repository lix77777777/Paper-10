"""Part A runner for FROZEN_Y5X_D2CLEAN. One job: n nu seed. Appends jsonl.
Must not be used for a frozen verdict until G1–G3 have passed.
"""
import sys, json, time, os
import numpy as np
from exact_risk import risk_float64, TWO_PI

def main():
    n=int(sys.argv[1]); nu=float(sys.argv[2]); seed=int(sys.argv[3])
    refine=int(sys.argv[4]) if len(sys.argv)>4 else 2
    rng=np.random.default_rng(seed)
    X=rng.uniform(0, TWO_PI, (n,2)); y=rng.normal(size=n)
    t0=time.time()
    try:
        risk,relres,meta,c,K,M=risk_float64(X,y,nu,refine=refine)
        status='ok' if relres<1e-10 else 'UNRESOLVED'
        rec=dict(d=2,n=n,nu=nu,seed=seed,risk=float(risk),relres=float(relres),
                 sec=time.time()-t0,status=status,refine=refine,
                 n_images=meta.get('n_images'),C=meta.get('C'),
                 cmax=float(np.max(np.abs(c))),
                 Kcond_est=None)
    except Exception as e:
        rec=dict(d=2,n=n,nu=nu,seed=seed,status='ERROR',error=repr(e),sec=time.time()-t0)
    print(json.dumps(rec), flush=True)

if __name__=='__main__':
    main()
