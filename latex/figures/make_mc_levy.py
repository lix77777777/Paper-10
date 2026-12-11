#!/usr/bin/env python3
"""Compare archived cubic runs with the independently estimated Lévy law."""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import norm

from export_figure import save_figure, set_style

ARCHIVE = Path(__file__).resolve().parents[1] / "package" / "experiments" / "y5x"


def summaries():
    with (ARCHIVE / "sharp_cubic_mc_hi.jsonl").open() as records:
        by_size = {}
        for line in records:
            row = json.loads(line)
            by_size.setdefault(row["n"], []).append(row["risk_over_n"])
    data = {}
    for n in (400, 800, 1600):
        values = by_size[n]
        # Reproduce sharp_cubic_mc_hi.py's percentile bootstrap.
        rng = np.random.default_rng(0)
        medians = [np.median(rng.choice(values, len(values))) for _ in range(2000)]
        data[n] = {"median": np.median(values), "ci95": np.quantile(medians, [.025, .975])}
    pooled = json.loads((ARCHIVE / "table2_pooled_bootstrap.json").read_text())
    data.update({int(n): row for n, row in pooled.items()})
    return data


def main():
    set_style()
    data = summaries()
    n = sorted(data)
    median = np.array([data[k]["median"] for k in n])
    lo, hi = np.array([data[k]["ci95"] for k in n]).T
    levels = np.array([.10, .25, .50, .75])
    a_hat = .299914  # Reported half-line Monte Carlo estimate in Appendix A.
    predicted = 2 * a_hat**2 / norm.ppf(1 - levels / 2)**2
    fig, (left, right) = plt.subplots(1, 2, figsize=(6.55, 2.62))
    left.axhspan(.3924, .3985, color="#efd4ac", label="95% simulation interval for limit median")
    left.axhline(predicted[2], ls="--", lw=1.1, color="#8e4b13", label="Estimated limit median")
    left.errorbar(n, median, yerr=[median-lo, hi-median], fmt="o", capsize=3,
                  ms=4, color="#164e65", label="Cubic median and 95% bootstrap interval")
    left.set(xscale="log", ylabel="Median of risk / n", xlabel="Number of knots",
             ylim=(.30, .485), yticks=[.30, .35, .40, .45])
    left.set_xticks(n, [str(k) for k in n])
    left.minorticks_off()
    left.legend(loc="upper left", bbox_to_anchor=(0, 1.41), frameon=False, fontsize=8)
    pos = np.arange(4)
    right.scatter(pos-.13, predicted, marker="x", color="black", s=27, label="Lévy limit (estimated scale)")
    intervals = json.loads(
        (ARCHIVE.parents[1] / "archive" / "seed-summaries" / "cubic_intervals.json").read_text()
    )
    for size, marker, color, offset in [(3200, "o", "#164e65", 0), (6400, "s", "#8e4b13", .13)]:
        row = data[size]
        keys = ("q10", "q25", "median", "q75")
        estimates = np.array([row[key] for key in keys])
        stats = intervals[str(size)]["statistics"]
        lower, upper = np.array([stats[key]["percentile_95"] for key in keys]).T
        right.errorbar(pos+offset, estimates, yerr=[estimates-lower, upper-estimates],
                       fmt=marker, ms=4, mfc="white", color=color, capsize=2, lw=0.8,
                       label=f"Cubic at n = {size}")
    right.set(yscale="log", xlabel="Percentile", ylabel="Quantile of risk / n")
    right.set_xticks(pos, ["10", "25", "50", "75"])
    right.set_yticks([.05, .1, .2, .5, 1, 2], ["0.05", "0.1", "0.2", "0.5", "1", "2"])
    right.minorticks_off()
    right.legend(loc="upper left", bbox_to_anchor=(0, 1.41), frameon=False, fontsize=8)
    fig.subplots_adjust(wspace=.35)
    save_figure(fig, "mc_levy")
    plt.close(fig)


if __name__ == "__main__":
    main()
