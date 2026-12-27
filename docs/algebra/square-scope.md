# Scope of the square criterion and the rank–dimension equality

[Contents](../README.md) · D028 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/square-scope.md)

Throughout, we work over a field $F$. The coincidence equation gives

$$
R(A)=\{X:AX=A\circ X\},\quad M_j=A-\operatorname{diag}(Ae_j),\quad K_j=\ker M_j.
$$

First, replace the $K_j\le F^n$ by arbitrary subspaces and write

$$
\mathcal S=\bigoplus_{j=1}^n K_j e_j^T,\quad
J=\{j:K_j\ne0\},\quad m=|J|,\quad
r=\max_{X\in\mathcal S}\operatorname{rank}X,\quad d=\dim\mathcal S .
$$

This direct sum is taken in the matrix space. Different $K_j$ may intersect in $F^n$ or even coincide. Unless otherwise specified, $H$ is a single fixed ambient matrix that may be singular and **need not belong to** $\mathcal S$. When we say that a multiplication has an identity, we require $\mathcal S\ne0$ and an identity $B\in\mathcal S$.

## 1 What does the square criterion actually use?

### 1.1 Two columns suffice even in characteristic two

Write $Q_H(X)=XHX$. The following conditions are equivalent.

$$
\begin{aligned}
&\forall X,Y\in\mathcal S,\quad XHY\in\mathcal S \\
\iff{}&\forall X\in\mathcal S,\quad Q_H(X)\in\mathcal S\\
\iff{}&\text{the test holds for every }X\text{ with at most two nonzero columns}\\
\iff{}&e_i^THK_j\ne0\ \Longrightarrow\ K_i\subseteq K_j\qquad(\forall i,j).
\end{aligned}
$$

**Proof.** The first two forward implications are immediate. For $i\ne j$, take $x\in K_i,y\in K_j$ and set $Z=xe_i^T+ye_j^T$. Then

$$
Q_H(Z)e_j=(e_i^THy)x+(e_j^THy)y.
$$

Both the left-hand side and the second term belong to $K_j$. If the first coefficient is nonzero, it follows that every $x\in K_i$ belongs to $K_j$. Conversely, every summand in $(XHY)e_j=\sum_i(e_i^THy_j)x_i$ belongs to $K_j$. This completes the proof.

We have not divided $XHY+YHX$ by two. The mixed terms occur in different columns and can therefore be separated. Once a basis of each $K_i$ has been fixed, it suffices to test the sum of each pair of basis vectors from distinct columns, requiring at most $\sum_{i<j}\dim K_i\dim K_j$ tests. The square of a matrix supported in a single column is always a scalar multiple of the matrix itself and cannot witness failure.

The matrices that preserve $\mathcal S$ under right multiplication are precisely

$$
\mathcal P=\{T:t_{ij}=0\text{ if }K_i\not\subseteq K_j\}.
$$

Necessity follows by testing $xe_i^T$ alone, and sufficiency follows by summing column by column. Since inclusion is reflexive and transitive, $\mathcal P$ is a unital structural matrix algebra. All admissible $H$ form a linear space of dimension exactly

$$
\sum_{i=1}^n\left(n-\dim\sum_{j:K_i\not\subseteq K_j} K_j\right).
$$

Indeed, row $i$ need only annihilate the subspace in parentheses, and the conditions on different rows are independent. This verifies Theorem 1 of Chapter 27 and its criterion for right multiplication.

### 1.2 What step in the square criterion goes beyond ordinary polarization?

It is still insufficient merely to require that the space be spanned by rank-one matrices. Over any field, the space of symmetric matrices of order two is spanned by $E_{11},E_{22},\mathbf1\mathbf1^T$. Take $H=I$. Every square is symmetric, whereas $E_{11}\mathbf1\mathbf1^T$ is not symmetric. This also gives a counterexample of the smallest possible order.

The sufficient condition can be broadened further. Suppose that a matrix space is spanned by rank-one matrices and can be characterized exactly by a family of scalar equations $f^TXg=0$. Then it too satisfies the square criterion. For rank-one generators $U=uv^T,V=st^T$, if $f^TUHVg\ne0$ for one of the equations, then necessarily $f^Tu\ne0,t^Tg\ne0$. From $f^TUg=f^TVg=0$ we obtain $v^Tg=f^Ts=0$. Hence $f^TVHUg=0$, contradicting the fact that $Q_H(U+V)-Q_H(U)-Q_H(V)$ satisfies that equation. Bilinearity then extends the result from the generators to the entire space.

