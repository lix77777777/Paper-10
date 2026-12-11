#!/usr/bin/env python3
"""The proved risks and the experimental record for the nine Matérn cells."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from export_figure import save_figure, set_style

# Experimental labels follow Appendix A and the archived protocol verdicts.
ROWS = [
    ("1", ["Mean < 2/3; tends to 2/3\nas mesh shrinks", "Linear median;\nLévy limit", "Open"],
          ["Median 0.543 at n=50\n(window 0.6 to 0.75)", "Slope 0.944 in\nwindow [0.6, 1.4]", "Short-window slope 1.35\n(descriptive)"]),
    ("2", ["Open", "Logarithmic median", "Open"],
          ["Slow increase in\nfour-seed control", "Inconclusive. Same-seed rerun\nmet both criteria post hoc.", "Unresolved under\nresidual threshold"]),
    ("3", ["Open", "Bounded mean\nand median", "Open"],
          ["Cross-size gap 14.2%\n(fails 2% check)", "Cross-size gap 6.9%\n(fails 2% check)", "Mean ratio 1.279 at n=4000\n(two-seed SE 0.042)"]),
]


def main():
    set_style()
    fig, ax = plt.subplots(figsize=(6.70, 2.76))
    ax.set(xlim=(0, 7.3), ylim=(0, 6.7))
    ax.axis("off")
    for j, label in enumerate(["1/2", "3/2", "5/2"]):
        ax.text(2.25 + j*2.02, 6.46, label, ha="center", va="center",
                fontsize=11, weight="bold")
    ax.text(.05, 6.46, "Smoothness", va="center", fontsize=9)
    for i, (dimension, theory, evidence) in enumerate(ROWS):
        top = 6.18 - 2.06*i
        ax.axhline(top, lw=.65, color="#67747a")
        ax.fill_between([0, 7.3], top-.99, top, color="#e9f0f3", linewidth=0)
        ax.text(.03, top-.49, "d = "+dimension, weight="bold", va="center", fontsize=9)
        ax.text(.60, top-.49, "Theory", va="center", fontsize=8)
        ax.text(.60, top-1.50, "Data", va="center", fontsize=8)
        for j in range(3):
            for offset, lines in [(.49, theory[j]), (1.50, evidence[j])]:
                ax.text(2.25 + j*2.02, top-offset, lines, ha="center", va="center", fontsize=8.6)
    save_figure(fig, "phase")
    plt.close(fig)


if __name__ == "__main__":
    main()
