# The center of the common algebra and a criterion for singularity

[Contents](../README.md) · D051 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/jacobian.md)

This paper brings [the linearization in Paper 43](linearization.md), [the local rings in Paper 46](diagonal.md), [the common algebra in Paper 48](motion-algebra.md), and [the operators in Paper 50](operators.md) to bear on a single question. Given an exact solution pair, can we determine whether the solution set is smooth near that pair using only the linear equations on the two sides?

Write $V=M_n(\mathbb F)$, where $\mathbb F=\mathbb C$ or $\mathbb R$. Set

$$
\Delta(A,B)=AB-A\circ B=0,\qquad
D_{A,B}(X,Y)=\Delta(X,B)+\Delta(A,Y),\qquad
\nu(A,B)=n^2-\operatorname{rank}D_{A,B}.
$$

$\nu$ is the number of independent first-order linear relations among all the scalar equations. We work over the complex numbers when discussing analytic singularities. At real points, the same algorithm can also be used to compute the value after complexification.

## 1 Main result

Both matrices are invertible in a sufficiently small neighborhood of $(I,I)$. Let $\mathcal A$ be their common algebra. Regard the nonzero positions of $A$ as directed edges and then forget their orientations. Denote the resulting connected components by $H$, counting isolated vertices as well. By Paper 48, using $B$ instead gives the same components.

**Theorem 1.** In this neighborhood,

