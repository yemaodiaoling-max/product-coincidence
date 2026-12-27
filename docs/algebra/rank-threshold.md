# Recovering exact coincidence from any defect rank threshold

[Contents](../README.md) · D033 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/rank-threshold.md)

Let $F=\mathbb R$ or $\mathbb C$, let $V=M_n(F)$, and assume $n\ge3$. Set

$$
\Delta(A,B)=AB-A\circ B,\qquad
\Gamma_k=\{(A,B):\operatorname{rank}\Delta(A,B)\le k\}.
$$

For **all ordered pairs**, we are told only whether they belong to $\Gamma_k$. We are not given the actual products, the error matrix, or its rank. What follows describes the mathematical structure determined by the full relation. We make no claim that it can be recovered with finitely many queries.

## 1 Results

**Theorem 1 (Threshold recovery).** Fix any $1\le k<n$. Suppose that another bilinear map $E:V\times V\to V$ satisfies

$$
\operatorname{rank}E(A,B)\le k
\quad\Longleftrightarrow\quad
(A,B)\in\Gamma_k\qquad(\forall A,B),
$$

Then there exists an invertible linear transformation $T:V\to V$, independent of both inputs, that preserves the rank of every matrix and satisfies

$$
\boxed{E(A,B)=T\big(\Delta(A,B)\big).}
$$

Thus a single threshold uniquely determines all defect ranks and, in particular, the exact coincidence relation. The weakest case is $k=n-1$, where one need know only whether the defect matrix is singular for each pair.

**Theorem 2 (One-sided strengthening).** The conclusion of Theorem 1 remains valid if we weaken the equivalence to $\operatorname{rank}\Delta\le k\Rightarrow\operatorname{rank}E\le k$ and assume in addition that there exists some $A_*$ for which $B\mapsto E(A_*,B)$ is invertible.

**Corollary.** Let $F_1,G_1$ be invertible linear transformations of $V$. Assume only that

$$
(A,B)\in\Gamma_k\Longrightarrow (F_1(A),G_1(B))\in\Gamma_k,
$$

Then there must exist a permutation matrix $P$ and invertible diagonal matrices $D_1,D_2$ such that

$$
F_1(A)=D_1PAP^T,\qquad G_1(B)=PBP^TD_2.
$$

Write $J$ for the all-ones matrix. Taking $A_*=F_1^{-1}(J)$ gives the invertible slice $B\mapsto(J-I)G_1(B)$. Applying Theorem 2 to $E(A,B)=\Delta(F_1(A),G_1(B))$ shows that exact coincidence is also preserved, so [Article 23](symmetries.md) applies. The converse follows directly from the transformation law for the defect matrix itself.

If the same change of coordinates is used for both inputs and fixes $I$, the only remaining freedom is simultaneous relabeling. Together with [Article 22](reconstruction.md), this shows that, if the data are known a priori to come from the standard matrix model, the vector space, the distinguished element $I$, and $\Gamma_k$ uniquely determine both ordinary matrix multiplication and the Hadamard product. The case $k=0$ is treated in Article 22. When $k=n$, all ordered pairs qualify and the constraint disappears.

This does not mean that two arbitrary unknown bilinear products can be recovered separately. Adding the same bilinear map to both leaves even their difference unchanged. In general one cannot infer the exact rank for a particular pair from the outcome of a single test on that pair.

## 2 Two elementary lemmas

### Lemma 1 A linear transformation that preserves one rank threshold preserves every rank

Assume $1\le k<n$. Let $S:V\to V$ be an invertible linear transformation satisfying $\operatorname{rank}X\le k\Rightarrow\operatorname{rank}S(X)\le k$. Then $\operatorname{rank}S(X)=\operatorname{rank}X$.

**Proof.** First consider the matrices of rank at most $k$ and all homogeneous polynomials of degree $k+1$ that vanish on them. These polynomials form a finite-dimensional space. Pullback by $S$ induces an injection of this space into itself and is therefore surjective. Thus pullback by $S^{-1}$ also preserves the space. Since it contains all minors of order $k+1$, $S^{-1}$ also preserves the rank threshold.

