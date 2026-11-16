# Ridgeless kernel interpolation of pure noise on the torus T^d=[0,2pi)^d with periodised Matern kernels.
# Fourier coefficients of the kernel: lambda_k ∝ (kap^2+|k|^2)^-(nu+d/2), k in Z^d  (exact, by Poisson summation)
import numpy as np, numba, math, json, sys, itertools
from scipy.linalg import cho_factor, cho_solve
TWO_PI=2*math.pi
def images(d,kap,R=None):
    R=R if R else 46.0/kap
    out=[]
    for m in itertools.product(range(-3,4),repeat=d):
        lb=math.sqrt(sum(((2*abs(a)-1)*math.pi)**2 for a in m if a!=0))
        if lb<R: out.append(m)
    return np.array(out,dtype=np.float64)*TWO_PI
@numba.njit(cache=True)
def kfun(u,nu2):  # nu2 = 2*nu in {1,3,5}
    e=math.exp(-u)
    if nu2==1: return e
    if nu2==3: return (1+u)*e
    return (1+u+u*u/3)*e
@numba.njit(cache=True)
def kmat(A,B,IM,kap,nu2):
    na,d=A.shape; nb=B.shape[0]; K=np.zeros((na,nb))
    for i in range(na):
        for j in range(nb):
            s=0.0
            for q in range(IM.shape[0]):
                r2=0.0
                for t in range(d):
                    x=A[i,t]-B[j,t]
                    x=x-TWO_PI*math.floor(x/TWO_PI+0.5)   # wrap to [-pi,pi)
                    x+=IM[q,t]; r2+=x*x
                u=kap*math.sqrt(r2)
                if u<46.0: s+=kfun(u,nu2)
            K[i,j]=s
    return K
def risk(d,n,kap,nu2,seed,T=8000,design='random'):
    r=np.random.default_rng(seed); IM=images(d,kap)
    if design=='random': X=r.uniform(0,TWO_PI,(n,d))
    else:
        g=round(n**(1/d)); n=g**d
        X=(np.stack(np.meshgrid(*[np.arange(g)]*d,indexing='ij'),-1).reshape(-1,d)+r.uniform(size=d))*TWO_PI/g
    y=r.normal(size=n); K=kmat(X,X,IM,kap,nu2)
    cf=cho_factor(K); c=cho_solve(cf,y)
    res=y-K@c; c=c+cho_solve(cf,res)                       # one refinement step
    relres=float(np.linalg.norm(y-K@c)/np.linalg.norm(y))
    Z=r.uniform(0,TWO_PI,(T,d)); acc=0.0
    for i in range(0,T,1000):
        f=kmat(Z[i:i+1000],X,IM,kap,nu2)@c; acc+=float((f*f).sum())
    return dict(d=d,n=n,kap=kap,nu=nu2/2,seed=seed,design=design,meas=acc/T,relres=relres,cmax=float(np.abs(c).max()))
if __name__=='__main__':
    d,n,kap,nu2,seed=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
    design=sys.argv[6] if len(sys.argv)>6 else 'random'
    T=int(sys.argv[7]) if len(sys.argv)>7 else 8000
    print(json.dumps(risk(d,n,kap,nu2,seed,T=T,design=design)),flush=True)
