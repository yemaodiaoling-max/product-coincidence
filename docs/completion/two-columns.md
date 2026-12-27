# Off-diagonal entries of both matrices and recovery from two columns

[Contents](../README.md) · D038 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/two-columns.md)

Throughout, the equation is $AB=A\circ B$. Write

$$
A=X+\operatorname{diag}d,\qquad B=Y+\operatorname{diag}e,
\qquad x_{ii}=y_{ii}=0.
$$

Fix $X$ and require that $B$ have no zero columns. By the [derangement completion theorem](generic-pairs.md), general complex data admit $D_n-1$ completions up to independent rescaling of the columns of $B$. There are 8 completions in order four, 43 in order five, and 264 in order six.

**Theorem A Any two columns suffice.** Let $n\ge4$. For general $X$, fix any two columns $j,k$ in advance. The directions of these two columns of $Y$ alone distinguish all $D_n-1$ completions. Recovering $d$ requires only solving a linear system in two unknowns and then back-substituting row by row. Neither diagonal entry need be given. Any pair of columns works, simultaneously for all solutions with the same $X$.

Here “general” means belonging to some nonempty Zariski open set. The recovery algorithm also works over the reals, and its applicability can be checked directly from the given data. The advantage of having two directions is that only linear equations are needed. If the sole objective is to distinguish the completions, one known direction also suffices, as shown in Section 3.

**Theorem B When the off-diagonal entries of both matrices are given.** This theorem initially allows zero columns in the partner. For any zero pattern, the set of completions is either empty or an affine space whose dimension can be computed one connected component at a time. If $n\ge3$ and all off-diagonal entries of both matrices are nonzero, the set of completions can only be empty, a single point, or a line. No line occurs in order three. For every $n\ge4$, there are examples of lines containing solutions in which both matrices are entrywise nonzero and invertible. The locus of such exceptions in the full complex solution set has dimension at most $n^2-1$ and cannot itself form an irreducible component.

## 1 Computational procedure

Let $c_{ij}=x_{ij}y_{ij}-(XY)_{ij}$. Expanding the original equation gives

$$
\boxed{\quad (XY)_{ii}=0,\qquad y_{ij}d_i+x_{ij}e_j=c_{ij}\quad(i\ne j).\quad} \tag{1}
$$

Computing $(XY)_{ij}$ on the right requires only the row of $X$ indexed by $i$ and the column of $Y$ indexed by $j$. In particular, processing a given column requires no other column of $Y$.

### Given the directions of two columns

Choose an arbitrary nonzero representative of each direction and first check the corresponding conditions $(XY)_{jj}=(XY)_{kk}=0$. In what follows, assume that the off-diagonal parts of both columns are entrywise nonzero. Set

$$
r_{ij}=\frac{x_{ij}}{y_{ij}},\qquad h_{ij}=\frac{c_{ij}}{y_{ij}}.
$$

For each $i\notin\{j,k\}$, form the equation

$$
r_{ij}e_j-r_{ik}e_k=h_{ij}-h_{ik}. \tag{2}
$$

If we can find two distinct rows $i,\ell\notin\{j,k\}$ such that

$$
\boxed{\quad r_{ij}r_{\ell k}\ne r_{ik}r_{\ell j},\quad} \tag{3}
$$

then we can solve for $e_j,e_k$ and set

$$
d_i=h_{ij}-r_{ij}e_j\quad(i\ne j),\qquad d_j=h_{jk}-r_{jk}e_k.
$$

Rescaling a column representative rescales the corresponding entry of $e$ by the same factor and leaves $d$ unchanged. If the input is not known to come from an actual solution, also check (2) in all remaining rows. Finally, for each remaining column $m$, compute

$$
K_m=\ker(A-\operatorname{diag}(A\mathbf e_m)).
$$

If $B$ is required to have no zero columns, each $K_m$ must be nonzero, and any nonzero vector in it will do. For general data, each $K_m$ is one-dimensional.

### Given all off-diagonal entries of both matrices, including zeros

First check all the conditions $(XY)_{ii}=0$. Construct a bipartite graph with $d_1,\ldots,d_n$ on the left and $e_1,\ldots,e_n$ on the right. For each $i\ne j$, process (1) as follows.

