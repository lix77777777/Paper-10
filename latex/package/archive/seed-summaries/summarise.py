"""Re-score the archived seed records. Run with python3 -B summarise.py."""
from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy
import shutil
from statistics import mean, stdev
from tempfile import TemporaryDirectory

import numpy as np
from scipy.stats import linregress, rankdata

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parents[1] / "experiments"
Y5X = EXPERIMENTS / "y5x"
N_BOOT = 10000
RNG_SEED = 20261119


def rows(filename):
    return [json.loads(line) for line in (Y5X / filename).read_text().splitlines()]


def score_recovered():
    # The original scorer writes score.json next to its source. Re-run it on
    # linked, read-only inputs in a scratch directory, then check its output.
    source = EXPERIMENTS / "d2_hp_rerun"
    with TemporaryDirectory(dir=HERE) as temp:
        work = Path(temp) / source.name
        work.mkdir()
        (work.parent / "y5x").symlink_to(Y5X, target_is_directory=True)
        (work / "rerun.jsonl").symlink_to(source / "rerun.jsonl")
        script = work / "score.py"
        shutil.copyfile(source / script.name, script)
        with redirect_stdout(StringIO()):
            runpy.run_path(str(script))
        result = json.loads((work / "score.json").read_text())
    assert result == json.loads((source / "score.json").read_text())
    return [dict(seed=r["seed"], risk=r["risk"], n=int(n))
            for n, cell in result["by_n"].items() for r in cell["seeds"]
            if r["status"] == "ok" and r["relres"] < 1e-10]


def interval(values):
    return np.quantile(values, [0.025, 0.975]).tolist()


def seed_summary(records, fit_sizes, *, log_risk, correlation=False):
    # Resample whole seed records within strata with the same planned sizes.
    # The same draw is used wherever a seed recurs.
    rng = np.random.default_rng(RNG_SEED)
    by_seed = defaultdict(dict)
    for r in records:
        assert r["n"] not in by_seed[r["seed"]]
        by_seed[r["seed"]][r["n"]] = r
    strata = defaultdict(list)
    for seed, cells in sorted(by_seed.items()):
        strata[tuple(sorted(cells))].append(seed)
    boot = defaultdict(list)
    gap_boot = defaultdict(list)
    for sizes, seeds in strata.items():
        ids = rng.choice(seeds, size=(N_BOOT, len(seeds)), replace=True)
        for n in sizes:
            indices = np.searchsorted(seeds, ids)
            boot[n].append(np.array([by_seed[s][n]["risk"] for s in seeds])[indices])
            if correlation:
                gaps = np.array([by_seed[s][n]["mingap"] for s in seeds])
                gap_boot[n].append(1 / gaps[indices]**2)
    samples = {n: np.concatenate(parts, axis=1) for n, parts in boot.items()}
    medians = {n: np.median(x, axis=1) for n, x in samples.items()}
    points = {n: np.median([r["risk"] for r in records if r["n"] == n])
              for n in samples}
    x = np.log(fit_sizes)
    y = np.array([points[n] for n in fit_sizes])
    y_boot = np.array([medians[n] for n in fit_sizes])
    if log_risk:
        y, y_boot = np.log(y), np.log(y_boot)
    fit = linregress(x, y)
    centered = x - x.mean()
    slopes = centered @ y_boot / (centered @ centered)
    result = {"sizes_in_fit": fit_sizes, "slope": float(fit.slope),
              "residual_slope_se": float(fit.stderr) if len(x) > 2 else None,
              "slope_seed_percentiles": interval(slopes),
              "median_by_n": {n: [float(points[n]), interval(medians[n])] for n in samples}}
    if 8000 in samples and 1000 in samples:
        result["median_increase_seed_percentiles"] = interval(medians[8000] - medians[1000])
    if correlation:
        def pooled_ranks(parts):
            within = [rankdata(part, axis=1) / part.shape[1] for part in parts]
            return rankdata(np.concatenate(within, axis=1), axis=1)

        def corr(risks, inverse_gaps):
            a, b = pooled_ranks(risks), pooled_ranks(inverse_gaps)
            a -= a.mean(axis=1, keepdims=True)
            b -= b.mean(axis=1, keepdims=True)
            return (a*b).sum(axis=1) / np.sqrt((a*a).sum(axis=1) * (b*b).sum(axis=1))

        sizes = sorted(samples)
        orig = [[r for r in records if r["n"] == n] for n in sizes]
        risk = [np.array([[r["risk"] for r in group]]) for group in orig]
        gap = [np.array([[1/r["mingap"]**2 for r in group]]) for group in orig]
        result["pooled_spearman"] = float(corr(risk, gap)[0])
        result["spearman_seed_percentiles"] = interval(corr(
            [samples[n] for n in sizes], [np.concatenate(gap_boot[n], axis=1) for n in sizes]))
        for n in (400, 800):
            max_ratio = samples[n].max(axis=1) / medians[n]
            result[f"max_over_median_{n}"] = [
                max(r["risk"] for r in records if r["n"] == n) / points[n], interval(max_ratio)]
    return result


