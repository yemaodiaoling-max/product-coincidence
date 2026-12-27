# Two-sided linear completion and its maximum dimension

[Contents](../README.md) · D042 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/linear-sections.md)

Let $\Delta(A,B)=AB-A\circ B$ and work over the real or complex numbers. Write $A_0,B_0$ for the known data and $X,Y$ for the unknown parts. We always have

$$
\Delta(A_0+X,B_0+Y)
=\Delta(A_0,B_0)+\Delta(X,B_0)+\Delta(A_0,Y)+\Delta(X,Y).
\tag{1}
$$

The same identity serves two purposes. The first is to leave entries blank in both matrices in such a way that a single round of linear elimination yields all solutions. The second is to identify genuine linear subspaces of $\Gamma_0$.

## 1 How to distribute the unknowns

Suppose that $X\in U,\ Y\in V$ can be chosen independently, where $U,V$ are linear spaces. The original equation is affine-linear in these parameters if and only if

$$
\boxed{\quad \Delta(U,V)=0.\quad}
$$

In other words, every $X\in U$ forms a coincidence pair with every $Y\in V$. It suffices to check all pairs of basis vectors, one from each basis. For necessity, scale both entries of $(X,Y)$ by $t$ and compare the coefficients of $t^2$.

If this criterion holds, the remaining equation is

$$
\Delta(X,B_0)+\Delta(A_0,Y)=-\Delta(A_0,B_0).
$$

The augmented matrix determines consistency and the general solution. If consistent, the system has as many degrees of freedom as the number of unknowns minus the rank of the coefficient matrix. Precisely when $\Delta(A_0,B_0)=0$, the solution set is an affine subspace through the original solution. Taking $U=0$ recovers the original problem with $A$ fixed. Taking $U=V=$ the space of diagonal matrices gives the [two-sided diagonal completion of Paper 38](../completion/two-columns.md).

### A criterion for arbitrary patterns of blanks

If the unknowns are independent blank entries, we have

$$
\Delta(E_{ik},E_{\ell j})
=\left(\mathbf1_{k=\ell}-\mathbf1_{i=\ell,\ k=j}\right)E_{ij}.
$$

Thus we need only exclude two types of conflict.

- Column $k$ of $A$ and row $k$ of $B$ each contain a blank, and the two blanks are not both at $(k,k)$.
- Both matrices have a blank in the same off-diagonal position.

The same diagonal position may be left blank in both matrices because the contributions from the two products cancel exactly. The criterion is entirely independent of the values of the known entries.

**A symmetric choice.** Partition the indices into two sets $I,J$. In $X$, leave blanks only in the columns indexed by $I$, and in $Y$ only in the rows indexed by $J$. Assign each cell of the overlap rectangle $J\times I$ to one side or the other. Then $XY=X\circ Y=0$, and the two matrices together have $n^2-|I||J|$ independent blanks. If $n$ is even, the two sets have equal size, and the overlap rectangle can be divided equally, each matrix can have $3n^2/8$ blanks.

One explicit arrangement in order four is given below. Asterisks denote unknown entries and dots denote known entries.

$$
A=\begin{pmatrix}
 *&*&\cdot&\cdot\\ *&*&\cdot&\cdot\\
 *&\cdot&\cdot&\cdot\\ \cdot&*&\cdot&\cdot
\end{pmatrix},\qquad
B=\begin{pmatrix}
 \cdot&\cdot&\cdot&\cdot\\ \cdot&\cdot&\cdot&\cdot\\
 \cdot&*&*&*\\ *&\cdot&*&*
\end{pmatrix}.
$$

We may also temporarily treat some blanks as external parameters, first making the remaining blanks conflict-free and then performing linear elimination. If a small number of external parameters ultimately require root-finding, all nonlinear computations are confined to those parameters. This method allows both matrices to contribute known information. The linearization criterion itself guarantees neither consistency nor uniqueness.

## 2 How many linear unknowns can be retained?

**Theorem.** For $n\ge2$, if $U,V\le M_n$ are both nonzero and $\Delta(U,V)=0$, then

$$
\boxed{\dim U+\dim V\le n^2-n+2.} \tag{2}
$$