For columnwise constraints, we may take $g=e_j$ and let $f$ range over the linear functionals annihilating $K_j$. This proof even dispenses with fixed column coordinates. The symmetric matrix space in the preceding counterexample cannot be characterized by equations of this kind, since the coefficient matrix of its sole defining equation $x_{12}-x_{21}=0$ has rank two.

### 1.3 The structure underlying the coefficient equality criterion

Let $P,Q$ be two unrelated matrices and set $q_j=Qe_j$. Consider instead

$$
PX=Q\circ X,\qquad K_j=\ker(P-\operatorname{diag}q_j).
$$

Let $S$ be the union of the positions at which elements of the solution space can have nonzero entries. For $x\in K_i$, we have

$$
(P-\operatorname{diag}q_j)x=(q_i-q_j)\circ x .
$$

Thus $K_i\subseteq K_j$ if and only if, for every $(p,i)\in S$, we have $q_{pi}=q_{pj}$. Setting $H=I$ gives

$$
\boxed{\quad\text{closure under multiplication}\iff
 (p,i),(i,j)\in S\ \Longrightarrow\ q_{pi}=q_{pj}.\quad}
$$

If the criterion fails, choose $x\in K_i,y\in K_j$ such that $x_py_i\ne0$. Since $i\ne j$, the matrix $Z=xe_i^T+ye_j^T$ formed from these two columns satisfies

$$
(PZ^2-Q\circ Z^2)_{pj}=(q_{pi}-q_{pj})x_p y_i\ne0.
$$

The argument relies on the fact that the kernels arise from a common left multiplication operator minus different diagonal matrices. The matrix $P$ on the left cancels upon subtraction. **Only when we interpret $q_{pi},q_{pj}$ as entries of $A$ do we need to set $P=Q=A$.** Even after establishing this equivalence, we must still determine $S$. It cannot be replaced by the set of nonzero positions of $A$.

The counterexample illustrating Theorem 2 of Chapter 27, with $A=\left(\begin{smallmatrix}1&0\\1&2\end{smallmatrix}\right)$ and $Z=\left(\begin{smallmatrix}-1&0\\1&1\end{smallmatrix}\right)$, satisfies $AZ=A\circ Z$, $Z^2=I$, and $(AI-A\circ I)_{21}=1$, even in characteristic two.

**Both corollaries hold.** If an invertible solution exists and the solution space is closed under ordinary squaring, closure under multiplication and the Cayley–Hamilton theorem give $I\in R(A)$, so $A$ is diagonal. The converse follows by substitution row by row. If $S$ is the entire set of positions, closure under ordinary squaring is equivalent to all columns of $A$ being identical. When both conditions hold, the assumption $n\ge2$ is needed to conclude that $A=0$. In order one, every $A$ satisfies $R(A)=F$. For general $P,Q$, the fact that $I$ is a solution gives only $P=\operatorname{diag}(q_{11},\ldots,q_{nn})$ and does not force $Q$ to be diagonal.

## 2 The meaning of $r=d$

### 2.1 The version with independently isolable columns

$$
d-r=\underbrace{\sum_{j\in J}(\dim K_j-1)}_{d-m}
     +\underbrace{\max_{I\subseteq J}
       \left(|I|-\dim\sum_{j\in I}K_j\right)}_{m-r}.
$$

