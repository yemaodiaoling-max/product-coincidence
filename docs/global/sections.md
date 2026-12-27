# Linear sections of fixed pairings and the monodromy of ninety solutions

[Contents](../README.md) · D094 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/sections.md)

Only the additional linear conditions may vary here. All bilinear relations between rows and columns are fixed in advance and remain unchanged throughout. This gives a direct application of the global classification.

## 1 The theorem and an example

Let $n\ge4$ and fix a system of bilinear equations over the complex numbers
$$
a_i H_{ij} b_j=0\qquad(1\le i,j\le n).
$$
Each row and each column is nonzero, and only its direction matters. Suppose that the locus defined by this system
$$
W\subset(\mathbb P^{n-1})^{2n}
$$
is a reduced, irreducible complete intersection of the expected dimension, $\dim W=m=n(n-2)$. We allow $W$ to be singular.

Choose any $2\le k\le n-2$. Impose $n-1-k$ general homogeneous linear conditions on each row direction and $k-1$ general homogeneous linear conditions on each column direction. Denote the number of additional conditions on each factor by $d_v$ and their sum by $m$. Let
$$
D(n,k)=\#\{\text{binary }n\times n\text{ matrices with }k\text{ ones per row and column}\}.
$$

**Theorem.** For general choices of the conditions, there are exactly $D(n,k)$ distinct tuples of directions satisfying the system. Designate any one of the additional conditions in advance as the last and fix all the others at general values. By varying the last hyperplane alone along loops in the complex parameter space that avoid the bad values, one can realize every permutation in $S_{D(n,k)}$.

In particular, for the order-four equation $AB=A\circ B$, imposing one general linear relation on each row and each column gives $D(4,2)=90$ tuples of solutions. With seven of these relations fixed and the eighth varying, the monodromy group is $S_{90}$. The eight solutions in the previous installment arose from fixing the off-diagonal entries, which is a different data completion problem.

For the original equations and their weighted versions with diagonal weights one and nonzero off-diagonal weights, when $n\ge4$, the required hypotheses follow from the [weighted classification](../core/classification.md) and the [direction space theorem](../core/directions.md).

## 2 Degree and dimensions of projections

Denote the hyperplane classes of the respective factors by $h_i,l_j$. In the Chow ring of the product of projective spaces, we have
$$
[W]=\prod_{i,j}(h_i+l_j),\qquad h_i^n=l_j^n=0.
$$
Multiply by the classes of the additional conditions and extract the coefficient of the top-degree monomial. In each cell, record a one if $h_i$ is chosen and a zero if $l_j$ is chosen. Each row must contain $k$ ones and each column must contain $n-k$ zeros, giving $D(n,k)$. For general hyperplanes, neither the singular locus nor any other lower-dimensional bad locus contributes to the final intersection, and the intersection points are distinct. More precisely, for a fixed point, the incidence conditions independently impose exactly one condition on the parameters of each hyperplane. Thus a lower-dimensional proper closed subset generally contains none of the final intersection points. On the smooth open locus, it suffices to apply generic smoothness to the map from the incidence variety to the parameter space.

For any nonempty proper subset $S$ of the set of factors, write $d(S)=\sum_{v\in S}d_v$ and $p(S)=\dim\pi_S(W)$. Then
$$
p(S)\ge d(S)+1,\qquad
p(S)\ge d(S)+2\quad\text{if }|S^c|\ge2. \tag{1}
$$

We prove these inequalities using the same product. Start with additional conditions corresponding to a nonzero top-degree coefficient. If the intersection number remains positive after increasing the number of additional conditions on $S$ by $r$ and decreasing the number on its complement by $r$, then $p(S)\ge d(S)+r$. Otherwise, general conditions would already have no solution on the image of the projection.

Regard each cell as an edge between a row vertex and a column vertex, and assign the edge to the endpoint whose hyperplane class is chosen. Choose an edge crossing between $S,S^c$, assign it first to its endpoint in $S$, and then reassign it to the other endpoint. To keep the final degree on each factor unchanged, we must add one condition at the endpoint in $S$ and remove one at the other endpoint. This realizes $r=1$. If the complement contains at least two vertices, we can choose two crossing edges with distinct endpoints in the complement. If $S$ contains vertices on only one side, every vertex on the opposite side is available as an endpoint in the complement. If $S$ meets both sides, every vertex in the complement is incident to a crossing edge.

We must check that both prescribed edges can indeed be assigned initially to their endpoints in $S$. For the initial zero-one matrix, take a block of $k$ consecutive ones in each row, shifting the block cyclically by one position from one row to the next, and then permute the rows and columns arbitrarily. If the two cells share an endpoint, we can prescribe either two ones or two zeros in the same row or column because $k,n-k\ge2$. If the cells share no endpoint, first choose an entry of the required type for the first cell, then choose an entry of the required type for the second cell in another row and a different column. This too is possible. Even if both adjustments occur at the same endpoint in $S$, at least two edges were originally assigned to that endpoint, so the number of additional conditions there will not exceed $n-1$. Each of the two endpoints in the complement has at least one additional condition available for removal. This proves (1).

## 3 All but the last condition cut out an irreducible curve

Let $v_0$ be the factor on which the last condition is imposed. Set $d'_v=d_v-\mathbf1_{v=v_0}$ and denote the ordered parameter space of the first $m-1$ hyperplanes by $P$. Write
$$
\mathcal C=\{(x,H):x\in W,\ H\in P,\ x\text{ lies on these hyperplanes}\}.
$$
For fixed $x$, each hyperplane independently passes through a prescribed point. Thus $\mathcal C$ is an irreducible fiber product of projective space bundles and has dimension $\dim P+1$. The positive intersection number obtained in Section 2 ensures that it dominates $P$, and its general fiber is one-dimensional.