- If both coefficients are nonzero, draw an edge. The value at either endpoint can be expressed as an affine function of the value at the other endpoint, with nonzero slope.
- If exactly one coefficient is nonzero, prescribe the value at the corresponding vertex directly.
- If both coefficients are zero, require $c_{ij}=0$.

Choose a root in each connected component, assign it the value $t$, and follow a spanning tree to express every vertex value as an affine function of $t$. Substitute these expressions into the remaining edge equations and the prescribed-value constraints. Each gives an identity, a contradiction, or a prescribed value of $t$. Treat isolated vertices in the same way. If there are no contradictions and the prescribed values are consistent, the number of roots whose values remain undetermined is the dimension of the space of all completions. This proves the first part of Theorem B. Here $\mathbf e_m$ denotes the standard basis vector. If $B$ must have no zero columns, also remove the hyperplanes $e_j=0$ for every $j$ with $Y_{\bullet j}=0$. The remaining open subset may be empty.

## 2 An exact criterion for the occurrence of a line

Throughout this section, assume that $n\ge3$, that all off-diagonal entries of $X,Y$ are nonzero, and that at least one completion exists. The graph is the complete bipartite graph with the diagonal matching removed and is therefore connected. Thus the space of completions has dimension at most one. Let $(\alpha,\beta)$ be the difference between two distinct completions. Then

$$
y_{ij}\alpha_i+x_{ij}\beta_j=0\qquad(i\ne j).
$$

By connectedness, every coordinate of a nonzero difference is nonzero. Setting $u_i=1/\alpha_i,\ v_j=-\beta_j$ gives the equivalent condition

$$
\boxed{\quad \text{the completion is not unique}
\iff y_{ij}=u_i v_j x_{ij}\quad(i\ne j),\qquad u_i v_j\ne0.\quad} \tag{4}
$$

Under the condition on the right, all completions are given by $(d+tu^{-1},e-tv)$, where $u^{-1}$ denotes the entrywise reciprocal. Moreover,

$$
0=(XY)_{ii}=v_i\sum_{k\ne i}x_{ik}x_{ki}u_k,\qquad
\boxed{(X\circ X^T)u=0.}
$$

This is precisely the matrix that appears at the point at infinity in the [completion theorem](generic-pairs.md). When it is invertible, $X$ alone guarantees that each $Y$ satisfying the hypotheses of this section admits at most one completion. In order three, this matrix has determinant $2\prod_{i\ne j}x_{ij}$, ruling out lines over both the real and the complex numbers.

For $n\ge4$, **recovery by (3) is possible from at least one pair of columns if and only if the two-sided completion is unique.** One implication follows immediately from (4). Conversely, if (3) fails for every pair of columns, then $r_{ij}/r_{ik}=\rho_{jk}$ is independent of $i\notin\{j,k\}$. For any three columns, there is a common admissible row outside the three column indices, so $\rho_{jk}\rho_{km}=\rho_{jm}$. Fixing a reference column, we may write $\rho_{jk}=s_j/s_k$. Thus $r_{ij}/s_j$ is constant within each row, giving (4).

## 3 Why any two columns chosen in advance work

[Paper 36](monodromy.md) proves that the $D_n-1$ completions for general data all lie on a single irreducible component that dominates the space of $X$. For general $X$, we have $\det(X\circ X^T)\ne0$. For example, this determinant is nonzero when all off-diagonal entries are 1. By Section 2, at a general point of this component at least one pair of columns satisfies (3). Here and in the appendix we use the entrywise nonvanishing conclusion of [D006, Theorem 1](generic-pairs.md), which holds for every solution over general data.

For each specified pair of columns, the existence of two rows witnessing (3) is an open condition. Simultaneous permutations of the indices preserve the unique principal component, so every pair of columns gives a nonempty open set. By irreducibility, the intersection of these open sets is again a dense open set.

Finally, failure of the test is invariant under independent rescaling of the columns of $B$. After projectivizing the individual columns, the projection to the space of $X$ is generically finite. Hence the proper closed subset of the principal component on which the test fails cannot dominate the space of $X$. For general $X$, **all completions simultaneously pass the test for every pair of columns**. This proves Theorem A. At the end of the paper we give another proof using only linear elimination and induction on the order, independent of Paper 36.

### Distinguishing completions versus computing them

