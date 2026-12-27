# A singularity undetected by simple cycles

[Contents](../README.md) · D116 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/hidden-singularity.md)

[112](cycles.md) gives an exact smoothness criterion for every cycle with invertible pairings. When using these criteria to screen fixed pairings, a natural question is whether checking all simple cycles suffices. We give a negative answer. **This paper treats general edge matrices separately from the weighted family with singular diagonal edges in the weighted classification.**

**Theorem.** For every $n\ge4$, there exist $n^2$ invertible complex matrices $H_{ij}$ satisfying all of the following assertions simultaneously.

* The direction space of every simple cycle taken in isolation is smooth. Equivalently, the cycle product of every simple cycle has $n$ distinct eigenvalues.
* The direction space $W\subset(\mathbb P^{n-1})^{2n}$ of the full graph is a normal, irreducible complete intersection of dimension $m=n(n-2)$. Thus all the conclusions concerning irreducible components in [111](directions.md) hold.
* $W$ has a prescribed singular point. At this point, the space of relations among the Jacobian rows is exactly one-dimensional, and its unique minimal support consists of the nine edges of $K_{3,3}$. The Jacobian restricted to any subgraph that does not contain all nine cells has full row rank at **this point**.

This separates questions of topology from those of irreducible components. Even when the classification for the full graph agrees with that for independent general coefficients and every simple cycle passes the smoothness test, singularities arising from the joint action of several cycles can still escape detection.

## 1 Prescribing a differential relation on nine cells

Let $N=n-1$ and write a vector in each direction space in terms of its first coordinate and $N$ trailing coordinates. Let $e_0$ denote the first coordinate axis and $e_1,\ldots,e_N$ a basis of the space of trailing coordinates. In the latter space, take two collections of $n$ vectors each
$$
 v=(e_1,e_2,-e_1-e_2,e_3,\ldots,e_N),\qquad
 z=(e_1,\ldots,e_N,e_1+\cdots+e_N).
$$
Let $R=\{1,2,3\}$ and set
$$
 H_{ij}=\begin{pmatrix}0&w_{ij}^T\\u_{ij}&D_{ij}\end{pmatrix},\qquad
 u_{ij}=\begin{cases}v_j&i\in R\\z_j&i\notin R,\end{cases}\qquad
 w_{ij}=\begin{cases}v_i&j\in R\\z_i&j\notin R.\end{cases}
$$
Each $D_{ij}\in M_N$ varies independently. Since $u,w$ are nonzero, each block matrix can be completed to an invertible matrix by a suitable choice of $D$. Thus all the matrices are invertible for general choices.

Taking the first coordinate axis for every row and column direction gives a solution $p$. In its affine chart, we have
$$
 f_{ij}=x_i^T u_{ij}+w_{ij}^T y_j+x_i^T D_{ij}y_j .
$$
Within a row, the only relation among the vectors in $v$ is that the first three sum to zero, whereas the unique relation among the vectors in $z$ has full support. The same holds for columns. If a coefficient matrix $\Lambda$ gives a linear dependence among the differentials, its first three rows all have zero in column $4$. By the full-support relation among the vectors in $z$, that entire column must vanish. Hence the entire row vanishes for every $i\ge4$ as well. Returning to the first three rows and the first three columns, we obtain precisely
$$
 \Lambda\in\mathbb C\,\mathbf1_R\mathbf1_R^T,\qquad
 \operatorname{rank}J(p)=n^2-1.
$$

## 2 Why all cycles can pass the test simultaneously

For a chosen simple cycle, consider the total zero locus with all $D$ included as parameters. Call a vertex fixed if its direction is the first coordinate axis and active otherwise. Suppose there is a linear dependence among the differentials. On an edge with both endpoints active, independently varying the corresponding $D_{ij}$ allows the differential of that edge equation to take an arbitrary value, forcing its coefficient in the relation to vanish. At any active vertex, the remaining pairings involve at most two fixed neighbors. The trailing-coordinate vectors contributed by these two neighbors are linearly independent because any two vectors within either $v$ or $z$ are independent. Thus the coefficients of these edges also vanish. Finally, the differentials for edges between fixed vertices are likewise independent. In projective space, one can perform the check on vector representatives because the differentials annihilate the scaling directions at a zero.

The total space of the cycle is therefore smooth, and generic smoothness over the complex numbers guarantees that the cycle fiber is smooth for general $D$. There are only finitely many cycles, so all these conditions can be satisfied simultaneously. The proof also applies to any subgraph of maximum degree at most two.

## 3 The full graph still has the expected dimension and is smooth in codimension one

When all vertices are active, variation of the individual $D_{ij}$ gives full Jacobian rank on the total space. Thus, for general parameters, this open stratum is smooth and of the expected dimension if nonempty. We now bound the dimensions of the other strata.

