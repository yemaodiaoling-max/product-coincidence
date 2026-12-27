# Component degrees and a local model with two rows and two columns

[Contents](../README.md) · D060 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/degrees.md)

[Component Membership](membership.md) describes the global irreducible components of the complex solution set in order four and their pairwise intersections. We now check this classification against the overall size of the solution set and its local geometry at special points. The first part counts the points in a general linear section, and the second explains how a single global component can split into two local branches at a point.

## 1 The degree of each component

We projectivize the 32 coordinates of a pair of matrices in $\mathbb P^{31}$ by taking them up to a common scalar. This is the usual projectivization of a homogeneous cone. Section 2 gives the multidegrees obtained by quotienting out the eight row and column scalings separately.

**Theorem.** Let $S$ be a proper subset and put $m=|S|$. Then
$$
\boxed{\deg X_S=\deg X_S^\vee=15^m,\qquad
\deg\mathcal P_4=35714.}
$$

**Proof.** Restrict $B$ by allowing only the columns indexed by $S$ to be nonzero. The resulting closed set is defined by $4m$ quadrics and is a reduced complete intersection, as shown in [Reducedness of the Direction Space](../core/directions.md). Its degree is $2^{4m}=16^m$. Its irreducible components are precisely the $X_T$ with $T\subseteq S$. Thus
$$
\sum_{T\subseteq S}\deg X_T=16^{|S|}.
$$
Inclusion–exclusion on the subset lattice gives $(16-1)^{|S|}$. The full scheme $\Gamma_0$ is likewise a reduced complete intersection of degree $2^{16}=65536$. Subtracting the contributions of the proper subsets on both sides gives
$$
\deg\mathcal P_4
=2^{16}-2\sum_{m=0}^3\binom4m15^m
=2\cdot15^4-2^{16}=35714.
$$

| Description at a general point | Number of components | Degree per component | Total |
|---|---:|---:|---:|
| One side identically zero | 2 | 1 | 2 |
| Exactly one row or one column retained | 8 | 15 | 120 |
| Exactly two rows or two columns retained | 12 | 225 | 2700 |
| Exactly three rows or three columns retained | 8 | 3375 | 27000 |
| Principal component | 1 | 35714 | 35714 |
| Total | 31 |  | 65536 |

The degree counts the intersection points with a general linear space of complementary dimension, with multiplicities. The count of just eight diagonal completions for general data arises from a different choice of what to prescribe. The two counts use different linear conditions, projectivizations, and boundaries.

## 2 Recovering the individual coefficients from the row and column directions

On $W\subset(\mathbb P^3)^8$, let $h_i,k_j$ denote the hyperplane classes corresponding to row $i$ and column $j$, respectively. Each pairing equation has class $h_i+k_j$. The complete intersection formula gives
$$
[W]=\prod_{i,j=1}^4(h_i+k_j),\qquad h_i^4=k_j^4=0.
$$
Each choice of summands in the expansion can be represented by a four-by-four array. In each cell, choose either the row or the column. No row may consist entirely of row choices, and no column may consist entirely of column choices. The sum of the coefficients of the surviving terms is
$$
15^4+15^4-16^4=35714.
$$
Indeed, choosing the row in every cell of some row is incompatible with choosing the column in every cell of some column. This number agrees with that in the preceding section. There is also an independent explanation for the equality. On $W$, form the direct sum $E$ of the eight tautological line subbundles corresponding to the eight directions. The natural map from the projective bundle $\mathbb P(E)$ to the usual projectivization of the principal component is birational. The hyperplane class pulls back to the relative hyperplane class. By the projective bundle formula, integrating its fifteenth power amounts to integrating over $W$ the degree-eight part of $\prod_i(1-h_i)^{-1}\prod_j(1-k_j)^{-1}$. This counts each surviving coefficient above exactly once.

**An application.** On row $i$ impose $a_i$ general linear conditions and on column $j$ impose $b_j$, with $\sum_i a_i+\sum_j b_j=8$. Counting solutions in terms of directions, the answer is the coefficient of
$$
\prod_i h_i^{3-a_i}\prod_j k_j^{3-b_j}
$$
in the product above. Interpret a coefficient with a negative exponent as zero. If this coefficient vanishes, there are no solutions for general conditions. Here “fixing a direction” counts as three conditions. Fixing two rows and two columns without first requiring them to be mutually compatible imposes too many conditions, so this formula does not apply directly to the problem in Chapter 39.

## 3 A general point with two zero rows and two zero columns

Choose the same index set $1,2$ on both sides. Set the first two rows of $A$ and the first two columns of $B$ equal to zero, and take general compatible data for the remaining two rows and two columns. We use the conditions defining the nonempty open set in [Chapter 39, Sections 1 and 3](../completion/mixed.md). The two retained rows impose two independent equations on each known column, so the parameter space of the retained data is smooth of dimension $8+4=12$. Once the unknown rows and columns satisfy their respective pairing equations with the known data, they lie in four two-dimensional spaces. Locally, we may choose bases analytically and write their coordinates as $u_1,u_2,v_1,v_2\in\mathbb C^2$.

