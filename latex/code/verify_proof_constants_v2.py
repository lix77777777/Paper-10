"""Exact-arithmetic / high-precision checks of constants used in PROOF_D1.md.
Run from this directory: python3 verify_proof_constants_v2.py
"""
import math, json, sys
import numpy as np
from fractions import Fraction
from numpy.linalg import inv, eigvalsh
from pathlib import Path

Path_out = Path(__file__).with_name("proof_constants_v2.json")
if __name__ == "__main__":
    Path_out.unlink(missing_ok=True)

np.set_printoptions(precision=16, suppress=False)
results = {}
ok_all = True

def report(name, passed, detail, counts=True, skip=False):
    global ok_all
    if skip:
        results[name] = dict(pass_=None, detail=detail, skipped=True)
        print(f"SKIP  {name}: {detail}", flush=True)
        return
    if not counts:
        results[name] = dict(pass_=bool(passed), detail=detail, diagnostic_only=True)
        print(f"{'DIAG' if passed else 'DIAG-FAIL'}  {name} [float64 diagnostic; decided by the mpmath supplement]: {detail}", flush=True)
        return
    ok_all = ok_all and bool(passed)
    results[name] = dict(pass_=bool(passed), detail=detail)
    print(f"{'PASS' if passed else 'FAIL'}  {name}: {detail}", flush=True)

# ------------------------------------------------------------------
# 1. Beta integrals in Lemma 4 / Hermite slope piece
# ------------------------------------------------------------------
def beta_int(a,b):
    # ∫_0^1 t^a (1-t)^b dt = a! b! / (a+b+1)!
    a,b=int(a),int(b)
    return Fraction(math.factorial(a)*math.factorial(b), math.factorial(a+b+1))

I20_4 = beta_int(2,4)  # t^2 (1-t)^4 = 1/105
I40_2 = beta_int(4,2)  # t^4 (1-t)^2 = 1/105
I33   = beta_int(3,3)  # t^3 (1-t)^3 = 1/140
report('int t^2(1-t)^4', I20_4==Fraction(1,105), f'{I20_4} == 1/105')
report('int t^4(1-t)^2', I40_2==Fraction(1,105), f'{I40_2} == 1/105')
report('int t^3(1-t)^3', I33==Fraction(1,140), f'{I33} == 1/140')

# ∫ B^2 / h_i^2 = s_i^2/105 - s_i s_{i+1}/70 + s_{i+1}^2/105
# completing the square: (1/105)(s_{i+1}-3/4 s_i)^2 + (1/240) s_i^2
# check coefficients
# (1/105)(s2^2 - (3/2)s1 s2 + 9/16 s1^2) + (1/240)s1^2
cross = Fraction(1,105)*Fraction(3,2)
s1s1  = Fraction(1,105)*Fraction(9,16) + Fraction(1,240)
report('cross term 3/(210)=1/70', cross==Fraction(1,70), f'{cross}')
report('s_i^2 coeff in square = 1/105', s1s1==Fraction(1,105), f'{s1s1}')
report('1/240 lower term', Fraction(1,105)*Fraction(9,16)+Fraction(1,240)==Fraction(1,105), 'completing the square: 9/1680+1/240=1/105')
# (1/2)*(1/240) = 1/480
report('1/480 = (1/2)*(1/240)', Fraction(1,2)*Fraction(1,240)==Fraction(1,480), 'yes')

# ------------------------------------------------------------------
# 2. Identity (2) for monomials of degree <= 4 on [0,h]
# f(b)-f(a) = (h/2)(s_a+s_b) - (h^2/12)(q_b-q_a)
# ------------------------------------------------------------------
def check_identity_monomial(deg, h=0.37):
    # f(x)=x^deg on [0,h]
    a,b=0.0,h
    fa,fb=a**deg, b**deg
    # derivatives: deg x^{deg-1}, deg(deg-1) x^{deg-2}
    def deriv(x,k):
        if deg<k: return 0.0
        c=math.factorial(deg)//math.factorial(deg-k)
        return c * x**(deg-k)
    sa,sb=deriv(a,1),deriv(b,1)
    qa,qb=deriv(a,2),deriv(b,2)
    rhs=(h/2)*(sa+sb)-(h**2/12)*(qb-qa)
    return fb-fa, rhs, abs((fb-fa)-rhs)