Let $I$ and $J$ be the index sets of fixed rows and fixed columns, of sizes $a,b$, respectively. If all vertices on one side are fixed, all vertices on the other side must also be fixed, since $v,z$ each span the entire space of trailing coordinates. It remains to consider only $a,b\le n-1$ with $a+b>0$. Each active column is initially subject to $a$ linear conditions, with one fewer condition precisely when its column index belongs to $R$ and $R\subset I$. The same holds on the row side. Each edge with both endpoints active then imposes one condition on its independent parameter $D_{ij}$. The dimension of the total incidence space minus the dimension of the parameter space is at most
$$
 (n-b)(N-a)+(n-a)(N-b)-(n-a)(n-b)
 +3\mathbf1_{a\ge3}+3\mathbf1_{b\ge3}
 =m-N(a+b)+ab+3\mathbf1_{a\ge3}+3\mathbf1_{b\ge3}.
$$
If the linear conditions already force some active vertex to be fixed, the stratum is empty. The preceding upper bound is at most $m-3$. Indeed, $N(a+b)-ab$ is nondecreasing in each variable on this range. With neither correction term present, its minimum is $N\ge3$. With one correction term present, it is at least $3N$, and with both present, it is at least $6N-9$. Thus, in a general fiber, all these strata together with $p$ have dimension at most $m-3$.

The point $p$ ensures nonemptiness. Every component has dimension at least $m$. The bound above forces each component to contain a point at which all vertices are active, and each has exactly the expected dimension. The direction space of the full graph is a local complete intersection, satisfies $S_2$, and is smooth in codimension one. It is therefore normal. We must still rule out the possibility of several disjoint irreducible components.

## 4 Connectedness and singularities

Use the Koszul resolution associated with the equations of the full graph to compute $H^0(W,\mathcal O_W)$. Each edge subset $F$ contributes the line bundle $\mathcal O(-\deg_F)$ in degree $-|F|$ of the complex. On $\mathbb P^{n-1}$, the line bundle $\mathcal O(-d)$ has no cohomology in any degree for $1\le d\le n-1$. Thus a contribution is possible only if every vertex has degree zero or $n$. Since the full graph is connected, only the empty set and the entire edge set remain, in total degrees $0$ and $2n(n-1)-n^2=m$, respectively. Since $m\ge8$, only the constants remain in degree zero. Hence $W$ is connected and, by normality, irreducible. The relation in §1 now indeed gives a singular point, completing the proof of the theorem.

## 5 An integer certificate in order four

[hidden_singularity.py](../../checks/hidden_singularity.py) lists 16 explicit integer blocks $D_{ij}$ and performs exact verification over the rationals. In order four, there are 36 four-cycles, 96 six-cycles, and 72 eight-cycles, disregarding the starting point and orientation. For each cycle, the greatest common divisor of the characteristic polynomial of the cycle product and its derivative is computed. All these greatest common divisors are constant. The matrices in all 16 cells are invertible.

At the prescribed point, the Jacobian has rank 15 and the tangent space has dimension 9. Taking the kernel basis $L$ from the script and restricting the Hessian of the sum of the nine equations to the tangent space gives
$$
 \det\big(L^T\operatorname{Hess}(\sum_{i,j\le3} f_{ij})L\big)=237068542968\ne0.
$$
First eliminate fifteen independent equations. The remaining equation has vanishing linear term, and its quadratic term is one half of the restricted Hessian above evaluated twice on the same tangent vector. Thus this explicit integer example has an ordinary double point at the prescribed point. The numerical value depends on the basis, but its nonvanishing does not.

**Scope.** The explicit integer table proves that all simple cycles are smooth and that the full graph has an ordinary double point. §§2–4 establish global normality and irreducibility for a general member of the parameter family. The global conclusions for a general member have not been applied automatically to the integer table. Since the integer table also verifies the open condition that the quadratic form be nondegenerate, a general member in order four likewise has this ordinary double point.

## 6 The other direction also holds

If a four-cycle with invertible pairings already has a singular point and $n\ge4$, that point can be extended to a point where the Jacobian of the full graph fails to have full rank. Fix the four directions. Each remaining vertex is initially subject to two constraints, leaving at least a $\mathbb P^{n-3}$. Choose such a linear subspace in each remaining space. The top Chern class $\prod(h_i+h'_j)$ of the direct sum of the line bundles corresponding to the edges of the remaining $K_{n-2,n-2}$ is nonzero, because one can choose the row variables from the edges of a perfect matching and the column variables from all other edges, with every exponent at most $n-3$. Hence there is a common zero. The original dependence relation remains valid when extended by zero coefficients. If the direction space of the full graph is a reduced complete intersection of the expected dimension, the extended point is indeed singular.

Thus a four-cycle can provide sufficient evidence of singularity, whereas smoothness of all cycles still does not guarantee smoothness of the full graph. The local obstruction here is a linear dependence involving all nine edges, distinct from the spectral data of the individual cycle products.
