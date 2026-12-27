# Recovering both products from the coincidence relation

[Contents](../README.md) · D022 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/reconstruction.md)

Retain only a vector space, a distinguished vector $I$, and the binary relation on ordered pairs

$$
A\sim B\quad\Longleftrightarrow\quad AB=A\circ B.
$$

For each pair, we can determine only whether the equality holds. Even when it does, we cannot see the product. Assume that in some system of linear coordinates these data arise from the standard matrix model $(M_n(F),I,\sim)$. Without specifying such coordinates, we recover both products directly from the data. The assumption on the model is indispensable. Adding an arbitrary bilinear map to both products leaves the coincidence relation unchanged.

## 1 Reconstruction theorem

**Theorem 1** Suppose $n\ge3$ and let $F$ be an arbitrary field. The data above uniquely determine ordinary matrix multiplication and the Hadamard product. All the matrix units $E_{ij}$ can also be recovered, with the only freedom being a simultaneous relabeling of the rows and columns.

This is an algebraic characterization given the complete relation. Over an infinite field, we do not assume that these subspaces can be found by asking finitely many random yes-or-no questions.

### Step 1 Identifying the diagonal

Write $R(X)=\{Y:X\sim Y\}$ and $L(X)=\{Y:Y\sim X\}$. Both are linear subspaces determined by the relation. Considering one column at a time gives

$$
\operatorname{codim} R(X)=\sum_j \operatorname{rank}(X-\operatorname{diag}(Xe_j)).
$$

If $X$ has at least two nonzero rows, every summand is at least one. Indeed, for each $j$ there is a nonzero row $i$ with $i\ne j$, and subtracting the diagonal matrix formed from column $j$ cannot annihilate this row. If the only nonzero row of $X$ is row $i$, all the terms with $j\ne i$ are one, and the term with $j=i$ is zero precisely when the diagonal entry is the only nonzero entry in that row.

Thus the nonzero inputs for which the right partner space has maximal dimension form precisely the following set.

$$
\boxed{\ \bigcup_i (F E_{ii}\setminus\{0\}),\qquad \max_{X\ne0}\dim R(X)=n^2-n+1.\ }
$$

Once the $n$ lines have been identified, label them arbitrarily. Decomposing $I$ with respect to their direct sum singles out a vector $e_i=E_{ii}$ on each line. Write $D=\bigoplus_i F e_i$.

### Step 2 Identifying each off-diagonal position

Membership in $R(e_i)$ requires all off-diagonal entries in row $i$ to vanish, and membership in $L(e_j)$ requires all off-diagonal entries in column $j$ to vanish. Thus for $i\ne j$ the relation determines

$$
H_{ij}:=\bigcap_{a\ne i} R(e_a)\cap\bigcap_{b\ne j}L(e_b)
=D\oplus F E_{ij}.
$$

We next need to remove the diagonal part from $H_{ij}$. Only at this point do we need a third index.

Among the elements $X\in H_{ij}\setminus D$, the following two conditions together single out precisely the elements of $F E_{ij}\setminus\{0\}$.

1. For every $k\ne j$ there exists $\ell\ne k$ with $(k,\ell)\ne(i,j)$ such that $R(X)$ contains an element of $H_{k\ell}\setminus D$.
2. There exists $k\notin\{i,j\}$ such that $L(X)$ contains an element of $H_{kj}\setminus D$.

