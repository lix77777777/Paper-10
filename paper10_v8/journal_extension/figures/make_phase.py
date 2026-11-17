#!/usr/bin/env python3
"""Regenerate figures/phase.pdf so cell labels match the qualified caption."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path

OUT = Path(__file__).resolve().parent

GREEN = "#DCEADF"
SALMON = "#F3D6C9"
AMBER = "#F7E3C3"
PURPLE = "#E6DCEC"
SAND = "#EDE6DA"
EDGE = "#2C3338"
TITLE = "#222222"
SUB = "#3A3A3A"

# Cell labels match the theorems and the numerical notes in the appendix.
CELLS = {
    (1, "1/2"): (GREEN, "tempered",
                 r"$\mathbb{E}[R_n]\to 2/3$" + "\n" + "(two-thirds law; numerics)"),
    (1, "3/2"): (SALMON, "linear median",
                 r"Median$(R_n)\asymp n$" + "\n" + "Lévy limit proved"),
    (1, "5/2"): (SAND, "exact-risk numerics",
                 "descriptive log–log\n"
                 r"slope $1.35$ ($n\in[50,400]$, $12$ seeds)"),
    (2, "1/2"): ("#D6E6F2", "bounded (upper bound)",
                 r"numerically $\approx 0.41$" + "\n" +
                 r"(App. G; slope $0.030$)"),
    (2, "3/2"): (AMBER, "log median law",
                 "two-sided law proved\nexact risk inconclusive"),
    (2, "5/2"): (PURPLE, "unresolved",
                 "MC large; residual gate\n"
                 r"fails at $n=2000$, $4000$"),
    (3, "1/2"): ("#D6E6F2", "upper bound only",
                 r"$R_{\mathrm{med}}/\mathrm{pred}=0.890$" + "\n" +
                 r"at $n=4000$"),
    (3, "3/2"): ("#D6E6F2", "upper bound only",
                 r"mean and median $O(1)$" + "\n" +
                 r"proved ($\nu=3/2$)"),
    (3, "5/2"): (PURPLE, "finite-sample ratio",
                 r"$R_{\mathrm{med}}/\mathrm{pred}=1.279$" + "\n" +
                 r"at $n=4000$ (descriptive)"),
}


def main():
    fig_w, fig_h = 11.2, 5.15
    fig, ax = plt.subplots(figsize=(11.2, 5.15), dpi=160)
    ax.set_xlim(0, fig_w)
    ax.set_ylim(0, fig_h)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    box_w, box_h = 2.95, 1.12
    x0 = 1.25
    dx = 3.22
    # bottoms of the three rows, top to bottom (d=1,2,3)
    row_bot = [3.40, 2.10, 0.80]
    cols = ["1/2", "3/2", "5/2"]

    ax.text(
        0.20, 4.88,
        "Noise-only risk of periodised Matérn interpolants at random points on the torus",
        fontsize=12.6, color=TITLE, ha="left", va="center",
        fontfamily="DejaVu Sans", zorder=5,
    )

    for j, nu in enumerate(cols):
        ax.text(
            x0 + j * dx + box_w / 2, 4.62,
            rf"$\nu={nu}$",
            fontsize=14.5, color=TITLE, ha="center", va="center", zorder=5,
        )

    for i, d in enumerate([1, 2, 3]):
        yb = row_bot[i]
        ax.text(
            0.55, yb + box_h / 2,
            rf"$d={d}$",
            fontsize=14.5, color=TITLE, ha="center", va="center", zorder=5,
        )
        for j, nu in enumerate(cols):
            fc, title, sub = CELLS[(d, nu)]
            x = x0 + j * dx
            box = FancyBboxPatch(
                (x, yb), box_w, box_h,
                boxstyle="round,pad=0.018,rounding_size=0.10",
                facecolor=fc, edgecolor=EDGE, linewidth=1.55,
                zorder=2,
            )
            ax.add_patch(box)
            cx, cy = x + box_w / 2, yb + box_h / 2
            title_lines = title.count("\n") + 1
            if title_lines == 1:
                ax.text(
                    cx, cy + 0.24, title,
                    fontsize=12.0, fontweight="bold", color=TITLE,
                    ha="center", va="center", fontfamily="DejaVu Sans",
                    zorder=3,
                )
                ax.text(
                    cx, cy - 0.24, sub,
                    fontsize=9.2, color=SUB, ha="center", va="center",
                    fontfamily="DejaVu Sans", linespacing=1.22, zorder=3,
                )
            else:
                ax.text(
                    cx, cy + 0.28, title,
                    fontsize=10.8, fontweight="bold", color=TITLE,
                    ha="center", va="center", fontfamily="DejaVu Sans",
                    linespacing=1.15, zorder=3,
                )
                ax.text(
                    cx, cy - 0.28, sub,
                    fontsize=9.2, color=SUB, ha="center", va="center",
                    fontfamily="DejaVu Sans", linespacing=1.28, zorder=3,
                )


    from matplotlib.patches import Patch
    handles = [
        Patch(facecolor=GREEN, edgecolor=EDGE, label="Proved tempered mean law"),
        Patch(facecolor="#D6E6F2", edgecolor=EDGE, label="Upper bound only (plus numerics)"),
        Patch(facecolor=AMBER, edgecolor=EDGE, label="Proved two-sided log law"),
        Patch(facecolor=SALMON, edgecolor=EDGE, label="Proved linear median law"),
        Patch(facecolor=SAND, edgecolor=EDGE, label="Descriptive numerics only"),
        Patch(facecolor=PURPLE, edgecolor=EDGE, label="Unresolved / descriptive ratio"),
    ]
    ax.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.55, -0.04),
              ncol=3, frameon=False, fontsize=8.0, handlelength=1.2,
              columnspacing=0.9, handletextpad=0.4, borderaxespad=0.2)

    fig.subplots_adjust(left=0, right=1, top=0.99, bottom=0.11)
    pdf = OUT / "phase.pdf"
    png = OUT / "phase.png"
    fig.savefig(pdf, dpi=200, facecolor="white", bbox_inches="tight", pad_inches=0.10)
    fig.savefig(png, dpi=160, facecolor="white", bbox_inches="tight", pad_inches=0.10)
    plt.close(fig)
    print("wrote", pdf, pdf.stat().st_size)
    print("wrote", png, png.stat().st_size)


if __name__ == "__main__":
    main()