For a rank-one matrix $X$, let the rank of $S(X)$ be $s$. Choose any minor of order $k+1$, denote it by $f$, and consider

$$
f(S(X+Z)).
$$

If $Z$ has at most $k-1$ nonzero entries, then $X+Z$ has rank at most $k$, so the polynomial vanishes identically on these coordinate subspaces. Hence the coefficients of all terms of degree less than $k$ vanish, since each such monomial involves at most $k-1$ variables. This remains true when we take the entries of $S(Z)$ as the new variables.

If $2\le s\le k$, extend a nonzero minor of $S(X)$ of order $s$ to one of order $k+1$. Perturb only the entries in matched positions of the added rows and columns, each by the same small parameter $t$. The lowest-degree term of the enlarged minor has the original nonzero minor as its coefficient, up to sign, and has degree $k+1-s<k$, a contradiction. If $k=1$, preservation of rank one already follows from the hypothesis and invertibility. Thus $S$ preserves rank one. Decomposing an arbitrary matrix into a sum of rank-one matrices shows that rank cannot increase. Applying the same result to the inverse gives equality.

This lemma belongs to the classical theory of linear preserver problems. Over the complex numbers, compare [Gesmundo, Han, and Lovitz, Proposition 3.7](https://arxiv.org/pdf/2407.16767#page=9). The next step in the proof is to show that the linear transformations, which might a priori depend on $A$, all coincide.

### Lemma 2 Restrictions on simple poles of rank-preserving transformations

Let $S(t)$ be a rational family of linear operators on complex matrices of order $n$. Suppose that for general $t$ the operator is invertible and maps rank-one matrices to rank-one matrices. If $t=0$ is a simple pole and

$$
S(t)=t^{-1}P+Q+O(t),\qquad
\operatorname{rank}_{\rm op}P=1,
$$

then $\det_{\rm op} S(t)$ has a removable singularity at zero and vanishes there after extension. The subscript $\rm op$ indicates that rank and determinant are computed using the $n^2\times n^2$ matrix representing the linear operator.

**Proof.** The image of $P$ is a fixed line in the matrix space. Since rank-one matrices span the whole space, we can choose a rank-one matrix $X$ such that $P(X)\ne0$. All minors of order two of $tS(t)X$ vanish, so its nonzero limit $P(X)$ also has rank one. Apply fixed invertible row and column transformations to the output so that this line is spanned by $E_{11}$.

Whenever $P(X)\ne0$ for a rank-one matrix $X$, we have

$$
tS(t)X=c E_{11}+t Q(X)+O(t^2),\qquad c\ne0.
$$

Consider the minor of order two on rows $1,i$ and columns $1,j$, where $i,j>1$. Its linear coefficient is $c(Q(X))_{ij}$ and must vanish. Substitute $X=uv^T$. Since $P(uv^T)\ne0$ is a nonempty open condition, this polynomial identity holds for all $u,v$. By linearity, the image of $Q$ consists of matrices supported on the union of the first row and the first column. The image of $P$ lies in the same subspace.

Thus the operator matrix has $(n-1)^2$ rows corresponding to output coordinates whose entries are all $O(t)$. Only the row corresponding to position $(1,1)$ can have a term in $t^{-1}$. Hence

$$
\det_{\rm op} S(t)=O\left(t^{(n-1)^2-1}\right).
$$

For $n\ge3$ the exponent is positive, which proves the lemma. The argument uses only the minors of order two of rank-one matrices. It does not assume that left and right factors for $S(t)$ can be chosen consistently as $t$ varies.

## 3 Proof of the two theorems

Let $J$ be the all-ones matrix and write $L_A(B)=\Delta(A,B)$ and $N_A(B)=E(A,B)$. Note that

$$
L_J(B)=(J-I)B
$$

is an invertible operator. The hypothesis of Theorem 1 automatically ensures that $N_J$ is invertible. Otherwise, choose $0\ne B_0\in\ker N_J$. The set of matrices of rank at most $k$ would then be invariant under translation by $L_J(B_0)$. But this set has no nonzero translation direction. Indeed, if the direction $Z$ has rank greater than $k$, translating the zero matrix gives a contradiction. If $1\le\operatorname{rank} Z=s\le k$, change bases on the left and right so that $Z=\operatorname{diag}(I_s,0)$. Take a matrix with $k+1-s$ diagonal ones in the remaining coordinates and zeros elsewhere. Translation raises its rank from $k+1-s$ to $k+1$. Thus it suffices to prove Theorem 2.

### 3.1 No repeated roots on a general line

Decomposing the operator column by column gives

$$
\det_{\rm op}L_A=\prod_{j=1}^n F_j(A),\qquad
F_j(A)=\det(A-\operatorname{diag}(Ae_j)).
$$

Here we need the structure of the coincidence equation itself. As proved in [A criterion for partners](partners.md), for $n\ge3$ the complex polynomials $F_j$ are irreducible and pairwise nonproportional. Up to an invertible linear change of variables, each is a generic determinant with exactly one entry fixed at zero.

For general $A$, the polynomial

$$
p_A(t)=\det_{\rm op}L_{A+tJ}
$$

has no repeated roots over the complex numbers. More precisely, first regard the entries of $A$ as independent variables. Adding $tJ$ is an invertible change of variables in $\mathbb C[A,t]$, so the polynomials $F_j(A+tJ)$ remain irreducible and distinct. As polynomials in $t$, they all have the same nonzero constant leading coefficient $\det(J-I)$, so they remain irreducible and pairwise coprime in $\mathbb C(A)[t]$. In characteristic zero each factor is separable, and the discriminant of the product is not identically zero. The conclusion persists upon specialization to a general complex matrix or a general real matrix.

### 3.2 Varying all inputs along the same direction

Choose $A$ satisfying the preceding simple-root condition and such that $L_A,N_A$ are both invertible. Such $A$ form a nonempty dense open set, since none of the determinants vanishes identically. Consider

$$
S_A(t)=N_{A+tJ}\,L_{A+tJ}^{-1}.
$$

For general $t$, this operator is invertible and maps the set of matrices of rank at most $k$ into itself. By Lemma 1, it preserves rank one. In the real case, fix $u,v$ and consider the minors of order two of $S_A(t)(uv^T)$. Clearing denominators gives polynomial identities in $t,u,v$. We may therefore apply Lemma 2 even when examining nonreal poles.

Finite poles can occur only at roots of $p_A$. Each root is simple, and at such a root $L_{A+tJ}$ has corank exactly one. Otherwise all cofactors would vanish, and so would the derivative of the determinant. The adjugate formula for the inverse shows that $L_{A+tJ}^{-1}$ has at most a simple pole, with residue of operator rank one. After left multiplication by $N_{A+tJ}$, the residue still has operator rank exactly one if the pole persists.

Thus Lemma 2 shows that $\det_{\rm op}S_A(t)$ has no finite poles and must vanish at every genuine pole of $S_A$. On the other hand, bilinearity gives

$$
\lim_{t\to\infty}S_A(t)=N_J L_J^{-1}.
$$

The determinant is a rational function with no finite poles and is bounded at infinity, so it is constant. Invertibility at $t=0$ shows that this constant is nonzero. Hence $S_A$ has no genuine poles at all. Applying the same boundedness argument to each matrix entry gives

$$
S_A(t)\equiv N_J L_J^{-1}=:T.
$$

All the lines share the same value at infinity. Setting $t=0$ gives $N_A=T L_A$ for all $A$ in a dense open set. Both sides depend linearly on $A$, so the identity holds for every $A$, including the degenerate points. By Lemma 1, $T$ preserves rank. This completes the proof.

### 3.3 What “recovery” means

Given only the vector space and the relation, consider all bilinear maps with values in the standard matrix space $M_n(F)$ that are compatible with this threshold relation. Assuming that the original data come from the standard model, this collection is nonempty. Theorem 1 shows that computing the output rank with any one of these maps gives exactly the same result. In particular, taking its zero set recovers $\Gamma_0$. If a standard model is known to exist, the preceding corollary can also be applied directly to two systems of standard coordinates.

For fixed $A$, the preserver problem in the proof is a matter of general linear algebra. Passing to a single transformation for all $A$ relies on the absence of repeated factors in the operator determinant. This method also applies to other bilinear maps with the same property. In the present project, the analysis of irreducible components ensures squarefreeness, whereas recovering both products also requires the specific structure established in Articles 22 and 23.

## 4 The exception in order two and the scope of the geometric result

In order two, write $A=\left(\begin{smallmatrix}a&u\\v&d\end{smallmatrix}\right)$ and $B=\left(\begin{smallmatrix}h&c\\b&l\end{smallmatrix}\right)$. Then

$$
\Delta(A,B)=
\begin{pmatrix}ub&(a-u)c+ul\\
vh+(d-v)b&vc\end{pmatrix}.
$$

Replace the diagonal entries $ub,vc$ by $uc,vb$, leaving the other entries unchanged, to obtain a bilinear map $E$. The two determinants agree identically, so the relations defined by rank at most one coincide exactly. Yet for $A=E_{12},B=E_{12}+E_{22}$ we have $\Delta=0$ but $E=E_{11}$. Thus the restriction on the matrix order in Theorem 1 is essential. This example concerns arbitrary compatible bilinear maps. We do not claim that this particular $E$ arises from separate changes of basis in the two inputs.

There is also an independent geometric observation. Over the complex numbers, let $\Omega=\{A:\det_{\rm op} L_A\ne0\}$. Then the map

$$
(A,B)\longmapsto(A,L_A B)
$$

identifies the part of $\Gamma_k$ over $\Omega$ biregularly with the direct product of $\Omega$ and the variety of matrices of rank at most $k$. The matrix factor in this product can be parametrized by multiplying $n\times k$ matrices by $k\times n$ matrices and is therefore irreducible. On the open locus of matrices of rank exactly $k$, taking the Schur complement of an invertible block of order $k$ gives dimension $2nk-k^2$. Thus there is a unique irreducible component whose projection onto the first input is dense, and it has dimension $n^2+2nk-k^2$.

Already for $k=1$, this principal component contains points at which both matrices are invertible and have no zero entries. Take

$$
A=2J-I,\qquad B=\frac{2J+I}{4(n-1)}.
$$

Direct calculation gives $\Delta(A,B)=J$. For any $j$, in the system $M_j(A)x=0$, row $j$ gives $\sum_{i\ne j}x_i=0$, and the other rows give $3x_i=2x_j$. Thus $x=0$, so $A\in\Omega$. For general $A$, taking $B=L_A^{-1}(J)$ likewise satisfies both nondegeneracy conditions, since the corresponding nonvanishing conditions hold in the preceding example. By contrast, a general $A$ has no nonzero exact partner. Thus if $B$ is required to be invertible and to have no zero entries, the minimum defect rank attainable for general $A$ is exactly one.

This does not rule out other irreducible components over $\det_{\rm op}L_A=0$. The questions in Conjecture 4 concerning all irreducible components and the count of diagonal corrections still require separate study. Threshold reconstruction has already shown that, measured by the information recoverable from the full relation, there is no loss from $k=0$ through $k=n-1$.

## Another proof of the irreducibility of the determinant

Work over the complex numbers and assume $n\ge3$.

Fix a general $A$. Then $B\mapsto\Delta(A,B)$ is an invertible linear change of variables, so $\det\Delta(A,B)$ is irreducible in $\mathbb C(A)[B]$. If it were reducible in $\mathbb C[A,B]$, it would have a nonconstant factor depending only on $A$, say $g(A)$. At a general point of $g=0$, for every $B$ we would have $\det[M_1b_1,\ldots,M_nb_n]=0$. By [Rado’s theorem on independent representatives](https://doi.org/10.1093/qmath/os-13.1.83), there would be some index set $I$ such that $\dim\sum_{j\in I}\operatorname{im}M_j<|I|$. But the polynomials $\det M_j$ are irreducible and pairwise nonproportional. At a general point of $g=0$, at most one $M_j$ is singular, and if so, it has corank 1 and its image has dimension at least $n-1$. Indeed, higher corank would annihilate all cofactors and hence the differential of the determinant, contradicting generic smoothness of the reduced hypersurface. If $|I|\ge2$, at least one other image is the entire space. If $|I|=1$, then $n-1\ge1$. Both cases give a contradiction. $\blacksquare$
