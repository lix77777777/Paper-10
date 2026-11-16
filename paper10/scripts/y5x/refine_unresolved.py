"""Disclosed extra refinement for UNRESOLVED Part A seeds. Not for the official refine=2 verdict.
Usage: python refine_unresolved.py n nu seed [nsteps]
Replays the same RNG, starts from the official 2-step solve, then applies more iterative refinement
and prints a residual-based first-order perturbation bound on c^T M c.
"""
import sys, json, time
import numpy as np
from exact_risk import risk_float64, KM_matrices, TWO_PI
from scipy.linalg import cho_factor, cho_solve

def main():
    n=int(sys.argv[1]); nu=float(sys.argv[2]); seed=int(sys.argv[3]); nsteps=int(sys.argv[4]) if len(sys.argv)>4 else 20
    rng=np.random.default_rng(seed)
    X=rng.uniform(0, TWO_PI, (n,2)); y=rng.normal(size=n)
    t0=time.time()
    K,M,meta=KM_matrices(X,nu)
    cf=cho_factor(K, lower=True, check_finite=False)
    c=cho_solve(cf, y, check_finite=False)
    history=[]
    for i in range(nsteps):
        c = c + cho_solve(cf, y - K@c, check_finite=False)
        relres=float(np.linalg.norm(y-K@c)/(np.linalg.norm(y)+1e-300))
        risk=float(c @ M @ c)
        # residual-based first-order: δc ≈ K^{-1} r, |2 c^T M δc| + |δc^T M δc|
        r=y-K@c
        dc=cho_solve(cf, r, check_finite=False)
        ferr=float(abs(2*c @ (M@dc)) + abs(dc @ (M@dc)))
        history.append(dict(step=i+1,risk=risk,relres=relres,ferr=ferr,ferr_rel=ferr/(abs(risk)+1e-300)))
        if relres<1e-12 and i+1>=2:
            break
    last=history[-1]
    rec=dict(d=2,n=n,nu=nu,seed=seed,kind='extra_refine',nsteps=last['step'],
             risk=last['risk'],relres=last['relres'],ferr=last['ferr'],ferr_rel=last['ferr_rel'],
             sec=time.time()-t0,cmax=float(np.max(np.abs(c))),
             history=history,note='disclosed; not official Part A')
    print(json.dumps(rec), flush=True)

if __name__=='__main__':
    main()