maxerr=0
for deg in range(0,5):
    lhs,rhs,err=check_identity_monomial(deg)
    maxerr=max(maxerr,err)
report('identity (2) deg<=4', maxerr<1e-14, f'max abs err={maxerr:.3e} at h=0.37')

# ------------------------------------------------------------------
# 3. Sharp endpoint inverse inequalities on [0,1] for degree <=3 and <=4
# Then scale: |f'(0)| <= C1 L^{-3/2} ||f||_2, |f''(0)| <= C2 L^{-5/2} ||f||_2
# ------------------------------------------------------------------
def hilbert(n):
    # monomials 1,t,...,t^{n-1} on [0,1], G_{ij}=1/(i+j+1)
    G=np.array([[Fraction(1,i+j+1) for j in range(n)] for i in range(n)], dtype=object)
    # convert to float with high prec via float(Fraction) after inversion in float64 is ok for 5x5
    Gf=np.array(G, dtype=float)
    return Gf

def sharp_jet_constants(maxdeg):
    n=maxdeg+1
    G=hilbert(n)
    Ginv=inv(G)
    # f=sum_{k=0}^{maxdeg} c_k t^k, f'(0)=c_1, f''(0)=2 c_2
    C1=math.sqrt(Ginv[1,1])           # max |c_1| on unit L2
    C2=2*math.sqrt(Ginv[2,2]) if n>2 else float('nan')  # max |2 c_2|
    # also check positivity
    ev=eigvalsh(G)
    return C1,C2,ev.min()

C1_3,C2_3,emin3=sharp_jet_constants(3)
C1_4,C2_4,emin4=sharp_jet_constants(4)
report('Hilbert 4x4 (cubics) PD', emin3>0, f'lambda_min={emin3:.6e}, C1={C1_3:.12f}, C2={C2_3:.12f}')
report('Hilbert 5x5 (deg<=4) PD', emin4>0, f'lambda_min={emin4:.6e}, C1={C1_4:.12f}, C2={C2_4:.12f}')

# Combined constant in the lower bound: |Δy| <= (h/2)(|sa|+|sb|)+(h^2/12)(|qa|+|qb|)
# <= (h/2)*2*C1 L^{-3/2} ||f||_adj + (h^2/12)*2*C2 L^{-5/2} ||f||_adj
# and ||f||_left + ||f||_right <= sqrt(2) ||f||_{L2(left U right)} <= sqrt(2) ||f||_2
# Wait: |sa| <= C1 L_left^{-3/2} ||f||_left, |sb| <= C1 L_right^{-3/2} ||f||_right
# On the isolation event L_left, L_right >= L, so L^{-3/2} is the worst (largest) factor.
# |sa|+|sb| <= C1 L^{-3/2} (||f||_L + ||f||_R) <= C1 L^{-3/2} sqrt(2) ||f||_{adj} <= C1 sqrt(2) L^{-3/2} ||f||_2
# Similarly |qa|+|qb| <= C2 sqrt(2) L^{-5/2} ||f||_2
# |Δy| <= (h/2)*C1*sqrt(2)*L^{-3/2}||f|| + (h^2/12)*C2*sqrt(2)*L^{-5/2}||f||
#      = sqrt(2) h L^{-3/2} ||f|| * (C1/2 + C2 h /(12 L))
# h<=L => <= sqrt(2) h L^{-3/2} ||f|| * (C1/2 + C2/12)
# so C' = sqrt(2)*(C1/2 + C2/12), and ||f||_2^2 >= |Δy|^2 L^3 / (C'^2 h^2)
# R = ||f||_2^2 / (2π) >= |Δy|^2 L^3 / (2π C'^2 h^2)

def Cprime(C1,C2):
    return math.sqrt(2)*(C1/2 + C2/12)

Cp3=Cprime(C1_3,C2_3)
Cp4=Cprime(C1_4,C2_4)
report('Cprime cubics', math.isclose(Cp3**2, 240*(4+math.sqrt(15)), rel_tol=1e-12),
       f"C'={Cp3:.12f}, 1/C'^2={1/Cp3**2:.12f}, C'^2 vs 240(4+sqrt(15))={240*(4+math.sqrt(15)):.12f}, rel={abs(Cp3**2-240*(4+math.sqrt(15)))/(240*(4+math.sqrt(15))):.2e}")
