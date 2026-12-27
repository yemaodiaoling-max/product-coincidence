# Recognizing the weighted equation from its coefficients

[Contents](../README.md) · D115 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/recognition.md)

Given $n^2$ complex matrices $H_{ij}$, consider $a_iH_{ij}b_j=0$. The following three questions differ in difficulty.

1. Can the entire weighted family of [114](classification.md) be recognized directly? Yes. Only kernels, intersections, changes of basis, and scalar ratios are needed.
2. For systems outside this family, can the hypothesis of [111](directions.md) be reduced to a one-sided test? Yes, although in general one must still establish the irreducibility and codimension of determinantal varieties.
3. Do all coefficient tables passing the test of 114 have the same geometry? The component counts and multidegrees agree, but four off-diagonal cells already suffice to detect a change in Euler characteristic.

## 1 A Coordinate-Free Recognition Theorem

Let $n\ge3$. Allow independent changes of basis in the target space at each row vertex and the source space at each column vertex, together with independent multiplication of each edge map by a nonzero scalar. First check that every row and every column contains exactly one cell of rank $n-1$ and that all other cells are invertible. If necessary, permute the column labels to place the singular cells on the diagonal. The objective is to determine whether there exist invertible $P_i,Q_j$ and nonzero $c_{ij}$ such that
$$
 P_i^{-1}H_{ij}Q_j=c_{ij}(I-\lambda_{ij} e_je_i^T),\quad
 \lambda_{ii}=1,\quad\lambda_{ij}\ne0. \tag{1}
$$
Reject the table if any of the following steps fails. Finally, verify (1) cell by cell. A successful verification gives a certificate. **The test is necessary and sufficient for membership in this family.**

### 1.1 Recovering the Coordinate Axes at Each Vertex

Denote the axes in the $i$th target space by $p_{ik}=[P_i e_k]$ and those in the $j$th source space by $q_{jk}=[Q_j e_k]$, where square brackets denote lines. Recover them in the following order.

$$
\begin{aligned}
q_{jj}&=\ker H_{jj},\\
p_{ij}&=H_{ij}q_{jj}\qquad(i\ne j),\\
q_{ji}&=H_{kj}^{-1}p_{ki}\qquad(k\notin\{i,j\},\ i\ne j),\\
p_{ii}&=\langle p_{ij},H_{ij}q_{ji}\rangle\cap
          \langle p_{il},H_{il}q_{li}\rangle
          \qquad(i,j,l\text{ pairwise distinct}).
\end{aligned}
$$

Necessity follows directly from (1). In the third step, the shear fixes the $i$th axis. The two planes in the final step are spanned by the axes indexed by $i,j$ and $i,l$, respectively, and their intersection is exactly one line. The $n$ lines recovered at each vertex must be independent. Choose an arbitrary nonzero representative of each to form $P_i^0,Q_j^0$, and write $D_{ij}=(P_i^0)^{-1}H_{ij}Q_j^0$.

### 1.2 Only Scalar Compatibility Remains

The $k$th diagonal entry $d_{ij}^k$ of $D_{ij}$ vanishes only when $i=j=k$. To make the nonzero diagonal entries equal, we require $d_{ij}^k=c_{ij}u_{ik}v_{jk}$. Taking $k=1$ as the reference, set $u_{i1}=v_{j1}=1$. For each $k\ne1$, solve the following equations on the complete bipartite graph with $(1,1),(k,k)$ removed
$$
 u_{ik}v_{jk}=d_{ij}^k/d_{ij}^1.
$$
The graph is connected, so it suffices to set an arbitrary row value equal to one, propagate the values by division along a spanning tree, and check the remaining edges. Compatibility among the nonzero diagonal entries at $(1,1)$ is left to the final step. Recompute the transformed matrices using
$$
 P_i=P_i^0\operatorname{diag}(u_{ik}),\qquad
 Q_j=Q_j^0\operatorname{diag}(v_{jk}^{-1})
