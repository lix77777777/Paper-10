"""Replay spacing.jsonl designs; compare exact Matérn risk to close-pair predictors
and to the periodic cubic-spline interpolant's exact L2 risk.
Coordinates are the same float64 draws that hp1d_exact converted to arb.
"""
import json, math, sys
import numpy as np
from collections import defaultdict
from scipy.interpolate import CubicSpline

TWO_PI = 2*math.pi

def median(xs):
    xs=np.sort(np.asarray(xs,float))
    m=len(xs)
    return float(xs[m//2] if m%2 else 0.5*(xs[m//2-1]+xs[m//2]))

def close_pair_geometry(X, y):
    X=np.asarray(X,float); y=np.asarray(y,float)
    n=len(X)
    order=np.argsort(X)
    Xs, ys = X[order], y[order]
    gaps=np.diff(Xs, append=Xs[0]+TWO_PI)
    j=int(np.argmin(gaps))  # closest pair is (j, j+1)
    h=float(gaps[j])
    Lleft=float(gaps[j-1])
    Lright=float(gaps[(j+1)%n])
    ya, yb = float(ys[j]), float(ys[(j+1)%n])
    dy=yb-ya
    Ltyp=(Lleft+Lright)/2
    return dict(h=h, Lleft=Lleft, Lright=Lright, Ltyp=Ltyp, dy=dy,
                ya=ya, yb=yb, j=j, gaps=gaps, Xs=Xs, ys=ys)

def cubic_periodic_risk(X, y):
    """(1/2π) ∫ f^2 for the periodic cubic spline interpolant of (X,y) on the circle."""
    g=close_pair_geometry(X,y)
    Xs, ys = g['Xs'], g['ys']
    # unwrap one period and append the first point
    xx=np.concatenate([Xs, [Xs[0]+TWO_PI]])
    yy=np.concatenate([ys, [ys[0]]])
    cs=CubicSpline(xx, yy, bc_type='periodic')
    # on each interval, cubic p(t)=a + b dt + c dt^2 + d dt^3, integrate p^2 exactly
    acc=0.0
    coef=cs.c  # shape (4, n): d,c,b,a for each interval (scipy: highest degree first)
    hs=np.diff(xx)
    # p(t)= d t^3 + c t^2 + b t + a, ∫_0^h p^2
    # use antiderivative of squares and cross terms
    d,c,b,a = coef[0], coef[1], coef[2], coef[3]
    # ∫_0^h (a + b t + c t^2 + d t^3)^2 dt
    # = a^2 h + a b h^2 + (2ac+b^2) h^3/3 + (ad+bc) h^4/2 + (2bd+c^2) h^5/5 + c d h^6/3 + d^2 h^7/7
    h=hs
    acc = (a*a*h + a*b*h**2 + (2*a*c + b*b)*h**3/3
           + (a*d + b*c)*h**4/2 + (2*b*d + c*c)*h**5/5
           + (c*d)*h**6/3 + (d*d)*h**7/7).sum()
    return float(acc/TWO_PI), g

def load_spacing(path='/workspace/paper10/y5x/spacing.jsonl'):
    recs=[]
    for l in open(path):
        recs.append(json.loads(l))
    return recs

def replay(n, seed):
    r=np.random.default_rng(seed)
    X=r.uniform(0, TWO_PI, n)
    y=r.normal(size=n)
    return X,y

if __name__=='__main__':
    recs=load_spacing()
    groups=defaultdict(list)
    print('nu n seed risk h Ltyp dy pred_unit pred_dy cubic_risk risk/unit risk/dy cubic/matern', flush=True)
    for rec in recs:
        n,nu,seed=rec['n'],rec['nu'],rec['seed']
        X,y=replay(n,seed)
        # check mingap if present
        g=close_pair_geometry(X,y)
        if 'mingap' in rec:
            if abs(g['h']-rec['mingap'])>1e-12:
                print('MINGAP_MISMATCH', n,nu,seed,g['h'],rec['mingap'], file=sys.stderr)
        unit = (g['Ltyp']**3) / (g['h']**2)
        pred_dy = (g['dy']**2) * unit
        typn = ((TWO_PI/n)**3) / (g['h']**2)
        cub, _ = cubic_periodic_risk(X,y)
        ratio_unit = rec['risk']/unit if unit else np.nan
        ratio_dy = rec['risk']/pred_dy if pred_dy else np.nan
        ratio_c = cub/rec['risk'] if rec['risk'] else np.nan
        row=dict(nu=nu,n=n,seed=seed,risk=rec['risk'],h=g['h'],Ltyp=g['Ltyp'],
                 dy=g['dy'],unit=unit,pred_dy=pred_dy,typn=typn,cubic=cub,
                 r_unit=ratio_unit,r_dy=ratio_dy,c_over_m=ratio_c)
        groups[(nu,n)].append(row)
        if nu in (0.5,1.5,2.5) and seed==rec.get('seed'):
            pass
    # print per-cell summaries
    print('\n==== cell summaries (median ratios) ====')
    for key in sorted(groups):
        nu,n=key
        rows=groups[key]
        def col(name):
            return median([r[name] for r in rows])
        print(f"nu={nu} n={n} k={len(rows)} med_risk={col('risk'):.6g} "
              f"med(R/Ltyp^3/h^2)={col('r_unit'):.5g} med(R/(dy^2 Ltyp^3/h^2))={col('r_dy'):.5g} "
              f"med(cubic/matern)={col('c_over_m'):.5g} "
              f"med(R)/med(unit)={col('risk')/median([r['unit'] for r in rows]):.5g} "
              f"med(R)/med((2π/n)^3/h^2)={col('risk')/median([r['typn'] for r in rows]):.5g}")

    # pooled spearman for nu=1.5
    from scipy.stats import spearmanr
    print('\n==== pooled nu=1.5 ====')
    rows=[r for k,rs in groups.items() if k[0]==1.5 for r in rs]
    R=np.array([r['risk'] for r in rows])
    U=np.array([r['unit'] for r in rows])
    D=np.array([r['pred_dy'] for r in rows])
    C=np.array([r['cubic'] for r in rows])
    T=np.array([r['typn'] for r in rows])
    print('N',len(rows),
          'spearman(R, Ltyp^3/h^2)', spearmanr(R,U).statistic,
          'spearman(R, dy^2 Ltyp^3/h^2)', spearmanr(R,D).statistic,
          'spearman(R, cubic)', spearmanr(R,C).statistic,
          'spearman(R, (2π/n)^3/h^2)', spearmanr(R,T).statistic)
    print('median R/unit', median(R/U), 'median R/pred_dy', median(R/D),
          'median cubic/R', median(C/R))
    # also nu=0.5 control should collapse
    for nu in (0.5,2.5):
        rows=[r for k,rs in groups.items() if k[0]==nu for r in rs]
        if not rows: continue
        R=np.array([r['risk'] for r in rows]); U=np.array([r['unit'] for r in rows])
        print(f'nu={nu} N={len(rows)} spearman(R,unit)={spearmanr(R,U).statistic:.4g} median(R/unit)={median(R/U):.4g}')
