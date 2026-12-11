"""Percentile intervals using the Table 1 seed records and median resamples."""
from collections import defaultdict
import json
from pathlib import Path
import runpy

import numpy as np


def main():
    experiments = Path(__file__).resolve().parents[2] / "experiments" / "y5x"
    pooled = runpy.run_path(str(experiments / "table2_pooled_bootstrap.py"))
    saved = json.loads((experiments / "table2_pooled_bootstrap.json").read_text())
    small = defaultdict(list)
    for line in (experiments / "sharp_cubic_mc_hi.jsonl").read_text().splitlines():
        row = json.loads(line)
        small[row["n"]].append(row["risk_over_n"])

    # The small-size runs reset the RNG at each n. The two pooled sizes
    # share one RNG stream, as in the archived median bootstrap.
    pooled_rng = np.random.default_rng(pooled["SEED"])
    levels = [0.10, 0.25, 0.50, 0.75]
    names = ["q10", "q25", "median", "q75", "P_gt_1"]
    result = {}
    for n in sorted(set(small) | set(pooled["STREAMS"])):
        if n in small:
            values = np.asarray(small[n])
            draws, seed = 2000, 0
            rng = np.random.default_rng(seed)
        else:
            values = pooled["load"](n)
            draws, seed = pooled["B"], pooled["SEED"]
            rng = pooled_rng

        batches = []
        for start in range(0, draws, 50):
            batch = min(50, draws - start)
            samples = rng.choice(values, size=(batch, len(values)), replace=True)
            quantiles = np.quantile(samples, levels, axis=1, method="linear").T
            fractions = np.mean(samples > 1, axis=1)
            batches.append(np.column_stack((quantiles, fractions)))
        limits = np.quantile(np.concatenate(batches), [0.025, 0.975], axis=0).T
        points = [*np.quantile(values, levels), np.mean(values > 1)]
        stats = {name: {"estimate": float(point), "percentile_95": interval.tolist()}
                 for name, point, interval in zip(names, points, limits)}
        if n in pooled["STREAMS"]:
            np.testing.assert_allclose(limits[2], saved[str(n)]["ci95"], rtol=1e-14)
        result[n] = {"seeds": len(values), "resamples": draws, "rng_seed": seed,
                     "statistics": stats}
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