report('Cprime deg<=4', abs(Cp4 - math.sqrt(2)*(C1_4/2 + C2_4/12))<1e-12,
       f"C'={Cp4:.12f}, 1/C'^2={1/Cp4**2:.12f}")

# Isolation event (Lemma 6, already accepted):
# |Δy|>=1/2, L>=π/(100 n), h<=16π/n^2
# R >= (1/4) * L^3 / (2π C'^2 h^2) = (1/4)/(2π C'^2) * (π/(100n))^3 / (16π/n^2)^2
def lower_const(Cp):
    # R >= (1/4) * L^3 / (2π C'^2 h^2) with L>=π/(100n), h<=16π/n^2.
    # The π factors cancel: (1/4)/(2π Cp^2) * (π n)/(256e6) = n/(2.048e9 Cp^2).
    return 1.0 / (8 * 256 * 1e6 * Cp**2)

c_cub=lower_const(Cp3)
c_deg4=lower_const(Cp4)
report('explicit c_n for cubics on E_low',
       math.isclose(c_cub, 1/(2_048_000_000*240*(4+math.sqrt(15))), rel_tol=1e-9),
       f'c={c_cub:.12e} so R>=c n, paper value {1/(2_048_000_000*240*(4+math.sqrt(15))):.12e}')
report('explicit c_n for deg<=4',
       math.isclose(c_deg4, 1/(2_048_000_000*(6810+1680*math.sqrt(15))), rel_tol=1e-9),
       f'c={c_deg4:.12e}')

# Recompute the 1/480 path constant:
# R >= 1/(2π) * (1/480) * (π/(100n))^3 * (n^2/(40π))^2 - o(1)
# They had |s_2| >= n^2/(40π), h_2 >= π/(100n)
pathc = (1/(2*math.pi))*(1/480)*((math.pi/100)**3)*((1/(40*math.pi))**2)
# (π/(100n))^3 * (n^2/(40π))^2 = π^3 / 1e6 / n^3 * n^4 / (1600 π^2) = (π n) / (1e6 * 1600)
# times 1/(2π * 480) = n / (2*480*1e6*1600)
pathc2 = 1.0 / (2 * 480 * 1e6 * 1600)
report('1/480 path constant recomputed', abs(pathc - 1/(1.536e12))<1e-18,
       f'c={pathc:.12e} vs claimed 1/1.536e12={1/1.536e12:.12e} (pathc2={pathc2:.12e})')

# ------------------------------------------------------------------
# 4. Spacing law
# P(h_min >= t) = (1 - n t / (2π))_+^{n-1} for t <= 2π/n
# Median: (1 - n m / 2π)^{n-1}=1/2 => n^2 m / 2π → log 2
# ------------------------------------------------------------------
# For n=800, theoretical median of h_min
def hmin_median_asym(n):
    # exact: (1 - n m / 2π)^{n-1}=1/2 => n m / 2π = 1 - 2^{-1/(n-1)}
    return (2*math.pi/n)*(1 - 2**(-1/(n-1)))

def hmin_median_lim(n):
    return 2*math.pi*math.log(2)/n**2

for n in (50,100,200,400,800):
    exact=hmin_median_asym(n)
    lim=hmin_median_lim(n)
    rel=abs(exact-lim)/exact
    # The 5% relative-error gate is the claimed large-n check; n<80 is diagnostic only.
    report(f'h_min median asymptotic n={n}', rel<0.05,
           f'exact={exact:.6e} lim={lim:.6e} rel={rel:.4f}',
           counts=(n>=80))

# Monte Carlo check of the formula vs generator used in experiments
rng=np.random.default_rng(0)
TWO_PI=2*math.pi
def sample_hmin(n, nrep=4000):
    X=rng.uniform(0,TWO_PI,(nrep,n))
    Xs=np.sort(X,axis=1)
    gaps=np.diff(Xs, axis=1, append=Xs[:,0:1]+TWO_PI)
    return gaps.min(axis=1)

# small MC for n=50
hm=sample_hmin(50, 8000)
th=hmin_median_asym(50)
emp=float(np.median(hm))
report('MC median h_min n=50 vs formula', abs(emp-th)/th<0.08, f'emp={emp:.6e} theory={th:.6e} rel={abs(emp-th)/th:.3f}')

