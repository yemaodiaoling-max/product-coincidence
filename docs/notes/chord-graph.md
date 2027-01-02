# Adjacency of components by rank-one chords

**Proof draft · Independent review pending** · [Research map](index.md) · [Membership test](../global/membership.md) · [Chord rank](lifting.md) · [中文对照](../../docs-zh/notes/chord-graph.md)

Work over the complex numbers in order $n\ge4$. Join two exact pairs when $\delta=1$ exactly. The zero pair is isolated. An edge records the ordinary cost. Active liftability is a separate question.

## 1. Two steps through the boundary

For $P=(A,B),Q=(C,D)$, put $K_j(A)=A-\operatorname{diag}(A_{*j})$ and $R_i(B)=B-\operatorname{diag}(B_{i*})$. Then

$$
F(Q-P)=-F(A,D)-F(C,B).
$$

If both first matrices are nonzero, choose $j$ so that neither shifted matrix vanishes. Each excludes at most one index. Choose $z$ outside both kernels. The pair $(0,ze_j^T)$ is a common neighbor. Transpose and exchange for nonzero second matrices.

For $(A,0),(0,D)$ use $(e_ix^T,ye_j^T)$ with $x^T(I-e_je_i^T)y=0$. Choose $i,j$ so $R_i(D),K_j(A)$ are nonzero. The bilinear hypersurface is irreducible since its coefficient rank is at least two. It projects onto both factors, so both $x^TR_i(D)$ and $K_j(A)y$ may be kept nonzero.

All these neighbors lack at least two rows and two columns, so belong to the principal component by the membership test. Two distinct nonzero multiples of such a vertex are not adjacent. Thus deleting the origin gives diameter two both for the full graph and on the principal component. The graph restricted to active pairs remains open.

## 2. Avoiding intersections

Call a point pure if it belongs to just one component. Use $X_S$ for the column family and $Y_T$ for its row counterpart. A pure point of $X_S$ has no zero first-matrix row and second-matrix column support exactly $S$. All missing columns have invertible shifts. These conditions also suffice by the membership test. Thus two pure points on different components have positive chord rank, by any missing column active on the other side or its row analogue.

**Draft claim.** The minimum is always one. Here are the details to review. At a general active pair all shifts have corank one. The row and column relation matrices $L,K$ of the [fourth-order witness](scale-cover.md) can be taken entrywise nonzero and diagonally inequivalent. Indeed the witness has

$$
L_{11}L_{22}K_{12}K_{21}\ne L_{12}L_{21}K_{11}K_{22}.
$$

Padding with units preserves the inequality and coranks. Permuting indices moves nonzero diagonal and off-diagonal entries to every position. Intersect the resulting open sets using [irreducibility](../../paper/classification.md). The differential of $F$ is onto since any nonzero annihilator would have rows proportional to those of $L$ and columns proportional to those of $K$, forcing diagonal equivalence.

* **Opposite families.** Perturb to $F(A,B)=\epsilon uv^T$ with general vectors supported on $T^c,S^c$. Project the second matrix onto columns in $S$ for one point and the first onto rows in $T$ for the other. The difference defect is $-\epsilon uv^T$. The missing shifts are invertible. Indeed applying the adjugate to the perturbed column equation gives a nonzero vector on the right by the nonvanishing original left-kernel pairing. The row case is dual.
* **Two column components.** First perturb with $u=e_i$ and full $v$. Now $R_i(B)$ is invertible. Deleting row $i$ of any column shift leaves independent rows by the original full left kernel. Prescribe the error row $f$ by choosing first-matrix row $fR_i(B)^{-1}$. Use the two complementary supports in turn and discard their bad columns. A nonzero residual kills the unique remaining kernel direction, giving purity. Only one first-matrix row changes. Transpose for the row family.
* **Principal and column components.** For two or more missing columns, change one row at an active point. Its attainable errors form the hyperplane orthogonal to the corresponding row of $L$, so a small change with precisely that missing support exists. Delete the bad columns as above. For one missing column use the [first chart example](chord-chart.md). Take one exact root and at a general nonroot zero the bad column. Its shift determinant is nonzero by direct substitution. The difference defect is supported in that column. Pad by units and permute to treat any order and index.

## 3. A projection question

For a pair of endpoints of order $N$ with chord rank $d$, let $d_m$ measure the defect rank of the difference restricted to a principal block of size $m$. The two restricted endpoints need not be exact. The [border interval](border-ranks.md) gives

$$
\max(0,d-3(N-m))\le d_m\le\min(m,N-m+d).
$$

All permitted successive ranks occur if zero directions are allowed. Construct a pair $(C,D)$ one border at a time and use endpoints $(C,0),(0,-D)$. Every truncation is then exact. The stronger simultaneous sharpness claim for active endpoints and all principal blocks is left for separate verification.