The bound is attained. Leave only $a_{11}$ blank in the first matrix and allow every entry of $B$ to be unknown except the off-diagonal entries in the first row. Thus

$$
U=\langle E_{11}\rangle,\qquad V=\{Y:y_{1j}=0\ (j\ne1)\}.
$$

In this case $E_{11}Y=E_{11}\circ Y=y_{11}E_{11}$. Applying the flip gives the reverse construction.

| Order | Maximum number of parameters with unknowns on only one side | Maximum number of parameters with unknowns on both sides | Difference |
|---|---:|---:|---:|
| 1 | 1 | 2 | $-1$ |
| 2 | 4 | 4 | 0 |
| 3 | 9 | 8 | 1 |
| 4 | 16 | 14 | 2 |
| $n\ge2$ | $n^2$ | $n^2-n+2$ | $n-2$ |

In order one, $\Delta$ vanishes identically. In order two, all four parameters can indeed be retained even when both sides have unknowns. Thus differences between small orders already arise in the most basic problem concerning linear subspaces. The table counts input parameters. After solving the linear equations, one must still subtract the rank of the coefficient matrix.

### Proof

For $X$, write row $i$ as $x^T$. As the matrix ranges over $U$, the possible column vectors $x$ form a space $U_i$. Similarly, let $V_j$ be the projection of $V$ onto column $j$. Write

$$
a_i=\dim U_i,\quad b_j=\dim V_j,\quad a=\max a_i,\quad b=\max b_j.
$$

Entry $(i,j)$ involves only these two vectors, so

$$
\dim U+\dim V\le\sum_i (a_i+b_i),\qquad
H_{ij} V_j\subseteq W_i=U_i^\perp,\quad H_{ij}=I-e_j e_i^T .
$$

Over the complex numbers, $\perp$ refers to the bilinear pairing $x^Ty$. For $i\ne j$, the matrix $H_{ij}$ is invertible, whereas $H_{ii}$ has a one-dimensional kernel. Hence

$$
a_i+b_j\le n+\mathbf1_{i=j}.
$$

If $a+b\le n-1$, the desired bound already follows. If $a+b=n+1$, the two maxima can only be attained at a single common index. At every other index, each side falls short of its maximum by at least one dimension, so the sum is at most $(n+1)+(n-1)^2=n^2-n+2$.

It remains to consider $a+b=n$. Let $S=\{i:a_i=a,\ b_i=b\}$ and $s=|S|$. Each $i\notin S$ incurs a loss of at least one dimension. If $s\le2$, this suffices. Henceforth assume $s\ge3$.

**Indices at which both maxima are attained.** For $i,j\in S,\ i\ne j$, dimension considerations force $H_{ij}V_j=W_i$. Set $P_i=I-e_ie_i^T$. Then

$$
P_jW_i=P_jV_j\subseteq W_j,\qquad P_iP_j W_i\subseteq W_i.
$$

Since $I-P_iP_j=E_{ii}+E_{jj}$, every such sum leaves $W_i$ invariant. Multiplying the sums corresponding to two distinct indices other than $i$ gives $E_{ii}$. Subtraction then gives the remaining $E_{jj}$. Thus $W_i$ contains the corresponding coordinate axis whenever a coordinate indexed by $S$ takes a nonzero value on that space.

If some $W_i$ contains $e_k,\ k\in S$, then $P_jW_i\subseteq W_j$ implies that for every $j\in S\setminus\{k\}$, the space $W_j$ contains $e_k$. For $\ell\in S\setminus\{k\}$, choose $j$ distinct from both $\ell,k$ to obtain

$$
H_{k\ell}H_{j\ell}^{-1}e_k=e_k-e_\ell\in W_k .
$$

By the coordinate projections of the preceding paragraph, $W_k$ contains $E_S=\langle e_i:i\in S\rangle$. Since every off-diagonal $H_{ij}$ with both indices in $S$ and its inverse preserve any subspace containing $E_S$, the identity $W_j=H_{j\ell}H_{k\ell}^{-1}W_k$ shows that all the $W_j$ are equal and that the $V_j$ are equal to this same space.

