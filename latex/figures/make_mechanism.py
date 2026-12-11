#!/usr/bin/env python3
"""Compare two periodic interpolants on the same illustrative circle design."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.interpolate import CubicSpline

from export_figure import save_figure, set_style


def main():
    set_style()
    # Retain the five visible observations in the original illustration.
    x = np.array([0, 1.18, 1.40, 3.15, 4.85, 2 * np.pi])
    y = np.array([1.08, 1.28, -0.70, 1.12, -0.48, 1.08])
    grid = np.linspace(0, 2 * np.pi, 1200)
    cubic = CubicSpline(x, y, bc_type="periodic")
    np.testing.assert_allclose(cubic(x), y, atol=1e-12)

    fig, ax = plt.subplots(figsize=(3.30, 1.97))
    ax.axvspan(x[1], x[2], color="#e9cb91", lw=0)
    ax.axvspan(x[2], x[3], color="#e8f0f3", lw=0)
    ax.axhline(0, color="#999999", lw=0.55)
    ax.plot(grid, cubic(grid), color="#164e65", lw=1.6, label="Periodic cubic")
    ax.plot(x, y, "--", color="#865020", lw=1.35, label="Piecewise linear")
    ax.scatter(x, y, color="black", s=12, zorder=4, clip_on=False)
    gap = ax.annotate("gap ", xy=((x[1]+x[2])/2, -2.9), xytext=(2.65, -3.2),
                      arrowprops={"arrowstyle": "->", "lw": .65}, va="center",
                      fontsize=8)
    # Italic h set as plain text right after "gap", so no math font is embedded.
    ax.annotate("h", xy=(1, 0.5), xycoords=gap, va="center", fontsize=8,
                fontstyle="italic")
    ax.annotate("", xy=(x[1], -1.7), xytext=(x[0], -1.7),
                arrowprops={"arrowstyle": "<->", "lw": .65, "shrinkA": 0, "shrinkB": 0})
    ax.text((x[0] + x[1]) / 2, -1.58, "L", ha="center", va="bottom", fontsize=8,
            fontstyle="italic")
    ax.text((x[2] + x[3]) / 2, 2.35, "right flank", ha="center", fontsize=8)
    ax.set(xlim=(0, 2*np.pi), ylim=(-3.7, 3.15), ylabel="Fitted value",
           xlabel="Position on the circle (radians)", xticks=[0, 2, 4, 6],
           yticks=[-3, -1, 1, 3])
    ax.legend(loc="upper center", ncol=2, bbox_to_anchor=(.5, 1.28),
              frameon=False, handlelength=1.8, columnspacing=1.2, fontsize=8)
    save_figure(fig, "mechanism")
    plt.close(fig)


if __name__ == "__main__":
    main()