$$
\boxed{\nu(A,B)\le\dim Z(\mathcal A)=\#\{H\}.} \tag{1}
$$

Each component contributes either zero or one. The ratio test in Section 3 determines which. The coefficient matrix of every first-order relation is block diagonal with respect to these components, and each block is either zero or invertible.

When $n\ge3$, we also have throughout this neighborhood

$$
\boxed{(A,B)\text{ smooth}\iff\nu(A,B)=0,\qquad
\dim T^{\rm Zar}_{(A,B)}\Gamma_0=n^2+\nu(A,B).} \tag{2}
$$

This follows from Paper 46, which proves that near the identity pair the defining equations themselves cut out a reduced complete intersection of pure dimension $n^2$, so the Jacobian criterion applies. More precisely, the Jacobian of the off-diagonal equations used in the elimination is invertible with respect to the corresponding variables, and the remaining equations define a reduced complete intersection at the identity pair. This remains true after shrinking the neighborhood. For an arbitrary redundant system of equations, knowing only that $\nu>0$ does not suffice to establish singularity.

In size 2, the normalized equations impose only one independent condition, $x_{12}x_{21}=0$. The solution set nearby has pure dimension 5, with $\nu=1$ at smooth points and $\nu=2$ where the two local branches meet. In size 1, the original equation vanishes identically and $\nu=1$. The solution set is everywhere smooth. The bound (1) still holds.

In particular, if $n\ge3$ and the center of the common algebra consists only of scalar matrices, a nearby singular point has at most one additional first-order degree of freedom. If the common algebra has a singleton block completely isolated from the remaining indices, the point is necessarily singular. Even two points whose centers have the same dimension, or whose common algebras are identical, may differ in that one is smooth and the other singular.

## 2 Computing first-order relations from the kernels on both sides

Represent the coefficients of a scalar linear combination of the equations by a matrix $C=(c_{ij})$ and use the bilinear pairing $\sum c_{ij}D_{ij}$, without conjugation in the complex case. Collecting the coefficients of the entries of $X,Y$ gives

$$
\mathcal N_{A,B}=\{C:CB^T=C\circ B,\ A^T C=A\circ C\},\qquad
\dim\mathcal N_{A,B}=\nu(A,B). \tag{3}
$$

Under the trace pairing of Paper 50, these conditions say precisely that $T_C B=0$ and that $\operatorname{tr}(A T_C Y)=0$ for every $Y$. We can also write them directly, column by column and row by row, as

$$
M_j=A-\operatorname{diag}(Ae_j),\qquad
N_i=B-\operatorname{diag}(B_{i,*}),\qquad
M_j^T C_{*,j}=0,\quad N_i C_{i,*}^T=0.
$$

Here $\operatorname{diag}$ places the entries of a row or column vector on the diagonal of a matrix. At a solution, $M_jB_{*,j}=0,\ N_i^TA_{i,*}^T=0$. Near the identity pair, these vectors are nonzero, as are the principal minors obtained in each case by deleting the row and column corresponding to the distinguished index. Thus $M_j,N_i$ both have rank $n-1$. Choose the unique vectors satisfying

$$
M_j^T\ell_j=0,\quad (\ell_j)_j=1,\qquad
N_i h_i=0,\quad (h_i)_i=1 .
$$

Put $\ell_{ij}=(\ell_j)_i,\ h_{ij}=(h_i)_j$. Only the diagonal entries $s_i=c_{ii}$ of the relation matrix remain to be determined. The full set of compatibility conditions is

$$
\boxed{c_{ij}=\ell_{ij}s_j=h_{ij}s_i\qquad (i\ne j).} \tag{4}
$$

This is the dual of the elimination procedure in Paper 41. There one solves for the off-diagonal entries of the partner. Here one solves for the coefficients of relations among the equations. Even far from the identity pair, (4) remains a valid algorithm as long as all the kernels are one-dimensional and their generators can be normalized at the corresponding diagonal positions.

## 3 Why one ratio test per component suffices

First apply diagonal scalings to write $A=I+X,\ B=I+Y(X)$, where $X,Y$ have zero diagonal. Arbitrary invertible row and column scalings satisfy $\Delta(D_1 A,B D_2)=D_1\Delta(A,B)D_2$. They preserve the support and the corank. The relation matrix need only be scaled inversely along its rows and columns, so the invertibility of each block is unchanged as well.

Set $\rho=\max|x_{ij}|$. Solving the remaining $n-1$ rows of each kernel system gives $\ell_j,h_i$. The resulting expressions are analytic for all sufficiently small $X$ and give the kernel vectors above at actual solutions. Since $Y=-X+O(\rho^2)$, we have

$$
\ell_{ij}=-x_{ji}+O(\rho^2),\qquad h_{ij}=x_{ji}+O(\rho^2)\quad(i\ne j).
$$

**Key estimate.** For any partition of the indices into two nonempty sets, let $\delta$ be the maximum of $|x_{ij}|$ over positions crossing the partition in either direction. If $i,j$ belong to different sets, then

$$
\ell_{ij}=-x_{ji}+O(\rho\delta),\qquad h_{ij}=x_{ji}+O(\rho\delta). \tag{5}
$$

Indeed, setting all entries crossing the partition to zero makes $X$ block diagonal. The matrix $Y(X)$ obtained by elimination and both families of kernel vectors respect the same block decomposition. The power series for the two remainders have no constant or linear terms, and every monomial contains at least one variable crossing the partition. This proves (5). Since there are only finitely many partitions, we can shrink the neighborhood so that every implied constant times $\rho$ is less than $1/2$. The ordinary $O(\rho^2)$ estimate cannot replace this step when the edges connecting the two sets are very weak.

Construct an undirected graph by adding an edge for each ordered position $(i,j)$ for which $\ell_{ij},h_{ij}$ are both nonzero. The reverse position may contribute a separate edge. This graph has the same connected components as the original graph. Indeed, when $\delta=0$, neither graph has an edge crossing the partition. When $\delta>0$, choose an entry $x_{ji}$ whose absolute value attains the maximum. By (5), there must be an edge crossing the partition.

On each component, choose a spanning tree of the new graph. Assign the value 1 to the root and propagate values along the tree using $s_j=h_{ij}s_i/\ell_{ij}$ or its inverse. It remains to check (4) at **every** position, including the reverse constraints and the cases in which exactly one coefficient vanishes.

- If all checks succeed, this component contributes one dimension. All the $s_i$ are nonzero.
- If any inconsistency arises, the only possible value for the root is zero, and the entire component contributes zero dimensions.

When the coefficients on both sides are nonzero, the test is equivalent to requiring that the product of the ratios around every cycle, taken according to the direction of traversal, be 1. This compatibility of ratios is the classical balance condition for gain graphs. See [Rybnikov and Zaslavsky](https://arxiv.org/pdf/math/0210052#page=2). Here we must also handle constraints with a zero coefficient on just one side. The steps specific to the present problem are the derivation of (4) and the estimate (5), which ensures that no connected component is lost.

**Interpreting the count algebraically.** Since $\mathcal A$ contains all diagonal matrices, every central matrix must be diagonal. Commutation with each allowed $E_{ij}$ is equivalent to equality of the diagonal entries at its two endpoints. Thus each component corresponds to a primitive central idempotent $P_H=\sum_{i\in H}E_{ii}$. This proves (1). The coefficient matrix is $C=(\ell_1,\ldots,\ell_n)\operatorname{diag}s$. The first factor is block diagonal and close to the identity, so every nonzero block of the coefficient matrix is invertible.

Now choose one nonzero relation on each component that passes the test, denote their sum by $C_*$, and put $P_*=\sum_{H\ {\rm passing}}P_H$. This gives an isomorphism of modules over the center

$$
\boxed{Z(\mathcal A)P_*\ \xrightarrow{\ \sim\ }\ \mathcal N_{A,B},
\qquad D\longmapsto DC_*.} \tag{6}
$$

The point determines the set of components that pass the test, but the choice of $C_*$ is not unique. Only the center is used for blockwise scaling in this formula. Multiplication by arbitrary elements of $\mathcal A$ need not preserve the relation space.

## 4 A family of solutions for which the singular locus can be computed explicitly

Partition the indices into two sets $U,W$ and allow only edges directed from $U$ to $W$. Choose arbitrary $x_{ij}\ne1$ and set

$$
A=I+X,\quad B=I+Y,\quad y_{ij}=-\frac{x_{ij}}{1-x_{ij}}\quad(i\in U,j\in W),
$$

Set all other off-diagonal entries equal to zero. Since $XY=0$, an entrywise check shows that this pair is a solution. We allow $x_{ij}=0$ for some entries and count only nonzero entries as edges.

For each edge, the corresponding coefficients in (4) are $\ell_{ji}=-x_{ij},\ h_{ji}=-y_{ij}$, so

$$
s_j=-(1-x_{ij})s_i\quad(i\to j).
$$

The other off-diagonal conditions hold automatically. Since the triangular systems can be solved directly here, this corank calculation does not require small edge weights. If the support graph is connected, then $\nu=1$ if and only if $1-x_{ij}=v_j/u_i$ on every edge for some choice of nonzero vertex variables. Choosing a root and propagating values along a spanning tree shows that for a graph with $e$ edges this condition defines a smooth subset of codimension $e-n+1$ in the parameter space with fixed support. Once the root value is normalized, the $n-1$ nonzero ratios on the tree edges can be chosen freely subject to being different from 1, after which one excludes the degenerate cases in which any of the remaining ratios equals 1. Near the identity pair, we may take all the ratios equal to one another and close to, but different from, 1, so this subset is nonempty.

For example, take $U=\{1,2\}$ and $W=\{3,4\}$, with all four edge weights nonzero and sufficiently small. Put

$$
K=\begin{pmatrix}1-x_{13}&1-x_{14}\\1-x_{23}&1-x_{24}\end{pmatrix}.
$$

Then we have the exact criterion

$$
\boxed{(A,B)\text{ is a singular point of the full variety }\Gamma_0\text{ }\iff \det K=0.} \tag{7}
$$

Taking all four edge weights equal to $a$, with $0<|a|\ll1$, gives a singular point. Changing only $x_{24}$ to $2a$ makes the determinant $-a(1-a)$ and gives a smooth point. The two points have exactly the same common algebra, consisting of matrices supported on the diagonal and the four upper-right positions. The four-parameter family of solutions is itself everywhere smooth. Equation (7) identifies the points that are singular in the full solution set when all positions are allowed to vary.

**Returning to the calculation for size 4 in Paper 46.** Write $x_{ij}=t z_{ij}+o(t)$. Dividing the determinant equation in (7) by $t$ and taking the limit gives
$$
z_{13}-z_{14}-z_{23}+z_{24}=0.
$$
This is precisely the cubic criticality condition in [Appendix D of Paper 46](diagonal.md) for this orientation and $\lambda=0$. Here we can also prove **sufficiency**. Given four nonzero velocities satisfying this equation, take $t z_{ij}$ for the first three entries and solve (7) uniquely for the fourth as an analytic function. This yields an analytic arc of solutions lying entirely in the singular locus.

If the edge weights are allowed to vanish, the full condition for a point of the four-parameter family to be singular in the ambient solution set is
$$
x_{13}x_{14}x_{23}x_{24}\det K=0 .
$$
Indeed, deleting any one or more edges leaves a forest, and on each component one can solve for nonzero ratios along the tree. This gives five smooth three-dimensional germs. The four coordinate hyperplanes are clearly smooth. The equation $\det K=0$ has nonzero gradient at the origin and defines a hypersurface distinct from each coordinate hyperplane. By Paper 46, the normalized singular locus in size 4 has dimension exactly three. Thus each germ is itself a top-dimensional irreducible component of the entire singular locus.

**Corollary.** In size 4, the solution set has only one analytic branch at the identity pair, yet its singular locus has at least **70 top-dimensional analytic branches**.

- Choose one completely isolated index. The remaining block of size 3 has eight branches, giving $4\times8=32$ branches in all. At a general point of each branch, the chosen index is the only isolated vertex and the undirected support of the block of size 3 is connected.
- Partition the four indices into two ordered groups of two. There are $\binom42=6$ choices, each giving the five branches described above, for a total of $30$ branches. At a general point, the support is the complete bipartite graph or the path obtained by deleting one edge, with the edges directed from the first group to the second. The nonzero edges determine the entire ordered partition, so there is no double counting.
- Direct edges from one index to the other three or from all three to that index. This gives $4\times2=8$ three-dimensional families with star-shaped support. The ratios on a tree are automatically compatible, so every point in each family is singular. At a general point, the undirected support is a star, unlike either of the preceding cases.

In all three groups, the branches have dimension three after removing the two diagonals and dimension eleven after restoring them. This gives a lower bound. We do not claim that other edge orientations cannot yield additional branches.

## 5 Two versions without smallness assumptions

**Using the kernels on only one side.** Consider an arbitrary solution with both matrices invertible. Suppose that each $\ker M_j^T$ is one-dimensional and that choosing one nonzero vector $\ell_j$ from each kernel gives an invertible matrix $L$ with these vectors as columns. Then (1) still holds, as does the conclusion that every nonzero relation block is invertible. This requires neither an assumption on the dimensions of the kernels on the other side nor diagonal normalization. Interchanging the matrices and transposing both exchanges the roles of the two sides.

Indeed, any first-order relation can be written as $C=L\operatorname{diag}d$. Set $T=\{j:d_j\ne0\}$. The columns of $C_{*,T}$ are linearly independent, and all other columns of the relation matrix are zero. Inspecting the columns of $CB^T=B\circ C$ indexed by $T^c$ gives
$$
C_{*,T}(B_{T^c,T})^T=0,\qquad B_{T^c,T}=0.
$$
Hence the rows of $B\circ C$ indexed by $T^c$ also vanish, and the invertibility of $B$ forces $C_{T^c,*}=0$. Thus $C_{TT}$ is invertible. From $A^TC=A\circ C$ we further obtain $A_{T,T^c}=0$. By the common reachability relation of Paper 48, neither matrix has nonzero entries crossing the partition in either direction. Consequently, $T$ is a union of entire connected components.

Since both input matrices are block diagonal with respect to these components, the equation $CB^T=B\circ C$ in (3) and the invertibility of $B$ force $C$ to be block diagonal in the same way. Relations can be chosen independently on each block. If there were two linearly independent relation blocks on the same component, a linear combination could cancel one of their coordinates in $d$ while leaving a nonzero block, a contradiction. This argument also gives an independent proof of (1). The cut estimate in Section 3 further guarantees that the computation can be carried out directly using one spanning tree per component.

**The upper triangular case.** Suppose that a simultaneous reordering of the indices makes both matrices invertible and upper triangular. First apply row and column scalings to normalize both diagonals to 1. In what follows, $a_{ij},b_{ij}$ denote the normalized entries. Then

$$
\nu(A,B)\ \le\ \dim Z(\mathcal A)+
\#\{(i,j):i<j,\ a_{ij}=b_{ij}=1\}. \tag{8}
$$

Indeed, for $i<j$, (3) gives
$$
(1-a_{ij})c_{ij}=-\sum_{k<i}a_{ki}c_{kj},\qquad
(1-b_{ij})c_{ij}=-\sum_{k>j}b_{jk}c_{ik}.
$$
Proceeding recursively in decreasing order of $j-i$, we see that each entry is determined unless both coefficients vanish. Thus the image of the relation space under projection onto the strictly upper triangular part has dimension at most the second term in (8). The matrices in the kernel of this projection satisfy
$$
C=A^{-T}\operatorname{diag}s=\operatorname{diag}s\,B^{-T}.
$$
For every cover relation $i\prec j$ in the reachability poset, both matrices must have a nonzero entry in that position. There is no alternative path through an intermediate vertex, so the corresponding entries of the inverse matrices are $-a_{ij},-b_{ij}$, respectively. Hence $a_{ij}s_i=b_{ij}s_j$. Since the cover edges already connect each weakly connected component, the dimension of the kernel of the projection is at most the dimension of the center. This completes the proof.

## 6 Counterexamples away from the identity and a family of high-corank singularities with a single branch

**Theorem 2.** For any $p,q\ge2,\ n=p+1+q$, there exist exact solution pairs in which both matrices are invertible and upper triangular and have connected support, such that, with the common algebra and all nonzero positions held fixed, $\nu$ can jump from 0 to $(p-1)(q-1)$. At points of the latter kind, the complex solution set still has only **one** local analytic branch, of dimension $n^2$ and local multiplicity $2^{(p-1)(q-1)}$.

Partition the indices into three groups of sizes $p,1,q$. Let $J$ denote the all-ones matrix of the size determined by its block and set

$$
A=\begin{pmatrix} I_p&2J&cJ\\0&1&J/3\\0&0&I_q\end{pmatrix},
\qquad
B=\begin{pmatrix} I_p&2J&J\\0&1&-J/2\\0&0&I_q\end{pmatrix}.
$$

This is a solution for every $c$. In particular, the upper-right block of the ordinary matrix product is $(1-1+c)J=cJ$. We consider only $c$ near 1, where the center of the common algebra remains one-dimensional.

**Exact computation of the corank.** Let $C_{ab}$ denote block $(a,b)$ of the relation matrix. In blocks $(1,2),(2,3)$ of (3), use the equations from the first and second triangular matrices, respectively, to obtain $C_{12}=C_{23}=0$. Using the equation from the other matrix in each of these blocks, together with the conditions in block $(1,3)$, gives

$$
C_{13}=W,\qquad W\mathbf1=0,\quad\mathbf1^TW=0,\quad (1-c)W=0.
$$

The first and last diagonal blocks are both diagonal matrices. Set $C_{22}=h$. Comparing the two equations in each of the blocks $(2,1),(3,2)$ gives

$$
C_{11}=h I_p,\quad C_{33}=-2h I_q/3,\quad
C_{21}=-2hJ,\quad C_{32}=-hJ/3 .
$$

Finally, block $(3,1)$ requires $C_{31}=(2/3-c)hJ=4hJ/3$. Thus for $c$ near 1 we must have $h=0$. These conditions are also sufficient. Hence

$$
\boxed{\nu(A,B)=
\begin{cases}
0,&c\ne1\text{ and close to }1,\\
(p-1)(q-1),&c=1 .
\end{cases}}
$$

For example, when $p=2,q=3$, we already have $\nu=2>1$ in size 6. When the two groups are of comparable size, the excess over the dimension of the center can grow on the order of $n^2$.

**Proof that there is only one branch at $c=1$.** Put $r=(p-1)(q-1)$. By the corank calculation above, we can use $n^2-r$ independent equations to eliminate variables by the implicit function theorem, leaving $n^2+r$ variables and $r$ equations with no linear terms. Taking $\ker D_{A,B}$ as the parameter space, we may use the $r$ linear combinations given by (3) as the remaining equations. Their quadratic terms are precisely the pairings of $\Delta(X,Y)$ with the relation matrices. Indeed, the pairing annihilates all linear terms, including the images under $D_{A,B}$ of the second-order corrections introduced by elimination.

Vary only the upper-right block, taking the increments in this block on the two sides to be arbitrary $p\times q$ matrices $U,V$, respectively. Since $a_{ij}=b_{ij}=1$, all these $2pq$ independent directions lie in $\ker D_{A,B}$. Extend them to a basis of the kernel and denote the remaining coordinates collectively by $w$. Assign weight one to the variables in $U,V$ and weight two to $w$. The lowest-weight parts of the remaining equations are precisely

$$
-\sum_{i,j} W_{ij}U_{ij}V_{ij},\qquad
W\mathbf1=0,\quad \mathbf1^TW=0, \tag{9}
$$

where $W$ ranges over a basis. Equivalently, the matrix with entries $P_{ij}=U_{ij}V_{ij}$ must admit a representation $P_{ij}=u_i+v_j$. This is a linear space of dimension $p+q-1$ containing points with all entries nonzero, such as the all-ones matrix.

We reuse the argument of [Section 4 of Paper 46](diagonal.md). In each cell, the equation $UV=P$ has one-dimensional fibers. Over the open set where $P_{ij}\ne0$ for every entry, the total space is the product of this open subset of the base with $(\mathbb C^\times)^{pq}$ and is therefore irreducible and smooth. Where some $P_{ij}=0$, the dimension of the base drops by at least one and the fiber dimension does not increase. By the height theorem the codimension of a component cannot exceed the number of equations, so these lower-dimensional strata cannot contain a component. Thus (9) defines an irreducible complete intersection of codimension $r$. It is smooth on a dense open subset and has no embedded components, so it is reduced and its coordinate ring is an integral domain. The free variables $w$ do not affect this conclusion.

To compute the ordinary multiplicity as well, first consider only the **ordinary quadratic terms** of the remaining equations. Taking their lowest-weight parts with the weights specified above again gives (9). Since these initial forms constitute a regular sequence, the ring defined by the ordinary quadratic terms has the integral domain above as its associated graded ring for the weight filtration. It is therefore itself an integral domain, and the ordinary quadratic terms also form a regular sequence. Repeating the argument for the full remaining equations, now using ordinary degree, shows that their completed local ring is an integral domain and that the ordinary tangent cone is precisely the complete intersection of these $r$ quadrics. The filtration argument used here can be applied one equation at a time. If the initial form is nonzero and is not a zero divisor in the graded quotient already obtained, then multiplication by the equation adds orders exactly, and the associated graded ring of the new quotient is the previous graded ring modulo that one initial form. When this argument is applied to a complete power series ring with positive integer weights, the filtration is separated and complete.

Since the ordinary quadratic forms are homogeneous, the corresponding polynomial quotient ring embeds in its completion at the origin. The preceding argument also shows that the coordinate ring of the ordinary tangent cone is an integral domain. Its Hilbert series is
$$
\frac{(1-s^2)^r}{(1-s)^{n^2+r}}=\frac{(1+s)^r}{(1-s)^{n^2}}.
$$
Hence the local dimension is $(n^2+r)-r=n^2$, the multiplicity is $2^r$, and there is only one local analytic branch. In particular, these points are indeed singular. The additional first-order degrees of freedom cannot be explained by the intersection of several branches.

**A further codimension bound.** The singular locus of (9) has codimension exactly seven. Indeed, fix the set $S=\{(i,j):U_{ij}=V_{ij}=0\}$ of positions where both entries vanish and put $s=|S|$. On taking differentials, the products at all remaining positions can vary independently. Thus the rank deficiency $b$ of the Jacobian is exactly the dimension of the space of matrices supported on $S$ whose row and column sums all vanish. The stratum has codimension $2s-b$, by the same count as in [Appendix A of Paper 46](diagonal.md). A nonzero matrix with zero row and column sums occupies at least four cells. If $b>0$, one can successively remove from $S$ a cell that decreases $b$ by one until the deficiency is one. Hence $s\ge b+3$, so $2s-b\ge7$. Equality holds when the four cells form a rectangle.

This lower bound carries over to the ordinary tangent cone and to the original solution set. In the Jacobian of the ordinary quadratic terms, restrict to the columns corresponding to $U,V$ and take minors of order $r$. Whenever the corresponding minor for (9) is not identically zero, it is the lowest-weight part of the minor under consideration, since linear terms involving $w$ have weight at least two. Thus the zero set of the weighted initial ideal of the singular locus of the ordinary tangent cone is contained in the singular locus of (9). Repeat the same comparison for the full remaining equations using ordinary degree. Passing to an initial ideal for positive weights preserves dimension, so at neither step can the codimension of the actual singular locus fall below seven. The depth condition for complete intersections, together with regularity in codimension one, now gives normality of the local ring at this point by Serre's normality criterion. We do not assert that the codimension in the original solution set is exactly seven.

## 7 A common calculation for two degenerations

After elimination at the identity pair, the first terms to appear are the products $x_{ij}x_{ji}$ for pairs of opposite positions. The sum of these products at each vertex is then required to vanish. Here the first products retained are $U_{ij}V_{ij}$ at corresponding positions in the rectangular blocks of the two increment matrices. The resulting matrix must then be the sum of a row potential and a column potential. In the first case, the linear constraints come from the unsigned incidence matrix of a graph. In the second, they come from the space of rectangular matrices with zero row and column sums. Both constructions constrain a collection of independent coordinate products to lie in a linear subspace. For criteria for irreducibility and normality of these systems of quadrics under additional rank hypotheses, see [Bulois, Theorem 2.2](https://arxiv.org/pdf/1706.05456#page=7). We make no assertion of irreducibility or normality in every size for either model.

This paper gives a method for obtaining both local models from the same coincidence equation and describes the range of validity of the bound in terms of the center and the specific ways in which it fails. The examples far from the identity pair also show that the common algebra alone does not determine the full geometry. At a minimum, one must also record the positions at which the left and right linear equations simultaneously cease to impose a constraint. We do not classify the local rings at all points where both matrices are invertible.
