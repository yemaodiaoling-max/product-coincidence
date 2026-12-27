# Tensor powers of the golden-ratio example and an obstruction to longer chains

[Contents](../README.md) · D032 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/tensor-powers.md)

Continuing [Paper 25](golden-ratio.md), write

$$
M_j(X)=X-\operatorname{diag}(Xe_j),\quad K_j(X)=\ker M_j(X),\quad
\kappa(X)=\min_j\dim K_j(X).
$$

**Result.** For every $d\ge1$, set $N=4^d$. Over the real numbers, there exist two commuting, symmetric, invertible, entrywise nonzero matrices of order $N$, say $A,B$, such that

$$
\boxed{
AB=A\circ B,\qquad
\dim K_j(A)=\binom{2d}{d},\qquad
K_j(AB)=0\quad(\forall j).
}
$$

Thus $\kappa(A)$ can be much larger than $\sqrt N$. At the same time, with these two matrices fixed, there is not even a nonzero matrix $C$ satisfying $(AB)C=(AB)\circ C$, let alone one giving coincidence on all consecutive segments of the three-factor chain.

| $d$ | Order $N$ | Dimension of each column kernel of the first factor | $\sqrt N$ | Dimension of each column kernel of the product |
|---:|---:|---:|---:|---:|
| 1 | 4 | 2 | 2 | 0 |
| 2 | 16 | 6 | 4 | 0 |
| 3 | 64 | 20 | 8 | 0 |
| 4 | 256 | 70 | 16 | 0 |
| 5 | 1024 | 252 | 32 | 0 |
| 10 | 1048576 | 184756 | 1024 | 0 |

## 1 An Exact Criterion for Extending a Consecutive Chain

Suppose that $A_1,\ldots,A_m$ already satisfy coincidence on every consecutive segment. Write $P_i=A_i\cdots A_m$ for the suffix products. Appending a matrix $C$ on the right preserves all the requirements if and only if

$$
\boxed{C\in \bigcap_{i=1}^m R(P_i).}
$$

Indeed, the only new nontrivial segments have products $P_i C$. Since coincidence already holds on the old segments, the requirement for each new segment is precisely $P_iC=P_i\circ C$. Column by column, this reads

$$
W_j=\bigcap_{i=1}^m K_j(P_i),\qquad Ce_j\in W_j.
$$

Thus a nonzero matrix can be appended if and only if $W_j\ne0$ for some index. An invertible, entrywise nonzero matrix can be appended if and only if both of the following conditions hold.

1. For every $I\subseteq[N]$, $\dim\sum_{j\in I}W_j\ge |I|$.
2. For every $j$ and every coordinate $a$, $W_j$ is not contained in $\{x:x_a=0\}$.

The first condition is the criterion in the theorem on independent representatives, and the second ensures that each coordinate can be nonzero. Over the real or complex numbers, the determinant times the product of all the coordinates is a nonzero polynomial, so all the nonvanishing requirements can be met simultaneously. See [Paper 26](partners.md) for details.

In particular, given $A,B$, one should examine $K_j(B)\cap K_j(AB)$. For a nondegenerate three-term chain, checking $\dim K_j(A)\ge2$ tests a necessary condition established in [Paper 24](products.md). This distinction is important for searches in higher orders.

## 2 Reducing the Column Kernels of Tensor Powers to a Single Spectral Calculation

For an entrywise nonzero matrix $X$, define

$$
T_j(X)=\operatorname{diag}(Xe_j)^{-1}X.
$$

Then $K_j(X)$ is the eigenspace of $T_j(X)$ for the eigenvalue one. Indexing the columns by multi-indices, we obtain directly

$$
T_{(i,j)}(X\otimes Y)=T_i(X)\otimes T_j(Y).
$$

Indeed, a column of a tensor product is the tensor product of two columns, and the diagonal matrix formed from that column factors in the same way. If all the $T_j(X)$ are diagonalizable and have the same spectrum, the dimension of each column kernel of the tensor power is exactly the number of ordered choices of $d$ spectral values, counted with multiplicity, whose product is one. If the sole aim is to rule out the eigenvalue one, triangularization suffices.

## 3 The Two Roles of the Golden Ratio

Let $r=(\sqrt5-1)/2$ and $q=-1/r$. Take

$$
P=\begin{pmatrix}
1&r^2&r&r\\
r^2&1&r&r\\
r&r&1&r^2\\
r&r&r^2&1
\end{pmatrix},\qquad
Q=\begin{pmatrix}
1&q&1/2&1/2\\
q&1&1/2&1/2\\
1/2&1/2&1&q\\
1/2&1/2&q&1
\end{pmatrix}.
$$

