# Mixed completion and symmetry of the principal component

[Contents](../README.md) · D039 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/mixed.md)

In $AB=A\circ B$, choose any two indices, using the same pair for rows and columns, and relabel them $1,2$. Retain rows $3,\ldots,n$ of $A$ and columns $3,\ldots,n$ of $B$. The known parts must satisfy all equations involving only these parts. How can the remaining two rows and two columns be completed?

**Conclusion.** Assume $n\ge3$. For general compatible data, there are exactly two complex completions if each of the four remaining vectors is required to be nonzero and independent rescalings of these vectors are disregarded. Only linear elimination and the eigendirections of a matrix of order two are needed. For real data, the sign of the discriminant directly distinguishes the case of two solutions from that of no solutions. Both cases occur on nonempty real open sets in every order.

Both general completions lie on the same principal irreducible component $\mathcal P_n$ of [36](monodromy.md). Consequently, the principal component is invariant under the flip $(A,B)\mapsto(B^T,A^T)$. For any pair of indices, fixing the other rows and columns of a general solution and switching to the other solution defines a rational involution on the principal component modulo row and column rescalings.

Here the term “general compatible data” has a precise meaning. First prescribe the known rows of $A$, requiring that the $n-2$ constraints associated with each column below be independent. Then choose the known columns of $B$ freely in their respective two-dimensional kernels. This parameter space is irreducible. We exclude only finitely many algebraic degeneracy conditions on it. If the known data themselves belong to some other special family, we do not assume that the general conclusion applies.

## 1 Four two-dimensional spaces

Write row $i$ of $A$ as $x_i^T$ and column $j$ of $B$ as $y_j$. Set

$$
H_{ij}=I-e_je_i^T,\qquad
(AB-A\circ B)_{ij}=x_i^T H_{ij} y_j.
$$

Let $K=\{3,\ldots,n\}$. First check the known equations for $i,j\in K$. Then solve

$$
\begin{aligned}
U_i&=\{x:x^TH_{ik}y_k=0\ \forall k\in K\}\quad(i=1,2),\\
V_j&=\{y:x_k^TH_{kj}y=0\ \forall k\in K\}\quad(j=1,2).
\end{aligned}
$$

Each of the four spaces has dimension at least two. Suppose that all four have dimension exactly two and choose basis matrices $X_i,Y_j$ of size $n\times2$. The four remaining equations are

$$
x_i=X_i u_i,\quad y_j=Y_j v_j,\qquad
u_i^T Q_{ij}v_j=0,\quad Q_{ij}=X_i^TH_{ij}Y_j\quad(i,j=1,2).
$$

Take $J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$ and set $L_{ij}=JQ_{ij}^T$. If all four matrices $Q_{ij}$ are invertible, then for nonzero vectors the equations are equivalent to

$$
[v_j]=[L_{ij}u_i].
$$

Square brackets denote directions. Thus, starting from $u_1$, we determine $v_1,u_2,v_2$ in succession and finally return to $u_1$. It suffices to find the eigendirections of the following matrix

$$
\boxed{\quad T=\operatorname{adj}(L_{12})L_{22}\operatorname{adj}(L_{21})L_{11}.\quad}
$$

Once an eigenvector has been chosen, we may simply take $v_1=L_{11}u_1$, $u_2=\operatorname{adj}(L_{21})v_1$, and $v_2=L_{12}u_1$. A change of bases affects $T$ only by a similarity transformation and an overall nonzero scalar factor.

| Condition | Complex solutions in directions | Real solutions in directions for real data |
|---|---:|---:|
| $\Delta=(\operatorname{tr}T)^2-4\det T>0$ | 2 | 2 |
| $\Delta<0$ | 2 | 0 |
| $\Delta=0$ and $T$ is not scalar | 1 | 1 |
| $T$ is scalar | A projective line | A real projective line |

For complex data, the only distinction is between $\Delta=0$ and $\Delta\ne0$. If any of the spaces has higher dimension or any $Q_{ij}$ is singular, the preceding bilinear equations remain equivalent to the completion problem, but the table is no longer exhaustive. If any of the vectors to be completed is allowed to vanish, the cases involving zero vectors must also be considered separately.