def torus_means():
    # The protocol used the three-decimal predictions printed before the runs.
    frozen = (Y5X / "FROZEN_Y5X.md").read_text()
    line = next(s for s in frozen.splitlines() if s.startswith("- d=3: nu=1/2:"))
    predict = runpy.run_path(str(Y5X / "pred.py"))["pred"]
    cells = defaultdict(list)
    for r in rows("main.jsonl"):
        if r["d"] == 3 and r["design"] == "random":
            assert r["relres"] < 1e-8
            cells[r["nu"], r["n"]].append((r["seed"], r["meas"]))
    out = []
    for (nu, n), measures in sorted(cells.items()):
        label = f"{int(2*nu)}/2"
        series = line.split(f"nu={label}: ")[1].split(";")[0].rstrip(".")
        pred = float(series.split("/")[[500, 1000, 2000, 4000].index(n)])
        recomputed, _ = predict(3, n, 3.0, nu)
        assert round(float(recomputed), 3) == pred
        values = [v for _, v in sorted(measures)]
        se = stdev(values) / len(values)**0.5
        out.append(dict(nu=nu, n=n, seed_risks=sorted(measures), mean=mean(values),
                        mean_se=se, prediction=pred, unrounded_prediction=float(recomputed),
                        mean_ratio=mean(values)/pred,
                        ratio_se=se/pred, median_ratio=float(np.median(values))/pred))
    return out


def main():
    circle = rows("spacing.jsonl")
    boundary = rows("nu.jsonl")
    complete = score_recovered()
    out = {"bootstrap_draws": N_BOOT, "bootstrap_seed": RNG_SEED,
           "d1_spacing": seed_summary([r for r in circle if r["nu"] == 1.5],
                                      [100, 200, 400, 800], log_risk=True, correlation=True),
           "d1_control": seed_summary([r for r in circle if r["nu"] == 0.5],
                                      [50, 200, 800], log_risk=True),
           "d1_boundary_descriptive": seed_summary([r for r in boundary if r["nu"] == 0.75],
                                                   [25, 50, 100], log_risk=True),
           "d1_smooth": seed_summary([r for r in circle if r["nu"] == 2.5],
                                     [50, 100, 200, 400], log_risk=True),
           "d1_boundary": seed_summary([r for r in boundary if r["nu"] == 0.9],
                                       [50, 100, 200], log_risk=True),
           "d2_recovered": seed_summary(complete, sorted({r["n"] for r in complete}), log_risk=False),
           "d2_control": seed_summary([r for r in rows("d2clean_parta.jsonl") if r["nu"] == 0.5],
                                      [500, 8000], log_risk=False),
           "d3_means": torus_means()}
    print(json.dumps(out, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
