"""Compare the reproduced original stream (seed 20261116) with the pooled
twelve-stream replication, reading only archived output files."""
import math, sys
from scipy.stats import norm

orig_file, pooled_file = sys.argv[1], sys.argv[2]
line = open(orig_file).read().splitlines()[1].split()
a0, se0 = float(line[0].split("=")[1]), float(line[1].split("=")[1])
f = open(pooled_file).read().split()
a1, se1 = float(f[1]), float(f[2])
d = a1 - a0
sd = math.hypot(se0, se1)
z = d / sd
print(f"original  ahat={a0:.8f} se={se0:.8f}")
print(f"pooled12  ahat={a1:.8f} se={se1:.8f}")
print(f"difference={d:.8f} se_diff={sd:.8f} z={z:.3f} two-sided p={2*norm.sf(abs(z)):.3f}")
w0, w1 = 1 / se0**2, 1 / se1**2
a13 = (w0 * a0 + w1 * a1) / (w0 + w1); se13 = 1 / math.sqrt(w0 + w1)
lam = lambda a: 2 * a * a / norm.ppf(0.75) ** 2
print(f"inverse-variance pool of all 13 streams: ahat={a13:.8f} se={se13:.8f} "
      f"95%a=({a13-1.96*se13:.6f},{a13+1.96*se13:.6f}) lambda={lam(a13):.6f}")