If one rational solution is already known, $T$ has a rational eigenvalue $\lambda$, and the other eigenvalue is $\operatorname{tr}T-\lambda$. When $\Delta\ne0$, switching to the other solution requires only rational operations and no extraction of square roots.

## 2 An example in order three that can be worked out by hand

Prescribe only the third row of $A$ and the third column of $B$

$$
x_3^T=(1,2,1),\qquad y_3=(2,-1,t)^T.
$$

These are compatible. Take the second and third coordinates of each unknown vector as free variables. Direct elimination gives

$$
T=\begin{pmatrix}-1&3t/2\\ 1/2&-(t+3)/2\end{pmatrix},\qquad
\Delta=\frac{t^2+14t+1}{4}.
$$

The determinants of the four matrices $Q_{ij}$ are $1,(6-t)/2,-1/2,-1$, respectively. For $t=-1$, there are no real solutions in directions. For $t=-14$, there are the following two real solutions.

$$
A_1=\begin{pmatrix}9/2&-7&1\\ 3&25/2&-1/2\\ 1&2&1\end{pmatrix},
\quad
B_1=\begin{pmatrix}2&-5&2\\-1&-25/2&-1\\-7&-30&-14\end{pmatrix},
$$

$$
A_2=\begin{pmatrix}5&-6&1\\7/2&27/2&-1/2\\1&2&1\end{pmatrix},
\quad
B_2=\begin{pmatrix}2&-4&2\\-1&-12&-1\\-6&-28&-14\end{pmatrix}.
$$

These can be checked by direct multiplication. All four matrices are invertible and have no zero entries. In order three, fixing all the off-diagonal entries of $A$ generically gives a unique completion. Here we fix a different set of data, so the existence of two completions is consistent with that result.

## 3 Irreducibility of the double cover in arbitrary order

Let $R$ be the matrix of known rows of $A$ and $S$ the matrix of known columns of $B$. Restrict to the open set on which the $n-2$ linear conditions imposed by $R$ for each column index are independent. Each known column can then be chosen freely in a two-dimensional kernel. Hence the base space is a vector bundle over an open set and is smooth and irreducible of dimension

$$
n(n-2)+2(n-2)=n^2-4 .
$$

Require further that each $U_i$ have dimension exactly two and that all four matrices $Q_{ij}$ be invertible. We first show that this open set is nonempty in every order and that the discriminant is not a square in the function field of the base space.

**Increasing the order.** Start with known data of order $m$ and suppose that the rows of $R$ are independent. For the new index $m+1$, take

$$
R^+=\begin{pmatrix}R&0\\ r&d\end{pmatrix},\qquad
S^+=\begin{pmatrix}S&0\\ b&1\end{pmatrix},\qquad
b_k=-\frac{r y_k}{d-r_k}\quad(k\in K).
$$

Here $r$ is a general row vector outside the row space of $R$, with $d\ne0$ and $d\ne r_i$. These data are compatible. For each old column, the new row contributes one additional equation with coefficient $d-r_k$ on the new coordinate. For the new column, the coefficient matrix imposed by all known rows is $\binom{R}{r}$ with a zero column appended on the right. Thus all the required row-rank conditions hold. The new column forces the last coordinate of each of the two rows to be completed to vanish. The last coordinate of each of the two columns to be completed is likewise uniquely determined by $-r y_j/(d-r_j)$. Deleting the last coordinate recovers the original four two-dimensional spaces, and in compatible bases the four pairing matrices remain exactly the same.

Starting from the example of order three in Section 2 and repeatedly increasing the order gives the same $\Delta$ in every order. In particular, $\Delta$ has two simple zeros, and the matrices $Q_{ij}$ are invertible at both points. Bases can be chosen regularly in a neighborhood by using fixed nonvanishing minors. A change of bases multiplies the discriminant only by the square of a unit. Hence a simple zero along this parameter curve ensures that the discriminant also vanishes with multiplicity one along a divisor on the smooth ambient base space. Thus $\Delta$ cannot be a square in the function field.

