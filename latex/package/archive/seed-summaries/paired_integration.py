"""Compare test-location means with quadratic-form risks for the same fits in Table 4."""
import json
from pathlib import Path

RECORDS = Path(__file__).resolve().parents[2] / "experiments" / "y5x"


def read_fits(filename):
    fits = {}
    for line in (RECORDS / filename).read_text().splitlines():
        row = json.loads(line)
        cell = (row["d"], row["nu"], row["n"], row["kap"], row["design"])
        if cell == (3, 1.5, 1000, 3, "random"):
            seed = row["seed"]
            assert seed not in fits
            fits[seed] = row
    return fits


def main():
    monte_carlo = read_fits("main.jsonl")
    exact = read_fits("d3_o1_official_exact.jsonl")
    assert set(monte_carlo) == set(exact) == set(range(4))
    pairs = []
    for seed, row in sorted(exact.items()):
        estimated_risk = monte_carlo[seed]["meas"]
        exact_risk = row["meas"]
        difference = exact_risk - estimated_risk
        assert estimated_risk == row["official_mc"] and difference == row["exact_minus_mc"]
        pairs.append({
            "seed": seed,
            "mc": estimated_risk,
            "exact": exact_risk,
            "exact_minus_mc": difference,
            "abs_difference_pct_of_exact": 100 * abs(difference) / exact_risk,
        })
    differences = [pair["exact_minus_mc"] for pair in pairs]
    result = {
        "d": 3, "nu": 1.5, "n": 1000, "kappa": 3, "pairs": pairs,
        "exact_minus_mc_range": [min(differences), max(differences)],
        "max_abs_difference_pct_of_exact": max(pair["abs_difference_pct_of_exact"] for pair in pairs),
    }
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
