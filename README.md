# Close-Pair Overfitting: A Lévy Limit for Random-Knot Interpolation

Author: Xiang Li (Hanyang University ERICA)

A periodic cubic spline fitted to pure noise at i.i.d. uniform knots on the circle overfits badly because of close pairs of knots. The risk divided by n converges in distribution to a Lévy-type law with infinite mean, so the median excess risk grows linearly in n. The same holds for the periodised Matérn kernel of smoothness 3/2. On higher-dimensional tori the median grows logarithmically in two dimensions, while the mean and median stay bounded in three.

## Contents

| Path | What it is |
| --- | --- |
| `paper/Paper-10_Close-Pair_Overfitting.pdf` | The paper (25 pages: main text, references, appendices A–G with the proofs). |
| `latex/` | LaTeX source. Entry point `main.tex`; appendices in `latex/appendix/`, figure scripts in `latex/figures/`, proof constants in `latex/code/`, and the numerical records in `latex/package/` (start at `package/experiments/INDEX.md`). |
| `paper10_v8/` | An earlier version of the manuscript, kept for reference. Superseded by the files above. |

## Rebuild

```sh
cd latex
tectonic -X compile main.tex
```

The figure scripts `make_mechanism.py` and `make_mc_levy.py` in `latex/figures/` regenerate Figures 1 and 2 (Python, NumPy, SciPy, Matplotlib).

## Citation

The preprint is archived on Zenodo: DOI [10.5281/zenodo.24769640](https://doi.org/10.5281/zenodo.24769640) (concept DOI; it always resolves to the latest version).
