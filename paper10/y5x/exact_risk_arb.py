"""128/256-bit exact c^T M c on T^d, periodised Matern, python-flint."""
import sys, math, json, itertools, time
import numpy as np
from flint import arb, arb_mat, ctx

TWO_PI_F = 2*math.pi

def A_pref(d, nu, kap):
    # all arb
    return (arb(2)**d) * (arb.pi()**(arb(d)/2)) * (nu+arb(d)/2).gamma() / nu.gamma() * kap**(2*nu)

def matern_norm(nu, u):
    """u is arb, kap*r >= 0."""
    if u == 0:
        return arb(1)
    return (arb(2)**(1-nu) / nu.gamma()) * (u**nu) * u.bessel_k(nu)

def images_list(d, kap, R=None):
    kapf=float(kap)
    R = R if R is not None else 46.0/kapf
    mmax=int(math.ceil(R/TWO_PI_F))+2
    out=[]
    for m in itertools.product(range(-mmax,mmax+1), repeat=d):
        lb2=0.0
        for a in m:
            if a!=0:
                lb2 += (TWO_PI_F*abs(a)-math.pi)**2
        if math.sqrt(lb2)<R or all(ai==0 for ai in m):
            out.append(tuple(TWO_PI_F*a for a in m))
    return out

def wrap_comp(x):
    # wrap arb to [-pi,pi)
    pi=arb.pi(); tw=2*pi
    return x - tw*((x/tw)+arb('0.5')).floor()

def risk_arb(X, y, nu, kap=3.0, prec=128):
    ctx.prec=int(prec)
    X=np.asarray(X, float)
    if X.ndim==1:
        X=X[:,None]
    n,d=X.shape
    nu_a=arb(nu); kap_a=arb(kap)
    nu_M=2*nu_a + arb(d)/2
    A=A_pref(d, nu_a, kap_a); B=A_pref(d, nu_M, kap_a)
    C=A*A / (B * (2*arb.pi())**d)
    IM=images_list(d, kap_a)
    Xa=[[arb(float(X[i,t])) for t in range(d)] for i in range(n)]
    ya=[arb(float(v)) for v in y]
    K=arb_mat(n,n); M=arb_mat(n,n)
    def per_pair(i,j, nu_use):
        s=arb(0)
        for m in IM:
            r2=arb(0)
            for t in range(d):
                dt=wrap_comp(Xa[i][t]-Xa[j][t]) + arb(m[t])
                r2+=dt*dt
            r=r2.sqrt()
            s+=matern_norm(nu_use, kap_a*r)
        return s
    d0K=per_pair(0,0, nu_a)  # translation invariant, same at all i=j... wait images of 0
    # actually per_pair(i,i) is independent of i
    d0K=per_pair(0,0, nu_a)
    d0M=C*per_pair(0,0, nu_M)
    for i in range(n):
        K[i,i]=d0K; M[i,i]=d0M
        for j in range(i):
            a=per_pair(i,j, nu_a); b=C*per_pair(i,j, nu_M)
            K[i,j]=a; K[j,i]=a; M[i,j]=b; M[j,i]=b
    c=K.solve(arb_mat([[v] for v in ya]))
    risk=(c.transpose()*M*c)[0,0]
    return float(risk.mid()), float(risk.rad()), dict(n_images=len(IM), C=float(C.mid()), prec=ctx.prec)

if __name__=='__main__':
    # timing / G3 helper: args n nu seed prec
    n=int(sys.argv[1]); nu=float(sys.argv[2]); seed=int(sys.argv[3]); prec=int(sys.argv[4]) if len(sys.argv)>4 else 128
    rng=np.random.default_rng(seed)
    X=rng.uniform(0, TWO_PI_F, (n,2)); y=rng.normal(size=n)
    t0=time.time()
    risk, rad, meta = risk_arb(X,y,nu,prec=prec)
    dt=time.time()-t0
    print(json.dumps(dict(d=2,n=n,nu=nu,seed=seed,risk=risk,risk_rad=rad,sec=dt,**meta)), flush=True)
