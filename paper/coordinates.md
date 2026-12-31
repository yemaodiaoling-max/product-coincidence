# Quadratic coordinates for ordinary–Hadamard product coincidence

[English paper · 9 pages](coordinates-en.pdf) · [中文论文 · 9 页](coordinates-zh.pdf) · [Source](coordinates.tex) · [Exact tests](check_chart.py) · [Preprint DOI](https://doi.org/10.5281/zenodo.25817068) · [BibTeX](coordinates.bib)

**yemaodiaoling-max** · 30 December 2026 · Preprint v1.0.0 · [Article](https://yemaodiaoling-max.github.io/product-coincidence/coordinates/) · [Open problems](https://yemaodiaoling-max.github.io/product-coincidence/problems/)

Choose two rows of $A$ and two columns of $B$ to hide. Read the remaining columns, two entries per remaining row, and one entry per hidden vector. For $n\ge4$, these $n^2$ values generically determine two pairs satisfying $AB=A\circ B$ on the principal component. One common square root recovers both pairs. Switching it changes each matrix by rank two.

| Reading path | Pages |
|---|---|
| Construct both solutions and recover the inputs | 2–3 |
| Prove the degree and rank statements for all allowed entry patterns | 4–5 |
| Construct an elliptic curve and a product of exchanges of infinite order | 6–8 |
| Compare the other components and check assumptions | 9 |

The argument builds on [directional recovery](https://github.com/yemaodiaoling-max/product-coincidence/blob/v1.3.0/docs/applications/recovery.md), [independence](https://github.com/yemaodiaoling-max/product-coincidence/blob/v1.3.0/docs/core/directions.md) and the [classification](https://github.com/yemaodiaoling-max/product-coincidence/blob/v1.3.0/docs/core/classification.md). It does not settle the square-root lower bound under arbitrary changes of parameters.

## Reproduction

From this directory, with Python 3 and SymPy installed, run `python check_chart.py`. The script tests the order-four residual, the quartic and its two good reductions, and both roots in sample orders four to eight. The proof for all orders is in the paper.

Use XeLaTeX from TeX Live 2025 with Fandol, TeX Gyre and newpxmath. The figure PDF is included. Run each command twice for bookmarks.

~~~sh
xelatex -no-shell-escape -jobname=coordinates-en coordinates.tex
xelatex -no-shell-escape -jobname=coordinates-zh "\def\Chinese{1}\input{coordinates.tex}"
~~~

To regenerate the illustration, run `python coordinates_figure.py` with ReportLab installed.

## Citation

yemaodiaoling-max (2026). *Quadratic coordinates for ordinary–Hadamard product coincidence*. Preprint v1.0.0. [Zenodo](https://doi.org/10.5281/zenodo.25817068).

The original article is also part of the [v1.4.0 collection](https://doi.org/10.5281/zenodo.25780381). The standalone edition changes the citation line only.

AI-assisted research and writing. No independent human peer review. Text and figure [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code [MIT](https://opensource.org/license/mit).
