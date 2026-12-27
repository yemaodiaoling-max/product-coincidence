# An irreducibility criterion for deleting equations

[Contents](../README.md) · D111 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/directions.md)

For comparison, [Paper 82](../global/triangular.md) considers the bilinear system with an independent coefficient matrix in each cell
$$
a_i H_{ij} b_j=0,\qquad H_{ij}\in M_n(\mathbb C),\quad 1\le i,j\le n .
$$
The original equations have $H_{ij}=I-e_je_i^T$. For general coefficients, there are $2^{n+1}-1$ affine irreducible components starting in order three, whereas for the original coefficients this count holds only starting in order four. The transfer theorem below gives a common mechanism and **requires no a priori rank condition on any individual pairing matrix**.

## 1 The Theorem

Let $n\ge3,\ N=n-1$. The direction space at each vertex is $\mathbb P^N$, with rows regarded as covectors and columns as vectors. Every subgraph $G\subseteq K_{n,n}$ determines a directional zero scheme $Y_G$ and an affine zero scheme $\Gamma_G$. Vertex deletions and isolated vertices are allowed. Write $W=Y_{K_{n,n}}$.

**The sole hypothesis** is that the directional zero set of the full graph is irreducible of dimension $m=n(n-2)$. This is a purely set-theoretic requirement.

**The conclusions** hold simultaneously for every subgraph.

1. $Y_G$ is a reduced, irreducible complete intersection of the expected dimension $N|V(G)|-|E(G)|$.
2. $\Gamma_G$ is a reduced complete intersection of dimension $n|V(G)|-|E(G)|$. If the two sides have respectively $r,s$ vertices of degree $n$, then there are exactly $2^r+2^s-1$ irreducible components, indexed by subsets of the full-degree vertices on either one side, with the empty set counted only once.
3. At a general directional solution, any collection of at most $N$ edges incident to a vertex imposes independent linear conditions on that vertex. Consequently, the reconstruction algorithm of 106 and the strict-budget monodromy group theorem of 107 also apply. The direction space of every proper subgraph admits a rational parametrization with a rational inverse.
4. The multidegrees of all directional subgraph schemes and the multigraded Hilbert series of all affine subgraph schemes agree with those for independent general coefficients.

The first assertion includes the full graph, so the hypothesis is also necessary. This paper proves only the propagation of these properties. For $n\ge4$, the [weighted classification](classification.md) supplies this hypothesis for the original equations and for all weights with unit diagonal and nonzero off-diagonal entries. For independent general coefficients, see [Triangular Solutions and General Pairings](../global/triangular.md).

### Indexing the Irreducible Components of a Bipartite Graph

**Theorem A** For every subgraph of $K_{n,n}$, allowing vertex deletions, $Y_G$ is an irreducible, reduced complete intersection of dimension
$$
d_G=N|V(G)|-|E(G)|.
$$
The affine equations likewise define a reduced complete intersection of dimension $n|V(G)|-|E(G)|$. Suppose that the numbers of vertices of degree $n$ on the left and right are respectively $r,s$. The affine irreducible components are precisely

- the closure of the locus of solutions in which every vector is nonzero,
- the closure of the locus obtained by choosing any nonempty subset of the vertices of degree $n$ on the left and setting precisely those vectors equal to zero,
- the analogous closures for choices on the right.

