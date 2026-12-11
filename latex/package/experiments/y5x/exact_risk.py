"""Exact noise-only risk c^T M c for periodised Matern on T^d=[0,2pi)^d.
M has Fourier coefficients λ_k^2. Prefactor matches hp1d_exact.py in d=1.
"""
import numpy as np, math, itertools
from scipy.special import kv, gamma, kv as besselk
from scipy.linalg import cho_factor, cho_solve

TWO_PI = 2*math.pi

def A_pref(d, nu, kap):
    return (2**d) * (math.pi**(d/2)) * gamma(nu+d/2) / gamma(nu) * kap**(2*nu)

def matern_norm(nu, u):
    """normalized Matern, u=kap*r; value 1 at 0."""
    u = np.asarray(u, dtype=float)
    out = np.empty_like(u, dtype=float)
    z = u == 0
    out[z] = 1.0
    w = u[~z]
    # (2^{1-nu}/Gamma(nu)) * w^nu * K_nu(w)
    out[~z] = (2**(1-nu) / gamma(nu)) * (w**nu) * kv(nu, w)
    return out

def images(d, kap, R=None):
    R = R if R is not None else 46.0/kap
    out = []
    # conservative box: enough that the inscribed lower bound can exceed R
    mmax = int(math.ceil(R/TWO_PI)) + 2
    for m in itertools.product(range(-mmax, mmax+1), repeat=d):
        # lower bound of |x+2pi m| for x in [-pi,pi)^d: if m_i=0, x_i in [-pi,pi]; if m_i!=0, |x_i+2pi m_i| >= 2pi|m_i|-pi
        lb2 = 0.0
        for a in m:
            if a != 0:
                lb2 += (TWO_PI*abs(a) - math.pi)**2
        if math.sqrt(lb2) < R or all(ai==0 for ai in m):
            out.append(m)
    return np.array(out, dtype=np.float64)*TWO_PI

def periodised_matern(delta, nu, kap, IM):
    # delta: (n,n,d) or (n,d) wrapped later
    r = np.linalg.norm(delta[...,None,:] + IM.reshape((1,)* (delta.ndim-1) + IM.shape), axis=-1)
    # r shape (..., n_images)
    u = kap * r
    s = matern_norm(nu, u).sum(axis=-1)
    return s

def wrap(X):
    # wrap each coord of a difference to [-pi,pi)
    return X - TWO_PI*np.floor(X/TWO_PI + 0.5)

def KM_matrices(X, nu, kap=3.0, d=None):
    X = np.asarray(X, dtype=float)
    if X.ndim==1:
        X = X[:,None]
    n, d = X.shape
    nu_M = 2*nu + d/2
    A = A_pref(d, nu, kap)
    B = A_pref(d, nu_M, kap)
    C = A*A / (B * (TWO_PI)**d)
    IM = images(d, kap)
    # pairwise wrapped differences
    D = wrap(X[:,None,:] - X[None,:,:])
    # build with a loop over images to avoid huge tensors at large n
    K = np.zeros((n,n))
    Mv = np.zeros((n,n))
    for m in IM:
        r = np.linalg.norm(D + m, axis=-1)
        u = kap * r
        K += matern_norm(nu, u)
        Mv += matern_norm(nu_M, u)
    M = C * Mv
    return K, M, dict(A=A,B=B,C=C,n_images=len(IM),nu_M=nu_M)

def risk_float64(X, y, nu, kap=3.0, refine=2):
    K, M, meta = KM_matrices(X, nu, kap)
    cf = cho_factor(K, lower=True, check_finite=False)
    c = cho_solve(cf, y, check_finite=False)
    for _ in range(refine):
        c = c + cho_solve(cf, y - K@c, check_finite=False)
    relres = float(np.linalg.norm(y-K@c) / (np.linalg.norm(y)+1e-300))
    risk = float(c @ (M @ c))
    return risk, relres, meta, c, K, M

if __name__=='__main__':
    import sys, json
    # G1: d=1, n=50, nu=1.5, seed 100, compare to spacing.jsonl
    n, nu, seed = 50, 1.5, 100
    r = np.random.default_rng(seed)
    X = r.uniform(0, TWO_PI, n)
    y = r.normal(size=n)
    risk, relres, meta, c, K, M = risk_float64(X, y, nu)
    # load official
    official=None
    for l in open('/workspace/paper10/y5x/spacing.jsonl'):
        rec=json.loads(l)
        if rec['n']==n and rec['nu']==nu and rec['seed']==seed:
            official=rec['risk']; rad=rec['risk_rad']; break
    print(json.dumps(dict(gate='G1', n=n, nu=nu, seed=seed, risk_f64=risk, official=official,
                          relerr=abs(risk-official)/official if official else None,
                          relres=relres, **{k:meta[k] for k in meta})))
