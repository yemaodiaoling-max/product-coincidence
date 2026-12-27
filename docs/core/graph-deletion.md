# Edge deletion and affine components for general graphs

[Contents](../README.md) · D113 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/graph-deletion.md)

Given a finite simple graph $F$, assign to each vertex $v$ a complex vector space of dimension $d_v\ge2$ and to each edge an arbitrary bilinear form, allowing the dimensions and ranks to vary. Write $Y_F$ for the zero scheme in direction space, with ambient space $\prod_v\mathbb P^{d_v-1}$. Assume that

$$
 \deg_F v\le d_v,\qquad Y_F\text{ is integral and }\dim Y_F=\sum_v(d_v-1)-|E(F)|,
 \qquad Y_F\to\mathbb P^{d_v-1}\text{ for each }v\text{ nonconstant}.
$$

**Conclusion.** For every subgraph $G$, the zero scheme in direction space is an integral complete intersection of the expected dimension. The affine solution scheme is a reduced complete intersection whose irreducible components are in bijection with
$$
 \{Z\subseteq T_G:Z\text{ is independent}\},\qquad T_G=\{v:\deg_G v=d_v\}.
$$
The corresponding irreducible component is the closure of the stratum on which the zero vector occurs precisely at the vertices in $Z$. At a general solution in direction space, for every vertex, any collection of at most $d_v-1$ incident edges imposes linearly independent conditions on the vector at that vertex.

**Proof by edge deletion.** Since the solution scheme is the direct product of the solution schemes for the connected components, we may first argue within a single connected component. Each factor is integral and has the expected dimension, since every irreducible component has dimension at least the expected dimension. Write $d=\dim Y_F$. If some irreducible component after deletion of the edge $uv$ is disjoint from $Y_F$, then there is an irreducible closed subset of dimension at least $d+1$, say $T$, on which all the remaining equations hold and the equation for the deleted edge fails everywhere. Both endpoint projections are constant, since their joint image is complete and lies in an affine hyperplane complement under the Segre embedding.

Forgetting $u$ gives a closed subset $B$ of the same dimension. If $B\times\mathbb P^{d_u-1}$ meets the solution scheme for the full graph, their intersection has dimension at least
$$
 \dim B+d_u-1-\deg_F u\ge d .
$$
By irreducibility of the solution scheme for the full graph, the intersection must then contain all of $Y_F$, contradicting the constancy of the projection to $v$. Thus at every point of $B$, it is impossible to restore a nonzero vector at $u$ satisfying all the incident edge equations simultaneously. This forces $\deg_F u=d_u$, and the determinant of the coefficient matrix of the incident edge equations is everywhere nonzero. The determinant has degree one in the coordinates of each neighbor, so the same argument with an affine complement under the Segre embedding shows that all neighboring directions are constant.

We may now take any incident edge $uw$ as the missing edge instead. Choose for $u$ the unique direction satisfying the remaining $d_u-1$ conditions. It necessarily fails to satisfy the equation for $uw$. This new direction is constant, so we again obtain a closed subset of the same dimension, with the projections to all other vertices unchanged. Each coordinate is already constant before its first replacement. Until that step its projection is the original one. Repeat this operation along adjacent edges until the entire connected component has been traversed. It follows that every original direction was constant, contradicting $\dim T\ge d+1$.

Thus every irreducible component after deletion meets the solution scheme for the full graph in dimension at least $d$ and hence contains it. Choose a smooth point of the solution scheme for the full graph. The differentials of all the equations are linearly independent and remain so after deletion. After deletion, exactly one irreducible component passes through this point, and it has dimension $d+1$. The scheme after deletion is therefore irreducible, of the expected dimension, and generically reduced. Being a complete intersection, it is integral. The original nonconstant vertex projections remain nonconstant. Repeated edge deletion followed by removal of the unconstrained isolated vertices gives all subgraphs.

**Proof in the affine case.** The stratum on which the zero vector occurs precisely at the vertices in $Z$ is obtained by restoring the scales of the active vertices to the solutions in direction space on the active subgraph. Its dimension falls short of the expected affine dimension $\sum d_v-|E(G)|$ by
$$
 \sum_{v\in Z}(d_v-\deg_G v)+|E(G[Z])|.
$$
The deficit vanishes precisely for the independent sets listed above. All strata are irreducible, and their closures have distinct generic sets of zero vertices. The lower-dimensional strata cannot give rise to irreducible components of their own. For a full-dimensional stratum, the direction space obtained by restoring any $u\in Z$ has dimension one less than $Y_{G-Z}$, and its image under projection is precisely the vanishing locus of the determinant at that vertex. Thus at a general point the Jacobian blocks for all zero vertices are invertible. These vertices are pairwise nonadjacent, and the active part is also generically smooth. Hence the affine complete intersection is reduced.

**Proof of the local rank assertion.** If $\deg_G u<d_u$, forgetting $u$ gives a surjection, and comparing the dimensions of the source and target yields the generic rank. If the vertex has full degree, delete an incident edge $e$. Then $Y_{G-e}\to Y_{G-u}$ is surjective, and its source and target have the same dimension. Over the locus in the base where the remaining $d_u-1$ conditions have rank deficiency at least $k\ge1$, the fibers have dimension at least $k$. The inverse image of this locus is also a proper closed subset, so the locus has codimension at least $k+1$ in the base. On the other hand, the image of $Y_G$ is the nonempty divisor cut out by a determinant that does not vanish identically, so it cannot lie entirely in the bad locus of codimension at least two. It suffices to take a point general for all incident edges simultaneously.

**How the count applies to the original problem.** For any subgraph of $K_{n,n}$, take $d_v=n$. The subgraph induced by the vertices of full degree is $K_{r,s}$, and the number of its independent sets is $2^r+2^s-1$. This explains why the two types of pairings yield the same count and shows how generally the count itself applies. General graphs need not be bipartite, and the value of the independence polynomial at one replaces this formula in powers of two.

## How this differs from orthogonal representations

[Conca and Welker, Corollary 1.2(2)](https://arxiv.org/pdf/1801.07916) have already proved that primeness and the complete intersection property each pass to subgraphs for standard graph orthogonality ideals. [Liwski, Theorems 3.18, 4.2, and 5.8](https://arxiv.org/pdf/2512.22954) treats orthogonal representations of forests. The argument above allows each edge to have its own pairing and starts from hypotheses on the direction space. Any comparison of the conclusions must retain the hypotheses on vertex dimensions, degrees, and projections.
