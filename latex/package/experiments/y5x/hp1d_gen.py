# d=1, general-nu periodised Matern (Bessel K), exact arb arithmetic; exact risk c^T M c, M ∝ periodised Matern_{2nu+1/2}
import sys, json, numpy as np
from flint import arb, arb_mat, ctx
n=int(sys.argv[1]); nuf=float(sys.argv[2]); seed=int(sys.argv[3]); ctx.prec=int(sys.argv[4]) if len(sys.argv)>4 else 256
kap=arb(3); MI=int(sys.argv[5]) if len(sys.argv)>5 else 4; pi2=2*arb.pi(); nu=arb(nuf); nup=2*nu+arb(1)/2
def mat(v):
    c0=arb(2)**(1-v)/v.gamma()
    def f(u):
        if u==0: return arb(1)
        return c0*u**v*u.bessel_k(v)
    return f
g=lambda v: v.gamma()
A=2*arb.pi().sqrt()*g(nu+arb(1)/2)/g(nu)*kap**(2*nu); B=2*arb.pi().sqrt()*g(nup+arb(1)/2)/g(nup)*kap**(2*nup); C=A*A/B/pi2
k1=mat(nu); k2=mat(nup)
def per(f,x):
    s=arb(0)
    for m in range(-MI,MI+1):
        u=kap*abs(x+pi2*m); s+=f(u) if m!=0 or x!=0 else arb(1)
    return s
r=np.random.default_rng(seed)
X=[arb(float(v)) for v in r.uniform(0,2*np.pi,n)]; y=[arb(float(v)) for v in r.normal(size=n)]
K=arb_mat(n,n); M=arb_mat(n,n); d0a=per(k1,arb(0)); d0b=C*per(k2,arb(0))
for i in range(n):
    K[i,i]=d0a; M[i,i]=d0b
    for j in range(i):
        d=X[i]-X[j]; a=per(k1,d); b=C*per(k2,d); K[i,j]=a; K[j,i]=a; M[i,j]=b; M[j,i]=b
c=K.solve(arb_mat([[v] for v in y])); risk=(c.transpose()*M*c)[0,0]
xs=sorted(float(v.mid()) for v in X); gaps=np.diff(xs+[xs[0]+2*np.pi])
print(json.dumps(dict(d=1,n=n,nu=nuf,seed=seed,risk=float(risk.mid()),risk_rad=float(risk.rad()),mingap=float(gaps.min()),prec=ctx.prec)),flush=True)
