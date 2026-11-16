# Gate: Gaussian design with the same spectrum must match pred.py (checks the prediction code)
import numpy as np, sys, math
from pred import shells, pred
d,n,nu=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); kap=3.0; s=nu+d/2
M=int((30*n**(1/d))**2); cnt=shells(d,M); m=np.arange(M+1.)
lam=np.repeat((kap**2+m)**(-s),cnt.astype(int)); lam=np.sort(lam)[::-1]
_,_=0,0
full=pred(d,n,kap,nu)[0]
P=min(len(lam),12*n); top=lam[:P]; tail=lam[P:].sum()  # tail sum (up to M) acts as ridge
# normalise like pred (approx: total mass up to M)
tot=lam.sum(); top=top/tot; tail=tail/tot
out=[]
for seed in range(6):
    r=np.random.default_rng(seed); X=r.normal(size=(n,P))*np.sqrt(top); e=r.normal(size=n)
    G=X@X.T+tail*np.eye(n); a=np.linalg.solve(G,e); b=X.T@a
    out.append(float((b*b*top).sum()+tail*0))  # noise-only excess; tail part of the predictor ~ tail*a, contributes O(tail^2|a|^2)
print(d,n,nu,'gauss %.4f ± %.4f'%(np.mean(out),np.std(out)/math.sqrt(6)),'pred %.4f'%full,'ratio %.3f'%(np.mean(out)/full))
