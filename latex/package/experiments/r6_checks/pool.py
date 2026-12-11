"""Pool the equally sized, independent scale estimates and transform to a median."""
import math
from pathlib import Path
import sys

from scipy.stats import norm


def main(log_file):
    estimates = []
    errors = []
    seeds = set()
    for line in log_file.read_text().splitlines():
        run = dict(field.split("=", 1) for field in line.split())
        seed = int(run["seed"])
        if seed in seeds or (run["K"], run["m"]) != ("40", "200000"):
            raise ValueError("Expected independent runs with K=40 and m=200000.")
        seeds.add(seed)
        estimates.append(float(run["ahat"]))
        errors.append(float(run["se"]))
    if seeds != set(range(1, 13)):
        raise ValueError("Expected one row from each of seeds 1 through 12.")

    count = len(estimates)
    mean = sum(estimates) / count
    se = math.sqrt(sum(x * x for x in errors)) / count
    lo, hi = mean - 1.96 * se, mean + 1.96 * se
    z = norm.ppf(0.75)

    def median(a):
        return 2 * a * a / z**2

    print(count, mean, se, lo, hi, median(mean), median(lo), median(hi))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("levy_a_mc.out"))
