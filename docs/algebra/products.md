# Products of partners and coincidence on consecutive segments

[Contents](../README.md) · D024 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/products.md)

Over the real or complex numbers, write

$$
A\sim B\iff AB=A\circ B,\qquad
R(A)=\{X:A\sim X\}.
$$

For fixed $A$, partners can be added, and their columns can be scaled independently. We ask whether partners can be multiplied and how many more matrices can be appended to $AB$.

## 1 The Multiplication Table

Suppose that $B\in R(A)$ is invertible. For arbitrary matrices, define

$$
X*_B Y=XB^{-1}Y.
$$

This multiplication is associative and has identity $B$. Indeed, setting $U=B^{-1}X,\ V=B^{-1}Y$ gives $B^{-1}(X*_B Y)=UV$. We begin with the simplest and most frequently used result.

**Theorem 1** If every partner of $A$ is obtained from $B$ by scaling its columns independently, allowing zero scale factors, then for any $X,Y\in R(A)$,

$$
\boxed{\quad X B^{-1}Y=Y B^{-1}X\in R(A),\qquad
B\circ(X B^{-1}Y)=X\circ Y.\quad}
$$

If $B$ has no zero entries, then

$$
(XB^{-1}Y)_{ij}=\frac{x_{ij}y_{ij}}{b_{ij}}.
$$

**Proof.** Write $X,Y$ as $BD,BE$, respectively, where $D,E$ are diagonal matrices. Multiplication gives $BDE=BED$. In column $j$, the two coefficients $d_j,e_j$ are replaced by their product $d_je_j$. This completes the proof.

Similarly, we have

$$
[X_1 B^{-1}X_2 B^{-1}\cdots B^{-1}X_m]_{ij}
=\frac{\prod_{\ell=1}^m (X_\ell)_{ij}}{b_{ij}^{m-1}}.
$$

If $X$ is invertible, taking $D^{-1}$ gives its inverse under this multiplication

$$
\boxed{\quad X^{-*}=BX^{-1}B,\qquad
(BX^{-1}B)_{ij}=\frac{b_{ij}^2}{x_{ij}}.\quad}
$$

Both fractional expressions here require that $B$ have no zero entries. The matrix $A$ itself need not be invertible. The columnwise criterion for the hypothesis is

$$
\ker M_j(A)=\langle b_j\rangle,\qquad M_j(A)=A-\operatorname{diag}(Ae_j),\qquad b_j=Be_j.
$$

This is precisely the kernel-line condition used in the original project to construct the adjoint operator. The [generic completions in 06](../completion/generic-pairs.md) satisfy these conditions under the genericity assumptions stated there.

**A shorter equivalent criterion.** Provided only that $B$ is an invertible partner, the following two conditions are equivalent, with no requirement that the entries of $A,B$ be nonzero.

- All partners differ only by column scalings.
- For any two partners, $XB^{-1}Y=YB^{-1}X$.

Necessity follows from the preceding argument. For sufficiency, take $Y=BE_{ii}$. It follows that $B^{-1}X$ commutes with every $E_{ii}$ and is therefore diagonal. It even suffices to check that the single matrix $Y=B\operatorname{diag}(1,2,\ldots,n)$ commutes with every $X$ under this multiplication.

## 2 Squares Alone Determine Closure

**Theorem 2** Assume only that $B\in R(A)$ is invertible. The following two conditions are equivalent.

$$
\begin{array}{rl}
\text{(i)}& \forall X\in R(A),\quad XB^{-1}X\in R(A),\\
\text{(ii)}& \forall X,Y\in R(A),\quad XB^{-1}Y\in R(A).
\end{array}
$$

If $B$ is entrywise nonzero and the columns of $A$ are pairwise distinct, these two conditions are also equivalent to

$$
\boxed{R(A)=\{BD:D\text{ is diagonal}\}.}
$$

Under the stated nonvanishing and distinct-column hypotheses, merely requiring that the square under the new multiplication remain a partner, without even prescribing its value, yields the entire multiplication table of the preceding section.

**Proof.** Write $S=B^{-1}R(A)$. The space $S$ contains all diagonal matrices, and $U\in S$ implies $UE_{jj}\in S$ because right multiplication by $E_{jj}$ retains only one column. Assuming that $S$ is closed under squaring, we obtain

$$
E_{ii}U=(E_{ii}+U)^2-E_{ii}-U^2-UE_{ii}\in S.
$$

Consequently, $E_{ii}UE_{jj}=u_{ij}E_{ij}\in S$. Every position at which a nonzero entry is allowed can thus be isolated. If $E_{ij},E_{jk}\in S$ and $i,j,k$ are pairwise distinct, then

$$
(E_{ij}+E_{jk})^2=E_{ik}\in S .
$$

When some indices coincide, the same closure property follows directly from the matrix units or diagonal matrices already present. Thus $S$ is closed under multiplication, so (i) implies (ii). For the converse, simply take $Y=X$.

Which positions are allowed? Write $a_i=Ae_i$. Since $A b_i=a_i\circ b_i$, we obtain

$$
\boxed{E_{ij}\in S\iff BE_{ij}\in R(A)
\iff (a_i-a_j)\circ b_i=0.}
$$

When $B$ is entrywise nonzero, the condition reduces to $a_i=a_j$. Hence, if $S$ is closed under squaring, it consists precisely of all block diagonal matrices obtained by grouping equal columns of $A$. If the columns are pairwise distinct, only diagonal matrices remain. This completes the proof.