$$
Normalize each cell by one of its nonzero diagonal entries. In each off-diagonal cell, take the negative of the entry in position $(j,i)$ as $\lambda_{ij}$ and require it to be nonzero. Finally, verify (1) entry by entry. Each diagonal cell must be exactly $I-e_ie_i^T$.

If the original table admits the desired reduction, arbitrary choices of axis representatives introduce only separate row and column scalings. Connectivity of the graph ensures that any two solutions of the ratio equations differ only by a pair of reciprocal constants for each $k$, which does not affect whether the final step succeeds. Conversely, the final step itself gives a certificate. In total, the procedure requires $O(n^2)$ standard linear algebra operations on matrices of order at most $n$. A naive implementation uses $O(n^5)$ field operations, disregarding the bit lengths of exact numbers.

### 1.3 When the System Is Equivalent to the Original Equations

Once the matching and labels are fixed, two tables in standard form are equivalent if and only if
$$
 \lambda'_{ij}/\lambda_{ij}=d_i/d_j
$$
holds for some choice of nonzero $d_i$. Necessity follows from the uniqueness of axis recovery and the connected ratio graphs above. Sufficiency follows by applying the same diagonal change of basis at every vertex. One may set $d_1=1$, read off the values directly from the first column, and check the entire table. Equivalently, the products of the weights around all directed two-cycles and three-cycles must agree cycle by cycle.

Thus only a small fraction of the family is equivalent to the original equations. There are $n(n-1)$ continuous weight parameters. Subtracting the $n-1$ effective diagonal degrees of freedom leaves $(n-1)^2$ parameters. For $n\ge4$, the weighted classification simultaneously classifies the irreducible components under every pattern of cell deletions for these mutually inequivalent systems.

**Usage.** The function $\mathrm{recognize}(H)$ in the [Recognition Module](../../coincidence/recognition.py) takes an exact matrix table with zero-based indexing and assumes that the singular matching has already been placed on the diagonal. It returns $L,F,G,C$, with the direct certificate $F_iH_{ij}G_j=C_{ij}(I-L_{ij}e_je_i^T)$. Use $\mathrm{gauge\_equal}(L,\mathbf1\mathbf1^T)$ to determine whether the system is equivalent to the original equations. The implementation is intended for exact numbers and provides no numerical tolerance test for noisy data.

## 2 Why the Ranks of the Individual Cells Do Not Suffice

Set all off-diagonal weights equal to zero. The rank of the pairing matrix in every cell remains exactly the same as for nonzero weights. Take $B$ to have zero diagonal and rank two, and impose $AB=0$. Write $B=UV$, where $U$ has size $n\times2$ and $V$ has size $2\times n$, with both factors of full rank. Each equation $U_{i*}V_{*i}=0$ independently defines a three-dimensional irreducible cone. Generically, all the row and column factors can be nonzero and both matrices can have full rank. After subtracting the four degrees of freedom of $\mathrm{GL}_2$, the family of matrices $B$ has dimension $3n-4$. Next, choose each row of $A$ to annihilate $U$, giving a total of $n(n-2)$ dimensions. The rows and columns can all be nonzero at a general point. The combined dimension is
$$
 n^2+n-4 .
$$
For $n\ge5$, this exceeds the expected dimension. For $n=4$, it equals the expected dimension, but the family lies in the closed locus where every diagonal entry of $B$ vanishes, which excludes $(I,I)$. Thus even in order four, irreducibility and the expected dimension cannot hold simultaneously. This argument uses the vanishing of all shears and does not imply that an arbitrary single zero weight destroys the classification. On this open set of nonzero rows and columns we may scale them independently. Passing to directions subtracts $2n$ from both the actual and the expected dimension.

## 3 An Equivalent One-Sided Criterion for Arbitrary Coefficients

