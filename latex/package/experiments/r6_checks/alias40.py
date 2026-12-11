"""Recompute the grid coefficient table and check the cotangent identities in Appendix C."""
from mpmath import mp


def alias_sum(beta, t):
    return mp.zeta(beta, t) + mp.zeta(beta, 1 - t)


def grid_coefficient(alpha):
    def integrand(t):
        return alias_sum(2 * alpha, t) / alias_sum(alpha, t)**2

    return mp.quad(integrand, [0, mp.mpf(1) / 2, 1], method="tanh-sinh")


def main():
    mp.dps = 40
    for alpha in [mp.mpf("1.25"), mp.mpf("1.5"), 2, 3, 4, 8, 16]:
        print(alpha, mp.nstr(grid_coefficient(alpha), 20))
    print("E4 closed", mp.nstr((56 + 3 * mp.sqrt(3)) / 70, 20))

    points = [mp.mpf(5) / 100 + k * mp.mpf(9) / 100 for k in range(11)]
    error2, error4, error_ratio = [], [], []
    for t in points:
        sine = mp.sin(mp.pi * t)
        s2, s4 = alias_sum(2, t), alias_sum(4, t)
        error2.append(abs(s2 - mp.pi**2 / sine**2))
        error4.append(abs(s4 - mp.pi**4 / 3 * (2 + mp.cos(2 * mp.pi * t)) / sine**4))
        error_ratio.append(abs(s4 / s2**2 - (1 - mp.mpf(2) / 3 * sine**2)))
    print("cot S2 err", mp.nstr(max(error2), 3), "S4 err", mp.nstr(max(error4), 3),
          "ratio err", mp.nstr(max(error_ratio), 3))


if __name__ == "__main__":
    main()
