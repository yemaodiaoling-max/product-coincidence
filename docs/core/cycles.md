# Distinguishing coincidence from general pairings with four equations

[Contents](../README.md) · D112 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/cycles.md)

Extract the smallest off-diagonal cycle from [111](directions.md). Retain only the directions incident to its edges, disregarding the other rows and columns. In order four, retain the four cells $(1,3),(1,4),(2,3),(2,4)$.

| Projective solution space for the four directions | Independent general pairings | Two-product coincidence |
| --- | ---: | ---: |
| Number of irreducible components | 1 | 1 |
| Complex dimension | 8 | 8 |
| Multidegree | Same | Same |
| Smoothness | Smooth | Singular |
| Topological Euler characteristic | **84** | **83** |

Both numbers are topological invariants of the entire space of four directions, not counts of solutions on a section or of irreducible components. If the other four unused directions are also retained, both numbers must be multiplied by $4^4$. This paper is independent of the classification of the original equations in all orders.

## 1 The distinction first appears on a cycle

Fix $n\ge4$ and suppose that all edge pairing matrices are invertible. On a tree, successive changes of basis at the vertices, proceeding from the root toward the leaves, simultaneously reduce all pairing matrices to the identity. Each new direction is subject to just one nonzero linear condition, so the solution space of a tree is an iterated projective bundle. **With only off-diagonal edges allowed, no configuration of three or fewer cells can distinguish the pairing coefficients.**

For a simple bipartite cycle of length $2k$, denote the column directions by $y_1,\ldots,y_k$, with the $i$th row direction $x_i$ paired with the two adjacent columns. After removing one edge of the cycle, changes of basis reduce all the remaining pairings to the identity, leaving $M$ as the matrix on the omitted edge. Alternatively, define directly
$$
T_i=H_{r_i c_{i+1}}^{-1}H_{r_i c_i},\qquad
M=T_k\cdots T_1,\quad c_{k+1}=c_1.
$$
Changing the starting point changes the matrix only by conjugation, and reversing the orientation replaces it by its inverse. The two columns impose identical conditions on row $i$ if and only if $[y_{i+1}]=[T_i y_i]$. The starting directions for which the conditions coincide all the way around the cycle are precisely the eigendirections of $M$.

Let $\mathcal E(M)$ denote the reduced projective set of all eigenlines, and define
$$
g(M)=\chi(\mathcal E(M))=\sum_{\lambda}\dim\ker(M-\lambda I).
$$
The last quantity is precisely the total number of Jordan blocks.

## 2 A formula for cycles

**Theorem.** The direction variety $Y$ of the entire cycle satisfies
$$
\boxed{\chi(Y)=(n-1)^{2k}+g(M)-1.}
$$
More strongly, let $\mathbb L=[\mathbb A^1]$ and $P_d=1+\mathbb L+\cdots+\mathbb L^d$. In the Grothendieck ring of complex algebraic varieties, we have
$$
[Y]=P_{n-2}^{2k}+\mathbb L^{k(n-2)}\big([\mathcal E(M)]-1\big).
$$

**Proof.** Given the column directions, each row direction generally ranges over $\mathbb P^{n-3}$. The space of choices jumps to $\mathbb P^{n-2}$ precisely on $D_i=\{[y_{i+1}]=[T_i y_i]\}$. After stratifying according to which of these conditions hold, the kernels form vector bundles, so the classes of the projective bundles can be multiplied directly. Write the contribution of each row as $P_{n-3}+\mathbb L^{n-2}\mathbf 1_{D_i}$ and expand. When $s<k$ coincidence conditions are specified, the corresponding edges form a forest, and the intersection is $(\mathbb P^{n-1})^{k-s}$. In the Grothendieck ring of varieties we take each intersection with its reduced structure. When all $k$ conditions are specified, the reduced intersection is $\mathcal E(M)$. Thus
$$
[Y]=(P_{n-3}P_{n-1}+\mathbb L^{n-2})^k+
\mathbb L^{k(n-2)}([\mathcal E(M)]-1).
$$
The expression in parentheses is $P_{n-2}^2$. Taking the compactly supported Euler characteristic sends $\mathbb L$ to 1. Since $Y$ is projective, this gives the ordinary Euler characteristic. $\square$

Irreducibility can also be checked directly. The open stratum on which no pair of adjacent conditions coincides is a fiber product of projective bundles over an irreducible base and has dimension $2k(n-2)$. When exactly $s$ coincidences occur and $0<s<k$, the base loses $s(n-1)$ dimensions, whereas the fiber gains only $s$ dimensions. The dimension deficit of the stratum on which all conditions coincide is at least $k(n-2)-(n-1)>0$. Each irreducible component has codimension at most the number of equations, so no irreducible component lies in the boundary. Smoothness of the open stratum and the fact that the entire variety is a complete intersection of the expected dimension also imply reducedness. The multidegree depends only on the graph.

## 3 The same matrix also detects singularities

**Proposition.** $Y$ is smooth if and only if $M$ has no repeated eigenvalues.

