# Ordinary–Hadamard product coincidence

When does ordinary matrix multiplication equal the Hadamard product (also called the Schur or entrywise product)? This project studies the matrix equation $AB=A\circ B$.

[中文首页](README.zh-CN.md) · [Research homepage](https://yemaodiaoling-max.github.io/product-coincidence/) · [Explore component counts](https://yemaodiaoling-max.github.io/product-coincidence/components/) · [Open problems](https://yemaodiaoling-max.github.io/product-coincidence/problems/)

Try a 2 × 2 example first. [Compare matrix multiplication and element-wise multiplication](https://yemaodiaoling-max.github.io/product-coincidence/matrix-vs-elementwise/) or [see when squaring each entry gives the matrix square](https://yemaodiaoling-max.github.io/product-coincidence/matrix-square/).

## Reading routes

1. **Core papers** · [Components](paper/classification.md) → [Strata](paper/strata.md) → [Quadratic coordinates](paper/coordinates.md). Count the pieces, locate a solution and parametrize it. [Tensor embeddings](paper/embeddings.md) follow it into higher orders.

   **Geometry across orders** · [Active lifts and monodromy](https://yemaodiaoling-max.github.io/product-coincidence/lifts/) · [Lift a chord](docs/notes/lifting.md) → [Compare two order-four examples](docs/notes/chord-chart.md) → [Classify attainable ranks](docs/notes/border-ranks.md). [Try the rank interval](https://yemaodiaoling-max.github.io/product-coincidence/lifting/) · [Proofs and research map](docs/notes/index.md)

2. **External problems** · [Sharp port threshold](docs/notes/ports.md) · [Five settings for Fourier identification](docs/notes/fourier.md) · [Two observations and the full orbit](docs/notes/rectangles.md).
3. **Proof advances** · [Four exceptional circulants](docs/notes/seven.md) · [Cyclic elimination](docs/notes/circulant.md) · [Conditional induction table](docs/notes/coverage.md).

**New working notes** · [Terminal singularities in every order](docs/notes/terminal.md) · [Noise threshold](docs/notes/precision.md) · [Input and detector budgets](docs/notes/resources.md) · [Coherent matching](docs/notes/matching.md)

The [research map](docs/notes/index.md) separates published preprints from working notes and conditional steps. The notes are outside the archived editions.

## Seven independent preprints

Start with the classification, then use the strata paper to locate a particular solution. Each title opens a guide to the proofs and checks. Cite the DOI in the same row as the paper.

| Paper | Question | PDF | Citation |
|---|---|---|---|
| [Irreducible components](paper/classification.md) | How do components change as equations are removed? | [EN](paper/classification-en.pdf) · [中文](paper/classification-zh.pdf) | [10.5281/zenodo.25817716](https://zenodo.org/records/25817716) · [BibTeX](paper/classification.bib) |
| [Component strata](paper/strata.md) | Which components pass through a given solution? | [EN](paper/strata-en.pdf) · [中文](paper/strata-zh.pdf) | [10.5281/zenodo.25819259](https://zenodo.org/records/25819259) · [BibTeX](paper/strata.bib) |
| [Quadratic coordinates](paper/coordinates.md) | Which entries determine two completions with one square root? | [EN](paper/coordinates-en.pdf) · [中文](paper/coordinates-zh.pdf) | [10.5281/zenodo.25817068](https://zenodo.org/records/25817068) · [BibTeX](paper/coordinates.bib) |
| [Tensor embeddings](paper/embeddings.md) | When does a component return, and when does a point first enter? | [EN](paper/embeddings-en.pdf) · [中文](paper/embeddings-zh.pdf) | [10.5281/zenodo.25888538](https://zenodo.org/records/25888538) · [BibTeX](paper/embeddings.bib) |
| [Active chord lifts](paper/lifts.md) | What field degree is needed to choose a one-index lift along a line? | [EN](paper/lifts-en.pdf) · [中文](paper/lifts-zh.pdf) | [10.5281/zenodo.25894796](https://zenodo.org/records/25894796) · [BibTeX](paper/lifts.bib) |
| [Squares and cubes](paper/powers.md) | Why do two tests suffice for all positive powers over the reals? | [EN](paper/powers-en.pdf) · [中文](paper/powers-zh.pdf) | [10.5281/zenodo.25817718](https://zenodo.org/records/25817718) · [BibTeX](paper/powers.bib) |
| [Coupled diagonal shifts](paper/coupled-shifts/README.md) | How do perfect matchings count simultaneous singular shifts? | [EN](paper/coupled-shifts/coupled-shifts-en.pdf) · [中文](paper/coupled-shifts/coupled-shifts-zh.pdf) | [10.5281/zenodo.25680364](https://zenodo.org/records/25680364) · [BibTeX](paper/coupled-shifts/CITATION.bib) |

[Three distinct equations](https://yemaodiaoling-max.github.io/product-coincidence/#equations) · [Order-four examples](https://yemaodiaoling-max.github.io/product-coincidence/strata/) · [Coordinate guide](https://yemaodiaoling-max.github.io/product-coincidence/coordinates/) · [Exact checks](paper/check_chart.py)

## Research collection

The collection and individual papers have separate versions. Release v1.4.0 adds quadratic coordinates to the v1.3.0 material. Cite the [series DOI](https://doi.org/10.5281/zenodo.25673501) for the project as a whole or the version DOI below for this snapshot.

[Zenodo · 10.5281/zenodo.25780381](https://doi.org/10.5281/zenodo.25780381) · [GitHub v1.4.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.4.0)

| Starting point | What you can determine | Where to go |
|---|---|---|
| One matrix is fixed | Find all partners by solving independent linear systems | [Worked examples and six related questions](docs/dual/landscape.md) |
| Both matrices move | Count components and track them as equations disappear | [Core paper](paper/classification.md) · [Theorems A and B](docs/core/deletions.md) |
| A determinant loses rank | Compare kernel dimension with vanishing order, including an order-41 example of multiplicity 162 | [Two-page PDF](paper/dual/dual-en.pdf) · [Four proofs](docs/dual/index.md) |
| You study symmetric matrix spaces | Relate the generic degree of a quadratic map to rational singularities | [Degree criterion](docs/dual/quadrics.md) · [Prior results](docs/dual/prior-art.md) |
| You want to check a claim | Run an exact certificate or trace a citation | [Reproduction guide](docs/reproducing.md) · [Bibliography](docs/bibliography.md) |

**Search across both languages** with the [downloadable offline finder](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.3.0/find-1.3.0.html) or run `python tools/find.py "corank"` in a checkout. Every result points to its source. This is an AI-assisted working paper without independent peer review.

## The original equation

**[Start here · Six pages](paper/guide/digest.md)** · [中文六页精编](paper/guide/digest.zh.md) · [Bilingual PDF](paper/guide/coincidence.pdf) · [Choose a topic](paper/guide/README.md)

For the geometry, read §§1–3. For the two counting problems, go to §4. For the complexity of filling missing entries, see §§5–6. The [source guide](paper/guide/sources.md) marks which proofs are public and which results are still outlines.

[Earlier collection v1.3.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.3.0) · [Cite this work](CITING.md) · [中文首页](README.zh-CN.md)

**For the classification proof, read the [standalone paper](paper/classification.md).** Both the classification and its proof are in one place. [Theorem B](docs/core/deletions.md) tracks each component as equations are removed. The full collection remains available in [English](docs/README.md) and [Chinese](docs-zh/README.md).

We study complex matrices for which ordinary matrix multiplication agrees with entrywise multiplication.

$$
\Gamma_n=\{(A,B)\in M_n(\mathbb C)^2: AB=A\circ B\},
\qquad (A\circ B)_{ij}=a_{ij}b_{ij}.
$$

Fix $A$. Each column $b_j$ of $B$ can be chosen independently from the kernel of $A-\operatorname{diag}(a_{1j},\ldots,a_{nj})$. The solutions form a linear space. When $A$ and $B$ vary together, those kernels change dimension and the solution set can split into several irreducible components.

For introductory examples see the [short mathematical guide](README.en.md) or go directly to the [classification theorem and proof](docs/core/classification.md). The [manuscript](docs/README.md) includes the proofs, worked examples and bibliography in English. Every chapter links to its [Chinese counterpart](docs-zh/README.md). The five [offline demonstrations](demos/README.md) have Chinese controls.

## Classification over the complex numbers

The working paper treats the weighted equation

$$
AB=\Lambda\circ A\circ B,\qquad \lambda_{ii}=1,\qquad \lambda_{ij}\ne 0\ \ (i\ne j).
$$

The original equation has every weight equal to one. For the **direction space**, require each row of $A$ and each column of $B$ to be nonzero, then identify independent rescalings of these rows and columns. The **affine solution set** keeps the scales and allows zeros.

| Order | Direction components | Affine components | Dimensions of the affine components |
|---|---:|---:|---|
| 1 | 1 | 1 | 2 |
| 2 | 2 | 4 | 5, 5, 4, 4 |
| 3 | 7 | 21 | 9 each |
| 4 | 1 | 31 | 16 each |
| 5 | 1 | 63 | 25 each |
| $n\ge 4$ | 1 | $2^{n+1}-1$ | $n^2$ each |

For $n\ge 4$, one component is the closure of the locus where all the specified rows and columns are nonzero. Each proper subset of the row indices gives one more component by prescribing exactly which rows of $A$ are nonzero and taking the closure. The columns of $B$ give a second family. Thus the count is $1+2(2^n-1)$.

At order three, six triangular families survive as separate components, one for each ordering of the coordinates. The [classification proof, D114](docs/core/classification.md) establishes completeness. The counts concern algebraic irreducibility over $\mathbb C$. Real connected components are a separate question.

## A point on two components

Set $A=I_4$ and $B=\operatorname{diag}(1,1,1,0)$. The fourth column of $B$ vanishes. Replacing the last diagonal entry by any nonzero number also gives a solution, so the original point lies in the closure of the full-support locus. The [membership criterion](docs/global/membership.md) counts exactly two components through this point.

With Python 3.11 or later, run the following commands from the repository root.

```sh
python -m pip install -r requirements.txt
python -m checks
```

```python
from sympy import diag, eye
from coincidence import branch_info, kernels

A = eye(4)
B = diag(1, 1, 1, 0)
print([len(K) for K in kernels(A)])  # [1, 1, 1, 1]
print(branch_info(A, B)["number"])  # 2
```

Run `python -m checks --all` for the full suite or open [demos/index.html](demos/index.html) locally. The [reproduction guide](docs/reproducing.md) distinguishes exact certificates, numerical diagnostics and general proofs.

## Further results

| Topic | Chapters |
|---|---|
| Fixed factors and closure under squaring | [Column kernels](docs/algebra/partners.md) · [Squares](docs/algebra/squares.md) |
| The change from order three to four | [Velocities at the identity](docs/local/velocities.md) · [Triangular families](docs/global/triangular.md) |
| Recognizing the weighted family | [Change-of-basis certificates](docs/core/recognition.md) · [Classification](docs/core/classification.md) |
| Removing equations | [Direction spaces](docs/core/directions.md) · [Graph deletion](docs/core/graph-deletion.md) |
| Detecting singularities | [Cycle geometry](docs/core/cycles.md) · [A four-dimensional counterexample](docs/core/hidden-singularity.md) |
| Recovering missing entries | [Matrix completion](docs/completion/derangements.md) · [Local recovery](docs/applications/recovery.md) · [Interference alignment](docs/applications/alignment.md) |

## Citation and scope

> yemaodiaoling-max (2026). *Ordinary–Hadamard product coincidence* (Version 1.4.0) [Working paper]. [Zenodo · 10.5281/zenodo.25780381](https://doi.org/10.5281/zenodo.25780381)

For a specific claim, give its chapter and theorem or section. The [Zenodo series](https://doi.org/10.5281/zenodo.25673501) points to the latest archived version. Cite the version DOI above for this edition. [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [Citation guide](CITING.md)

The [review notes](REVIEW.md) list the corrections in this edition. The [provenance statement](docs/provenance.md) describes human and AI contributions to the derivations, writing and checks. This working paper has not undergone independent peer review. The [literature review](docs/references.md) and [bibliography](docs/bibliography.md) identify earlier work and the scope of each claim.

Original prose and figures use [CC BY 4.0](LICENSES/CC-BY-4.0.txt), code uses [MIT](LICENSES/MIT.txt), and project-generated CSV and JSON data in `data/` use [CC0 1.0](LICENSES/CC0-1.0.txt). See the [license map](LICENSE) for boundaries and exceptions.

[Change log](CHANGELOG.md) · [Review and contributions](CONTRIBUTING.md) · [Release process](RELEASING.md) · [Automated checks](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)
