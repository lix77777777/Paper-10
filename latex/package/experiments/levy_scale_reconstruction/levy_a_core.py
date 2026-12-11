"""Half-line energy A^{(K)} from recurrences (42)-(43) of the recipe
(package/levy_constant_recipe.tex; Appendix E of the paper), and the summary
lines printed by the original run (y5x/simulate_lambda_a.out).

Written from the recipe; does not import the archived replication script."""
import math
import numpy as np
from scipy.stats import norm


def side_energy(L):
    """L has shape (m, K+1) holding L_0..L_K. Returns A^{(K)} for one side."""
    m, n = L.shape
    K = n - 1
    r = np.zeros((m, K + 2))           # r[:, K+1] = 0
    for j in range(K, 0, -1):           # j = K, ..., 1
        r[:, j] = L[:, j] / (2.0 * (L[:, j - 1] + L[:, j]) - L[:, j - 1] * r[:, j + 1])
    w = np.zeros((m, K + 2))            # w_0 = 1, w_j = prod r_1..r_j, w_{K+1} = 0
    w[:, 0] = 1.0
    for j in range(1, K + 1):
        w[:, j] = w[:, j - 1] * r[:, j]
    u, v = w[:, :K + 1], w[:, 1:K + 2]
    return np.sum(L**3 / 210.0 * (2 * u * u + 3 * u * v + 2 * v * v), axis=1)


def summary(sqrtA, K, m, seed, label="candidate list B functional a=E sqrt(A)", ddof=1):
    a = float(np.mean(sqrtA))
    sd = float(np.std(sqrtA, ddof=ddof))
    se = sd / math.sqrt(m)
    lo, hi = a - 1.96 * se, a + 1.96 * se
    z = norm.ppf(0.75)
    lam = lambda x: 2 * x * x / z**2
    q = lambda p, x: 2 * x * x / norm.ppf(1 - p / 2) ** 2   # P(Lambda<=t)=2(1-Phi(x sqrt(2/t)))
    a0 = 15 * math.sqrt(math.pi) / (8 * math.sqrt(105)) * (0.5 + math.asinh(math.sqrt(3)) / (4 * math.sqrt(3)))
    a1 = math.sqrt(32 / 105)
    lines = [
        label if label.endswith(f"seed={seed}") else f"{label}, K={K}, m={m}, seed={seed}",
        f"ahat={a:.8f}  se={se:.8f}  emp95 a in ({lo:.6f}, {hi:.6f})",
        f"truncation bias bound {math.sqrt(K + 2) * 2.0**(-K):.1e}",
        f"predicted median lambda={lam(a):.6f}  emp95 ({lam(lo):.6f}, {lam(hi):.6f})",
        f"analytic bounds a in [{a0:.10f}, {a1:.10f}], lambda in [{lam(a0):.6f}, {lam(a1):.6f}]",
        f"pred P(Lambda>1)={2 * norm.cdf(a * math.sqrt(2)) - 1:.5f}",
        "pred " + " ".join(f"q{int(round(100*p))}={q(p, a):.4f}" for p in (0.10, 0.25, 0.50, 0.75, 0.90, 0.95)),
        f"Var(sqrt(A)) emp={sd*sd:.6f} <= 32/105={32/105:.4f}",
    ]
    return a, se, "\n".join(lines)
