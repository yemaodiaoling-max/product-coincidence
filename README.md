# Ordinary–Hadamard product coincidence

**[Start here · Six pages](paper/guide/digest.md)** · [中文六页精编](paper/guide/digest.zh.md) · [Bilingual PDF](paper/guide/coincidence.pdf) · [Choose a topic](paper/guide/README.md)

For the geometry, read §§1–3. For the two counting problems, go to §4. For the complexity of filling missing entries, see §§5–6. The [source guide](paper/guide/sources.md) marks which proofs are public and which results are still outlines.

[Core paper](paper/README.md) · [English PDF · 19 pages](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.2.0/product-coincidence-1.2.0-en.pdf) · [中文全文](docs-zh/README.md) · [中文 PDF · 15 页](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.2.0/product-coincidence-1.2.0-zh.pdf)

[Independent preprint · Perfect matchings and monodromy of coupled diagonal shifts](paper/coupled-shifts/README.md) · [English PDF](paper/coupled-shifts/coupled-shifts-en.pdf) · [中文 PDF](paper/coupled-shifts/coupled-shifts-zh.pdf) · [Article DOI 10.5281/zenodo.25680364](https://zenodo.org/records/25680364)

[Working paper v1.2.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.2.0) · [DOI 10.5281/zenodo.25676730](https://doi.org/10.5281/zenodo.25676730) · [Cite this work](CITING.md) · [中文首页](README.zh-CN.md)

**For the classification proof, read the [standalone paper](paper/README.md).** Both the classification and its proof are in one place. [Theorem B](docs/core/deletions.md) tracks each component as equations are removed. The full collection remains available in [English](docs/README.md) and [Chinese](docs-zh/README.md).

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

> yemaodiaoling-max (2026). *Ordinary–Hadamard product coincidence* (Version 1.2.0) [Working paper]. Zenodo. [https://doi.org/10.5281/zenodo.25676730](https://doi.org/10.5281/zenodo.25676730)

For a specific claim, give its chapter and theorem or section. The [Zenodo series](https://doi.org/10.5281/zenodo.25673501) points to the latest archived version. Use the version DOI above for this edition. [BibTeX](CITATION.bib) · [CFF](CITATION.cff) · [Citation guide](CITING.md)

The [review notes](REVIEW.md) list the corrections in this edition. The [provenance statement](docs/provenance.md) describes human and AI contributions to the derivations, writing and checks. This working paper has not undergone independent peer review. The [literature review](docs/references.md) and [bibliography](docs/bibliography.md) identify earlier work and the scope of each claim.

Original prose and figures use [CC BY 4.0](LICENSES/CC-BY-4.0.txt), code uses [MIT](LICENSES/MIT.txt), and project-generated CSV and JSON data in `data/` use [CC0 1.0](LICENSES/CC0-1.0.txt). See the [license map](LICENSE) for boundaries and exceptions.

[Change log](CHANGELOG.md) · [Review and contributions](CONTRIBUTING.md) · [Release process](RELEASING.md) · [Automated checks](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)