It follows that after removing $\Delta=0$, the double cover parametrizing eigendirections is irreducible. More explicitly, the generic fiber is defined by an irreducible quadratic polynomial, both roots are simple, and local analytic continuation is possible everywhere. There is no component lying over a proper closed subset alone. Restoring the four nonzero rescaling factors preserves irreducibility and gives dimension $n^2$. This yields a nonempty irreducible open subset of the original solution set, which we denote by $\mathcal U_{12}$. Real examples with positive and negative discriminant can likewise be obtained by increasing the order, and the sign remains unchanged in a real neighborhood.

## 4 Proof that this open set lies on the principal component of the general diagonal completion problem

A further verification is needed here. The fact that both families have dimension $n^2$ does not suffice to identify them as the same component.

We prove that in every order there is a point of $\mathcal U_{12}$ at which both matrices are invertible and

$$
\det J_A\ne0,\qquad
J_A=\left(\frac{\partial F_j}{\partial a_{ii}}\right)_{j,i=1}^n,\quad
F_j=\det(A-\operatorname{diag}(Ae_j)).
$$

This condition allows the off-diagonal entries of $A$ to vary freely in a neighborhood. In order three, use the first pair in Section 2 for $t=-14$. The nonvanishing of the Jacobian determinant in order three follows from the three linear polynomials in [37](../global/order-three.md).

Suppose that in order $m$ we already have such a point $(A_0,B_0)$. Let $A(x)$ retain the off-diagonal entries of $A_0$ but have diagonal entries $x$. Denote their original values by $x^0$ and set $J_0=J_{A_0}$. Choose a general $r$ and a general $z\in\ker r$, and take

$$
q_0=A_0z,\qquad r A_0^{-1}q_1\ne0,\qquad q=q_0+\tau q_1.
$$

Consider

$$
\widetilde A=\begin{pmatrix}A(x)&\varepsilon q\\r&y\end{pmatrix}.
$$

Write $M_j(x)=A(x)-\operatorname{diag}(A(x)e_j)$. In a neighborhood where $y\ne r_j$ and $\det(A(x)-\varepsilon\operatorname{diag}q)\ne0$, for $\varepsilon\ne0$ rewrite [36, equation (1)](monodromy.md) as

$$
F_j(x)=\frac{\varepsilon r\operatorname{adj}(M_j(x))q}{y-r_j},\qquad
H=r(A(x)-\varepsilon\operatorname{diag}q)^{-1}q=0.
$$

The original last determinant equals $-\varepsilon\det(A(x)-\varepsilon\operatorname{diag}q)\,H$. At $\varepsilon=0$ the implicit function theorem below is applied to the auxiliary extension after division.

At $\varepsilon=\tau=0$, the choice $x=x^0$ solves the first $m$ equations, and the last expression also vanishes. First use the first $m$ equations to solve for $x$ as $x(\varepsilon,\tau,y)$. At $\varepsilon=0$, this function is identically $x^0$. Substitute it into $H$ to obtain $\bar H$. We have $\bar H_\tau(0,0,y)=rA_0^{-1}q_1\ne0$. Thus for any suitable fixed $y$, we can maintain the last equation by taking $\tau=\tau(\varepsilon)$.

It remains to verify that once all off-diagonal entries are fixed, the Jacobian with respect to the diagonal variables $(x,y)$ is invertible. After elimination using the first $m$ rows, it suffices to have $\bar H_y\ne0$, where $\tau$ is held fixed when taking the partial derivative. Write

$$
d_j=r\operatorname{adj}(M_j(x^0))q_0,\qquad
a_i=(rA_0^{-1})_i z_i,\qquad c^T=a^T J_0^{-1}.
$$

Direct differentiation gives

$$
x_\varepsilon(0,0,y)=J_0^{-1}\left(\frac{d_j}{y-r_j}\right)_j,\qquad
\bar H_y(\varepsilon,\tau(\varepsilon),y)
=\varepsilon\sum_j\frac{c_j d_j}{(y-r_j)^2}+O(\varepsilon^2).
$$