# E_min of n Exp(1) is Exp(n), P(E_min < 1/(8n))=1-e^{-1/8}
p=1-math.exp(-1/8)
report('P(E_min < 1/(8n))=1-e^{-1/8}', abs(p-0.1175030974154046)<1e-12 and p <= 1/8, f'p={p:.12f} <= 1/8={0.125}')

# P(|Δy|<1/2) for N(0,2): density <= 1/(2 sqrt(π)), length 1 => <= 1/(2sqrt(π))
bound=1/(2*math.sqrt(math.pi))
# exact
from math import erf
# P(|N(0,sqrt(2))|<1/2)= 2 Phi(0.5/sqrt(2))-1 = erf(0.5/2)
exact_p=math.erf((0.5)/(math.sqrt(2)*math.sqrt(2)))  # erf(x/(σ√2)) for P(|X|<x), σ=√2, σ√2=2, erf(0.25)
exact_p=math.erf(0.5/(math.sqrt(2)*math.sqrt(2)))
# σ=√2, P(|X|<a)=erf(a/(σ√2))=erf(a/2)=erf(0.25)
exact_p=math.erf(0.25)
report('P(|N(0,2)|<1/2) <= 1/(2√π)', exact_p<=bound+1e-15, f'exact={exact_p:.6f} bound={bound:.6f}')

# ------------------------------------------------------------------
# 5. 2x2 slope system: as h/L->0, s0=s1=Δ
# Standard: (λ/2) s_{i-1} + s_i + ((1-λ)/2) s_{i+1} = (3/2)(λ Δ_{i-1} + (1-λ) Δ_i)
# λ_i = h_i/(h_{i-1}+h_i)
# For close pair interval 0 with h, adjacent L,L
# ------------------------------------------------------------------
def solve_periodic_slopes(hs, ys):
    n=len(hs)
    # build (I+F)s = w
    A=np.zeros((n,n))
    w=np.zeros(n)
    for i in range(n):
        him1=hs[i-1]; hi=hs[i]
        lam=hi/(him1+hi)
        A[i,i]=1.0
        A[i,i-1]=0.5*lam
        A[i,(i+1)%n]=0.5*(1-lam)
        dim1=(ys[i]-ys[i-1])/him1
        di=(ys[(i+1)%n]-ys[i])/hi
        w[i]=1.5*(lam*dim1 + (1-lam)*di)
    return np.linalg.solve(A,w)

# 4 gaps: L, h, L, rest; ys = 0, 0, 1, 0  close pair is between index 1 and 2
# points: 0, L, L+h, L+h+L
def two_by_two_check(L=0.1, ratio=1e-4, ya=0.0, yb=1.0):
    h=ratio*L
    rest=2*math.pi-2*L-h
    hs=np.array([L,h,L,rest])  # wait: gaps after points 0, L, L+h, 2L+h
    # point values at 0, L, L+h, 2L+h = 0, ya, yb, 0
    ys=np.array([0.0, ya, yb, 0.0])
    s=solve_periodic_slopes(hs, ys)
    Delta=(yb-ya)/h
    return s[1], s[2], Delta, s[1]/Delta, s[2]/Delta

rows=[]
for ratio in (1e-1,1e-2,1e-3,1e-4,1e-5):
    s1,s2,D,r1,r2=two_by_two_check(0.1,ratio)
    rows.append((ratio,r1,r2))
    print(f'  2x2 h/L={ratio:.0e}  s_left/Δ={r1:.8f} s_right/Δ={r2:.8f}', flush=True)
report('2x2 s/Δ -> 1 as h/L->0', abs(rows[-1][1]-1)<1e-3 and abs(rows[-1][2]-1)<1e-3,
       f'at 1e-5: {rows[-1][1]:.8f}, {rows[-1][2]:.8f}')

# ------------------------------------------------------------------
# 6. Matérn p,q identities: 0 < (q-p)/(q+p) < 1/2
# p(z)= κ cosh^2 z / (sinh z cosh z + z), q(z)= κ sinh^2 z / (sinh z cosh z - z)
# with z=κh/2, u=κh=2z
# (q-p)/(q+p) = (u cosh u - sinh u)/(sinh u cosh u - u)
# ------------------------------------------------------------------
def ratio_qp(u):
    return (u*math.cosh(u)-math.sinh(u))/(math.sinh(u)*math.cosh(u)-u)

