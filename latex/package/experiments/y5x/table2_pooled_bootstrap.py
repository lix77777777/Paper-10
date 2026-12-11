#!/usr/bin/env python3
"""Pooled bootstrap for the two largest rows of the finite-sample cubic quantile table.

For each size, Appendix A pools the following two independent streams:

  n=3200: sharp_cubic_mc_lg.jsonl (2000) + sharp_cubic_mc_lg2.jsonl (6000)
  n=6400: sharp_cubic_mc_lg.jsonl (1500) + sharp_cubic_mc_lg2.jsonl (6500)

The smaller exploratory rows in sharp_cubic_mc.jsonl are not included.
There is no pre-run frozen protocol for this high-seed Monte Carlo; the
n=3200/6400 samples were extended after the first streams. The intervals
below are descriptive percentile bootstrap intervals, not a certified
sampling-error bound.

Procedure (documented here so the printed intervals can be regenerated):
  - statistic: ordinary sample median (mean of the two central values when N
    is even);
  - B = 10000 resamples with replacement of size N;
  - 95% interval = the 2.5 and 97.5 percentiles of the bootstrap medians,
    using NumPy's linear quantile;
  - RNG: numpy.random.default_rng(20261119).

Run from this directory:
  python3 table2_pooled_bootstrap.py
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
STREAMS = {
    3200: [("sharp_cubic_mc_lg.jsonl", 2000), ("sharp_cubic_mc_lg2.jsonl", 6000)],
    6400: [("sharp_cubic_mc_lg.jsonl", 1500), ("sharp_cubic_mc_lg2.jsonl", 6500)],
}
SEED = 20261119
B = 10000


def median(a: np.ndarray) -> float:
    a = np.sort(a)
    m = a.size
    if m % 2:
        return float(a[m // 2])
    return float(0.5 * (a[m // 2 - 1] + a[m // 2]))


def load(n: int) -> np.ndarray:
    xs = []
    for fn, expect in STREAMS[n]:
        recs = [json.loads(l) for l in (ROOT / fn).open() if l.strip()]
        recs = [r for r in recs if r["n"] == n]
        if len(recs) != expect:
            raise SystemExit(f"{fn} n={n}: got {len(recs)} expected {expect}")
        xs.extend(r["risk_over_n"] for r in recs)
    return np.asarray(xs, dtype=float)


def main() -> None:
    rng = np.random.default_rng(SEED)
    out = {}
    for n in (3200, 6400):
        x = load(n)
        med = median(x)
        q10, q25, q75 = np.quantile(x, [0.10, 0.25, 0.75], method="linear")
        pgt1 = float(np.mean(x > 1.0))
        boots = np.empty(B)
        for b in range(B):
            boots[b] = median(rng.choice(x, size=x.size, replace=True))
        lo, hi = np.quantile(boots, [0.025, 0.975], method="linear")
        rec = {
            "n": n,
            "N": int(x.size),
            "median": med,
            "ci95": [float(lo), float(hi)],
            "q10": float(q10),
            "q25": float(q25),
            "q75": float(q75),
            "P_gt_1": pgt1,
            "seed": SEED,
            "B": B,
        }
        out[str(n)] = rec
        print(
            f"n={n} N={x.size} median={med:.6f} CI=({lo:.6f},{hi:.6f}) "
            f"q10={q10:.6f} q25={q25:.6f} q75={q75:.6f} P(R/n>1)={pgt1:.6f}"
        )
    dest = ROOT / "table2_pooled_bootstrap.json"
    dest.write_text(json.dumps(out, indent=2) + "\n")
    print("wrote", dest)


if __name__ == "__main__":
    main()
