# The exact range of defect ranks after bordering

**Working note · Core geometry** · [Chord lifts](lifting.md) · [Research map](index.md) · [Checks](../../checks/lifts/verify_lifts.py) · [中文对照](../../docs-zh/notes/border-ranks.md)

## 1. Arbitrary borders

Fix any pair of complex matrices of order $n$. Let $r$ be the rank of $G=XY-X\circ Y$. Append $k$ rows and columns to each matrix. The possible defect ranks $s$ are exactly the integers

$$
\boxed{\max(0,r-k)\le s\le\min(n+k,r+3k).}
$$

The old block changes by a matrix of rank at most $k$. The additional rows and columns contribute at most another $2k$. For sufficiency take a single step. Let $D_u$ denote diagonalization of a vector.

$$
F\left(\begin{pmatrix}X&u\\p&c\end{pmatrix},
\begin{pmatrix}Y&q\\w&d\end{pmatrix}\right)
=\begin{pmatrix}G+uw&(X-D_u)q+ud\\p(Y-D_w)+cw&pq\end{pmatrix}.
$$

A zero border preserves rank. Cancel one term of a rank decomposition to decrease it by one when possible. For increases, general $u,w$ make $H=G+uw$ have rank $h=\min(n,r+1)$ and both shifted matrices invertible. These conditions are nonempty opens by the rank-one update and the diagonal product terms in the determinants.

Set $c=d=0$. The two off-diagonal blocks can be prescribed freely. Set both to zero, put just one outside the corresponding space, or put both outside. For $h<n$ the ranks are respectively $h,h+1,h+2$, regardless of the last scalar in the third case. For $h=n$ put $p=0,c=1,d=0$ and choose $q$ with $wH^{-1}(X-D_u)q\ne0$. The Schur complement gives full rank. Adjacent intervals overlap, so iteration proves the assertion, including all intermediate rank sequences satisfying the one-step bounds.

Let $\mathcal D_{n,j}$ be the defect rank at most $j$ locus and $\pi$ the corner projection. Then

$$
\pi(\mathcal D_{n+k,s})=\mathcal D_{n,\min(n,s+k)} .
$$

Starting from an exact pair, full defect first becomes possible after $\lceil n/2\rceil$ steps. Returning from full defect to zero needs $n$ steps. These statements concern arbitrary borders. If the endpoints of a chord are required to lift to exact pairs, apply the bounds to their difference for necessary conditions only.

## 2. Active affine lifts with two auxiliary indices

Suppose $E=X\circ Y-XY=UV$ with inner size $r>0$ and the old pair active. Take $e=\mathbf1_r,J=ee^T$. The following construction adds $r+2$ indices.

$$
C=\begin{pmatrix}2&1&e^T\\0&1&e^T\\e&e&J\end{pmatrix},\quad
D=\begin{pmatrix}-1&-1&-e^T\\r&1&e^T\\-e&0&0\end{pmatrix},
\quad M=[-e,-e,I_r-J],\quad N=[0,-e,I_r]^T .
$$

$$
\widehat X=\begin{pmatrix}X&UM\\0&C\end{pmatrix},\qquad
\widehat Y=\begin{pmatrix}Y&0\\NV&D\end{pmatrix}.
$$

Check $MN=I_r,MD=CN=0,CD=C\circ D$. No new row of the first matrix or new column of the second vanishes. Using the affine factors of the [ordinary lift](lifting.md) therefore preserves an entire line.

This cost is optimal **with both displayed zero blocks imposed** when the defect has rank $r$. At width at most $r+1$, orthogonality to the cross blocks forces both new corner matrices to have rank at most one. Activity forces $C=xa^T,D=by^T$ with every entry of $x,y$ nonzero. Thus $a^Tb=b_i a_j$ for every pair. This constant is nonzero. Summing over the diagonal forces width one, which contradicts annihilation of the nonzero cross blocks. The unrestricted affine minimum remains open.

## 3. Composition

Begin with auxiliary indices 1 and 3 of the displayed blocks. Removing those columns from $M$ and rows from $N$ leaves two bases. Append the rest in any order. With $j$ more indices retained, the missing outer products bound the defect rank by $r-j$. Their old corner has that rank by independence when the original factorization was minimal. All these intermediate pairs remain active since column 3 of $C$ and row 1 of $D$ remain.

Direct sums add chord ranks. A [tensor embedding](../../paper/embeddings.md) by an exact pair $(C,D)$ multiplies them by $\operatorname{rank}(CD)$, since the two products factor separately. Thus three ways of changing order give addition, multiplication and an integer interval.

## 4. Polynomial lifts at higher ranks

For a chord active on the entire complex line and of rank $r\ge3$, the minimum polynomial width is $r$. Rank two costs two or three. To see the upper bounds fix polynomial cross blocks from the ordinary lift, padding to width $k=\max(r,3)$ with zeros. Work over the rational function field. Each new row and column has at least $k$ free dimensions after the old equations.

Choose $k-3$ rows and then $k-2$ compatible columns. Restrict each remaining row to a plane and each remaining column to a three-space. Each remaining equation is bilinear in the corresponding directions. For one remaining column make the first two row constraints dependent. Their coefficients are $La,Mb$ for two matrices of size $3\times2$. Solve $La=Mb$ nontrivially. If one vector is zero, replace it by any nonzero vector, since the opposite functional already vanishes. Choose the other column against those two rows, the last row against that column, then the first column against at most two independent constraints. Clear denominators and make each direction primitive as in the lifting criterion.