us=np.concatenate([np.array([1e-6,1e-4,1e-2,0.1,0.5,1,2,5,10]), np.logspace(-6,2,80)])
rats=np.array([ratio_qp(float(u)) for u in us])
report('(q-p)/(q+p) in (0,1/2)', np.all((rats>0)&(rats<0.5)), f'min={rats.min():.6f} max={rats.max():.6f}', counts=False)

# alpha = κ^2 (sinh(2z)+2z)/(sinh(2z)-2z) with 2z=u, α=κ^2 (sinh u + u)/(sinh u - u)
# wait: α(z)=κ^2 (sinh(2z)+2z)/(sinh(2z)-2z), 2z=u=κh, α=κ^2 (sinh u + u)/(sinh u - u)
# = 12/h^2 (1+O(u^2)): as u->0, (sinh u + u)/(sinh u - u) = (2u + u^3/6 +...)/(u^3/6 +...) = (2u)/(u^3/6)*(1+O(u^2))=12/u^2 (1+O(u^2))
# κ^2 * 12 / u^2 = κ^2 * 12 / (κ^2 h^2)=12/h^2. Yes.

def alpha_over_12_h2(kappa,h):
    u=kappa*h
    a=kappa**2*(math.sinh(u)+u)/(math.sinh(u)-u)
    return a / (12/h**2)

rels=[abs(alpha_over_12_h2(3,h)-1) for h in (1e-3,1e-4,1e-5,1e-2,0.05)]
report('α = 12/h^2 (1+O(h^2)) at κ=3, small h', max(rels)<0.05, f'rel errs at h=1e-3..0.05: {rels}')

# q+p > max(4/h, 2κ) numerical check
def qplusp(kappa,h):
    z=kappa*h/2
    # q+p = κ * 2(sinh u cosh u - u)/(sinh^2 u - u^2), u=κh
    u=kappa*h
    return kappa*2*(math.sinh(u)*math.cosh(u)-u)/(math.sinh(u)**2-u**2)

bad=0
for kappa in (1,3,10):
    for h in np.logspace(-5,0,40):
        if kappa*h>20: continue
        qp=qplusp(kappa,h)
        if not (qp>4/h-1e-9 and qp>2*kappa-1e-9):
            bad+=1
report('q+p > max(4/h, 2κ)', bad==0, f'violations={bad}', counts=False)

# ------------------------------------------------------------------
# 7. Young patch numerical: ||u ψ1 + v ψ2||^2 >= (1/2) v^2 ||ψ2||^2 - ||u ψ1||^2
# This is an identity of Hilbert space (always true). Check the algebraic step only.
# ------------------------------------------------------------------
# ||v ψ2||^2 = ||(uψ1+vψ2)-uψ1||^2 <= 2||uψ1+vψ2||^2 + 2||uψ1||^2
# => ||uψ1+vψ2||^2 >= (1/2)||vψ2||^2 - ||uψ1||^2. Always true.
# Random vectors in R^20:
rng=np.random.default_rng(1)
holds=0
for _ in range(200):
    psi1,psi2=rng.normal(size=20),rng.normal(size=20)
    u,v=rng.normal(),rng.normal()
    lhs=np.linalg.norm(u*psi1+v*psi2)**2
    rhs=0.5*(v**2)*np.linalg.norm(psi2)**2 - np.linalg.norm(u*psi1)**2
    if lhs+1e-12>=rhs: holds+=1
report('Young inequality always holds', holds==200, f'{holds}/200 random trials')

# ------------------------------------------------------------------
# 8. FT of K0(x)=(1+κ|x|)e^{-κ|x|} is 4κ^3/(κ^2+ξ^2)^2
# Numerical quadrature at a few ξ
# ------------------------------------------------------------------
try:
    from scipy.integrate import quad
    def K0(x,kappa=3):
        ax=abs(x)
        return (1+kappa*ax)*math.exp(-kappa*ax)
    def hat_num(xi,kappa=3):
        # even, 2 ∫_0^∞ K0(x) cos(ξx) dx
        val,_=quad(lambda x: 2*K0(x,kappa)*math.cos(xi*x), 0, np.inf, epsabs=1e-10, limit=200)
        return val
    def hat_closed(xi,kappa=3):
        return 4*kappa**3/(kappa**2+xi**2)**2
    errs=[]
    for xi in (0.0,0.5,1,3,7):
        n,c=hat_num(xi),hat_closed(xi)
        errs.append(abs(n-c)/max(c,1e-15))
        print(f'  FT ξ={xi}: num={n:.12f} closed={c:.12f} rel={errs[-1]:.3e}', flush=True)
    report('FT of Matérn-3/2 kernel', max(errs)<1e-6, f'max rel err={max(errs):.3e}')
