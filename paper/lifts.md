# Active lifts of chords for ordinary–Hadamard product coincidence

**yemaodiaoling-max · Preprint v1.0.0 · 2027-01-02** · [DOI 10.5281/zenodo.25894796](https://zenodo.org/records/25894796) · [BibTeX](lifts.bib)

[English PDF](lifts-en.pdf) · [中文全文](lifts-zh.pdf) · [中文导读](../docs-zh/notes/scale-cover.md) · [Source ZIP](lifts-source-1.0.0.zip) · [Checks](check_lifts.py)

Join two solutions of $AB=A\circ B$ by a line. Keep both old blocks fixed at each point. When can one add a single index and still require every first-matrix row and every second-matrix column to be nonzero?

| Pages | What to look for |
|---|---|
| 1–3 | The scalar compatibility equation separates a pointwise lift from a polynomial lift. |
| 4–9 | Construct actual chords in every order from four on. A cofactor calculation prevents a new root from splitting off. |
| 10–11 | The two sets of roots join. The family dominates the first endpoint. |
| 12–13 | Among pure points on any two distinct components, the minimum ordinary chord cost is one. |
| 14–15 | Monodromy contains all permutations of the scales. |
| 16 | Scope, prior work and references. |

For each $n\ge4$ the theorem gives **one irreducible component** of the chord incidence dominating the first endpoint. For a general member every finite complex point lifts by one index. The minimum field degree over $\mathbb C(z)$ is $2n-2$, with scale Galois group $S_{2n-2}$. A polynomial lift takes exactly two extra indices. The theorem does not classify all dominant families or give a lower bound for parametrizing the principal component.

## Reproduce

Run `python -B paper/check_lifts.py` with Python 3 and SymPy. Run `python -B paper/build_lifts.py` with XeLaTeX, newpxmath, TeX Gyre, xeCJK and Fandol. Both editions share [one source](lifts.tex). In the ZIP, run the commands without the paper/ prefix.

The checks cover finite witnesses and discriminants. The analytic induction requires mathematical review. This AI-assisted preprint has not been peer reviewed. Text is CC BY 4.0 and code is MIT.

[Classification](classification.md) · [Strata](strata.md) · [Coordinates](coordinates.md) · [Tensor embeddings](embeddings.md) · [Worked examples](../docs/notes/chord-chart.md)
