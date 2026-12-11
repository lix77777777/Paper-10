#!/usr/bin/env python3
"""Score Part A using official valid seeds + high-precision reruns of previously unresolved seeds."""
import json, math
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
OFFICIAL = HERE.parent / "y5x" / "d2clean_parta.jsonl"
RERUN = HERE / "rerun.jsonl"
GATE = 1e-10

def midavg(xs):
    xs = sorted(xs)
    m = len(xs)
    if m == 0:
        return None
    if m % 2:
        return xs[m//2]
    return 0.5*(xs[m//2-1] + xs[m//2])

def ols_slope(ns, ys):
    # slope of y vs ln n
    x = [math.log(n) for n in ns]
    n = len(x)
    mx = sum(x)/n
    my = sum(ys)/n
    sxx = sum((xi-mx)**2 for xi in x)
    sxy = sum((xi-mx)*(yi-my) for xi,yi in zip(x,ys))
    slope = sxy/sxx
    intercept = my - slope*mx
    yhat = [intercept + slope*xi for xi in x]
    sst = sum((yi-my)**2 for yi in ys)
    sse = sum((yi-yh)**2 for yi,yh in zip(ys,yhat))
    r2 = 1 - sse/sst if sst else float('nan')
    # residual se
    df = n-2
    sigma2 = sse/df if df>0 else float('nan')
    se = math.sqrt(sigma2/sxx) if df>0 else float('nan')
    return slope, se, r2, intercept

official = [json.loads(l) for l in OFFICIAL.read_text().splitlines() if l.strip()]
rerun_rows = []
if RERUN.exists():
    # last record per (n,nu,seed) wins
    seen = {}
    for l in RERUN.read_text().splitlines():
        if l.strip():
            r = json.loads(l)
            seen[(r['n'], float(r['nu']), r['seed'])] = r
    rerun_rows = list(seen.values())

# Build combined Part A nu=3/2
rows = []
for r in official:
    if float(r['nu']) != 1.5:
        continue
    key = (r['n'], 1.5, r['seed'])
    rec = dict(n=r['n'], seed=r['seed'], source='official', official_status=r['status'],
               official_risk=r['risk'], official_relres=r['relres'], official_cmax=r['cmax'])
    # if official already valid, keep it
    if r['status']=='ok' and r['relres'] < GATE:
        rec.update(risk=r['risk'], relres=r['relres'], status='ok', cmax=r['cmax'])
        rows.append(rec)
        continue
    # else need rerun
    rec['needs_rerun'] = True
    rows.append(rec)

rerun_map = {(r['n'], float(r['nu']), r['seed']): r for r in rerun_rows}
for rec in rows:
    if rec.get('needs_rerun'):
        rr = rerun_map.get((rec['n'], 1.5, rec['seed']))
        if not rr:
            rec.update(status='MISSING', risk=None, relres=None)
        else:
            rec.update(status=rr['status'], risk=rr.get('risk'), relres=rr.get('relres'),
                       cmax=rr.get('cmax'), method=rr.get('method'), source='rerun',
                       rerun=rr)

# also include any rerun-only? no

by_n = defaultdict(list)
for rec in rows:
    by_n[rec['n']].append(rec)

print("n  planned valid  valid_median  all_median  max_relres  notes")
med_valid = {}
med_all = {}
summary = {}
for n in sorted(by_n):
    recs = sorted(by_n[n], key=lambda r: r['seed'])
    planned = len(recs)
    valid = [r for r in recs if r.get('status')=='ok' and r.get('relres') is not None and r['relres']<GATE]
    missing = [r for r in recs if r.get('status') in ('MISSING','UNRESOLVED') or r.get('risk') is None]
    risks_v = [r['risk'] for r in valid]
    risks_all = [r['risk'] for r in recs if r.get('risk') is not None]
    mv = midavg(risks_v)
    ma = midavg(risks_all)
    med_valid[n] = mv
    med_all[n] = ma
    maxr = max((r['relres'] for r in valid), default=None)
    note = f"missing={[(r['seed'], r.get('status')) for r in missing]}" if missing else ""
    print(f"{n:5d} {planned:3d} {len(valid):3d}  {mv}  {ma}  {maxr}  {note}")
    summary[n] = dict(planned=planned, valid=len(valid),
                      valid_median=mv, all_median=ma,
                      seeds=[{k:r.get(k) for k in ('seed','status','risk','relres','source','method','cmax','official_risk','official_relres')} for r in recs])

# OLS on valid medians, include n only if valid count > 0
ns = [n for n in sorted(med_valid) if med_valid[n] is not None]
ys = [med_valid[n] for n in ns]
if len(ns) >= 2:
    slope, se, r2, intercept = ols_slope(ns, ys)
    print(f"\nOLS valid median vs ln n over {ns}: slope={slope:.6f} se={se:.6f} r2={r2:.4f} intercept={intercept:.6f}")
    if 8000 in med_valid and med_valid[8000] is not None and 1000 in med_valid:
        print(f"median(8000)-median(1000) = {med_valid[8000]-med_valid[1000]:.6f}   clause: > 0.2")
    if 4000 in med_valid and med_valid[4000] is not None and 1000 in med_valid:
        print(f"median(4000)-median(1000) = {med_valid[4000]-med_valid[1000]:.6f}")
    # verdict
    h_slope = slope >= 0.15
    if 8000 in med_valid and med_valid[8000] is not None:
        large = med_valid[8000] > med_valid[1000] + 0.2
        print(f"H-SUPPORTED requires slope>=0.15 ({h_slope}) AND median(8000)>median(1000)+0.2 ({large})")
        if h_slope and large:
            verdict = "H-SUPPORTED"
        elif abs(slope) < 0.08:
            verdict = "TEMPERED"
        else:
            verdict = "INCONCLUSIVE"
    else:
        verdict = "INCOMPLETE (n=8000 not fully valid)"
    print("VERDICT", verdict)

out = HERE / "score.json"
out.write_text(json.dumps(dict(by_n=summary, ns=ns, med_valid=med_valid, med_all=med_all), indent=2, default=str))
print("wrote", out)
