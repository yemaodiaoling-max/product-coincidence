# Recovery from partial equations and additional measurements

[Contents](../README.md) · D106 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/recovery.md)

We retain Theorem A and property (L) from the [entry-deletion theorem](../core/directions.md). We retain all $2n$ vertices throughout. General means Zariski general. The objects to be recovered below are the row directions of $A$ and the column directions of $B$. The equations impose no constraint on the overall scale of each direction.

## 1 An exact criterion for hiding entire rows and columns

Start with a general point of $Y_G$ and forget the directions of $p$ rows and $q$ columns, leaving all other readings unchanged. Write $\delta$ for the number of missing entries **incident with at least one hidden endpoint**, counting each entry only once. The known readings guarantee compatibility.

| Hiding pattern | Generic completion |
| --- | --- |
| Only one side hidden | Dimension $\sum_{v\text{ hidden}}\max(0,N-\deg v)$, with a unique completion when the dimension is zero |
| Both sides hidden, $\min(p,q)=1,\ \delta\le1$ | Unique |
| $p=q=2,\ \delta=0$ | Exactly two solutions |
| All other cases with both sides hidden | A positive-dimensional family of infinitely many solutions |

**Proof.** The one-sided case follows directly from (L). Suppose both sides are hidden. The total dimension of the unknown directions minus the number of equations involving them is
$$
(p+q)(n-1)-[n(p+q)-pq-\delta]=pq-p-q+\delta.
$$
A positive value already implies infinitely many solutions. If only one row is hidden, first recover all hidden columns for which the visible rows supply at least $N$ constraints. When $\delta\le1$, at most one column remains. If one column remains, the sole missing entry lies at its intersection with a visible row, so the hidden row now has exactly $N$ available constraints, after which the last column can also be recovered. If no column remains, the hidden row has at least $N$ constraints. The same argument applies with rows and columns interchanged.

The remaining case is $2+2$. The solution set for the remaining vertices is the irreducible variety $Y_{G-\mathrm{hidden}}$, of the same dimension as $Y_G$. For any directions compatible with the visible subgraph, each of the four unknowns is initially subject to $n-2$ external constraints, so we can choose a projective line in each of the four solution spaces. The intersection number of the four internal bilinear forms on the product of these four lines is
$$
[h_1h_2l_1l_2]\prod_{i,j=1}^2(h_i+l_j)=2.
$$
This counts the two cyclic orientations of the four-cycle. If there were no common zero, the corresponding direct sum bundle would admit a nowhere-vanishing section, contradicting the nonvanishing of its top Chern class. Thus the projection is surjective and its general fiber is zero-dimensional. For general external data, (L) guarantees that all four linear spaces are precisely lines, so the intersection number is the length of the fiber. Characteristic zero and reducedness of the source ensure that the general fiber is reduced. The two solutions differ in every hidden direction, since fixing any one of them puts us in a case of unique recovery. If the data come from a general real solution, one solution is known to be real, so the other must also be real. $\square$

**How can we compute the second solution?** Choose bases for the four two-dimensional kernels and write the four equations as $u_i^TM_{ij}v_j=0$. On an edge, set $J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$. The forward transfer is $v_j\sim JM_{ij}^Tu_i$ and the reverse transfer is $u_i\sim JM_{ij}v_j$. Generically, all the matrices are invertible. Indeed, by (L), at both solutions the edge equation induces a nonzero linear form at either endpoint. If the matrix had rank one, the vanishing of the pairing would force the linear form at at least one endpoint to vanish. Composing the transfers around the cycle gives a matrix of order two whose two eigendirections yield all the solutions. A repeated eigendirection is a warning to recheck the ranks. Given one solution, we can recover the other rationally by Vieta's formulas for the quadratic equation.

**Intrinsic symmetries.** For the complete graph, each $2+2$ window induces a birational involution of the direction space that fixes the visible directions and exchanges the two completions. Different windows change different sets of directions, so there are at least $\binom n2^2$ distinct nonidentity involutions. In order four there are at least 36. We do not assert that they commute with one another or generate a finite group. The generality assumption cannot be omitted. For example, for the pair of identity matrices, hiding two rows and two columns with the same indices already yields a continuous family of upper triangular solutions in the corresponding submatrix of order two.

## 2 Each sensor can read only its own vector

Sensor $v$ returns $d_v$ scalars from the unknown vector $x_v$ at its own endpoint
$$
y_{vj}=\ell_{vj}(x_v)/\ell_{v0}(x_v),\qquad 1\le j\le d_v.
$$
The linear forms are chosen independently and generically in advance, the denominators are nonzero, and the cost is measured in exact complex scalars. The budget allocation $0\le d_v\le N$ is a design variable. The objective is generic unique recovery. Allowing deliberately degenerate measurement directions, nonlinear encoding, joint readings across endpoints, or estimation in the presence of noise leads to different problems.

**Theorem B** Write $m=2n(n-1)-|E|$. The minimum total number of readings is exactly
$$
\boxed{m+\mathbf1_{G=K_{n,n}}.}
$$
Thus both the complete graph and the graph with just one entry missing require $n(n-2)+1$ generic local scalar readings. For the former this is one more than the dimension, while for the latter it is exactly the dimension.