We next check geometric irreducibility. For each $S$, choose a nonempty open subset of the image of the projection over which the fibers have their generic dimension $m-p(S)$. Intersect the inverse images of these open subsets with the smooth locus of $W$ to obtain a common dense open subset $W^\circ$. In the fiber product
$$
\mathcal C\times_P\mathcal C
$$
we impose the restriction $x\in W^\circ$ on the first point alone. Suppose that the factor directions of the other point $y$ agree with those of $x$ precisely on $S$. Choosing $x,y$ then requires at most $2m-p(S)$ parameters. Passing through two distinct directions imposes two conditions on a hyperplane, whereas passing through a single direction imposes only one. Hence the dimension of this stratum is at most
$$
\dim P+2-p(S)+d'(S). \tag{2}
$$

- For $S=\varnothing$, the resulting stratum is a fiber product of projective space bundles over a nonempty open subset of $W^\circ\times W$. It is irreducible of dimension $\dim P+2$. The open subset is nonempty because every projection onto an individual direction factor is nonconstant.
- For $\varnothing\ne S\ne[2n]$, inequality (1) bounds the dimension by $\dim P+1$.
- When the two points coincide, the dimension is again only $\dim P+1$.

Every irreducible component of the fiber product on this open set has dimension at least $\dim P+2$, since only $2(m-1)$ equations are imposed in $W^\circ\times W\times P$. Thus the fiber product on this open set is irreducible.

Why does restricting the first point not discard an irreducible component of the general curve? The generic fiber of $\mathcal C$ over the function field of the parameter space is irreducible, and the restriction $x\in W^\circ$ retains a dense open subset of that fiber. Density is preserved upon extension to an algebraic closure. If the geometric generic fiber had several irreducible components, the components of the product would fall into two Galois-stable classes according as the first and second points lie on the same component or on different components. Both classes would meet the retained open set, contradicting the irreducibility of the fiber product proved above. By [the spreading out of geometric irreducibility to an open subset](https://stacks.math.columbia.edu/tag/0559), the first $m-1$ general cuts leave an irreducible curve $C$. We equip it with its reduced structure in what follows.

## 4 Projection onto the factor carrying the last hyperplane

In (2), when $v_0\in S$ and $|S^c|\ge2$, we have $d'(S)=d(S)-1$. By (1) the upper bound is at most $\dim P-1$. For general parameters no such pair has its first point in $W^\circ$.

If $|S^c|=1$, denote the unique missing factor by $w$. The edge assignment of Section 2 also gives $p(S)=m$. In any initial zero-one matrix, exactly $d_w+1$ of the edges incident to $w$ are assigned to the opposite endpoint. Reassign any $d_w$ of these edges to $w$. This reduces the number of additional conditions on that factor to zero and brings the total number of conditions on the other factors to $m$, while preserving a positive intersection number. Hence the projection that forgets $w$ is generically finite. Once the other factors are fixed, the fiber of $W$ in factor $w$ is defined by a system of linear equations. For points of $W^\circ$, it is a zero-dimensional projective linear space and must therefore consist of a single point.

Consequently, the projection of $C$ onto the projective space corresponding to factor $v_0$ is generically one-to-one. It is nonconstant because one further cut gives a positive finite intersection number. In characteristic zero, the projection is birational onto its image curve, whose degree is $D(n,k)$. Even if the image lies in a smaller linear subspace, the ambient hyperplanes still induce all hyperplanes in its linear span.

Finally, we invoke the classical theorem on sectional monodromy for irreducible complex projective curves. See [Kadets, Sectional monodromy groups of projective curves, Proposition 1.1](https://arxiv.org/abs/1809.07293). The monodromy group of the points of a general hyperplane section is the full symmetric group. A birational map is an isomorphism on dense open subsets, so hyperplanes avoiding finitely many bad points suffice to transfer these permutations back to $W$. Removing a further proper closed subset of bad hyperplanes does not reduce the permutation group at the geometric generic point. Equivalently, in the present setting, one can perturb the loops slightly in the complex parameter space to avoid the additional bad locus. This proves the assertion.

## 5 What the result adds

[The enumeration of the zero-one matrices themselves](https://oeis.org/A058527) has a long history. For example, $D(4,2)=90$ and $D(6,3)=297200$. The count of 90 in order four can also be obtained directly. There are six choices for the first row. According as the second row is identical to the first, is complementary to it, or has a one in exactly one common position, the respective numbers of ways to complete the last two rows are $1,6,2$. The total is $6(1+6+4\cdot2)=90$.

The new connection is that, when solving a fixed system of bilinear relations for the directions, varying just the last linear measurement already allows the solutions to be permuted arbitrarily. Over the complex numbers, these data provide no natural global labeling of the solutions. Counting the matrices gives the number of solutions but provides no natural pairing between the matrices and the individual solutions.

[Esterov's result on general polynomial systems](https://arxiv.org/abs/1801.08260) concerns symmetric groups for systems with general coefficients. Here the bilinear coefficients remain fixed throughout, and only the additional linear conditions vary. The proof above concentrates the difficulty on the geometric irreducibility of the fixed correspondence and the dimensions of its projections. Both the counting formula and the classical curve theorem have their own antecedents. This paper makes no claim of priority for the theorem obtained by combining them.