Near this point, the remaining equations of the original solution set are precisely
$$
u_i^T Q_{ij}v_j=0,\qquad i,j\in\{1,2\}.
$$
All four matrices $Q_{ij}$ are invertible and vary analytically with the known data. Each nonzero row direction determines the direction of each adjacent nonzero column, and conversely. Going once around the cycle and returning to the starting vertex gives a projective transformation, which we assume has exactly two fixed directions, excluding the identity projectivity.

**Eliminating the parameter dependence as well.** Choose coordinates successively along the three edges of a spanning tree of this quadrilateral so that the vanishing of each pairing becomes the condition that the two vectors be parallel. The fourth edge requires one vector to be parallel to the image of the other under an invertible matrix $T$. Since $T$ has two distinct eigenvalues, we may locally make the same analytic change of basis at all four vertices simultaneously to diagonalize $T$. The ratio of the diagonal entries may vary with the known data. The count below uses only the distinctness of the two eigenvalues. We need not assume that the entire family of equations becomes constant in analytic coordinates.

### 3.1 Eight local analytic branches

| General configuration of the four new vectors | Number of local branches | Dimension of each branch with the known data fixed |
|---|---:|---:|
| Both rows zero or both columns zero | 2 | 4 |
| Exactly one vector zero and the other three nonzero | 4 | 4 |
| All four vectors nonzero, with one of the fixed directions chosen | 2 | 4 |

Each case in the first row immediately gives a linear space. In the second row, deleting one vertex leaves a tree on three vertices. Taking the middle vector as a reference, change coordinates at the two endpoints so that all three vectors on the tree are parallel. The closure is precisely the cone of $2\times3$ matrices of rank at most one. This cone is irreducible because every rank-one matrix factors as a column vector times a row vector. Its analytic germ at the vertex is also irreducible. For instance, this follows from the fact that its homogeneous coordinate ring is a domain and coincides with the associated graded ring at the vertex. The change of coordinates depends analytically on the known parameters, so each such branch is locally the product of this cone with a smooth base. In the third row, the direction of each nonzero vector is determined and its scale is free, giving two smooth branches with four-dimensional linear fibers.

If only two nonzero vectors remain, one on each side, they must be compatible along an edge. We can extend them along a tree by a third vector and then let that vector tend to zero. Hence these configurations already lie in the closures from the second row. All other omitted cases fall under the first row. All eight branches pass through the origin, and none contains another. Restoring the known parameters gives each branch dimension exactly sixteen. Thus there are exactly eight local analytic branches here.

By [Component Membership](membership.md), only $2^2+2^2-1=7$ global irreducible components pass through this point. The first row accounts for two components, each with only the last two indices active on its respective side. The second row accounts for four components, each missing one index. The two choices of direction in the last row both belong to the principal component. **As the scales tend to zero, the two completions of general compatible data in Chapter 39 give two local branches of the same global component.**

### 3.2 A multiplicity check

In the local ring of the four bilinear equations, assign degree one both to the deviations of the known data from their base values and to the coordinates of the new vectors. The initial forms are precisely the four quadrics obtained by freezing the known data. The classification above shows that the zero locus of the frozen equations has dimension four, so the four initial forms constitute a regular sequence. Thus the local multiplicity is $2^4=16$.

Counting branch by branch, the first and third rows give four smooth branches in all. The rank-one cone in the second row is the affine cone over the Segre variety $\mathbb P^1\times\mathbb P^2$ and has degree $\binom31=3$. Additivity of multiplicities again gives
$$
4\cdot1+4\cdot3=16 .
$$

It is useful to compare these numbers with those at the identity point. Both points lie on the same global principal component, and both have multiplicity sixteen in the full scheme $\Gamma_0$. By [D046](../local/diagonal.md), there is only one analytic branch at the identity point, but there are eight here. Multiplicity and the number of local branches capture different information.

## 4 Connections with lower and higher orders

In order three, scaling two rows and two columns to zero reveals a similar pair of solutions in directions. At the identity point in order three, however, the [eight branches](../local/velocities.md) arise from the vanishing of three products of entries in opposite positions. There are exactly six triangular orderings and two directed three-cycles. In order four, the eight branches above arise from the pairings among the four new vectors. The branch counts agree, but for different reasons.

The proof in Section 3 in fact requires only that the constraints on the retained compatible data have full rank, that the four pairings be invertible, and that the return map have exactly two fixed directions. Chapter 39 constructs such an open set for every $n\ge3$. Thus, for any such $n$, setting two rows and the two columns with the same indices equal to zero, with the remaining data satisfying these open conditions and lying on a general smooth base, again gives eight local branches and multiplicity sixteen. The dimension of the base is now $n(n-2)+2(n-2)=n^2-4$. Determining how these eight branches fit together globally requires separate global results for the order in question.
