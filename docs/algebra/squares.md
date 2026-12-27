# The square criterion and the classification of partner multiplications

[Contents](../README.md) · D027 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/squares.md)

Over an arbitrary field, fix any matrix of order $n$, denoted by $A$. Write

$$
R=\{X:AX=A\circ X\},\qquad
a_j=Ae_j,\qquad K_j=\ker(A-\operatorname{diag}(a_j)).
$$

$X$ belongs to $R$ if and only if, for each column index $j$, the corresponding column belongs to $K_j$. When $R=0$, the closure result of Section 1 still holds, but there is no nonzero multiplication to study. For a criterion distinguishing this case, see [26](partners.md).

## 1 Closure under squaring and closure under multiplication are equivalent

**Theorem 1.** For any given $A,H$, the following conditions are equivalent.

1. For every partner $X$, the matrix $XHX$ is also a partner.
2. For any two partners $X,Y$, the matrix $XHY$ is also a partner.
3. Every partner $X$ with at most two nonzero columns passes the test that $XHX$ be a partner.
4. If some $y\in K_j$ satisfies $(Hy)_i\ne0$, then $K_i\subseteq K_j$.

$H$ need not be invertible or be the inverse of a partner. The choice $H=I$ recovers ordinary matrix multiplication.

**Proof.** Clearly, 2 implies 1, and 1 implies 3. Assume 3. Take $i\ne j$ and $x\in K_i,y\in K_j$. Form a partner $Z$ whose columns $i,j$ are $x,y$, respectively, and whose remaining columns are zero. Then

$$
(ZHZ)e_j=(Hy)_i x+(Hy)_j y.
$$

Both the left-hand side and the second term belong to $K_j$. Whenever $(Hy)_i\ne0$, it follows that $x\in K_j$. Since $x$ was arbitrary, we obtain $K_i\subseteq K_j$. The case $i=j$ requires no proof.

Conversely, by 4, in the expansion

$$
(XHY)e_j=\sum_i (Hy_j)_i\,x_i
$$

every nonzero summand already belongs to $K_j$. Their sum therefore belongs to the same space, proving 2. This completes the proof.

**Why this is substantive.** For a general linear space, closure under squaring immediately implies only that $XY+YX$ also belongs to the space. For instance, the square of a symmetric matrix is symmetric, but the product of two symmetric matrices need not be symmetric. Here we can separate $XY$ and $YX$ because the columns of a partner can be isolated independently. The same mechanism applies to any matrix space defined by prescribing a subspace independently for each column.

### A stronger equivalent formulation

Let $U(X)=\{(i,j):x_{ij}\ne0\}$. For a family of matrices, take the union of these sets. Define

$$
\mathcal P=\{T:XT\in R\text{ for each }X\in R\}.
$$

Testing one column at a time gives

$$
\boxed{T\in\mathcal P\iff t_{ij}\ne0\ \Longrightarrow\ K_i\subseteq K_j.}
$$

In particular, $\mathcal P$ is always a unital algebra. The four conditions of Theorem 1 are also equivalent to $HR\subseteq\mathcal P$. Under these conditions, whenever the nonzero positions of $T$ lie among the allowed positions of $HR$, the matrix $XT$ is a partner for every partner $X$, regardless of the entries assigned to those positions. For fixed $A$, all matrices $H$ satisfying Theorem 1 can also be found by solving a system of linear equations. Row $i$ must vanish identically on $\sum_{j:K_i\not\subseteq K_j} K_j$.

## 2 A criterion specific to the original equation compares only two entries in the same row

Mark every position at which some matrix in $R$ has a nonzero entry, and denote the resulting set by $S$. Then

$$
\boxed{
K_i\subseteq K_j\iff
a_{pi}=a_{pj}\quad\text{for each }(p,i)\in S.
}
$$

Indeed, $x\in K_i$ implies $Ax=a_i\circ x$, so the condition $x\in K_j$ is precisely the requirement that $(a_i-a_j)\circ x=0$.

**Theorem 2.** For any $A$, the following four statements are equivalent.

- The square of every partner is a partner.
- The ordinary product of any two partners is a partner.
- Right multiplication of any partner $X$ by any matrix supported on $S$ yields another partner.
- For every pair of allowed positions $(p,i),(i,j)\in S$, we have $a_{pi}=a_{pj}$.

