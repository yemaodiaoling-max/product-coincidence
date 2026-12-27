# Existence of an invertible partner

[Contents](../README.md) · D026 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/partners.md)

[24](products.md) studies what happens once an invertible partner has been fixed. Here we start with an arbitrary $A$ and first determine which partners it admits. The unconditional closure theorem for ordinary multiplication is given in [27](squares.md).

Write $a_j=Ae_j$, $R(A)=\{X:AX=A\circ X\}$,

$$
M_j=A-\operatorname{diag}(a_j),\qquad K_j=\ker M_j .
$$

Writing $X=[x_1,\ldots,x_n]$ columnwise, the sole requirement is $x_j\in K_j$, and the columns can be chosen independently. The column-kernel and maximum-rank criteria hold over arbitrary fields. The open-set argument for simultaneous entrywise nonvanishing and invertibility is restricted to infinite fields. Probabilistic statements are made over the real or complex numbers, while general points and irreducibility are discussed over the complex numbers.

## 1 How $A$ Is Chosen

### Specifying the Entire Matrix Directly

Assume $n\ge2$. If the real or complex entries have a joint density, then almost surely $R(A)=\{0\}$.

Indeed, a nonzero partner exists if and only if

$$
\prod_{j=1}^n F_j(A)=0,\qquad F_j(A)=\det M_j(A).
$$

At the all-ones matrix $J$, each $M_j=J-I$ has determinant $(n-1)(-1)^{n-1}\ne0$. Hence the product is a nonzero polynomial, and its zero set has measure zero. In this setting, checking that “all partners satisfy a given homogeneous equation” may well amount to checking only the zero matrix.

### Restricting to Matrices Admitting at Least One Nonzero Partner

**Proposition.** Over the complex numbers, for $n\ge3$, the set of matrices admitting a nonzero partner has exactly $n$ irreducible components. At a general point of each component, only one column of a partner can be nonzero, and that column has only one possible direction. Thus $\dim R(A)=1$, and every nonzero partner has rank one.

Here a “general point” means a point outside a lower-dimensional algebraic exceptional set in each component. We do not compute a conditional probability directly on an event of measure zero.

**Proof.** For fixed $j$, replace the coordinates of $A$ by all the coordinates of $M_j$ except the one in position $(j,j)$, together with $a_{jj}$. This linear change of coordinates is invertible because the off-diagonal entries are preserved and, for $i\ne j$, we can use $(M_j)_{ii}+a_{ij}$ to recover $a_{ii}$. Thus $F_j$ is the determinant of a matrix in which only the entry in position $(j,j)$ is fixed at zero and all other entries are completely free.

This determinant is irreducible. Suppose that it factors into two nonconstant polynomials. Its total degree in the variables of any given row is one, so that row can occur in only one factor. The same holds for each column. The variable at every allowed position actually occurs in the determinant because, once that position has been selected, one can still choose a permutation of the remaining $n-1$ rows and columns that avoids the forbidden position. The corresponding row and column must therefore belong to the same factor. Only one position is missing from the row-column incidence graph, and the remaining positions connect all the rows and columns, a contradiction.

The polynomial $F_j$ does not involve $a_{jj}$, whereas every other $F_i$ involves $a_{jj}$. Thus the polynomials are pairwise nonproportional, and each defines an irreducible component. On component $j$, exclude its intersections with the other components and then exclude the points at which $\operatorname{rank}M_j\le n-2$. The latter form a proper exceptional set because, at $A=I$, the matrix $M_j=I-E_{jj}$ has rank $n-1$. At every remaining point, there is exactly one nonzero kernel, and it is one-dimensional. This completes the proof.

The exception in order two is $F_1=F_2=-a_{12}a_{21}$.

### Fixing the Off-Diagonal Entries and Completing the Diagonal

The [generic completion theorem in 06](../completion/generic-pairs.md) solves $F_1=\cdots=F_n=0$ simultaneously for generic complex off-diagonal data. All $D_n-1$ finite completions are simple solutions, each column kernel is one-dimensional, and the partner assembled from the columns is entrywise nonzero and invertible. Invertibility has a separate proof here and cannot be inferred from columnwise uniqueness alone.

At these completion points, the Jacobian with respect to the diagonal variables is invertible. Hence there are locally only $n(n-1)$ free parameters, which is $n$ fewer than the full set of $n^2$ matrix parameters. This local count neither rules out other special components nor guarantees a real completion for every set of real data.

**Conclusion.** Choosing $A$ directly, choosing $A$ from the locus of matrices admitting a nonzero partner, and choosing $A$ from a completion component on which every column is solvable are three distinct problems.

## 2 Invertibility and Uniqueness Can Be Tested Separately

Write

$$
J_A=\{j:K_j\ne0\},\quad m=|J_A|,\quad
d=\dim R(A)=\sum_j\dim K_j,\quad
r=\max_{X\in R(A)}\operatorname{rank} X .
$$

We always have $r\le m\le d$. The number $m$ is the maximum number of columns that can be nonzero in a single partner, $d$ is the number of degrees of freedom in the full partner space, and $r$ is the maximum number of linearly independent columns that can be assembled.

| Requirement | Necessary and sufficient condition |
|---|---|
| A nonzero partner exists | $m>0$ |
| All columns can be made nonzero simultaneously | $m=n$ |
| Each column that can be nonzero has only one possible direction | $d=m$ |
| An invertible partner exists | $r=n$ |
| An invertible partner exists, and every partner is obtained from it by column scaling | $r=d=n$ |