The first term counts the contributions column by column, and the second follows from [Rado’s theorem on independent representatives](https://doi.org/10.1093/qmath/os-13.1.83). Let $h$ be the maximum deficiency on the right. Add to each basis of $K_j$ the same $h$ vectors forming a basis of an auxiliary direct summand. Every nonempty index set $I$ now has rank at least $|I|$. Rado’s theorem gives $m$ independent representatives, at most $h$ of them auxiliary. Thus rank $m-h$ is attainable. Conversely, count the representatives inside and outside an index set $I$ attaining the maximum deficiency to obtain the matching upper bound. The maximum-rank formula is entirely unnecessary if we wish only to determine when equality holds. From $r\le m\le d$ we obtain

$$
r=d\iff
\text{each nonzero }K_j\text{ is a line, and these lines form a direct sum.}
$$

The lines are counted by index. If two columns give the same nonzero line, equality fails. The meaning of the row-sum condition is equally clear. The map $X\mapsto X\mathbf1$ is precisely the summation map $\bigoplus_j K_j\to F^n$. Injectivity is equivalent to the sum of the column spaces being direct, but **injectivity alone does not guarantee one-dimensionality**. Take $A=\operatorname{diag}(1,\mathbf1_2\mathbf1_2^T)$. Then $K_1=\langle e_1,e_2-e_3\rangle$ and $K_2=K_3=0$. The row-sum map is injective, yet $r=1<d=2$. Thus retaining $d=m$ in condition 4 of Theorem 3 of Chapter 27 is indeed necessary. In Theorem 1 of Chapter 26, by contrast, we have $m=n$, so injectivity automatically gives $n=m\le d\le n$.

### 2.2 A more general equivalence theorem

**Proposition.** Let $\mathcal T\subseteq M_n(F)$ be any nonzero linear space of matrices spanned by rank-one matrices. Denote its maximum rank by $r$ and its dimension by $d$. The following three conditions are equivalent.

1. $r=d$。
2. Independent invertible row and column transformations reduce the space to $\{\operatorname{diag}(t_1,\ldots,t_d,0,\ldots,0)\}$.
3. There exists a fixed $H\in M_n(F)$ such that $XHY$ defines a closed, commutative multiplication on $\mathcal T$ with a two-sided identity.

**Proof.** Choose a rank-one basis $L_i=u_iv_i^T$ and set $U=[u_1,\ldots,u_d]$ and $V=[v_1,\ldots,v_d]$. Every element can be written as

$$
X=U\operatorname{diag}(t_1,\ldots,t_d)V^T.
$$

If rank $d$ is attained by some $X$, then $U,V$ both have full column rank. Independent changes of basis on the two sides give 2. Conversely, if each of the two families of vectors is linearly independent, setting all $t_i=1$ gives rank $d$. Now choose $H$ satisfying $V^THU=I_d$. Such a matrix can be constructed by extending bases, and we can even choose an invertible $H$. The relation

$$
L_iHL_j=\delta_{ij}L_i
$$

gives a commutative multiplication with identity $\sum_iL_i$.

Finally, assume 3. If $i\ne j$, then $L_iHL_j=L_jHL_i$. If this matrix were nonzero, its column space would coincide with each of the spaces $Fu_i,Fu_j$ and its row space with each of the spaces $Fv_i^T,Fv_j^T$, making the two basis elements proportional. Thus all products with distinct indices vanish. Write the identity as $B=\sum_i b_i L_i$. From $L_iHB=L_i$ we obtain

$$
b_i v_i^THu_i=1,\qquad v_i^THu_j=0\quad(i\ne j).
$$

Thus $V^THU$ is an invertible diagonal matrix, and both families of vectors are linearly independent. This completes the proof.

The preceding proof of the reverse implication used only commutativity and the existence of an identity. Given a rank-one basis, these two properties already imply closure. The space $R(A)$ automatically has a rank-one basis. Simply choose a basis of each $K_j$ and place each basis vector in its corresponding column alone.

**Two counterexamples without the rank-one spanning hypothesis.**

- Take $\mathcal T=FI_2,H=I_2$. The multiplication is commutative and has an identity, but $r=2,d=1$. Even under the rank-one spanning hypothesis, if we drop the identity requirement, $H=0$ always gives the commutative zero multiplication.
- In the other direction, the smallest possible order is three. The space $\mathcal T=\operatorname{span}(I_3,E_{12},E_{23})$ satisfies $r=d=3$. If there were an identity $B$, substituting $I_3$ would give $H=B^{-1}$ and hence $h_{22}\ne0$. Yet $E_{12}HE_{23}=h_{22}E_{13}\notin\mathcal T$. In order two, the case $r=d=1$ is immediate. If $r=d=2$, choose an invertible $B\in\mathcal T$. Then $B^{-1}\mathcal T$ is a two-dimensional space containing $I$ and has the form $\operatorname{span}(I,T)$, which is a commutative algebra by the Cayley–Hamilton theorem for matrices of order two.

### 2.3 How many multiplications are available when equality holds?

With the rank-one basis above, when $r=d$, closure holds if and only if $V^THU$ is diagonal. Indeed, for $i\ne j$, independent changes of basis transform $u_iv_j^T$ into an off-diagonal matrix unit, so it cannot belong to $\mathcal T$. Write $V^THU=\operatorname{diag}(\lambda_i)$. Then

$$
(s*t)_i=\lambda_i s_i t_i,\qquad
\text{unital}\iff\prod_i\lambda_i\ne0,\qquad
B=\sum_i\lambda_i^{-1}L_i.
$$

The map $H\mapsto V^THU$ is surjective. Hence the space of matrices $H$ for which the multiplication is closed has dimension $n^2-d(d-1)$. Over $\mathbb F_q$, exactly $(q-1)^d q^{n^2-d^2}$ of these matrices give a unital multiplication. In particular, $r=d$ guarantees the existence of a suitable $H$ but offers no guarantee for the prescribed choice $H=I$.

## 3 Revised quantifiers and general unital multiplications

### 3.1 Requiring $H$ to be a partner as well makes the original assertion false

The opening of Section 3 of Chapter 27 should be revised to read

> We consider only $R(A)\ne0$. We may choose a fixed $H\in M_n(F)$ and separately choose $B\in R(A)$ as a two-sided identity. Neither matrix is assumed in advance to be invertible. The same $H$ is used in every product.

The real example in Chapter 27 itself already rules out the alternative interpretation. Let

$$
A=\begin{pmatrix}3&1&1\\1&3&1\\1&1&1\end{pmatrix},\quad
B=\begin{pmatrix}1&-1&0\\-1&1&0\\1&1&0\end{pmatrix},\quad
H_0=\tfrac12\begin{pmatrix}1&0&1\\-1&0&1\\0&0&0\end{pmatrix}.
$$

The three kernels have dimensions $1,1,0$, and $R(A)=\{B\operatorname{diag}(s,t,0)\}$. Since $H_0B=\operatorname{diag}(1,1,0)$, the matrix $B$ is indeed the identity. However, every $H\in R(A)$ satisfies $He_3=0$, whereas $b_1+b_2=2e_3$. Thus for any candidate identity $B'\in R(A)$, we have $\operatorname{rank}(HB')\le1$. Testing the right identity condition $XHB'=X$ one column at a time requires the first two rows of $HB'$ to be $e_1^T,e_2^T$, respectively, a contradiction.

