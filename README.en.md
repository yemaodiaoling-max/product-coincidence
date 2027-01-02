# From linear fibers to irreducible components

[Research homepage](https://yemaodiaoling-max.github.io/product-coincidence/) · [Explore component counts](https://yemaodiaoling-max.github.io/product-coincidence/components/) · [Open problems](https://yemaodiaoling-max.github.io/product-coincidence/problems/)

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

[Dual determinants and cancellation](docs/dual/index.md) · [Two-page summary](paper/dual/dual-en.pdf) · [Read by problem](docs/dual/landscape.md)

**[Start here · Six pages](paper/guide/digest.md)** · [中文六页精编](paper/guide/digest.zh.md) · [Bilingual PDF](paper/guide/coincidence.pdf) · [Choose a topic](paper/guide/README.md)

[Quadratic coordinates and exact checks](paper/coordinates.md) · [Project overview](README.md) · [Working paper v1.4.0](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.4.0) · [中文首页](README.zh-CN.md)

For the complete deletion theorem, read [the core paper](paper/classification.md) and its [results and scope](docs/core/deletions.md).

This English guide follows [D114, §§1–9](docs/core/classification.md) and [D111, §1](docs/core/directions.md). It derives the fiber description, the count from the support classification and the dimension of the triangular families. The full induction proving that the list is exhaustive appears in D114. [English text and proofs](docs/README.md) · [English PDF](paper/classification-en.pdf) · [中文全文](docs-zh/README.md)

## 1. One equation, two linear descriptions

Write $a_i$ for row $i$ of $A$, $b_j$ for column $j$ of $B$, and $e_i$ for the standard coordinate vectors. Over $\mathbb C$, assume $\lambda_{ii}=1$ and $\lambda_{ij}\ne 0$ for $i\ne j$. The $(i,j)$ equation of $AB=\Lambda\circ A\circ B$ is

$$
a_i H_{ij}b_j=0,\qquad H_{ij}=I-\lambda_{ij}e_je_i^T.
$$

Indeed, $a_i e_j=a_{ij}$ and $e_i^T b_j=b_{ij}$. Stack the $n$ equations involving $b_j$ and define

$$
K_j(A)=A-\operatorname{diag}(\lambda_{1j}a_{1j},\ldots,\lambda_{nj}a_{nj}).
$$

Each column satisfies $K_j(A)b_j=0$. Once $A$ is fixed, its entire fiber is therefore

$$
\prod_{j=1}^n \ker K_j(A),\qquad
\dim \Gamma_A=\sum_{j=1}^n\bigl(n-\operatorname{rank}K_j(A)\bigr).
$$

The same equations read by rows give $a_i N_i(B)=0$, where the $j$th column of $N_i(B)$ is $H_{ij}b_j$. Either factor can be fixed first. For example, at $A=I_n$ every column has one free coordinate. At $A=0$ all $n^2$ coordinates of $B$ are free.

## 2. Counting the components

Call a pair **full support** if no row of $A$ and no column of $B$ vanishes. Individual entries may vanish. Independent nonzero rescalings of the $n$ rows and $n$ columns preserve every equation. Removing these $2n$ scales gives the direction space $W$ in $(\mathbb P^{n-1})^{2n}$.

The substantive input from [D114](docs/core/classification.md) is the following classification for $n\ge 3$.

- Every irreducible component of $W$ gives a component of the affine variety by restoring the scales and taking the closure.
- For every proper subset $S$ of $\{1,\ldots,n\}$, the closure of the locus with nonzero columns of $B$ indexed exactly by $S$ is one component. The same statement holds for nonzero rows of $A$.
- These components are distinct and exhaust the list. Their closures can meet. A pair with zeros on both sides can thus lie on several components.

Write $c(W)$ for the number of direction components. There are $2^n-1$ proper subsets on each side, including the empty set, so

$$
c(\Gamma)=c(W)+2(2^n-1).
$$

For $n\ge4$, the induction in D114 gives an irreducible $W$ of dimension $n(n-2)$. Restoring the scales yields $n(n-2)+2n=n^2$ dimensions. The count is $1+2(2^n-1)=2^{n+1}-1$. The other components also have dimension $n^2$ by the classification.

## 3. Why order three stands out

Fix an order of the coordinates and take $A$ upper triangular in that order. For a general such $A$, $K_j(A)$ is upper triangular with exactly one zero diagonal entry, at $j$. Its other diagonal entries are nonzero on an open set. Back substitution forces the entries of $b_j$ below $j$ to vanish, leaves its $j$th entry free and determines all the earlier entries. Thus $B$ is upper triangular in the same order.

The independent parameters are the $n(n+1)/2$ entries of $A$ and one scale for each of the $n$ columns of $B$. The gap between the component dimension and this family dimension is

$$
n^2-\left(\frac{n(n+1)}2+n\right)=\frac{n(n-3)}2.
$$

At $n=3$ the gap vanishes. The six orders give six distinct triangular families. Together with the component obtained from the locus where all off-diagonal entries are nonzero, they give $c(W)=7$. Hence $c(\Gamma)=7+2(8-1)=21$.

At $n=4$ the gap is two. These triangular families are now too small to be components. Ruling out other families of the full dimension is the hard part of the proof. D114, §§2–7 uses lower-order dimension bounds and the two descriptions in §1 to do so. This is why the parameter count alone cannot establish the general formula.

## 4. The first two orders

At order one the equation is an identity. At order two put

$$
A=\begin{pmatrix}x&a\\ b&y\end{pmatrix},\qquad
B=\begin{pmatrix}u&c\\ d&v\end{pmatrix}.
$$

The equations reduce to

$$
ad=bc=0,\qquad xc+av=\lambda_{12}ac,\qquad bu+yd=\lambda_{21}bd.
$$

Setting $a=c=0$ leaves one irreducible quadratic equation in six variables. The change of variable $y'=y-\lambda_{21}b$ puts it in the form $bu+y'd=0$. Setting $b=d=0$ gives the other five-dimensional component by the same argument. In the two remaining choices forced by $ad=bc=0$, either the pair belongs to one of these components or the equations force $A=0$ or $B=0$. Each of these last two spaces has dimension four. See [D114, §9](docs/core/classification.md).

## 5. Removing equations

Use one vertex for each row and column, and an edge for each retained equation $a_iH_{ij}b_j=0$. The transfer theorem in [D111](docs/core/directions.md) applies to general bilinear pairings once the full direction space is irreducible of dimension $n(n-2)$ and $n\ge3$. If $r$ row vertices and $s$ column vertices retain all $n$ incident edges, the affine count becomes

$$
2^r+2^s-1.
$$

For example, removing one equation at order four changes $r=s=4$ to $r=s=3$, so the count drops from 31 to 15. The weighted classification supplies the hypothesis for this example. At order three the direction space splits, so the same inference fails.

The [recognition algorithm](docs/core/recognition.md) tests for the weighted family up to the specified changes of basis. The chapters on [cycle geometry](docs/core/cycles.md) and [hidden singularities](docs/core/hidden-singularity.md) address properties the component count alone cannot detect.

[How to cite the working paper](CITING.md) · [Literature and scope](docs/references.md) · [Bibliography](docs/bibliography.md) · [AI disclosure](docs/provenance.md) · [Licenses](LICENSE)
