# Components through a given solution pair

[Contents](../README.md) · D101 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/membership.md)

Work over $\mathbb C$ and let $n\ge4$. We use the results of the [classification in all orders](../core/classification.md) with all weights equal to one.

## 1 From a given solution pair to all components through it

[branches.py](../../coincidence/branches.py) implements the following criterion for $n\ge4$. It requires only Python 3.10 or later and SymPy. Use exact integers or rational numbers. The program does not accept floating-point numbers. This is a directly applicable consequence of the algebraic classification.

~~~python
from sympy import eye, diag
from coincidence import branch_info

result = branch_info(eye(4), diag(1, 1, 1, 0))
print(result)
~~~

In the output, main indicates membership in the main component. A_rows denotes the family of components indexed by the nonzero rows of $A$, and B_columns denotes the family indexed by the nonzero columns of $B$. For each family, take all indices in required, add any subset of optional, and exclude the full label. Indexing starts at 1. The value of number is the total number of components. In this example, the point lies on exactly two components, the main component and $X_{\{1,2,3\}}$.

Write $e_j$ for standard basis vector $j$ and set $K_j(A)=A-\operatorname{diag}(Ae_j)$. For proper subsets $S,T\subsetneq[n]$, let $X_S$ be the closure of the set of solutions for which the nonzero columns of $B$ are precisely those indexed by $S$, and let $X_T^\vee$ denote the corresponding member of the row family obtained by interchanging and transposing the two matrices. For column labels of $B$, write $J$ for the set of actually nonzero columns and $D=\{j:\det K_j(A)=0\}$ for the set of columns permitted to be nonzero. Then
$$
(A,B)\in X_S\quad\Longleftrightarrow\quad J\subseteq S\subseteq D,\quad S\subsetneq[n].
$$
One implication follows from closedness. For the other, fill in the missing columns with kernel vectors and then scale them independently to zero. Thus the number of components in this family containing the point is
$$
2^{\lvert D\setminus J\rvert}-\mathbf1_{D=[n]} .
$$
Compute the count for the other family by interchanging and transposing the two matrices. There is no need to generate exponentially many labels.

Membership in the main component is tested separately. Suppose $A$ has $p$ zero rows and $B$ has $q$ zero columns. The incidence condition on directions for the closure defining the main component is equivalent to the existence of a completion in which every missing row and column is replaced by a nonzero vector and all the original equations hold simultaneously. Sufficiency follows by rescaling, and necessity follows from the projectivity of the direction space. A proof is given below.

- If vectors are missing on only one side, it suffices to check that all the spaces from which the missing vectors must be chosen are nonzero.
- If there is exactly one zero row and at least one zero column, first constrain that row using a generator of each one-dimensional column kernel. If a nonzero row can still be chosen, each remaining column kernel, of dimension at least two, is subject to just one further condition, so a nonzero column can still be chosen. If there is exactly one zero column, interchange and transpose the two matrices.
- For $p,q\ge2$, a completion always exists over the complex numbers, as shown by the top Chern class calculation below. This step does not guarantee a completion by real directions for every real input.

### Justification of completion by directions

Necessity follows from the closedness of projective projections. Assign to each original vector a direction line containing it, with all directions simultaneously satisfying all pairing equations. This defines a closed subset of the product of the direction space and the ambient affine space. Its projection is again closed and contains all solutions of full support. Conversely, given these directions, we can scale the originally missing vectors to zero along the chosen directions.

Write $P,Q$ for the sets of missing rows and columns, respectively, and $U_i,V_j$ for the respective row and column spaces satisfying all constraints imposed by the known vectors on the opposite side.

When $p,q\ge2$, we have $\dim U_i\ge q,\ \dim V_j\ge p$. In each row space choose a subspace of dimension $q$ and in each column space a subspace of dimension $p$. On the product
$$
(\mathbb P^{q-1})^p\times(\mathbb P^{p-1})^q
$$
the remaining pairing conditions are given by $pq$ bilinear sections. The top Chern class of the corresponding direct sum bundle is
$$
\prod_{i\in P,j\in Q}(\alpha_i+\beta_j),\quad
\alpha_i^q=\beta_j^p=0 .
$$
Here $\alpha_i,\beta_j$ are the hyperplane classes of the respective factors. The product is nonzero. Indeed, designate one row for each column, using at least two distinct row indices in all. Choose $\alpha_i$ in the designated cells and $\beta_j$ in all other cells. Each row contributes at most $q-1$ factors of $\alpha_i$, and each column contributes exactly $p-1$ factors of $\beta_j$. Thus this term survives, and all coefficients are positive. If the pairing equations had no common zero, the direct sum bundle would admit a nowhere-vanishing section. Taking the quotient by the resulting trivial line subbundle would force the top Chern class to vanish, a contradiction. This proof requires neither genericity nor independence of the pairings.

Consequently, when at least two vectors are missing on each side, dimension alone **guarantees** that all directions can be completed. This bilinear existence argument holds in arbitrary order. Interpreting it as a criterion for membership in a single main component additionally requires irreducibility of the incidence variety with full row and column support in that order.

## 2 From individual points to intersections

Regard the main component as the full label shared by both sides. For labels $S,T$ on the same side and for two proper labels on opposite sides, respectively, we have
$$
\dim(X_S\cap X_T)=n^2-\lvert S\triangle T\rvert,\qquad
\dim(X_S\cap X_T^\vee)=n^2-(n-\lvert S\rvert)(n-\lvert T\rvert).
$$
The first formula, for labels on the same side, allows one of the two components to be the main component. See [76](intersections.md) for the proof. The classification by support, the generic kernel statements, the dimension results, and the reducedness required there are now supplied by the classification in all orders for every $n\ge4$.

Join two components by an edge precisely when their intersection has codimension one. Each side gives the graph of an $n$-dimensional cube. The two cubes share the vertex at which all positions are active, and there are $n^2$ additional edges between the two sides. Thus the graph has
$$
2^{n+1}-1\ \text{ vertices},\qquad n2^n+n^2\ \text{ edges}.
$$
This is a graph of irreducible components. It differs from the complete graph used to record velocities near the identity point. The following numbers are obtained by substitution into the formulas.

| Order | Global irreducible components | Dimension of each component | Unordered pairs of components meeting in codimension one |
|---:|---:|---:|---:|
| 4 | 31 | 16 | 80 |
| 5 | 63 | 25 | 185 |
| 6 | 127 | 36 | 420 |
| 12 | 8191 | 144 | 49296 |
| 13 | 16383 | 169 | 106665 |
