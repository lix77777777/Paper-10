"""Refit the two-dimensional slopes using the archived stratified seed bootstrap."""
import json
from pathlib import Path
import runpy

BASE = Path(__file__).resolve().parent.parent / "seed-summaries"
analysis = runpy.run_path(str(BASE / "summarise.py"))
sizes = [250, 500, 1000, 2000, 4000, 8000]

# The preliminary experiment used a test-location mean named 'meas'.
mc = [dict(n=row["n"], seed=row["seed"], risk=row["meas"])
      for row in analysis["rows"]("d2.jsonl")
      if row["nu"] == 1.5 and row["relres"] < 1e-8]
assert [sum(row["n"] == n for row in mc) for n in sizes] == [8, 8, 8, 8, 4, 3]
complete = analysis["score_recovered"]()

# Pass all recovered records to preserve the same seed strata as the full
# analysis. Only the sizes used in the slope fit change.
results = {}
for name, records, fit_sizes in [
    ("preliminary_mc", mc, sizes),
    ("recovered_without_8000", complete, sizes[:-1]),
]:
    fit = analysis["seed_summary"](records, fit_sizes, log_risk=False)
    keys = ["sizes_in_fit", "slope", "residual_slope_se", "slope_seed_percentiles"]
    if 8000 in fit_sizes:
        # Second decision statistic of the preliminary test: median(8000) - median(1000).
        keys.append("median_increase_seed_percentiles")
    results[name] = {key: fit[key] for key in keys}
results["resamples"] = analysis["N_BOOT"]
results["bootstrap_seed"] = analysis["RNG_SEED"]
print(json.dumps(results, indent=2, allow_nan=False))