Let $n\ge3$ and work solely with the column directions $B\in(\mathbb P^{n-1})^n$. Define
$$
 N_i=[H_{ij}b_j]_j,\quad
 D=\{B:\det N_i=0\ \forall i\},\quad
 D_{\mathbf r}=\{B:\operatorname{corank}N_i\ge r_i\ \forall i\}.
$$
Write $m=n(n-2)$ and take $1\le r_i\le n$. The following two conditions together are equivalent to the sole hypothesis of 111.

* The underlying set of $D$ is irreducible of dimension exactly $m$.
* For every $\mathbf r\ne\mathbf1$,
$$
 \dim D_{\mathbf r}\le m-1-\sum_i(r_i-1), \qquad \dim\varnothing=-\infty. \tag{2}
$$

**Proof.** $D$ is precisely the image of the direction space of the full graph. If 111 holds, then at a general point every $N_i$ has rank exactly $n-1$, so the projection is generically one-to-one. The inverse image of each jump locus is a proper closed subset, and its fibers have dimension at least $\sum(r_i-1)$, giving (2). Conversely, all kernels are generically lines, and on this open set the row directions can be recovered uniquely using minors of maximal rank. Stratify the remainder by the exact kernel dimensions. By (2), the inverse image of each stratum has dimension at most $m-1$ and cannot contain any irreducible component. This proves the assertion.

The strict margin of one rules out an entire component over the exceptional locus. Weakening the inequality by one dimension still bounds the total dimension, but the argument would no longer exclude components of equal dimension. The count uses the fiber dimension principle. For $n\ge4$, the weighted classification gives (2) simultaneously for all nonzero shears, bounding all rank jumps in a concrete family of simultaneous determinantal loci without first decomposing their ideals.

## 4 The Same Components but Three Types of Four-Cycles

Choose $k$ row indices and $k$ column indices with the two sets disjoint, and form the cycle of [112](cycles.md). By (1), we have
$$
 M=I+Q,\quad Q=\sum_i
 (\lambda_{r_i c_{i+1}}e_{c_{i+1}}-\lambda_{r_i c_i}e_{c_i})e_{r_i}^T,
 \qquad Q^2=0.
$$
The determinant of the nontrivial block has only two perfect matching terms, and deleting one row and one column still leaves a nonzero path minor. Hence
$$
 \operatorname{rank} Q=k-\epsilon,\quad
 \epsilon=\mathbf1\{\prod_i\lambda_{r_i c_i}=\prod_i\lambda_{r_i c_{i+1}}\},
 \qquad \chi=(n-1)^{2k}+n-k-1+\epsilon.
$$

In order four, change only $\lambda_{13}$ to $t\ne0$. Consider the four cells in rows $1,2$ and columns $3,4$, omitting isolated vertices.

| Coefficients | Affine component count for the full graph | Euler characteristic of the four-cell direction space | Four-cell direction space |
|---|---:|---:|---|
| Independent general pairings | 31 | 84 | Smooth |
| $t=1$ | 31 | 83 | Singular |
| $t\ne0,1$ | 31 | 82 | Singular |

A four-cycle detects only whether the two products are equal. The coefficients cannot be recovered from the Euler characteristic. More precisely, all four-cycles of this type attain the balanced value if and only if the off-diagonal table can be written as $\lambda_{ij}=u_i v_j$. To prove this, observe that the row ratios on four-cycles make $\lambda_{ij}/\lambda_{kj}$ independent of $j\notin\{i,k\}$. Any three rows admit a fourth index as a common column, so these row ratios satisfy the transitivity law. We can therefore separate out $u_i$, leaving a factor that depends only on the column. The converse is immediate. This condition is still weaker than that of §1.3. For example, when all off-diagonal weights equal two, every four-cycle is balanced, but the product around each directed two-cycle is four. The argument requires $n\ge4$. There are no such four-cycles in order three.

A more refined question beyond the present scope is whether balance or imbalance affects the stability of solutions for these fixed explicit pairings. Without a noise model and condition number estimates, the three Euler characteristics in the table establish only topological differences and cannot serve as measures of communication performance.
