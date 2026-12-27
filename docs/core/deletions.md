# Components under deletion of equations

[Contents](../README.md) · D117 · [Standalone paper and checks](../../paper/README.md) · [中文对照](../../docs-zh/core/deletions.md)

The [standalone manuscript](../../paper/README.md) proves the following two results. No entry is removed from either matrix. Only scalar equalities at the cells of $D$ are omitted.

## Theorems A and B

For $n\ge3$ over $\mathbb C$, impose $(AB)_{ij}=\lambda_{ij}A_{ij}B_{ij}$ off $D$, with $\lambda_{ii}=1$ and $\lambda_{ij}\ne0$. Let $r,s$ count untouched rows and columns. In order three $l_D$ counts orders satisfying $i\prec j$ for every $(i,j)\in D$. In higher orders $l_D=0$.

$$
\dim\Gamma_D=n^2+|D|,\qquad
\#\operatorname{Irr}\Gamma_D=2^r+2^s-1+l_D.
$$

The scheme is a reduced complete intersection. Labels consist of a principal component, nonempty subsets of untouched rows or untouched columns indicating the exact generic zero vectors, and in order three the compatible orders.

For $D\subseteq E$, every old component lies in a unique new one. Restrict each zero label to the untouched vertices, and keep each order that is still compatible. Empty restrictions and lost orders go to the principal label. If $a,b$ count newly touched rows and columns, the numbers of old components per new principal, row, column and order label are respectively

$$
2^a+2^b-1+l_D-l_E,\qquad 2^a,\qquad 2^b,\qquad 1.
$$

## Comparison and limits

- [Copenhaver, Hiller and Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) study coincidence of the unweighted products. The journal abstract establishes this overlap. We do not infer an absence of stronger results from the abstract.
- For a forest, radicality for arbitrary pairings follows from [Conca, De Negri and Gorla, Theorem 4.1](https://arxiv.org/abs/2203.08732). Section 5 compares the four-cycle $K_{2,2}$ with the standard pairing and relates existence of a surviving order to a positive matching in the auxiliary graph of omitted cells.
- [Conca and Welker, Corollary 1.2(2)](https://arxiv.org/abs/1801.07916) pass primeness or the complete intersection property of a common-pairing ideal to subgraphs. [Liwski, Theorems 3.18 and 4.2](https://arxiv.org/abs/2512.22954) gives a zero-set classification and dimensions for forests. Here the pairing depends on the edge and the full graph has cycles. The support calculation alone is not a priority claim.
- The [earlier release](https://doi.org/10.5281/zenodo.25675576) contains the [integral transfer argument](directions.md), [graph lemma](graph-deletion.md), [full systems](classification.md) and higher-order deletion count. The present additions are the reducible transfer argument, the order-three survival criterion under every deletion and the explicit affine maps. The proof uses the standard reducedness criterion [Stacks, Tag 031R](https://stacks.math.columbia.edu/tag/031R). The expectation and fiber sizes are deductions. No claim of exhaustive priority is made.

[All 512 masks](../../data/deletion-3.csv) · [Review and search limits](../../REVIEW.md) · [Bibliography](../bibliography.md)
