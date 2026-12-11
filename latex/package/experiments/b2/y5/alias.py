# Exact noise-only ridgeless risk for EQUISPACED points, spectrum |k|^-alpha (aliasing formula, n->inf)
import numpy as np
from mpmath import mp, zeta, quad, mpf
mp.dps=30
def S(b,t): return zeta(b,t)+zeta(b,1-t)   # sum_m |t+m|^-b, Hurwitz
def E(a): return quad(lambda t: S(2*a,t)/S(a,t)**2,[0,mpf(1)/2,1])
for a in [1.25,1.5,2,3,4,6,8,16]:
    print(a, float(E(a)), 'eigenframework', a-1)
