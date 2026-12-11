"""Evaluate the two finite half-lines in equations (42) and (43) of the recipe."""
import sys

import numpy as np
from scipy.stats import norm


def side_energy(lengths):
    draws, intervals = lengths.shape
    ratios = np.zeros((draws, intervals + 1))
    for j in range(intervals - 1, 0, -1):
        left, right = lengths[:, j - 1], lengths[:, j]
        ratios[:, j] = right / (2 * (left + right) - left * ratios[:, j + 1])

    slopes = np.zeros_like(ratios)
    slopes[:, 0] = 1
    for j in range(1, intervals):
        slopes[:, j] = slopes[:, j - 1] * ratios[:, j]
    left, right = slopes[:, :-1], slopes[:, 1:]
    return np.sum(lengths**3 / 210 * (2 * left**2 + 3 * left * right + 2 * right**2), axis=1)


def main(seed):
    window, draws = 40, 200000
    rng = np.random.default_rng(seed)
    shape = (draws, window + 1)
    energy = side_energy(rng.exponential(size=shape)) + side_energy(rng.exponential(size=shape))
    samples = np.sqrt(energy)
    mean = samples.mean()
    se = samples.std(ddof=1) / np.sqrt(draws)
    lo, hi = mean - 1.96 * se, mean + 1.96 * se
    z = norm.ppf(0.75)

    def median(a):
        return 2 * a * a / z**2

    print(f"seed={seed} K={window} m={draws} ahat={mean:.8f} se={se:.8f} "
          f"95%a=({lo:.6f},{hi:.6f}) lambda={median(mean):.6f} "
          f"95%lam=({median(lo):.6f},{median(hi):.6f})")


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