[Paper 36](monodromy.md) also shows that even less information suffices. For general data, the ratio of two off-diagonal entries chosen in advance in a single column already distinguishes all completions. Given the direction of the entire off-diagonal part of that column, we can also construct an algorithm directly using univariate polynomials.

Suppose without loss of generality that the first column is given. In (1), set $e_1=t$, $d_1=s$, and $d_i=h_{i1}-r_{i1}t$ ($i\ge2$). Since the data come from an actual solution, the conditions for the first column are already satisfied. Write $A(t,s)=X+\operatorname{diag}d$. The remaining columns require

$$
F_j(t,s)=\det\big(A(t,s)-\operatorname{diag}(A(t,s)\mathbf e_j)\big)
=a_j(t)s+b_j(t)=0,\qquad 2\le j\le n .
$$

Since every nonzero term in the permutation expansion of the determinant uses at least two off-diagonal positions, $\deg a_j\le n-3$ and $\deg b_j\le n-2$. Take the greatest common divisor of all $a_j b_k-a_k b_j$. The polynomials involved have degree at most $2n-5$. For general $X$ and an input direction arising from an actual solution, the greatest common divisor has degree exactly one. Its monic normalization immediately gives $t$, after which back-substitution gives $s$.

Here is the proof. At any finite $t$, the coefficients $a_j(t)$ cannot all vanish. Otherwise, setting $d_1$ to infinity while keeping the remaining $d_i$ finite would give another boundary point of the completion equations, contrary to the uniqueness of the boundary point $(\infty,\ldots,\infty)$ stated in [Paper 06](generic-pairs.md). Thus every common root of the minors yields a finite completion. Since the given direction already distinguishes all completions, there is only one common root. If all the minors vanished to order at least two at this root, choose an index with $a_j\ne0$ at the root and set $s(t)=-b_j(t)/a_j(t)$. Then the first derivatives of all $F_k$ along this curve would vanish at the root. But $d_i'(t)=-r_{i1}\ne0$ ($i\ge2$), contradicting the fact that for general data all completions are isolated points and the Jacobian with respect to the diagonal variables is invertible at each of them. Hence the greatest common divisor has degree one.

The advantage of the two-column method is its low computational cost. It recovers $A$ using only the two given columns, without even expanding a determinant.

## 4 Exceptional lines do exist

Let $n=p+q$ with $p,q\ge2$, and set

$$
a=\sqrt{q(q-1)},\quad b=-\sqrt{p(p-1)},\quad s=pa+qb,\quad
r=\sqrt{s^2+(p-1)(q-1)},\quad c=s+r,\quad f=s-r.
$$

Let $J$ denote the all-ones matrix, with subscripts indicating its dimensions. Set

$$
P=\begin{pmatrix}aJ_p&cJ_{p\times q}\\fJ_{q\times p}&bJ_q\end{pmatrix},
\qquad T=\operatorname{diag}(rI_p,0_q).
$$

Then every real $t$ gives a solution pair

$$
\boxed{\quad A_t=P+T+tI,\qquad B_t=P-T-tI.\quad}
$$

Indeed, writing $S=T+tI$, we obtain $P^2+[T,P]-S^2$ for the ordinary product and $P\circ P-S^2$ for the Hadamard product. In the two diagonal blocks we have

$$
pa^2+qcf=a^2,\qquad pcf+qb^2=b^2,
$$

since $cf=-(p-1)(q-1)$. In the upper right and lower left blocks we have $sc+rc=c^2$ and $sf-rf=f^2$, respectively. Thus the two products agree.

Every off-diagonal entry is nonzero. As polynomials in $t$, the two determinants have leading terms $t^n,(-t)^n$, respectively, and every diagonal entry is a nonconstant affine function of $t$. Hence for all but finitely many values of $t$, both matrices are invertible and entrywise nonzero. The entire line shares exactly the same $X,Y$.

## 5 The locus swept out by the lines does not form a separate irreducible component

We now work over the complex numbers. We consider only the dimension of the locus of solution pairs $(A,B)$ for which all off-diagonal entries of both matrices are nonzero and the completion is not unique. Order three has already been ruled out, so assume $n\ge4$.

In (4), normalize by setting $u_1=1$. Left-multiply $A$ by $\operatorname{diag}u$ and right-multiply $B$ by $\operatorname{diag}(v^{-1})$. The resulting pair is still a solution, and the two off-diagonal parts are now identical. Denote their common value by $Z$. Recovering the original pair requires at most $2n-1$ scaling parameters.