### 3.2 Two key steps in Theorem 4 of Chapter 27

For each distinct nonzero column space $W$, write

$$
U=\sum_i K_i,\quad W_-=\sum_{i:K_i\subsetneq W}K_i,\quad
c(W)=\#\{i:K_i=W\}.
$$

Assume $\mathcal S\ne0$. A closed multiplication with a two-sided identity exists if and only if

$$
\dim U=m,\qquad \dim W-\dim W_-=c(W)\quad(\text{each }W).
$$

**Necessity.** The right identity property gives $e_i^THB=e_i^T$ for all $i\in J$, so the active columns $b_i$ are linearly independent. The left identity property gives $BH|_U=I_U$, so these columns span $U$. The square criterion ensures that

$$
K_j=\operatorname{span}\{b_i:i\in J,\ K_i\subseteq K_j\}.
$$

The inclusion from left to right follows by expanding $y=BHy$, and the reverse inclusion follows from $b_i\in K_i$. Consequently, $W_-$ is precisely the span of the $b_i$ corresponding to indices with strictly smaller column spaces. Subtracting the contributions of these independent vectors gives $c(W)$.

**Sufficiency.** Proceeding in order of increasing dimension, choose in each $W$ a family of $c(W)$ vectors whose images form a basis of $W/W_-$. By induction, the vectors chosen in the smaller spaces span $W_-$, so the vectors selected according to the inclusion relation span each $W$. At this stage, we cannot yet assert that they are linearly independent. Only at the end, when all $m$ vectors span the $m$-dimensional space $U$, does independence follow. Setting $Hb_i=e_i$ and extending arbitrarily gives a two-sided identity and closure. The original manuscript uses this step and has not omitted it.

The resulting algebra can also be described explicitly. Let $\widetilde B$ be the matrix whose columns are the active $b_i$, and write the active part of each $X\in\mathcal S$ as $\widetilde B C_X$. Then

$$
(C_X)_{ij}=0\text{ if }K_i\not\subseteq K_j,\qquad C_{XHY}=C_XC_Y.
$$

All allowed positions can be filled independently. This separates the existence question from the description of the resulting structural matrix algebra.

Both dimension conditions are indispensable. For example, $K_1=K_2=\langle e_1\rangle,K_3=\langle e_2,e_3\rangle$ satisfies $\dim U=m$ but fails the multiplicity condition. Conversely, three distinct coplanar lines satisfy every local condition, yet $\dim U=2<3$. The latter example is realized in Section 3 of Chapter 26.