The second identity uses $H_x(0,0,x^0)=-a^T$ and the fact that for fixed $x$, $H$ itself does not involve $y$. Since $\bar H_y(0,\tau,y)$ vanishes identically, substituting $\tau(\varepsilon)$ does not change the first-order coefficient.

For general $r,z$, we can arrange that $d_j\ne0$ for every index. Indeed, the invertibility of $J_0$ ensures that each $M_j$ has rank exactly $m-1$, so its adjugate is the product of a nonzero column and a nonzero row. A general $r$ annihilates none of these columns and is not proportional to any of these rows after right multiplication by $A_0$. Thus a general $z$ in $\ker r$ is annihilated by none of the requisite rows. We may also require $a\ne0$, whence $c\ne0$. The poles $r_j$ in the preceding expression are distinct, and at least one double pole has a nonzero coefficient. We can therefore choose a general nonzero $y$ for which the leading term is nonzero. For sufficiently small nonzero $\varepsilon$, the diagonal Jacobian of the original determinant system is invertible, since we have only multiplied or divided equations by nonzero factors and performed invertible elimination.

Finally, check the limiting partner. At $\varepsilon=0$, the old columns are obtained by appending the last coordinate $-r y_j/(y-r_j)$ to the original kernel vectors $y_j$, and the new column is taken to be $e_{m+1}$. All kernels are one-dimensional, so the kernel vectors can be chosen continuously. Both limiting matrices are invertible, the known parts are precisely the data obtained by increasing the order in Section 3, and all the open conditions required for $\mathcal U_{12}$ are preserved. Thus sufficiently small nonzero $\varepsilon$ gives the desired example in the next order.

By the implicit function theorem and [the uniqueness result in 36](monodromy.md), the closure of $\mathcal U_{12}$ is precisely $\mathcal P_n$. In particular, every solution satisfying all the open conditions of Section 3 and having four nonzero vectors to be completed must lie on the principal component. Both completions of general compatible data are therefore invertible and have no zero entries, since these properties define a dense open subset of the principal component and the projection is generically finite modulo rescaling.

## 5 The two sides indeed determine the same component

Under the flip, the four completion spaces are interchanged, and the four bilinear forms are transposed with their indices interchanged. Thus both the invertibility of the four matrices and the existence of two distinct solutions in directions are preserved. We must also verify that after the flip the constraints imposed by the known rows on each column are independent. Equivalently, for each $i$, the $n-2$ vectors $H_{ik}y_k\ (k\in K)$ must be independent.

This is a nonempty open condition on the irreducible base space of Section 3. Take all known rows to consist entirely of ones and all known columns to equal the same vector $v$, where $v_k=1\ (k\in K)$, $v_1,v_2\ne0$, and $\sum v_i=1$. The known equations hold, and the constraint vectors imposed by the known rows are $\mathbf1-e_k$, which are linearly independent. On the other side, $H_{ik}y_k=v-v_i e_k$. Examining first the initial two coordinates and then the coordinates in $K$ shows that these vectors are also linearly independent. This open condition therefore intersects the nonempty open set of Section 3.

Thus the flip sends a general point back into $\mathcal U_{12}$, and hence

$$
\boxed{(A,B)\in\mathcal P_n\iff (B^T,A^T)\in\mathcal P_n.}
$$

Consequently, a general point of this same component has three properties.

- Viewed from $A$, each column kernel is a line. Viewed from $B$, the left kernel for each row is likewise a line. Fixing either matrix leaves only independent rescalings of the other.
- For the respective off-diagonal data on the two sides, both projections are dominant, with the same counts and monodromy groups.
- When two rows on one side and two columns with the same indices on the other are omitted, each pair of indices gives a quadratic completion problem. A general point passes all $\binom n2$ tests simultaneously because the intersection of finitely many dense open sets is dense and open.

If there is any irreducible component other than the principal component with neither zero rows nor zero columns, its general point must violate at least one open condition for every pair of indices. This necessary condition specifies where to look next for components that may have been missed. It does not by itself prove that no other components exist.

Computations can be performed using the mixed function in [core.py](../../coincidence/core.py).