This follows immediately from Theorem 1 with $H=I$ and the boxed equivalence above. It characterizes closure under ordinary multiplication in the original problem without requiring the choice of a reference partner. The set $S$ consists of the positions available across all partners, not the nonzero positions of $A$ itself. In practice, it suffices to compute a basis of each $K_j$ separately and take the union of the nonzero positions of the basis vectors for each column.

**A short certificate of failure.** If the last condition fails, choose $x\in K_i,y\in K_j$ such that $x_p y_i\ne0$ and retain only these two columns to form $Z$. A direct calculation gives

$$
(AZ^2-A\circ Z^2)_{pj}=(a_{pi}-a_{pj})x_p y_i\ne0 .
$$

The square of a matrix with only one nonzero column is always a scalar multiple of the matrix itself. Thus two is the smallest possible number of nonzero columns in a counterexample.

**Example.** Take $A=\begin{pmatrix}1&0\\1&2\end{pmatrix}$ and $Z=\begin{pmatrix}-1&0\\1&1\end{pmatrix}$. We have $AZ=A\circ Z$, but $Z^2=I$ and $AI\ne A\circ I$. The entry in position $(2,1)$ witnesses the failure.

### Two immediate corollaries

1. $R$ is closed under squaring and contains an invertible matrix if and only if $A$ is diagonal. If there is an invertible partner $B$, closure implies that $B,B^2,\ldots$ are all partners. By the Cayley–Hamilton theorem, $I$ is a linear combination of these positive powers, so $A= A\circ I$. Conversely, for diagonal $A$, a partner can have a nonzero entry only in the diagonal position of each row for which $a_{ii}\ne0$, while the remaining rows are arbitrary. The partner space clearly contains $I$ and is closed under multiplication.
2. If a partner with no zero entries exists, then $R$ is closed under squaring if and only if all columns of $A$ are identical, since $S$ is then the entire set of positions. In particular, if an invertible partner with no zero entries exists and $n\ge2$, then closure under ordinary multiplication holds if and only if $A=0$.

This explains why [24](products.md) inserts the additional factor $B^{-1}$. If $A\ne0$ and both nondegeneracy conditions hold, ordinary multiplication necessarily takes some products outside the partner space. This means that at least one pair has a product outside the space, not that every pair does.

## 3 When do the partners admit a commutative unital multiplication?

We consider only $R\ne0$ and restrict attention to multiplications of the form $X*Y=XHY$. Associativity is automatic. The parameter $H$ may be chosen from the full matrix space. The identity element $B$ must belong to $R$. We assume neither matrix invertible in advance.

Write $J=\{j:K_j\ne0\}$, $m=|J|$, $d=\sum_j\dim K_j$, and $r=\max_{X\in R}\operatorname{rank}X$.

**Theorem 3.** The following conditions are equivalent.

1. There exists $H$ such that $R$ is closed under $XHY$ and the resulting multiplication is commutative and has a two-sided identity.
2. $r=d$, meaning that some partner has rank equal to the dimension of the entire partner space.
3. All nonzero $K_j$ are one-dimensional, and choosing one nonzero vector from each of these lines yields a linearly independent family.
4. $d=m$, and the zero matrix is the only matrix in $R$ whose row sums all vanish.

**Proof.** Assume 1 and let $B$ be the identity. Since $BE_{jj}\in R$, commutativity and the identity property give

$$
XE_{jj}=XH(BE_{jj})=(BE_{jj})HX.
$$

Every column on the right-hand side lies in the span of $b_j$. Thus every nonzero $K_j$ is spanned by $b_j$. Now substitute $X=BE_{jj}$ into $XHB=X$ to obtain $e_j^T HB=e_j^T$ for $j\in J$. Hence these $b_j$ are linearly independent, proving 3.

Conversely, choose $B$ as in 3, filling the inactive columns with zeros. Choose a linear transformation $H$ such that $Hb_j=e_j$ for $j\in J$. It can even be extended to an invertible transformation. Every partner can be written as $BD$ with a diagonal right factor, and

$$
(BD)H(BE)=BDE.
$$

Thus the multiplication is commutative and closed, with identity $B$. Conditions 2 and 3 are equivalent because $r\le m\le d$. In condition 4, the equality $d=m$ gives one-dimensionality, while the row-sum test gives independence. This completes the proof.

In terms of column coefficients, this multiplication is simply coordinatewise multiplication of $m$ scalars. If $m=n$, the identity $B$ must be invertible, and $H$ can only be $B^{-1}$. If $m<n$, every partner may be singular even though such a multiplication exists.

**Example.** Over the real numbers, take