Thus
$$
\boxed{\#\operatorname{Irr}\Gamma_G=2^r+2^s-1.}
$$
In particular, the ideal is prime if and only if every row and every column is missing at least one cell.

In order four, retaining all vectors and successively deleting the diagonal cells gives component counts of $31,15,7,3,1$ and affine dimensions of $16,17,18,19,20$. Deleting the four cells in a single row instead gives $2^3+2^0-1=8$ components. With four fewer cells to check in either case, the component counts can differ by a factor of eight.

We henceforth denote by (L) the property that any collection of at most $N$ incident edges imposes independent conditions at a general solution.

## 2 Two Small Intersection Numbers Rule Out Hidden Multiplicities

The full graph has the expected dimension, so its $n^2$ equations define a complete intersection in a smooth ambient space. Denote the hyperplane class at each vertex by $z_v$. In the ring with relations $z_v^n=0$, we have
$$
[W]=\prod_{uv\in E}(z_u+z_v).
$$
Each nonzero coefficient counts orientations with prescribed indegrees. If a vertex has indegree $n$, the corresponding term vanishes in the quotient ring.

**This expansion always contains coefficients 2 and 3.** Take as the core two rows and $b=2$ or $3$ columns. Orient the edges outside the core from earlier to later in a linear order, and orient the edges crossing its boundary from outside to inside. Within the core, each column sends exactly one edge to one of the two rows. Prescribe indegree one for the first row within the core and indegree $b-1$ for the second. Every vertex has an outgoing edge, so all indegrees are at most $n-1$. The edges on which two orientations with the same indegrees differ form a balanced subgraph in the original orientation and hence decompose into directed cycles. There are no cycles outside the core, and no crossing edge can belong to a cycle. Thus there are exactly $b$ orientations with the prescribed indegrees.

The underlying support is irreducible. If its generic multiplicity is $e$, then all the integers above are divisible by $e$. Hence $e\mid\gcd(2,3)=1$. A complete intersection has no embedded primes, so $W$ is already reduced. Characteristic zero guarantees the existence of a point at which the Jacobian has full rank.

We also need one further fact. The projection from the full graph to the direction space of any vertex is surjective. In the preceding orientation, any prescribed vertex can be placed first outside the core, giving it indegree zero. We can therefore impose $N$ general hyperplanes on its factor and still obtain a positive total intersection number. A $2+2$ core suffices here because $n\ge3$. The projection is a closed map and is therefore surjective. Take the number of hyperplanes on each factor to be $N$ minus the corresponding indegree. The resulting intersection number is the positive coefficient just computed.

## 3 The Only Obstruction to Vertex Deletion

We first show that no nonzero column vector $b$ can be annihilated simultaneously by $n-1$ of the matrices $H_{ij}$ in the same column. Otherwise, fixing this column direction at $[b]$ eliminates $N$ parameters but also removes at least $N$ equations. By the surjectivity established above, the fiber is nonempty. In the ambient space with this direction fixed, it has dimension at least $m$ and must therefore equal $W$, contradicting the surjectivity of the direction projection. The row case is analogous.

We use the following section lemma. Suppose that reinstating several equations gives an irreducible section of the expected dimension with a full-rank point, and that every irreducible component of the original space meets the section. Then the original space is also irreducible, of the expected dimension, and reduced. Indeed, the intersection of each component with the section has dimension at least that of the section, so every component contains the entire section. The full-rank point is smooth on the original space as well and therefore lies on only one component.

Delete one row from a rectangle for which the result has already been proved, leaving $K_{p,q}$. Take an irreducible component $T$ after deletion and form its product with the free row direction space. If $q<n$, the row can be restored at every point. If $q=n$ and the row cannot be restored at any point, the determinant of the coefficient matrix of the row constraints is everywhere nonzero. The image in the product of all column direction spaces lies in the affine complement of a Segre hyperplane. Completeness forces all column directions to be fixed. Hence
$$
pN\ \ge\ \dim T\ \ge\ pN+n(N-p).
$$
Since $p\le N$, the only possibility is $p=N$, with all row directions free. This forces each fixed column vector to be annihilated simultaneously by the $N$ matrices in its column, a possibility already excluded. The section lemma therefore applies. Column deletion is dual. Induction gives the result for all complete rectangles.

## 4 Edge Deletion Requires No Invertible Edges

Induct first on the number of vertices and then on the number of missing edges. Suppose that after deleting the edge $uv$, the scheme $Y_G$ has an irreducible component $T$ entirely disjoint from the zero locus of the original equation. Its projection to the pair of directions at $u,v$ lies in the affine complement of a Segre hyperplane, so **both endpoint directions are constant**. Forgetting $u$ causes no loss of dimension. Setting $d=N|V(G)|-|E(G)|$, we obtain
$$
d\le\dim T\le\dim Y_{G-u}=d+\deg_G u-N\le d.
$$
Equality holds throughout, and the image of the projection is the entire irreducible space $Y_{G-u}$. But this space contains the restrictions of solutions of the full graph, so $v$ must range over all directions, contradicting the constancy of $v$. This step does not even require examining the other edges incident to $u$. The section lemma completes the induction.

The affine stratum on which the set of vertices carrying zero vectors is exactly $Z$ has dimension deficit
$$
\sum_{v\in Z}(n-\deg_G v)+|E(G[Z])|
$$
This deficit vanishes precisely when $Z$ is a subset of the full-degree vertices on one side, including the empty subset. The component count, indexing, and complete intersection assertion follow as stated above. To prove reducedness, consider a full-dimensional zero-vector stratum and set $B_0=Y_{G-Z}$. For each $u\in Z$, the zero locus on $B_0$ of the determinant of order $n$ defined by the neighboring directions is precisely the image of the direction space obtained by restoring $u$ under projection to $B_0$. Restoring one full-degree vertex adds $n-1$ parameters and $n$ equations. Since the expected dimension has already been established, the source has dimension $\dim B_0-1$. Its image is a proper closed subset. By the irreducibility of $B_0$, all these determinants can be nonzero simultaneously, with the active part smooth at the same time. No two zero vertices are adjacent, so the Jacobian has mutually independent full-rank blocks in the zero-vector variables. The affine complete intersection is therefore generically reduced and hence reduced. There is no need here to assume that the column directions are free.

## 5 Why Omitting Any One Incident Edge Still Allows Linear Reconstruction

Fix a row and a set of $n-1$ of its column neighbors, denoted by $S$. Work first with the full graph. We show that $W\to(\mathbb P^N)^S$ is generically finite onto its image. Direct an edge from the column outside $S$ to the first row, and direct edges from the other $n-1$ rows to that column. Next, direct an edge from the first row to one column in $S$ and orient all remaining edges incident to $S$ toward the rows. All rows and the column outside $S$ then have indegree $N$, while the indegrees of the columns in $S$ sum to one. All $m$ hyperplane cuts can be imposed on the factors indexed by $S$ with positive intersection number, so the image of the projection to $S$ has dimension $m$.

If the $N$ corresponding constraints on some row are rank deficient at a general point, then fixing these $N$ column directions leaves at least one projective degree of freedom for that row. The omitted column must still be restored, however, so this alone does not immediately imply that there are infinitely many completions. A rigorous argument passes to the rectangle $K_{n,n-1}$ treated in the preceding section. Its projection to $S$ is surjective, and the source and target have the same dimension $m+1$. If the locus of column data for which the specified row is rank deficient has dimension at least $m$, every fiber over it has dimension at least one. This would give a proper closed subset of dimension at least $m+1$ in this irreducible rectangle, a contradiction. The bad locus is proper for the following reason. After deleting the specified row from the full graph, an arbitrary choice of all column directions need not admit a completion by the remaining rows. Nevertheless, the argument of the preceding section shows that the image obtained by restoring the specified row is only a proper closed subset. Hence the full determinant for the specified row does not vanish identically on the ambient space of column directions. Thus the rank-deficient column data have dimension at most $m-1$ and cannot contain the image of $W$. The same argument applies with rows and columns interchanged. The property passes to every subgraph by the nonemptiness of the relevant open locus.

In any proper subgraph, one can successively remove vertices of degree at most $N$ and then restore them one at a time in reverse order. Choosing nonzero maximal minors at a general solution and performing linear elimination one vertex at a time gives a rational parametrization.

## 6 What Remains the Same and What Changes

For every graph, the class of the direction space is $\prod_{uv\in E}(z_u+z_v)$. Grading the affine coordinate ring by the individual groups of vector variables gives the Hilbert series
$$
\mathrm{Hilb}_{G}(\mathbf t)=
\frac{\prod_{uv\in E}(1-t_ut_v)}{\prod_{v\in V}(1-t_v)^n}.
$$
These two formulas require only the complete intersection property. The list of irreducible components, generic uniqueness in local reconstruction, and the interchange of candidates require additional hypotheses such as irreducibility.

Thus, for a fixed graph, the counts for general linear sections of the directional varieties agree. One cannot infer that the directional varieties are all smooth or have the same topology. [The Four-Cycle Experiment in 112](cycles.md) computes the difference directly.

**Related background.** Direct each arrow from a column vertex to a row vertex, with arrow map $H_{ij}$. Assign the subspace $\langle b_j\rangle$ to each column vertex and the hyperplane $\ker a_i$ to each row vertex. The subrepresentation condition for each arrow is precisely the corresponding equation of our system. Thus $Y_G$ is a quiver Grassmannian with dimension vector taking the values $1,n-1$ at the column and row vertices, respectively. [Cerulli Irelli, Feigin, and Reineke](https://arxiv.org/abs/1106.2399) discuss degenerations and complete intersection questions for spaces of this type, although their paper concerns a different quiver and representation. The graph orthogonality ideals of [Conca and Welker](https://arxiv.org/abs/1801.07916) also provide a point of comparison. This paper records only the derivation and makes no claim of priority.
