# Perfect matchings and monodromy of coupled diagonal shifts

**[English preprint](coupled-shifts-en.pdf) · [中文对照](coupled-shifts-zh.pdf) · [Shared TeX source](tex/note.tex) · [Exact examples](checks/results.txt)**

yemaodiaoling-max · Version 1.0 · 27 December 2026 · Preprint, not peer reviewed

[Zenodo DOI 10.5281/zenodo.25680364](https://doi.org/10.5281/zenodo.25680364) · [Article BibTeX](CITATION.bib) · [Source for the archived PDFs](https://github.com/yemaodiaoling-max/product-coincidence/tree/42e5e3144bd79026b9d173fa575c2e2b88968391/paper/coupled-shifts)

A known matrix fixes the constant terms of several determinant equations. The unknowns are diagonal shifts shared across the equations. How many shifts make every matrix singular, and how many coordinates determine the whole shift?

For any fixed admissible weights and a general complex matrix, the number of solutions is the permanent of the support mask. Two masks of order four both give four solutions. Adding one entry that belongs to no matching changes the monodromy group from order four to order eight. It also makes either of the last two coordinates sufficient to identify the solution.

- **§§2–5** separate the classical count from the proof that this restricted family attains it. The common-point argument uses the [unshifted classification](https://doi.org/10.5281/zenodo.25676730).
- **§§6–9** give two families of groups, exact coordinate multiplicities and a test for selecting coordinates. Testing a proposed set takes polynomial time. Finding a smallest set is NP-hard.
- **§§10–11** give a regular dense pencil and examples showing why one needs the hypotheses. The full group for a dense mask remains open.

The paper concerns exact complex solutions for general input. No guarantee of real roots, numerical stability or identifiability under noise is implied. [Source comparisons](../../docs/core/coupled-shifts.md) distinguish the results from earlier counting, elimination and sensor-selection methods.

## Reproduction

Use TeX Live with XeLaTeX, Fandol, TeX Gyre and newpxmath. In the [source directory](tex/en.tex), run each command twice. The two PDFs in this directory are copies of the resulting en.pdf and zh.pdf.

    xelatex -no-shell-escape -halt-on-error en.tex
    xelatex -no-shell-escape -halt-on-error zh.tex

In the checks directory use Python with SymPy 1.14 and assertions enabled. The table describes the actual finite checks. They complement the proofs.

| Command | Scope |
|---|---|
| [python -B selection.py](checks/selection.py) | Symbolic order-three path, 65,536 mask and coordinate-set pairs, 343 covering instances |
| [python -B mep.py](checks/mep.py) | Dense elimination examples and a permutation start system |
| [python -B sparse.py](checks/sparse.py) | Quotient trace forms over the rationals and modulo 1009 |
| [python -B coordinates.py](checks/coordinates.py) | 384 coordinate polynomials in order three |
| [python -B star.py](checks/star.py) | Identities and discriminants for the two-block example and three larger cases |
| [python -B pencil.py](checks/pencil.py) | Exact pencils of orders six and twenty-four |

## Attribution

> yemaodiaoling-max (2026). *Perfect matchings and monodromy of coupled diagonal shifts* (Version 1.0) [Preprint]. Zenodo. [https://doi.org/10.5281/zenodo.25680364](https://doi.org/10.5281/zenodo.25680364)

Use the version DOI above for either language. The [all-versions DOI](https://doi.org/10.5281/zenodo.25680363) tracks the latest version of the preprint.

This article has its own citation, separate from the earlier classification. AI tools were used extensively in developing, checking and writing the arguments. Original text and figures are licensed under CC BY 4.0, scripts under MIT and project-generated numerical outputs under CC0 1.0. See the [license map](../../LICENSE).

## 中文导读

[中文论文](coupled-shifts-zh.pdf)与英文稿共用公式、章节与文献。第 3 至 5 节解释旧分支为何能证明新解族不可约。第 8 节末给出两张四阶掩码，第 9 节给出任意一组坐标观测之后还剩多少候选解。推论 F 的困难性归约借鉴了已有传感器选址工作，详见[文献对照](../../docs-zh/core/coupled-shifts.md)。这是独立预印本，尚未经过同行评议。