$$
A=\begin{pmatrix}3&1&1\\1&3&1\\1&1&1\end{pmatrix},\qquad
B=\begin{pmatrix}1&-1&0\\-1&1&0\\1&1&0\end{pmatrix},\qquad
H=\frac12\begin{pmatrix}1&0&1\\-1&0&1\\0&0&0\end{pmatrix}.
$$

The kernels corresponding to the first two columns are spanned by $b_1,b_2$, respectively, and the third kernel is zero. Thus the partners are precisely the matrices $X(s,t)=B\operatorname{diag}(s,t,0)$, whose third column must vanish. Direct calculation gives $HB=\operatorname{diag}(1,1,0)$, whence

$$
X(s,t)H X(u,v)=X(su,tv).
$$

No partner is invertible, and $H$ is not invertible either, but $B=X(1,1)$ is the identity for this multiplication.

## 4 A complete criterion without commutativity

Continue to assume $R\ne0$. For each distinct nonzero column space $V$ that occurs, write

$$
c(V)=\#\{j:K_j=V\},\qquad
V_-=\sum_{i:K_i\subsetneq V}K_i,\qquad U=\sum_j K_j.
$$

**Theorem 4.** There exists $H$ such that $XHY$ defines a closed multiplication on $R$ with a two-sided identity if and only if

$$
\boxed{\dim U=m,\qquad \dim V-\dim V_-=c(V)\quad(\forall V).}
$$

**Necessity.** Let $B$ be the identity. Applying $XHB=X$ to partners whose only nonzero column is column $i$ gives $e_i^T HB=e_i^T$ for $i\in J$. Hence the $b_i$ are linearly independent. By $BHX=X$, the transformation $BH$ acts as the identity on $U$, so $U$ is precisely the span of these columns. For $y\in K_j$, use the expansion $y=BHy$. Theorem 1 shows that $(Hy)_i\ne0$ implies $K_i\subseteq K_j$. Therefore

$$
K_j=\operatorname{span}\{b_i:i\in J,\ K_i\subseteq K_j\}.
$$

Subtracting the contributions of the strictly smaller spaces level by level gives the dimension conditions.

**Sufficiency.** Process the distinct spaces $V$ in order of increasing dimension. In $V$, choose $c(V)$ vectors that extend a basis of $V_-$ to a basis of $V$, and place the new vectors in the respective columns for which $K_i=V$. For each $V$, the vectors placed at the various levels within it span $V$. Altogether, we have chosen $m$ vectors spanning the $m$-dimensional space $U$, so they are linearly independent. The resulting $B$ satisfies the expansion displayed after the boxed criterion. Set $Hb_i=e_i$ for $i\in J$ and extend arbitrarily beyond $U$. Then $BH$ fixes $U$ pointwise, while $HB$ acts as the identity on the active coordinates and vanishes on the remaining coordinates. Hence $B$ is the identity element. The basis chosen in defining $H$ ensures that the coordinates of $y\in K_j$ can be nonzero only at indices for which $K_i\subseteq K_j$. Closure follows from Theorem 1. This completes the proof.

**Example.** The partners of $A=\operatorname{diag}(1,0)$ are precisely all lower triangular matrices. The choice $H=I$ works, with identity $I$. Here $r=2,d=3$, so no choice of $H$ can yield a commutative multiplication while retaining an identity.

## 5 Verification

The accompanying program checks/partners.py enumerated 256 and 262144 pairs $(A,H)$ over the field with two elements for matrices of orders two and three, respectively. For each pair, it checked closure under squaring, closure under multiplication, the column-space inclusion criterion, and the two-column counterexamples. It also checked the maximum rank by exhaustive enumeration of column vectors and independently searched for two-sided identities for the multiplication, thereby checking Sections 3 and 4. The following table counts matrices $A$. The last two columns require $R\ne0$ and separately determine whether a suitable $H$ exists.

| Order | All $A$ | A nonzero partner exists | An invertible partner exists | Invertible partners exist and differ only by column scaling | A unital multiplication can be chosen | A commutative unital multiplication can be chosen |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 12 | 8 | 5 | 8 | 5 |
| 3 | 512 | 496 | 68 | 16 | 206 | 175 |

Finite verification is no substitute for proof. These counts apply only to the field with two elements and cannot be used to estimate probabilities over the real numbers. This paper makes no determination of priority.

## The range of the multiplication parameter

The fixed matrix $H$ may be chosen from the entire matrix space. Requiring it to be a partner as well changes the existence statements. See [The rank–dimension equality and counterexamples](square-scope.md).