Using $r^2+r=1$ gives $PQ=QP=P\circ Q=:H$. The eigenvalues of $P$ are $1+r^2\pm2r$ and two copies of $1-r^2$. The eigenvalues of $Q$ are $2+q,q,1-q,1-q$. All these eigenvalues are nonzero. Take

$$
A=P^{\otimes d},\qquad B=Q^{\otimes d}.
$$

Both ordinary multiplication and Hadamard multiplication are compatible with this tensor decomposition, so $AB=A\circ B=H^{\otimes d}$.

### 3.1 The Eigenvalues for the First Factor Occur in Reciprocal Pairs

Interchanging the two indices within either pair and interchanging the two pairs leave $P,Q,H$ simultaneously invariant. These permutations act transitively on the four indices, so it suffices to examine the first column. Using $r^2=1-r$, we obtain

$$
\begin{aligned}
\chi_{T_1(P)}(x)&=(x-1)^2\left(x^2-3(1+r)x+1\right),\\
\ker(T_1(P)-I)&=\{(u,qu,v,u-v)^T:u,v\in\mathbb R\}.
\end{aligned}
$$

The second line can be verified by substitution. A nonzero principal minor of order two involving index one ensures that the kernel has dimension at most two. Hence $T_1(P)$ is diagonalizable, with spectrum $1,1,\alpha,\alpha^{-1}$, where $\alpha>1$. A product equals one precisely when the last two values occur equally often. Therefore

$$
\dim K_j(A)=[z^0]\,(2+z+z^{-1})^d
=[z^d]\,(1+z)^{2d}
=\binom{2d}{d}.
$$

### 3.2 All the Eigenvalues for the Product Lie off the Unit Circle

The spectrum in question is that of $T_1(H)$. Direct calculation gives

$$
\chi_{T_1(H)}(x)=(x-3-\sqrt5)\big[x^3-rx^2+(r-2)x-2\big].
$$

Denote the cubic factor by $f$. We have $f(1)=-3,\ f(2)=2-2r>0$, so by Descartes’ rule of signs there is exactly one positive real root $\rho\in(1,2)$. For $0\le x\le1$,

$$
f(-x)=-x^3-rx^2+(2-r)x-2<0.
$$

For $x\ge1$, we have $x^3+rx^2\ge(1+r)x>(2-r)x$, so again $f(-x)<0$. Hence the remaining two roots are complex conjugates of modulus $\sqrt{2/\rho}>1$. Including $3+\sqrt5$, all four eigenvalues have modulus strictly greater than one.

The eigenvalues of any tensor power are products of these numbers and therefore still have modulus greater than one. Thus $T_j(AB)$ does not have the eigenvalue one, and $R(AB)=0$. This proves the theorem.

## 4 Scope of the Tensor-Power Construction

[Paper 24](products.md) proves that a nondegenerate consecutive chain of length $m$ satisfies $m-1\le\kappa(A_1)$. Thus an upper bound on the column kernel dimensions yields an upper bound on the chain length. The converse requires a separate argument.

Here we obtain

$$
\frac{\kappa(A)}{\sqrt N}=
\frac{\binom{2d}{d}}{2^d}\ge\frac{2^d}{2d+1}\longrightarrow\infty.
$$

More precisely, $\kappa(A)\sim N/\sqrt{\pi d}$. Thus even the existence of an invertible, entrywise nonzero partner does not guarantee $\max_j\operatorname{rank}M_j(A)\ge N-O(\sqrt N)$. Simply adding the codimensions of the individual rank-drop conditions overlooks these families in which the ranks drop simultaneously.

What has been disproved is the simultaneous upper bound on the column kernel dimensions. For the specified $A,B$, we have proved that no third matrix can be appended. We have not ruled out appending a third matrix after choosing a different partner $B$ for the same $A$, nor have we determined whether the actual maximum $m_{\max}(N)$ is always two or is $O(\sqrt N)$. The most useful search criterion is the intersection of the column kernels of all the suffix products described in Section 1.

The [exact verification script](../../checks/rank_spectrum.py) checks the characteristic polynomials of the two normalized matrices over $\mathbb Q(\sqrt5)$. It also computes the kernels for one column of each of the first three tensor powers directly modulo $101$, using the representation in which $\sqrt5=45$, and obtains $2,6,20$ and $0,0,0$. The modular computation serves only as an independent check.