Let $S_1=I,\ S_{i+1}=T_iS_i$ for $i<k$. Substituting $y_i=S_i z_i$ and replacing the row variables by $x_i H_{r_ic_i} S_i$ puts the two adjacent equations at each row in standard pairing form, except that the last pairing has matrix $M^{-1}$. Inversion preserves eigenvalue multiplicities, eigendirections, and the pairings between corresponding left and right eigenvectors. In the following argument, temporarily denote the last pairing matrix by $M$ and continue to denote the directions by $x_i,y_i$. The equations are then $x_i y_i=x_i y_{i+1}=0$, with the last equation replaced by $x_k M y_1=0$. If the differentials are linearly dependent and one coefficient in a dependence relation vanishes, the differentials at adjacent vertices and the invertibility of the matrices successively force all coefficients to vanish. Thus every coefficient in a nontrivial relation is nonzero. Differentiating with respect to the row variables shows that all column directions coincide and that their representative $y$ is a right eigenvector of $M$. Differentiating with respect to the column variables shows that all row directions likewise coincide and that their representative $x$ is a left eigenvector. After choosing common representatives, denote the coefficients of the left-hand equations by $\alpha_i$ and those of the right-hand equations by $\beta_i$. If $My=\lambda y,\ xM=\mu x$, then
$$
\alpha_i+\beta_i=0\ (i<k),\quad
\alpha_k+\lambda\beta_k=0,\quad
\alpha_i+\beta_{i-1}=0\ (i>1),\quad
\alpha_1+\mu\beta_k=0.
$$
This requires precisely that $\lambda=\mu$. We must also have $xy=0$. Conversely, these conditions suffice to construct the coefficients of a dependence relation. The calculation can be performed on vector representatives because, at a zero, the differentials already annihilate the scaling directions.

For a simple eigenvalue, the corresponding left and right eigenvectors pair nontrivially. If the eigenspace has dimension at least two, one can choose a nonzero right eigenvector annihilated by a left eigenvector. If there is a nontrivial Jordan chain, its initial vector belongs to the image of $M-\lambda I$ and is automatically annihilated by every left eigenvector for the same eigenvalue. This completes the proof.

This reveals a subtlety. Repeated eigenvalues can produce singularities, but if the matrix remains diagonalizable, then $g(M)=n$ and the Euler characteristic is unchanged. The decrease in the Euler characteristic is precisely the sum, over all Jordan blocks, of the block length minus one.

## 4 Substitution into the original equations and computation of the difference

If the sets of row and column indices are disjoint, then $2k\le n$ and
$$
H_{rc}=I-e_ce_r^T,\qquad
T_i=I+(e_{c_{i+1}}-e_{c_i})e_{r_i}^T.
$$
All pairwise products of these rank-one increments vanish. Hence
$$
M=I+Q,\qquad Q=\sum_i(e_{c_{i+1}}-e_{c_i})e_{r_i}^T,
\quad Q^2=0,\quad \operatorname{rank}Q=k-1.
$$
The rank follows from the $k$ successive difference vectors around the cycle, whose only relation is that their sum vanishes. For independent general pairings, $M$ can be a general invertible matrix with $n$ simple eigenvalues. For two-product coincidence, however, $M$ has only the eigenvalue 1, with eigenspace of dimension $n-k+1$. Consequently,
$$
\boxed{\chi_{\mathrm{gen}}=(n-1)^{2k}+n-1,\qquad
\chi_{\mathrm{coinc}}=(n-1)^{2k}+n-k.}
$$
For the four cells in order four, $Q=(e_4-e_3)(e_1-e_2)^T$, giving $81+3=84$ versus $81+2=83$. When the row and column index sets overlap, the difference $k-1$ cannot be carried over unchanged. The matrix product must be recomputed. If diagonal cells are involved, the corresponding matrices are not invertible, and the cycle formula in this paper does not apply.

**Direct connection with the communications problem.** Starting in order four, the full cross-link graph in the paper on interference alignment contains the four-cycle above. A singular point of the four-cycle can be extended one vertex at a time to a solution on the full cross-link graph, because at most $n-1$ constraints arise at each step and no edges remain to be added among the four chosen vertices. The original dependence among the four Jacobian rows persists in the full system. By the expected-dimension assertion of the direction space theorem, the direction variety of the full cross-link graph is also singular. This corollary concerns the ambient variety on which no direct-link gain condition is imposed. It does not automatically follow that all the extended points are usable for communication, nor can one infer that the nine solutions obtained by a general section are ill-conditioned.

## 5 Verification and prior work

[cycles.py](../../checks/cycles.py) independently recomputes the Euler characteristics of smooth four-cycles for $n=3,\ldots,7$ by integrating Chern classes of the tangent bundle. It also enumerates the column directions and computes the kernel sizes over small finite fields. In order four over the field of five elements, the original four-cycle has 942271 direction points, whereas the comparison system with $\operatorname{diag}(1,2,3,4)$ on the last edge and identity matrices on all other edges has 925396. The original system has more points in the finite-field comparison because it has an entire projective plane of eigenlines, whereas the comparison system has only four eigenpoints. Finite-field point counts must not be interpreted as complex topological Euler characteristics.

There is an established literature on Euler characteristics of quiver Grassmannians, notably [Poettering's paper on tree and band modules](https://arxiv.org/abs/1002.3040), [the direct-sum formula in Proposition 3.6 of Caldero and Chapoton](https://arxiv.org/pdf/math/0410187#page=9) (see also [Proposition 1 of Caldero and Reineke](https://arxiv.org/pdf/math/0611074))  and [the work of Lorscheid and Weist on singularities](https://arxiv.org/abs/1706.00860). Here we reduce a simple cycle directly to an eigenvector calculation and make no claim of priority for the general cycle formula. What merits retention for this project is the explicit rank $k-1$ for the fixed pairings, the distinction in the minimal four-cell configuration, and its juxtaposition with the irreducibility theorem for cell deletions.
