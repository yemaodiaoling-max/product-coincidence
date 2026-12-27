# Upper triangular partners and common left and right solutions

[Contents](../README.md) · D030 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/triangular-partners.md)

See Copenhaver, Hiller, and Sciortino, [A Schur-fire Way to Make Matrix Products Coincide](https://scholarship.claremont.edu/jhm/vol16/iss1/4/), *Journal of Humanistic Mathematics* 16(1) (2026), pp. 29–40. The discussion below refers chiefly to pp. 34–38. Here we distinguish upper triangular partners, unrestricted partners and common left and right partners. We state our hypotheses explicitly for each calculation. We give the precise connection with [26](partners.md) and [27](squares.md).

Write $R(A)=\{X:AX=A\circ X\}$ and $L(A)=\{X:XA=A\circ X\}$. Clearly,

$$
R(A)\cap L(A)=\{X\in R(A):XA=AX\}.
$$

Both this identity and the notion of left and right partners have direct precedents. We make no claim of priority for the additional conditions or the general form derived below.

## 1 A complete criterion in the upper triangular case

Let $A$ be upper triangular over an arbitrary field. Let $r$ be the maximum rank of a matrix in $R(A)$ and put $d=\dim R(A)$. Define

$$
T_j=A[\{j,\ldots,n\},\{j+1,\ldots,n\}].
$$

The last matrix $T_n$ has no columns and is regarded as having full column rank. Then

$$
\boxed{
r=d=n\iff
\begin{cases}
a_{ii}\ne a_{ij} & (i<j),\\
\operatorname{rank}T_j=n-j &(1\le j\le n).
\end{cases}}
$$

Under the first set of conditions alone, we still have $r=n$, and moreover

$$
\boxed{\quad d-n=\sum_{j=1}^n\big(n-j-\operatorname{rank}T_j\big).\quad}
$$

**Proof.** $M_j=A-\operatorname{diag}(Ae_j)$ is upper triangular with a zero in diagonal position $j$, so each $K_j=\ker M_j$ contains a nonzero vector supported on the first $j$ coordinates. If $r=d=n$, each kernel must be one-dimensional, and all partners are upper triangular. If there exist indices $i<j$ such that $a_{ii}=a_{ij}$, the leading principal block of $M_j$ of order $j-1$ is singular, so there is already a nonzero kernel vector supported on the first $j-1$ coordinates. Hence every partner has a zero in diagonal position $j$, contradicting the existence of an invertible partner.

Now suppose the first set of conditions holds. Partition the coordinates into the first $j-1$ coordinates, the coordinate in position $j$, and the last $n-j$ coordinates. Then

$$
M_j=
\begin{pmatrix}
D_j& u_j & W_j\\
0&0&T_j
\end{pmatrix},
\qquad
\det D_j=\prod_{i<j}(a_{ii}-a_{ij})\ne0.
$$

The lower block has $n-j+1$ rows. The tail of a vector in the kernel may be chosen arbitrarily in $\ker T_j$, the entry in position $j$ is free, and the first $j-1$ entries are uniquely determined by back substitution. Thus $\dim K_j=1+\dim\ker T_j$. In each column, set the tail to zero and the entry in position $j$ to one. This yields an upper triangular partner with all diagonal entries equal to one. Summing the dimensions gives the formula and proves both directions.

**Role of the triangular restriction.** When only upper triangular solutions are sought, the tail is fixed at zero from the outset and one can directly apply back substitution. When arbitrary partners are allowed, every additional degree of freedom is accounted for exactly by the kernel of $T_j$. If $A$ is invertible, $T_j$ contains an invertible trailing principal block, so the second set of conditions holds automatically.

For example, $A=\operatorname{diag}(1,0)$ satisfies the first set of conditions. Its only upper triangular partners are diagonal matrices, yet its full partner space contains every lower triangular matrix, so $r=2,d=3$. If we replace it by $\left(\begin{smallmatrix}1&2\\0&0\end{smallmatrix}\right)$, the matrix is still singular over the reals, but $T_1=(2,0)^T$ has full column rank and $r=d=2$. This shows precisely how the sufficient condition that $A$ be invertible can be weakened.

## 2 Using $r=d$ to compute the dimension of the intersection of the left and right partner spaces

Here $A$ is arbitrary. It need not be upper triangular, and we make no assumption about the dimension of the left partner space. Suppose $r=d>0$ and let $J=\{j:K_j\ne0\}$. Choose a nonzero column $b_j$ from each active kernel and complete these columns to an invertible matrix $B$, keeping them in their original positions. When $J\ne[n]$, the completed matrix $B$ need not itself be a partner. Write

$$
D=\operatorname{diag}(t_1,\ldots,t_n),\quad
t_i=0\ (i\notin J),\qquad C=B^{-1}AB.
$$

The right partners are precisely the matrices $X=BD$. Thus

$$
\begin{aligned}
X\in R(A)\cap L(A)
&\iff ABD=BDA\\
&\iff CD=DA\\
&\iff c_{ij}t_j=a_{ij}t_i\qquad(1\le i,j\le n).
\end{aligned}
$$

This gives a direct way to compute the dimension, allowing solutions with zero columns.

1. First mark every $i\notin J$ as forced to zero. If $a_{ij}\ne0,c_{ij}=0$, mark $i$. If $a_{ij}=0,c_{ij}\ne0$, mark $j$. If both coefficients vanish, there is no constraint.
2. When both coefficients are nonzero, impose the relation $t_j=(a_{ij}/c_{ij})t_i$. Determine connectivity in the underlying undirected graph and use the reciprocal ratio when traversing an edge backwards. Retain loops and both edges between the same pair of vertices when they arise from two equations.
3. If a connected component contains any vertex marked for zero, all its variables must vanish. In each remaining component, assign the value $1$ to one vertex and propagate it along a spanning tree. If any edge is inconsistent, all variables in the component must again vanish. If all edges are consistent, the component contributes exactly one free parameter. Treat isolated vertices in the same way.

**Conclusion.** $\dim(R(A)\cap L(A))$ is exactly the number of connected components that are not forced to zero and have consistent ratios. Indeed, the tree edges already express every unknown in a component as a nonzero multiple of a single scalar. Each remaining equation either holds identically or forces that scalar to vanish. Every choice of completion to a basis gives the same dimension because the solution space is the original intersection.

**A short corollary.** Whenever $a_{ij}\ne0$, draw a directed edge $i\to j$. If the resulting graph is strongly connected and $r=d>0$, then

$$
R(A)\cap L(A)=0
\quad\text{or}\quad
R(A)\cap L(A)=F X_0,\quad X_0\text{ invertible}.
$$

Indeed, $t_i\ne0$ forces $t_j\ne0$ along every outgoing edge. Thus for any nonzero common partner, all $t_j$ are nonzero, and in particular $J=[n]$. Once one $t_i$ is fixed, the other values are uniquely determined along directed paths. Hence if $r=d<n$ and the graph is strongly connected, there is no nonzero common partner.

When $J=[n]$ and we require $t_j\ne0$ for all indices, the problem reduces to $C=DAD^{-1}$. In this case, consistency of the ratios on the graph is the classical criterion for diagonal similarity. See [Saunders and Schneider 1978, Theorem 2.1](https://people.math.wisc.edu/hans/paper_archive/scanned_papers/hs058.pdf#page=5). The zero-marking step above covers the case where $t_i=0$ is allowed for some indices. Reducing the coincidence problem to this system of equations is useful, but propagating the ratios is itself elementary.

## 3 Two boundary cases for common partners

### 3.1 Dimension of the common solution space in order two

Take $A=\left(\begin{smallmatrix}a&b\\0&c\end{smallmatrix}\right)$ and assume that $a,b,c$ are pairwise distinct. This alone does not imply that all nonzero common partners are scalar multiples of one another. The assumptions allow $b=0$. Taking $(a,b,c)=(1,0,2)$, we find that $E_{11},E_{22}$ are both common partners and the space has dimension two.

It suffices to add the hypothesis $b\ne0$. Writing $X=\left(\begin{smallmatrix}u&v\\w&z\end{smallmatrix}\right)$, we find that the conditions for a common solution imply

$$
aw=cw=bw=0,\qquad bz=(b-a)v,\qquad bu=(b-c)v.
$$

Hence when $b\ne0$, the solution space is precisely

$$
F\begin{pmatrix}b-c&b\\0&b-a\end{pmatrix}.
$$

This calculation does not even require $a,b,c$ to be pairwise distinct. When $b=0$ and the three scalars are pairwise distinct, we have $a,c\ne0$, and the solutions are precisely all diagonal matrices. This exception does not affect the proofs in Articles 26 and 27 of this project.

### 3.2 An extension from order three to all higher orders

We verify directly that for every $n>2$ one can arrange for the left and right partner spaces to be nonzero but to have zero intersection. For the base case of order three, we can take the following matrix

$$
T=\begin{pmatrix}1&3&5\\0&2&4\\0&0&6\end{pmatrix}.
$$

By Section 1, all right partners are upper triangular. Applying the preceding formula separately to the two adjacent principal blocks of order two, we see that every common partner must have the form

$$
X=\begin{pmatrix}s&3s&z\\0&2s&-4s\\0&0&-2s\end{pmatrix}.
$$

The entry in position $(1,3)$ of the right partner equation requires $z=-11s/2$, whereas the left partner equation requires $z=-17s$. Over the reals the only possibility is $s=z=0$. This also covers the case in which we cannot divide by $s$ at the outset.

Merely prescribing $T$ as the upper left block of a larger upper triangular matrix shows only that the upper left block of a common partner is zero. For example, $\operatorname{diag}(T,1)$ still has the common partner $E_{44}$. The following construction excludes these additional common partners.

Retain $T$ and put $1$ in every subsequent diagonal position. In each position $(i,i+1)$ put $2$ ($3\le i<n$), and set all other new entries to zero. The resulting real matrix $A_n$ is invertible and satisfies the first set of conditions in Section 1. All right partners are upper triangular. For any common partner $X$, the upper left block is zero. If $x_{ii}=0$ and $i\ge3$, then

$$
(XA_n)_{i,i+1}=(A_n\circ X)_{i,i+1}
\quad\Longrightarrow\quad
2x_{ii}+x_{i,i+1}=2x_{i,i+1}
\quad\Longrightarrow\quad x_{i,i+1}=0.
$$

Now $(A_nX)_{i,i+1}=2x_{i,i+1}$ gives $2x_{i+1,i+1}=0$. By induction, the entire diagonal vanishes, and uniqueness of back substitution gives $X=0$. On the other hand, $E_{11}\in R(A_n)$ and $E_{nn}\in L(A_n)$, so the left and right partner spaces are each nonzero.

## 4 Scope of verification

[rank_dimension.py](../../checks/rank_dimension.py) directly enumerates the column kernels for all 1024 upper triangular matrices of order four over the field with two elements and all 729 upper triangular matrices of order three over the field with three elements. Of these, 5 and 160, respectively, satisfy $r=d=n$. In each of these cases, the script also compares $CD=DA$ with the original left and right equations. Independently, it computes over the rationals the rank of the linear system for common solutions, checking the exception in order two, the direct sum counterexample, and the extension from order three through order eight. See Section 3 for the proof in arbitrary order.

The component count in Section 2 was also checked for all matrices of order three over the field with two elements. Of the 175 inputs satisfying $r=d>0$, 159 have inactive columns. Over the field with two elements, the only possible ratio on a nonzero edge is one, so this check mainly covers zero marking and the merging of components. The real matrix of order three in Section 3 of [Article 24](products.md) gives an example with a strongly connected graph and an intersection of dimension exactly one. The script recomputed this dimension over the rationals.