**Verification.** Write $X=\operatorname{diag}(d)+t E_{ij}$ with $t\ne0$. In condition 1, write $Y=\operatorname{diag}(d')+s E_{k\ell}$ with $s\ne0$. Since $k\ne j$ and the two positions are distinct, we have

$$
(XY-X\circ Y)_{k\ell}=s d_k.
$$

Thus for every $k\ne j$ we have $d_k=0$. Similarly, in condition 2, $Z=\operatorname{diag}(d'')+s E_{kj}$ satisfies

$$
(ZX-Z\circ X)_{kj}=s d_j.
$$

Hence $d_j=0$. Conversely, if $X=t E_{ij}$, simply take $Y=E_{k\ell}, Z=E_{kj}$. The assumption $n\ge3$ ensures that even when $k=i$ we can find $\ell\notin\{i,j\}$.

### Step 3 Fixing the scale on each coordinate axis

On the line just identified, find the unique nonzero $X$ such that

$$
e_i+X\sim e_i+X.
$$

Writing $X=tE_{ij}$ reduces the equation to $t=t^2$, so $t=1$. This step uses only self-pairings in the relation.

We have thus obtained all the $E_{ij}$ and recovered the multiplication rules

$$
E_{ij}E_{kl}=\delta_{jk}E_{il},\qquad
E_{ij}\circ E_{kl}=\delta_{ik}\delta_{jl} E_{ij}.
$$

Both multiplication tables are independent of the initial labeling. This proves the theorem.

**Corollary.** Over the real or complex numbers, the data also uniquely determine the Frobenius inner product for which these matrix units form an orthonormal basis, the transpose, the conjugate transpose, and the singular values of every matrix. The choice of bases in the SVD remains nonunique at repeated singular values.

**Linear symmetries.** If the same invertible linear transformation $T$ acting on both inputs preserves the coincidence relation and satisfies $T(I)=I$, then $T(A)=PAP^T$. Dropping $T(I)=I$ introduces precisely one additional degree of freedom, a common nonzero scalar factor. Indeed, the first two steps require only the individual diagonal lines, not a choice of scale on them. Thus, after relabeling, $T(E_{ii})=a_i E_{ii}$ and $T(E_{ij})=b_{ij}E_{ij}$. The self-pairings of $E_{ii}+E_{ij}$ and $E_{jj}+E_{ij}$ give the respective equalities in $b_{ij}=a_i=a_j$. For transformations acting separately on the two inputs, see [23](symmetries.md).

### Why order two is exceptional

For any nonzero $t$, define

$$
T(X)=X+t x_{12}(E_{11}-E_{22}).
$$

$T$ is invertible and fixes $I$. Let $C=AB-A\circ B$. Then

$$
T(A)T(B)-T(A)\circ T(B)=C+t(C_{22}-C_{11})E_{21}.
$$

Thus the zero relation is entirely unchanged, yet $T(E_{12})\circ T(E_{11})=tE_{11}$, whereas the Hadamard product of the two original matrix units was zero. Pulling back both standard products along $T$ therefore gives different multiplication tables on the same vector space with the same $I$ and the same relation.

## 2 Coincidence with two arbitrary prescribed lists of simple singular values

**Theorem 2** Suppose $n\ge3$. Prescribe any two lists of $n$ positive numbers, with distinct entries within each list but possibly common entries between the lists. There exist real matrices $A,B$, both invertible and entrywise nonzero, whose singular values are exactly the two prescribed lists, respectively, and for which $AB=A\circ B$. The matrices can be chosen arbitrarily close to the prescribed diagonal matrices with these two lists as their respective diagonals.

### Lemma Dense real solutions near the identity

Here and below, “dense” means only that every entry is nonzero. Let $P$ be the permutation matrix of an $n$-cycle and set

$$
X=P+P^2+\cdots+P^{n-2}+uP^{n-1},\qquad
Y=\sum_{k=1}^{n-1}y_kP^k.
$$

Put $A_0=I+tX,\ B_0=I+tY$. After canceling the common term $I$ on both sides, the original equation for $t\ne0$ is equivalent to

$$
\operatorname{off}\big[X+Y+t(XY-X\circ Y)\big]=0,\qquad
(XY)_{11}=0.
$$

Here $\operatorname{off}$ sets the diagonal entries to zero. All the matrices are circulant, so the diagonal conditions are identical. The off-diagonal system is linear in $Y$. At $t=0$ its coefficient matrix is the identity and its solution is $Y=-X$. It defines an analytic function $Y(t,u)$ near the base point of interest. Substitution into the last equation gives

$$
g(0,u)=-(X^2)_{11}=-(2u+n-3).
$$

Since $\partial_u g=-2$ is nonzero at the base point, we may choose a real analytic function $u(t)$ with $u(0)=-(n-3)/2$. When $n\ge4$, all off-diagonal entries of $X(0),Y(0)$ are nonzero, so every sufficiently small $t\ne0$ yields the desired solution. Invertibility follows by continuity.

In order three, $u(0)=0$. Simply take $0<x<1$ and set

$$
t=\frac{2x}{(1+x)(1+x^2)},\qquad y=-\frac{1+x}{1-x},\qquad
X=P+xP^2,\quad Y=yP-xyP^2.
$$

Then $XY$ has zero diagonal, and the two conditions on the off-diagonal coefficients are $1+y-t(1+x^2)y=0$ and $x-xy+t(1+x^2)y=0$. Direct substitution verifies both. Letting $x\to0^+$ gives the desired result. This proves the lemma.

### Proof of Theorem 2

For arbitrary invertible diagonal matrices $D,E$, we have

$$
(DA_0)(B_0E)-(DA_0)\circ(B_0E)=D(A_0B_0-A_0\circ B_0)E.
$$

We may therefore scale the rows of the first matrix and the columns of the second independently. For $D=\operatorname{diag}(d)$, in a neighborhood of the point where $A_0=I$ and $d=s$, label the singular values according to their respective targets $s_i$. Since $s_i>0$ and the target values are pairwise distinct, the eigenvalues of $DA_0(DA_0)^T$ are all simple at this point, so their positive square roots are smooth nearby. At this point we have

$$
\frac{\partial\,\sigma_i(DA_0)}{\partial d_j}=\delta_{ij}.
$$

The implicit function theorem gives a neighborhood of $I$ such that for every $A_0$ in this neighborhood we can choose, near $\operatorname{diag}(s)$, a positive diagonal matrix $D$ that makes the singular values exactly equal to $s$. The same argument applies to $B_0E$ after transposition. Applying the lemma and using the independence of the two scalings gives the result. The circulant structure is used only to construct the starting point. No circulant assumption is imposed on the final matrices. This proves the theorem.

**Scope.** Allowing arbitrary multiplicities presents a genuine obstruction. If all the singular values of $A$ are equal and positive, write $A=cQ$, where $Q$ is orthogonal or unitary. For entrywise nonzero $B$, we have

$$
\|QB\|_F^2=\|B\|_F^2>\sum_{ij}|q_{ij}|^2|b_{ij}|^2.
$$

Hence coincidence is impossible. We do not classify the cases in which only some singular values are repeated. Theorem 2 also implies that any continuous necessary inequality depending only on the two lists of singular values that holds for all entrywise nonzero invertible coincidence pairs must hold for any two lists of positive singular values.

## 3 Even the ordinary product itself can be kept fixed

Take any entrywise nonzero coincidence pair and write $C=AB=A\circ B$. For any diagonal sign matrix $S=\operatorname{diag}(\pm1)$, we have

$$
A'=AS,\qquad B'=SB,\qquad
A'B'=C,\qquad A'\circ B'=SCS .
$$

The singular values and entrywise absolute values of $A',B'$ are exactly the same as those of the respective original matrices. The singular values of each of the two products are also entirely unchanged. Yet whenever $S\ne\pm I$, we have $SCS\ne C$.

More generally, for any pair of real or complex matrices whose two products initially coincide, we have

$$
\|(AS)(SB)-(AS)\circ(SB)\|_F^2
=4\sum_{i,j:\ s_i\ne s_j}|c_{ij}|^2 .
$$

Join distinct vertices whenever $c_{ij}\ne0$ or $c_{ji}\ne0$. Coincidence is preserved precisely when the signs are constant on each connected component. This gives an exact criterion requiring neither invertibility nor entrywise nonvanishing.

## 4 Verification and context

The companion program checks/reconstruction.py constructs the complete $512\times512$ relation table for matrices of order three over the field with two elements and recovers the nine matrix units as in Section 1. It also verifies 48 examples of order three entry by entry over the rational numbers and performs floating-point checks with prescribed singular values for orders three through twelve. The proofs establish the results for general orders.

[Copenhaver, Hiller, and Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) studied which pairs of matrices make the two products coincide. Here we take all such ordered pairs as data and ask what structures can be recovered. The literature search to date is insufficient to establish priority.
