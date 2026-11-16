# Eigenframework (Gaussian-equivalent) prediction for noise-only ridgeless risk, spectrum (kap^2+|k|^2)^-s on Z^d
import numpy as np, math, sys, json
from scipy.optimize import brentq
from scipy.special import gamma
def shells(d,M):  # counts of k in Z^d with |k|^2 = m, m=0..M
    c1=np.zeros(M+1); r=np.arange(int(math.isqrt(M))+1); c1[r*r]=2; c1[0]=1
    out=c1.copy()
    for _ in range(d-1):
        L=2*M+2; f=np.fft.rfft(out,L)*np.fft.rfft(c1,L); out=np.rint(np.fft.irfft(f,L)[:M+1])
    return out
def pred(d,n,kap,nu,M=None):
    s=nu+d/2; M=M or (int(4e12) if d==1 else int(min(4e6, (60*n**(1/d)+10)**2)))
    if d==1:
        kk=np.arange(2**21+1.); m=kk*kk; cnt=np.r_[1.,2*np.ones(2**21)]; M=m[-1]
    else:
        cnt=shells(d,M); m=np.arange(M+1.)
    lam=(kap**2+m)**(-s); lam=lam/(lam*cnt).sum()
    R=math.sqrt(M); Sd=2*math.pi**(d/2)/gamma(d/2)
    # tail beyond radius R (continuum approx), lam normalised by same constant
    norm=1/((kap**2+m)**(-s)*cnt).sum()
    from scipy.integrate import quad
    tail1=lambda kr: norm*Sd*quad(lambda r: r**(d-1)*(kap**2+r*r)**(-s),R,np.inf)[0]
    T1=tail1(0)
    def F(k): return (cnt*lam/(lam+k)).sum()+T1/k-n   # tail: lam<<k
    k=brentq(F,1e-30,1e3,xtol=1e-300,rtol=1e-14,maxiter=500)
    S2=(cnt*lam**2/(lam+k)**2).sum()
    E0=n/(n-S2); return E0-1, k
if __name__=='__main__':
    for d in [1,2,3]:
        for nu in [0.5,1.5,2.5]:
            print(d,nu,[round(pred(d,n,3.0,nu)[0],4) for n in [500,1000,2000,4000]],'asymptote 2nu/d=',2*nu/d,flush=True)