**Proof.** Fewer readings than the dimension cannot suffice. With exactly $m$ readings, if the map is generically finite, it dominates the target, so we may take general readings. For fixed readings, the constraints are $\ell_{vj}-y_{vj}\ell_{v0}=0$. For general linear forms and general readings, these hyperplanes are jointly general, and the denominators do not vanish at the intersection points, since passing to these linear forms together with the original denominators is an invertible linear change of variables. The projective intersection number gives the number of candidates
$$
D_G(c)=[\prod_v z_v^{c_v}]\prod_{uv\in E}(z_u+z_v),\qquad c_v=N-d_v.
$$
Equivalently, this is the number of orientations obtained by designating one endpoint of each edge as its head, with indegree exactly $c_v$ at each vertex. General sections avoid the singular locus, and generic smoothness in characteristic zero ensures that the count is without multiplicities. If the intersection number is zero, the measurement map is not dominant and the fiber over general compatible readings is positive-dimensional.

In the complete graph, every vertex has degree $n$ but indegree at most $n-1$, so every vertex has an outgoing edge and there must be a directed cycle. Reversing a cycle preserves all indegrees, so any positive degree is at least two. We can attain two by taking a $2+2$ core with two solutions, using the orientation described in the next paragraph. One additional generic local reading at an endpoint where the two solutions differ then gives uniqueness.

Specifically, orient the edges among the four core vertices as a directed four-cycle, direct the edges between the exterior and the core toward the core, and orient the exterior edges from earlier to later in any total order. Each core vertex has indegree $n-1$, and each exterior vertex has indegree at most $n-2$. The edges on which two orientations with the same indegrees differ form a balanced directed subgraph that decomposes into directed cycles. Here only the core can be reversed. The exterior states can be recovered successively by linear algebra, after which the algorithm of Section 1 applies to the core. The extra reading can be taken at any endpoint specified in advance. We need only choose a core containing it.

For an incomplete graph, repeatedly remove a vertex of degree $\le N$ and then add the vertices back in reverse order. At each step, direct the $c_v$ edges to vertices already present toward the new vertex, then measure $N-c_v$ scalars. By (L) and the generality of the readings, we can solve for its direction by linear algebra. The total number of readings is $m$. Equivalently, this orientation is acyclic and yields a unique candidate. $\square$

**An alternative budget allocation.** For the complete graph in order four, reading one ratio at each endpoint leaves 90 solutions, whereas the allocation of readings to exterior vertices described above leaves 2 solutions. Both use 8 readings. In either case the 9th reading can eliminate the ambiguity. Under the uniform allocation, a reading at any single endpoint can distinguish all 90 candidates, as shown in [107](alignment.md). At the critical budget, given the number of readings at each endpoint, we can use a maximum-flow computation to check whether an orientation exists and then check for directed cycles to determine uniqueness. Connect the source to every edge node by a unit-capacity arc and require all these arcs to be saturated. Connect each edge node of the graph to its two endpoints with capacity 1 on each arc, and connect each endpoint to the sink with capacity $c_v$.

## 3 How restrictive is the assumption of generic readings?

Deliberately specializing the local measurements can exploit a common base point, causing some of the intersection number to be absorbed by inadmissible points. We give no lower bound covering all possible special measurement designs. Real data also behave differently. Complex candidates can occur in conjugate pairs. When there are two complex solutions, both are guaranteed to be real only when their fiber contains a general real solution. The preceding results do not guarantee numerical stability for ill-conditioned kernels.

In the literature, [Algebraic compressed sensing by Breiding et al.](https://arxiv.org/abs/2108.13208) systematically discusses dimension, recoverability, and uniqueness for algebraic models. [Király, Theran, and Tomioka](https://arxiv.org/abs/1211.4116) use algebraic and combinatorial methods to study missing entries in low-rank matrices. The distinguishing features here are the given model, endpointwise ratio measurements, and the hiding of entire vectors. The exact correspondence between local constraints and orientations of a bipartite graph yields the algorithms and thresholds above. We do not claim on this basis to have obtained a new lower bound for ordinary low-rank matrix completion.

## 4 A runnable example

[completion.py](../../coincidence/completion.py) takes two square matrices, two zero-based row indices, and two zero-based column indices. The inputs at hidden positions serve only as placeholders. Running the script displays a complete rational example. The visible rows are $(-1,-2,0,2),(0,-2,-1,-1)$ and the visible columns are $(1,0,0,0)^T,(-4,1,-3,3)^T$. With the bases chosen by the program, the transfer around the cycle is
$$
T=\frac1{16}\begin{pmatrix}15&-21\\9&-15\end{pmatrix}.
$$
The eigenvalues are $\pm3/8$. The program outputs two rational completions and substitutes them back into the original equations entry by entry. The third rows of the two solutions are $(0,0,1,1)$ and $(0,1,7/3,1)$, respectively. Measuring the ratio of the second coordinate to the third distinguishes them. If the rank drops or an eigendirection is repeated, the program reports a special case rather than misclassifying it as the generic two-solution case.