**Having no zero entries** is yet another condition. Over an infinite field, an entrywise nonzero partner exists if and only if, for every $i,j$, the space $K_j$ contains a vector whose component in position $i$ is nonzero. Each column need only avoid finitely many proper subspaces. If, in addition, $r=n$, then the same partner can be made both invertible and entrywise nonzero because the determinant and all the coordinate functions are nonzero polynomials on $R(A)$, and their product is therefore nonzero.

### An Equivalent Criterion Requiring Only the Solution of Linear Systems

**Theorem 1.** For any $A$, the following three conditions are equivalent.

1. There exists an invertible partner $B$ such that $R(A)=\{BD:D\text{ diagonal}\}$.
2. Every column can be nonzero, and the only matrix satisfying $AX=A\circ X,\ X\mathbf1=0$ is the zero matrix.
3. Every column can be nonzero, and for every prescribed row-sum vector $w$, there is exactly one partner satisfying $X\mathbf1=w$.

**Proof.** Under the first condition, $X\mathbf1=B\operatorname{diagvec}(D)$, where $\operatorname{diagvec}(D)$ is the column vector of diagonal entries. This proves the third condition, which implies the second upon taking $w=0$. The second condition means that the linear map taking a matrix to its row-sum vector is injective on $R(A)$, so $d\le n$. The feasibility of a nonzero choice for every column also gives $d\ge n$, so each $K_j$ is exactly one-dimensional. Choose $b_j\ne0$ in each of these spaces. If $\sum_j c_j b_j=0$, then the partner $[c_1b_1,\ldots,c_n b_n]$ has all row sums zero and must therefore be the zero matrix. Hence $B$ is invertible. This completes the proof.

**Computation.** First compute a basis of each $K_j$ separately. The conditions of the theorem hold precisely when every basis is nonempty and the matrix obtained by concatenating the bases horizontally has exactly $n$ columns and is invertible. There is no need to guess $B$ in advance or to enumerate all partners.

### An Exact Formula for the Maximum Rank

$$
\boxed{\displaystyle
r=n-\max_{I\subseteq [n]}
\left(|I|-\dim\sum_{j\in I}K_j\right).}
$$

The empty set contributes zero. In particular, an invertible partner exists if and only if the sum of any $k$ of the column spaces has dimension at least $k$. This is an application of [Rado’s theorem on independent representatives](https://doi.org/10.1093/qmath/os-13.1.83). We give a direct proof of the vector-space version.

If, for an index set $I$, the spaces corresponding to its $k$ columns together span only $k-t$ dimensions, the rank of the entire matrix is at most $n-t$. We first prove that when the maximum deficiency is zero, one can choose $n$ independent representatives. We proceed by induction on the number of spaces, the case of a single space being immediate. If equality holds for some nonempty proper subset $I$, first choose independent representatives within that subfamily. For the remaining spaces, choose representatives in the quotient by the sum of the spaces in that subfamily. The required inequalities follow by subtracting $|I|$ from the inequality for $I\cup S$. If the inequalities are strict for all nonempty proper subsets, choose any nonzero vector from one of the column spaces and take the quotient by the line it spans. The dimension of the sum of any subfamily of the remaining spaces decreases by at most one, so the induction hypothesis still applies.

In general, let the maximum deficiency be $t$. Enlarge the ambient space by taking its direct sum with a common $t$-dimensional space $W$, and replace each $K_j$ by $K_j\oplus W$. All the inequalities now hold. Choose $n$ independent representatives and project them back onto the original space. The rank decreases by at most $t$. This completes the proof.

## 3 Columnwise Uniqueness May Still Preclude Any Invertible Partner

Take

$$
A=\begin{pmatrix}6&1&4\\9&-5&7\\2&-5&-4\end{pmatrix},
\qquad
B=\begin{pmatrix}7&7&-5\\4&1&-2\\-1&-9&3\end{pmatrix}.
$$

Direct multiplication gives

$$
AB=A\circ B=
\begin{pmatrix}42&7&-20\\36&-5&-14\\-2&45&-12\end{pmatrix}.
$$

We have $\det A=240$, and both matrices are entrywise nonzero. Each $M_j$ has a nonzero kernel and a nonzero principal minor of order two, namely $-a_{ij}a_{ji}$, so its kernel is exactly one-dimensional. However,

$$
3b_1+2b_2+7b_3=0.
$$

Every partner has the form $BD$, so none is invertible. Here $(m,d,r)=(3,3,2)$. Any two of the column lines are independent, and a deficiency arises only when all three are taken together. The matrix $B\operatorname{diag}(3,2,7)$ is precisely the nonzero partner with all row sums zero that obstructs invertibility in Theorem 1.

**This example admits a continuous deformation.** Take

$$
A(t)=\begin{pmatrix}
6(t+4)/5&t&4\\9&7t-12&7\\2&-5&-(8t+4)/(3t)
\end{pmatrix},
\qquad
B(t)=\begin{pmatrix}
7(4-t)/3&7&-5\\4&(12-7t)/(5t)&-2\\-t&-9&2t+1
\end{pmatrix}.
$$

For $t\ne0$, we have identically $A(t)B(t)=A(t)\circ B(t)$, and

$$
\det B(t)=\frac{14(t-4)(t-1)(7t+6)}{15t}.
$$

In a sufficiently small neighborhood of $1$, the matrix $A(t)$ is invertible, both matrices remain entrywise nonzero, and each column still has only one possible direction. An invertible partner ceases to exist precisely at $t=1$.

**The converse also fails.** When $A=\operatorname{diag}(1,0)$, the partners are precisely all lower triangular matrices. The identity matrix is an invertible partner, but the first column has two degrees of freedom.
