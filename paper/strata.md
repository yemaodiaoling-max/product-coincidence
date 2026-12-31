# Parametrizing the component strata of ordinary–Hadamard product coincidence

[English PDF](strata-en.pdf) · [中文 PDF](strata-zh.pdf) · [Zenodo DOI 10.5281/zenodo.25819259](https://doi.org/10.5281/zenodo.25819259) · [BibTeX](strata.bib) · [Source archive](strata-source-1.0.0.zip)

**yemaodiaoling-max** · Preprint v1.0.0 · 31 December 2026 · [Academic page](https://yemaodiaoling-max.github.io/product-coincidence/strata/) · [中文导读](https://yemaodiaoling-max.github.io/product-coincidence/zh/strata/)

For a solution of $AB=A\circ B$, which global irreducible components pass through it? In order four, five components are possible and six are impossible. Section 8 compares two pairs with identical zero rows and columns. Only one admits simultaneous restoration of all lost directions.

| Question | Location |
|---|---|
| Which sets of labels occur? | Theorem B, p. 2 |
| How do I recover parameters? | Algorithms 1–2, pp. 3–4, and Section 6 |
| How can I classify a pair without extracting roots? | Section 5 and [profile calculator](profile_atlas.py) |
| What follows from the count alone? | Theorems A and C, pp. 1 and 7 |
| What changes after deleting one equation? | Sections 2, 6 and 9 |
| Which arguments transfer to other bilinear systems? | Proposition D, p. 10 |

## Contribution and prior work

The [classification](classification.md) is an input. [D076](../docs/global/intersections.md) and [D101](../docs/global/membership.md) already describe unweighted intersections, membership and the global dual graph. [D106](../docs/applications/recovery.md) includes the two-completion count. [D111](../docs/core/directions.md) gives rationality for proper direction graphs. [Quadratic coordinates](coordinates.md) treats prescribed entries and rank-two differences.

This work extends these results to **exact incidence strata** with weights and omitted equations. It proves realizability and irreducibility, gives a birational model for each stratum, and recovers codimension and the induced dual graph from cardinality. Rationality after deletion combines those models with D111. The order-four counts refer to global components. A specified degree-two projection gives no general obstruction to reparametrizing.

The equation appears in [Copenhaver, Hiller and Sciortino](https://doi.org/10.5642/jhummath.LUKM2785). [Laumann et al., p. 4](https://arxiv.org/pdf/0903.1904#page=4) already use single-cycle transfer for two generic directions. [Product satisfiability, Theorem 1](https://arxiv.org/pdf/0910.2058) guarantees existence on the four-cycle via matching. Section 4 checks the dependent compressed constraints. [Liwski](https://arxiv.org/abs/2512.22954) treats forest orthogonality components. [Benedetti and Varbaro](https://doi.org/10.1093/imrn/rnu191) study the dual graph convention.

Searches covered ordinary, entrywise, Schur and Hadamard products, orthogonal representations, graph ideals, dual graphs and two-dimensional constraint cycles. No matching external statement of the full profile table or count-to-geometry theorem was located in these searches. This limited comparison implies no priority claim. AI-assisted preprint without independent peer review.

## Reproduction

Run **python -B paper/check_strata.py** with Python 3.10+ and SymPy. It constructs all 490 profiles in order four at unit weights and again at fixed nonconstant weights. It also checks two four-cycles, 77 weighted single deletions and nine cyclic identities. The checks supplement the proofs. [TeX source](strata.tex) and [MIT-licensed checks](check_strata.py) are included. Text and figures are CC BY 4.0.