Equation (1) gives

$$
(Z^2)_{ii}=0,\qquad H_{ij}=z_{ij}-\frac{(Z^2)_{ij}}{z_{ij}}=d'_i+e'_j\quad(i\ne j).
$$

First consider only the first set of conditions. Set $p_{ij}=p_{ji}=z_{ij}z_{ji}$. Then $\sum_{j\ne i}p_{ij}=0$. These $n$ linear conditions are independent, since any linear dependence among them would give $\alpha_i+\alpha_j=0$ for all $i\ne j$, forcing $\alpha=0$. Within this linear kernel, require $p_{ij}\ne0$ for every pair. Then, for each undirected edge, choose an arbitrary nonzero value $z_{ij}$ for one orientation to recover $Z$. Thus this locus is irreducible of dimension $n(n-1)-n$.

The second set of conditions requires, at a minimum,

$$
H_{13}-H_{14}-H_{23}+H_{24}=0.
$$

This is not an identity. Under diagonal conjugation $Z\mapsto L Z L^{-1}$ with $L=\operatorname{diag}(\ell_i)$, the first set of conditions and all the ratios $(Z^2)_{ij}/z_{ij}$ remain unchanged. The four entries $z_{ij}$, however, are multiplied by four distinct Laurent monomials $\ell_i/\ell_j$, all of which occur with nonzero coefficients. Hence the left-hand side is not identically zero. The dimension drops by at least one more.

For fixed $Z$, the two diagonals together contribute at most one dimension. Adding back the scaling parameters gives

$$
\dim\{(A,B):\text{all off-diagonal entries nonzero, two-sided completion nonunique}\}
\le n(n-1)-n-1+1+(2n-1)=n^2-1.
$$

On the other hand, the full solution set is defined in $2n^2$ variables by $n^2$ equations, so every irreducible component has dimension at least $n^2$. Thus a general point of any irreducible component meeting the open set where all off-diagonal entries of both matrices are nonzero can be recovered uniquely and rationally from those entries. This conclusion also applies to components for which it is not yet known whether they dominate the space of $X$. For these components, Section 2 guarantees that some pair of columns works. The assertion in Section 3 that “any two columns chosen in advance” work is made only for general $X$.

This paper proves only the recovery and dimension results stated above. We draw no inference from them about the irreducibility of the full solution set or the total number of irreducible components, nor do we claim priority in the literature.

## Appendix An independent proof of Theorem A

Section 2 gives us “at least one pair.” To prove Theorem A, we must rule out the possibility that some completion happens to fail the test on the columns chosen in advance. The following proof does not rely on the monodromy group.

By permuting the indices, it suffices to consider columns $1,2$. If no pair of admissible rows satisfies (3), the ratios $y_{ij}/x_{ij}$ in the two columns are proportional on the common rows $i\ge3$. After rescaling the two columns independently, we may write

$$
y_{ij}=u_i x_{ij},\qquad j\in\{1,2\},\ i\ne j.
$$

Rows 1 and 2 each have only one visible position, so the same representation applies there as well. All the $u_i$ are nonzero. Set

$$
U=\operatorname{diag}u,\qquad V=XUX,\qquad
g_{ij}=u_i x_{ij}-\frac{V_{ij}}{x_{ij}}\qquad(j=1,2,\ i\ne j).
$$

Equation (1) gives $u_i d_i+e_j=g_{ij}$. Writing $c=e_1-e_2$, we obtain the necessary conditions

$$
V_{11}=V_{22}=0,\qquad
g_{i1}-g_{i2}=c\quad(3\le i\le n). \tag{5}
$$

This is a system of $n$ homogeneous linear equations in $(u_1,\ldots,u_n,c)$. If its rank is $n$, it suffices to fix any nonzero kernel vector, since a common factor can be absorbed by rescaling both columns together. This leaves only one unknown $t=e_1$, and the diagonal is given by

$$
d_1(t)=\frac{g_{12}-t+c}{u_1},\qquad
d_i(t)=\frac{g_{i1}-t}{u_i}\quad(i\ge2). \tag{6}
$$

Let $A(t)=X+\operatorname{diag}d(t)$ and denote the standard basis vectors by $\mathbf e_j$. For columns 3 and 4 both to be nonzero, we must have