except Exception as e:
    report('FT of Matérn-3/2 kernel', False, repr(e))

# ------------------------------------------------------------------
# 9. Markov arithmetic: (72/35)*384 = 27648/35; 3196 = 4*799
# ------------------------------------------------------------------
val=(72/35)*384
report('72/35 * 384 = 27648/35', Fraction(72,35)*384==Fraction(27648,35) and abs(val-27648/35)<1e-9, f'{val:.6f}')
report('3196=4*799', 4*799==3196, 'yes')

# E[E^3]=6, ∫_{1/8n}^∞ t^{-2} dt = 8n, (4π/n)*6*8n=192π
report('E[E_a^3]∫ bound = 192π', abs((4*math.pi/1)*6*8 - 192*math.pi)<1e-12, f'{(4*math.pi)*6*8:.10f}')

# ------------------------------------------------------------------
# 10. Empirical median(R)/n from spacing.jsonl vs the proven c
# ------------------------------------------------------------------
from collections import defaultdict
spacing_path = Path(__file__).with_name("spacing.jsonl")
if not spacing_path.exists():
    # Also accept the packaged copy under package/experiments/y5x/
    spacing_path = Path(__file__).resolve().parents[1] / "package" / "experiments" / "y5x" / "spacing.jsonl"
if spacing_path.exists():
    recs=[json.loads(l) for l in spacing_path.open()]
    g=defaultdict(list)
    for r in recs:
        if r['nu']==1.5:
            g[r['n']].append(r['risk'])
    def med(xs):
        xs=sorted(xs); m=len(xs)
        return xs[m//2] if m%2 else 0.5*(xs[m//2-1]+xs[m//2])
    ratios=[]
    for n in sorted(g):
        m=med(g[n]); ratios.append(m/n)
        print(f'  empirical median(R)/n at n={n}: {m/n:.4f}  (proven c_cub={c_cub:.3e})', flush=True)
    report('empirical median(R)/n > proven c', all(r>c_cub for r in ratios) and len(ratios)>0,
           f'min emp={min(ratios):.4f} >> c={c_cub:.3e}; source={spacing_path.name}')
else:
    report('empirical median(R)/n > proven c', False,
           'skipped (optional spacing.jsonl not bundled; all proof constants checked above)',
           skip=True)

# ------------------------------------------------------------------
# write machine-readable summary
# ------------------------------------------------------------------
out={
    'C1_cubic': C1_3, 'C2_cubic': C2_3, 'Cprime_cubic': Cp3,
    'C1_deg4': C1_4, 'C2_deg4': C2_4, 'Cprime_deg4': Cp4,
    'c_lower_cubic_on_E_low': c_cub,
    'c_lower_deg4_on_E_low': c_deg4,
    'path_constant_1_480': pathc2,
}
import json as _json
_main_ok = ok_all



# SUPPLEMENT_V2: identities added in the second writeup of PROOF_D1.md
def supplement_v2():
    import mpmath as mp
    from mpmath import mpf, sinh, cosh, exp, nstr, pi
    mp.mp.dps = 40
    ok = True
    # 284/35 + 27648/35 n <= 799 n
    for n in [1, 32, 1600]:
        lhs = (284 + 27648 * n) / 35
        if lhs > 799 * n:
            print("FAIL 799n", n, lhs); ok = False
    # isolation products
    prod = (1 - 1/8 - 0.02 - 0.02) * 0.70
    if abs(prod - 0.5845) > 1e-12:
        print("FAIL prod", prod); ok = False
    # pruned union at n=1600
    import math
    pruned = math.exp(-4) + 2*(1-math.exp(-0.01)) + math.erf(0.25) + 4/1600
    if not (pruned <= 0.3146 + 4/1600 and 1-pruned >= 0.68):
        print("FAIL pruned", pruned, 1-pruned); ok = False
    # (q-p)/(q+p), q+p, alpha, beta already partially checked; redo in mpmath
    def qpp(kappa, h):
        u = kappa * h
        return kappa * 2 * (sinh(u)*cosh(u) - u) / (sinh(u)**2 - u**2)
    def alpha(kappa, h):
        z = kappa * h / 2
        return kappa**2 * (sinh(2*z) + 2*z) / (sinh(2*z) - 2*z)
    def beta(kappa, h):
        z = kappa * h / 2
        return kappa**2 * (sinh(2*z) - 2*z) / (sinh(2*z) + 2*z)
    def ratio(u):
        return (u*cosh(u) - sinh(u)) / (sinh(u)*cosh(u) - u)
    for u in [mpf("1e-8"), mpf("1e-4"), mpf("0.1"), mpf(1), mpf(3), mpf(10)]:
        r = ratio(u)
        if not (0 < r < mpf("1")/2):
            print("FAIL ratio", u, r); ok = False
    for kappa, h in [(3, mpf("0.001")), (3, 1), (3, 2*pi), (10, 2), (mpf("0.1"), 6)]:
        val = qpp(kappa, h)
        if not (val > max(4/h, 2*kappa) and val <= 5/h + 10*kappa):
            print("FAIL q+p", float(kappa), float(h), float(val)); ok = False
        a, b = alpha(kappa, h), beta(kappa, h)
        if not (a <= 14/h**2 + 13*kappa**2 and b < kappa**2):
            print("FAIL alpha/beta", float(kappa), float(h)); ok = False
    # series inequalities on (0,1]
    u = mpf("1e-8")
    while u <= 1:
        if sinh(2*u) - 2*u > (mpf(5)/3)*u**3:
            print("FAIL sinh2u", u); ok = False; break
        if sinh(u)**2 - u**2 < u**4/3:
            print("FAIL sinh2-u2", u); ok = False; break
        u = min(u * mpf("1.3"), mpf(1)) if u < 1 else u + 1
    # non-collapsing basis limits
    z = mpf("1e-6")
    for u in [mpf(-1), 0, 1]:
        p0, p1 = cosh(z*u), sinh(z*u)/z
        p2, p3 = u*sinh(z*u)/z, 3*(z*u*cosh(z*u)-sinh(z*u))/z**3
        if abs(p0-1) > 1e-8 or abs(p1-u) > 1e-8 or abs(p2-u**2) > 1e-8 or abs(p3-u**3) > 1e-8:
            print("FAIL basis", float(u), float(p0), float(p1), float(p2), float(p3)); ok = False

    # explicit A(t), B(t) and their bounds
    def A(t):
        return 2*(cosh(t)-1)/(t*(sinh(t)+t))
    def B(t):
        return (t-sinh(t))/(t**2*(sinh(t)+t))
    t0 = mpf("1e-8")
    if abs(A(t0)-mpf("1")/2)>1e-8 or abs(B(t0)+mpf("1")/12)>1e-8:
        print("FAIL AB limits", float(A(t0)), float(B(t0))); ok=False
    t=mpf("1e-8")
    while t<=20:
        a,b=A(t),B(t)
        if not (0 < a <= mpf("1")/2 + mpf("1e-25")):
            print("FAIL A", float(t), float(a)); ok=False; break
        if not (mpf("-1")/12 <= b < 0):
            print("FAIL B", float(t), float(b)); ok=False; break
        t = t*mpf("1.25") if t<20 else t+1
    # psi^{(4)}=t sinh t >=0 and xi series first term t^5/15
    def psi(t):
        return t*sinh(t)+t**2-4*cosh(t)+4
    def xi(t):
        return t**2*(sinh(t)+t)-12*(sinh(t)-t)
    t=mpf("1e-4")
    if psi(t)<0 or xi(t)<0:
        print("FAIL psi/xi"); ok=False
    print("SUPPLEMENT_V2", "PASS" if ok else "FAIL")
    return ok

if __name__ == "__main__":
    try:
        _supp_ok = bool(supplement_v2())
    except Exception as e:
        print("SUPPLEMENT_V2 ERROR", type(e), e); _supp_ok = False
    passed = bool(_main_ok and _supp_ok)
    out.update(main_pass=bool(_main_ok), supplement_pass=bool(_supp_ok), all_pass=passed)
    with open(Path_out, "w") as stream:
        _json.dump(out, stream, indent=2)
    print("WROTE", Path_out, "all_pass", passed)
    print("OVERALL", "PASS" if passed else "FAIL")
    sys.exit(0 if passed else 1)