**There is no need to exclude the sparse case.** For an arbitrary invertible $B$, use the boxed criterion above to mark the allowed positions. Closure under squaring holds if and only if $S$ is spanned by all the matrix units at the allowed positions and the allowed positions satisfy $(i,j),(j,k)\Rightarrow(i,k)$. This also characterizes the result when zero entries are present.

## 3 Can One More Matrix Be Appended?

We require the following three equalities to hold simultaneously

$$
AB=A\circ B,\qquad BC=B\circ C,\qquad ABC=A\circ B\circ C.
$$

The first two concern only adjacent pairs. With the third equality imposed as well, both the original $B$ and the new $BC$ are partners of $A$.

**Theorem 3** If $B$ is invertible and entrywise nonzero, $n\ge2$, and $R(A)=B\{\text{diagonal matrix}\}$, then the three equalities can hold simultaneously only if $C=0$.

**Proof.** We have $BC\in R(A)$, so $BC=BD$. Cancelling $B$ gives $C=D$. Now $B\circ C$ is diagonal, whereas $BC$ is obtained from $B$ by multiplying column $j$ by $c_{jj}$. Since every column has a nonzero off-diagonal entry, we must have $c_{jj}=0$. This completes the proof.

Here the entrywise nonvanishing assumption can be weakened to the requirement that every column have a nonzero off-diagonal entry. If only the kernel for column $j$ is one-dimensional, the same proof applied to that column alone shows that in $C$, column $j$ vanishes, provided that $b_j$ has a nonzero off-diagonal entry.

**Example.** Take the following matrices of order three from the original project

$$
A=\begin{pmatrix}15&4&8\\8&15&4\\4&8&15\end{pmatrix},\qquad
B=\begin{pmatrix}5&4&-8\\-8&5&4\\4&-8&5\end{pmatrix}.
$$

We have $AB=BA=A\circ B$, with first row $(75,16,-64)$. Thus, for every adjacent pair in $A,B,A,B,\ldots$, the ordinary product can be computed correctly entrywise. Nevertheless,

$$
(ABA)_{11}=75\cdot15+16\cdot8-64\cdot4=997,\qquad
(A\circ B\circ A)_{11}=15\cdot5\cdot15=1125 .
$$

In this example, $B$ is invertible and all three matrices $M_j$ have rank two. Theorem 3 shows that no choice of a nonzero $C$ can make the third step work either.

## 4 Dropping the Uniqueness Assumption on Partners

Let $A_1,\ldots,A_m$ be invertible, entrywise nonzero matrices of order $n$, where $n\ge2$. We require that **every contiguous product** be computable entrywise, that is, for all $1\le s\le t\le m$,

$$
A_sA_{s+1}\cdots A_t=A_s\circ A_{s+1}\circ\cdots\circ A_t.
$$

**Theorem 4** For each $j$, the vectors

$$
A_2e_j,\quad A_2A_3e_j,\quad \ldots,\quad A_2\cdots A_m e_j
$$

are linearly independent and all lie in $\ker M_j(A_1)$. Consequently,

$$
\boxed{m\le 1+\min_j\dim\ker M_j(A_1)\le n-1.}
$$

For $n\ge4$, the bound can be strengthened to $m\le n-2$. In particular, for matrices of orders three and four, the maximum length is two, and this length is attained in both cases. See [25](golden-ratio.md) for the stronger bound and a real construction in order four. We make no claim that the bound is attained for every $n\ge5$.

**Proof.** Starting at an arbitrary position, fix a column index $j$ and consider the column vectors obtained by extending the product from that position one matrix at a time. Denote the first matrix by $H$. Given a linear relation, let $c$ be the coefficient of the first term, and let $z$ be the linear combination obtained by removing $H$ from the remaining terms and retaining their original coefficients. Ordinary multiplication and Hadamard multiplication give, respectively,

$$
H(ce_j+z)=0,\qquad (He_j)\circ(c\mathbf1+z)=0.
$$

The first equation gives $z=-ce_j$, and the second gives $z=-c\mathbf1$. Since $n\ge2$, we must have $c=0,z=0$. Remove the first matrix and repeat until the last nonzero column is reached. It follows that all coefficients vanish.

Now start with the second matrix. All the vectors lie in the stated kernel because premultiplying each such contiguous product by $A_1$ still gives the same result as taking the Hadamard product. For any $i\ne j$, the principal minor of $M_j(A_1)$ indexed by $\{i,j\}$ is $-a_{ij}a_{ji}\ne0$, so the rank is at least two. This gives the upper bound and completes the proof.

**Weaker assumptions.** In proving linear independence, for each matrix $H$ that must be removed, we need only that $He_j$ be entrywise nonzero and that $H(\mathbf1-e_j)\ne0$. Use the second equation first to get $z=-c\mathbf1$ and then substitute in the first to obtain $c=0$. For the last matrix, only column $j$ need be nonzero. This gives a single-column version applicable to certain singular matrices or matrices with zero entries. If we require only that every adjacent pair have its product computed correctly entrywise, the example in Section 3 shows that there is no upper bound on the length.

## 5 Relation to the Two Earlier Lines of Research

[22](reconstruction.md) recovers the two multiplications from the full partner relation. Here we consider only the partner space of a fixed $A$. The diagonalization in Section 1 follows by direct substitution. The converse criterion in Section 2 exploits the special property that each column can be isolated independently. Sections 3 and 4 interpret the dimension of the same kernel as the number of degrees of freedom needed to continue computing products entrywise. These arguments rely on neither the SVD nor a probabilistic model, and we make no claim of priority.