$$
F_3(t)=F_4(t)=0,\qquad
F_j(t)=\det\bigl(A(t)-\operatorname{diag}(A(t)\mathbf e_j)\bigr). \tag{7}
$$

Each $F_j$ has degree at most $n-2$, since the $(j,j)$ entry of the matrix in the determinant is zero and every nonzero term in the permutation expansion uses at least two off-diagonal entries.

**One witness in each order suffices.** We require that (5) have rank $n$, that the kernel vector satisfy $u_i\ne0$ for every index, and that $F_3,F_4$ both have degree $n-2$ and have no common complex root. These are all open conditions. On a coordinate chart defined by a nonvanishing maximal minor, the kernel vector can be chosen to depend rationally on the entries. The last two conditions are expressed by the nonvanishing of the leading coefficients and the resultant. To construct a witness, only the off-diagonal entries in columns 1 and 2 of $X$ need be nonzero. Zeros are allowed elsewhere. Once a witness exists, the conditions hold for general $X$ as well.

**A witness of order four.** Take

$$
X=\begin{pmatrix}
0&1&2&3\\2&0&1&3\\2&3&0&1\\3&1&2&0
\end{pmatrix}.
$$

The coefficient matrix of (5) is

$$
\begin{pmatrix}
0&2&4&9&0\\
2&0&3&3&0\\
2/3&-3&-1&-7/6&-1\\
3&-2/3&14/3&2&-1
\end{pmatrix},
$$

It has row rank 4, and its kernel is spanned by $(-30,-25,26,-6,36)$. Substitution into (6) gives

$$
d(t)=\left(\frac t{30}+\frac{22}5,\ \frac t{25}+\frac{49}{25},\
\frac{68}{13}-\frac t{26},\ \frac t6+6\right).
$$

Direct expansion of (7) gives

$$
F_3=-\frac{69t^2-826t+2832}{1500},\qquad
F_4=\frac{293t^2-27512t+469644}{19500}.
$$

The first quadratic has negative discriminant, and the second is not proportional to it. Hence these two quadratics with real coefficients have no common complex root.

**Increasing the order by one.** Suppose we have a witness of order $m$ and denote the new index by $N=m+1$. Take

$$
X'=\begin{pmatrix}X&0\\ z^T&0\end{pmatrix},\qquad
z=(\alpha,\beta,z_3,\ldots,z_m)^T.
$$

Choose $\alpha,\beta$ so that

$$
\alpha\beta(\alpha-\beta)\ne0,\qquad
x_{31}/\alpha\ne x_{32}/\beta.
$$

The original rows of (5) are unchanged, and one new row is added

$$
(\alpha-\beta)u_N
=c+\sum_{\ell=1}^m z_\ell u_\ell
\left(\frac{x_{\ell1}}{\alpha}-\frac{x_{\ell2}}{\beta}\right).
$$

Hence the rank increases by one. The new coordinate $u_N$ is an affine function of $z_3,\ldots,z_m$ in which the coefficient of $z_3$ is nonzero. Set

$$
g_{N1}=\alpha u_N-\frac1\alpha\sum_{\ell=1}^m z_\ell u_\ell x_{\ell1},
\qquad d_N(t)=\frac{g_{N1}-t}{u_N}.
$$

The block determinant formula gives

$$
F'_j(t)=F_j(t)\bigl(d_N(t)-z_j\bigr),\qquad j=3,4.
$$

The new roots are $\tau_j=g_{N1}-u_N z_j$. Neither root is a constant function. In $\tau_3$ the coefficient of $z_3^2$ is nonzero, and in $\tau_4$ the coefficient of $z_3z_4$ is nonzero. For general $z_3,\ldots,z_m$, we can simultaneously ensure that $u_N\ne0$, that $z_3\ne z_4$, and that both new roots avoid all the old roots. Moreover, $\tau_3-\tau_4=u_N(z_4-z_3)\ne0$, so the degree and coprimality conditions still hold in the new order. This completes the induction.

Thus for general $X$, failure of the test for columns 1 and 2 would force a common root in (7), a contradiction. Intersecting the finitely many nonempty open sets for all column pairs with the open set from the [generic completion theorem](generic-pairs.md) still yields a nonempty open set. Hence every pair of columns satisfies (3) for every completion, proving Theorem A.