If all the $W_i$ vanish in the coordinates indexed by $S$, the same transition map acts as the identity on these spaces, so they are again all equal. In this case $U_i$ contains $E_S$. Interchanging the two sides and transposing both reduces this case to the preceding one.

**The cost of the remaining indices.** We may therefore assume that for every $h\in S$, we have $V_h=V_*\supseteq E_S$ and $U_h=U_*=V_*^\perp$, of dimensions $b,a$, respectively. Since $a>0$, there is some $r\notin S$ such that $x_r$ does not vanish identically on $U_*$. For any $y\in V_r$,

$$
x^Ty=x_r y_h\quad(\forall x\in U_*,\ h\in S).
$$

Thus all the $y_h$ must equal a common value $t$, and $y-te_r\in V_*$. Since $V_*$ contains $E_S$, requiring a vector in $V_*$ to have the same arbitrary value in all coordinates indexed by $S$ costs exactly $s-1$ dimensions. The map $y\mapsto y-te_r$ is injective here, since any coordinate indexed by $h\in S$ recovers $t$. Hence $b_r\le b-s+1$.

The total loss is at least $(s-1)+(n-s-1)=n-2$ dimensions, completing the proof. $\square$

## 3 The bound is unchanged when the two sides share parameters

More generally, let $L\le M_n\oplus M_n$ be such that every $(X,Y)\in L$ satisfies $\Delta(X,Y)=0$. We do not require $L$ to be a direct product of two subspaces. Provided that both projections are nonzero, we still have

$$
\boxed{\dim L\le n^2-n+2\quad(n\ge2).}
$$

By (1), this is also precisely the maximum dimension for which the original residual remains affine-linear in the parameters when arbitrary linear relations between the unknowns on the two sides are allowed.

**Proof.** Write $U=\pi_1L$ and $V=\{Y:(0,Y)\in L\}$. Then $\dim L=\dim U+\dim V$. If $V\ne0$, subtracting the equations for $(X,Y_0)$ and $(X,Y_0+Y)$ gives $\Delta(U,V)=0$, and the conclusion follows from Section 2.

If $V=0$, then $L$ is the graph of a linear map $f:U\to M_n$, where $f$ is not identically zero. Choose $j$ so that column $j$ of $f(X)$ is not identically zero. For general $X\in U$, the matrix $M_j(X)=X-\operatorname{diag}(Xe_j)$ is singular. The polynomial identity principle then implies that it is singular for every $X\in U$. On the ambient matrix space, the kernel of $X\mapsto M_j(X)$ is precisely $\langle E_{jj}\rangle$. By the elementary lemma below,

$$
\dim L=\dim U\le n(n-1)+1<n^2-n+2 .
$$

**Lemma.** This is a special case of [Flanders’ bounded-rank theorem](https://doi.org/10.1112/jlms/s1-37.1.10). We give a direct proof. Over the real or complex numbers, a linear space $W$ consisting entirely of singular square matrices has dimension at most $n(n-1)$.

Let $r<n$ be the maximum rank. If $r=0$, the result is immediate. After invertible left and right transformations, we may assume $D=\operatorname{diag}(I_r,0)\in W$. Write $Z=\begin{pmatrix}A&B\\C&E\end{pmatrix}\in W$ and perform block elimination on $D+tZ$. Since the rank is at most $r$, we have

$$
tE-t^2 C(I_r+tA)^{-1}B=0
$$

for all sufficiently small $t$. Comparing coefficients gives $E=0,\ CB=0$. Thus on the image space of pairs $(B,C)$, we have $\operatorname{tr}(CB)=0$. By polarization, this space is contained in its own orthogonal complement with respect to the nondegenerate pairing $\operatorname{tr}(CB'+C'B)$, so it has dimension at most $r(n-r)$. Adding the contribution of $A$, which has dimension at most $r^2$, gives $\dim W\le nr$. $\square$

Consequently, for $n\ge3$, the only linear subspaces of maximum dimension in $\Gamma_0$ are $M_n\times0$ and $0\times M_n$. In order two, there are also mixed subspaces of the same dimension. The dimension bound here applies only to entire linear subspaces. In order two, for instance, the nonlinear components of dimension five exceed the linear bound of four. See [D114, Section 9](../core/classification.md).
