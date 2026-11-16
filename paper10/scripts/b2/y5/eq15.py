import numpy as np
from scipy.linalg import solve
from y5c import kexact
k=kexact('pow1.5')
D=np.array([1e-3,0.01,0.1,1.0,3.0]); kk=np.arange(1,2**22+1.)
print('kernel err',[float(k(np.array([d]))[0]-(1+2*np.sum(kk**-1.5*np.cos(kk*d)))) for d in D])
NG=2**16
for design in ['equispaced','uniform_random']:
  for n in [500,2000]:
    ms=[]
    for s in range(4):
        r=np.random.default_rng(7000+s)
        th=(np.arange(n)+r.uniform())*2*np.pi/n if design=='equispaced' else r.uniform(0,2*np.pi,n)
        y=r.normal(size=n); c=solve(k(th[:,None]-th[None]),y,assume_a='pos')
        tg=(np.arange(NG)+r.uniform())*2*np.pi/NG; acc=0.
        for i in range(0,NG,4096): f=k(tg[i:i+4096,None]-th[None])@c; acc+=(f*f).sum()
        ms.append(acc/NG)
    print(design,n,'%.4f ± %.4f'%(np.mean(ms),np.std(ms)/2),flush=True)
