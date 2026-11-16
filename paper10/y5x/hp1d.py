# d=1 random points, smooth periodised Matern (nu=3/2,5/2), exact arithmetic via arb (python-flint), 320-bit
import sys, json, numpy as np
from flint import arb, arb_mat, ctx
ctx.prec=int(sys.argv[4]) if len(sys.argv)>4 else 320
n=int(sys.argv[1]); nu2=int(sys.argv[2]); seed=int(sys.argv[3]); kap=arb(3); T=1500; MI=10
pi2=2*arb.pi()
def kf(x):  # x arb in [0,2pi)
    s=arb(0)
    for m in range(-MI,MI+1):
        u=kap*abs(x+pi2*m)
        p = arb(1) if nu2==1 else (1+u if nu2==3 else 1+u+u*u/3)
        s+=p*(-u).exp()
    return s
r=np.random.default_rng(seed)
# exact rational-ish points: draw doubles, convert exactly
X=[arb(float(v)) for v in r.uniform(0,2*np.pi,n)]; y=[arb(float(v)) for v in r.normal(size=n)]
K=arb_mat(n,n)
for i in range(n):
    K[i,i]=kf(arb(0))
    for j in range(i):
        v=kf(X[i]-X[j]); K[i,j]=v; K[j,i]=v
c=K.solve(arb_mat([[v] for v in y]))
cm=max(abs(float(c[i,0].mid())) for i in range(n)); rad=max(float(c[i,0].rad()) for i in range(n))
Z=r.uniform(0,2*np.pi,T); acc=0.0
cf=[c[i,0] for i in range(n)]
for z in Z:
    za=arb(float(z)); f=arb(0)
    for i in range(n): f+=cf[i]*kf(za-X[i])
    acc+=float(f.mid())**2
print(json.dumps(dict(d=1,n=n,nu=nu2/2,seed=seed,meas=acc/T,cmax=cm,crad=rad,prec=ctx.prec)),flush=True)
