# d=1 random points, periodised Matern nu (half-integer), exact arb arithmetic; EXACT risk = c^T M c,
# M_ij = sum_k lam_k^2 e^{ik(xi-xj)} = (C/(2pi)) * periodised Matern_{nu'}(xi-xj), nu'=2nu+1/2  (closed form)
import sys, json, numpy as np, math
from flint import arb, arb_mat, ctx
n=int(sys.argv[1]); nu2=int(sys.argv[2]); seed=int(sys.argv[3]); ctx.prec=int(sys.argv[4]) if len(sys.argv)>4 else 320
kap=arb(3); MI=12; pi2=2*arb.pi()
def matern_halfint(p):   # nu=p+1/2, value 1 at 0: e^{-u} p!/(2p)! sum_i (p+i)!/(i!(p-i)!) (2u)^{p-i}
    co=[math.factorial(p)*math.factorial(p+i)//(math.factorial(i)*math.factorial(p-i)) for i in range(p+1)]
    den=math.factorial(2*p)
    def f(u):
        s=arb(0)
        for i in range(p+1): s+=arb(co[i])*(2*u)**(p-i)
        return s*(-u).exp()/den
    return f
p=(nu2-1)//2; nu=arb(nu2)/2; nup=2*nu+arb(1)/2; pp=2*p+1   # nu'=2nu+1/2 -> p'=2p+1
k1=matern_halfint(p); k2=matern_halfint(pp)
g=lambda v: v.gamma()
A=2*arb.pi().sqrt()*g(nu+arb(1)/2)/g(nu)*kap**(2*nu)
B=2*arb.pi().sqrt()*g(nup+arb(1)/2)/g(nup)*kap**(2*nup)
C=A*A/B/pi2
def per(f,x):
    s=arb(0)
    for m in range(-MI,MI+1): s+=f(kap*abs(x+pi2*m))
    return s
r=np.random.default_rng(seed)
X=[arb(float(v)) for v in r.uniform(0,2*np.pi,n)]; y=[arb(float(v)) for v in r.normal(size=n)]
K=arb_mat(n,n); M=arb_mat(n,n)
for i in range(n):
    K[i,i]=per(k1,arb(0)); M[i,i]=C*per(k2,arb(0))
    for j in range(i):
        d=X[i]-X[j]; a=per(k1,d); b=C*per(k2,d); K[i,j]=a; K[j,i]=a; M[i,j]=b; M[j,i]=b
c=K.solve(arb_mat([[v] for v in y]))
risk=(c.transpose()*M*c)[0,0]
xs=sorted(float(v.mid()) for v in X); gaps=np.diff(xs+[xs[0]+2*np.pi])
print(json.dumps(dict(d=1,n=n,nu=nu2/2,seed=seed,risk=float(risk.mid()),risk_rad=float(risk.rad()),mingap=float(gaps.min()),prec=ctx.prec)),flush=True)
