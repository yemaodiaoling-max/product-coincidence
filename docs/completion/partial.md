# Partial diagonal completion and derangement numbers

[Contents](../README.md) · D007 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/partial.md)

The combinatorial numbers $R(k,t)$ used below appear in [OEIS A047920](https://oeis.org/A047920) as $T(k,t)$. The first inclusion–exclusion formula appears in the formula by Philippe Deléham in that entry, and the permutation interpretation appears in the comment by Robert Ferreol. Our aim here is to prove when the completion problem yields these numbers.

Let $n\ge3$ and fix all off-diagonal entries of a matrix $A$. Choose two index sets $I,J\subseteq[n]$.

- $I$ specifies the diagonal entries that may be changed. All other diagonal entries are fixed in advance.
- $J$ specifies the columns of $B$ that are required to be nonzero. All other columns are set to zero.

A choice of diagonal entries for which $AB=A\circ B$ holds is called a completion. Two choices of $B$ are identified if they differ only by independent column scalings. Throughout, the fixed data are general complex numbers, meaning that they lie outside some proper Zariski closed subset.

## 1 The counting theorem

Write $k=|I|$, $m=|J|$, and $t=|I\cap J|$. Set $D_0=1$ and $D_1=0$.

$$
R(k,t)=\sum_{r=0}^t(-1)^r\binom tr(k-r)!
      =\sum_{r=0}^{k-t}\binom{k-t}rD_{k-r}.
$$

**Theorem 2** The completion space falls into the following three cases.

| Condition | Solutions for the diagonal entries |
|---|---|
| $m>k$ | No solutions |
| $m=k$ | Exactly $R(k,t)-\mathbf1_{k=n}$ distinct simple solutions |
| $m<k$ | Nonempty, with every irreducible component of dimension $k-m$ |

In the finite nonempty case, each completion uniquely determines the lines spanned by the nonzero columns of $B$. The matrix $A$ is invertible and has no zero entries. The prescribed $m$ columns are linearly independent and have no zero entries, and no other column can be nonzero. In positive dimension, these properties hold at a general point of each irreducible component. The proofs of invertibility and entrywise nonvanishing use [Theorem 1](generic-pairs.md), whereas the count itself requires only the original paper.

For example, in a matrix of order six, fix the last three diagonal entries and leave the first three free. Vary only the choice of the three columns required to be nonzero.

| $J$ | Number of common indices | Number of completions |
|---|---:|---:|
| $\{4,5,6\}$ | 0 | 6 |
| $\{1,5,6\}$ | 1 | 4 |
| $\{1,2,6\}$ | 2 | 3 |
| $\{1,2,3\}$ | 3 | 2 |

The role of the boundary is also apparent with four free entries. In order five, fixing $x_5$ and requiring the first four columns to be nonzero gives $9$ solutions. Requiring instead that columns $1,2,3,5$ be nonzero gives $11$ solutions. In order four, leaving all diagonal entries free and requiring all four columns to be nonzero gives only $8$ solutions.

## 2 A geometric lemma

Write $X=(\mathbb P^1)^n$ and $F_j=\det(A-\operatorname{diag}(Ae_j))$, homogenizing to degree one in each coordinate $i\ne j$. Set

$$
Y_J=V(F_j:j\in J),\quad Z=Y_{[n]},\quad
L_j=\sum_{i\ne j}h_i,\quad p=(\infty,\ldots,\infty).
$$

Here $h_i$ is the divisor class obtained by fixing coordinate $i$. The original paper shows that $Z$ consists of $D_n$ simple points, of which only $p$ lies on the boundary.

**Lemma** If $J\subsetneq[n]$, then $Y_J$ is a reduced complete intersection of pure dimension $n-m$. Every irreducible component passes through a point of $Z$, and no irreducible component lies entirely in the boundary.

**Proof** Starting with $Z$, we proceed by induction on increasing $d=n-m$. Take an irreducible component $C$. We have $\dim C\ge d$. Choose $a\notin J$.

If $C$ is disjoint from $F_a=0$, then after we forget coordinate $a$, the image of $C$ under the Segre embedding avoids a hyperplane. The image is both projective and affine and must therefore be a point. Thus $C$ is a coordinate line along which only $x_a$ varies, which is possible only when $d=1$.

To rule out such a line, we need only the full system of order one less. When the order drops from three to two, each homogenized equation is a nonzero multiple of the homogenizing variable of the other coordinate. Their only solution is the simple point at infinity. For $i\ne a$, write the homogeneous form
$F_i=X_aP_i+U_aQ_i$, where $x_a=X_a/U_a$. If the entire line satisfies the equations, then $P_i=Q_i=0$ for every index at the base point. The equations $P_i=0$ are precisely the full system obtained by deleting index $a$. If all coordinates of the base point are infinite, then $Q_i=-a_{ia}a_{ai}\ne0$. If the base point is a finite simple point $y$, denote the matrix obtained by deleting index $a$ by $M_i^-$ and the remaining parts of row and column $a$ by $\omega,\rho$, respectively. Then

$$
Q_i(y)=-\omega\operatorname{adj}(M_i^-(y))\rho.
$$

Simplicity of the points of the smaller system ensures that the adjugate is nonzero. There are only finitely many base points, so general $\omega,\rho$ avoid all these zero values simultaneously.

Consequently, $C$ meets $F_a=0$. The intersection has dimension at least $\dim C-1$, whereas $Y_{J\cup\{a\}}$ has pure dimension $d-1$. Hence $\dim C=d$, and the intersection contains an irreducible component of the latter variety. By induction, $C$ contains a solution of the full system. At this point, every subset of the rows of the full Jacobian is linearly independent, so $Y_J$ is smooth there. Every irreducible component contains such a point and is therefore generically reduced. The number of equations equals the codimension, the ambient variety is smooth, and a complete intersection has no embedded components. Hence the entire scheme is reduced.

If $C$ lies in the boundary, the only solution of the full system through which it can pass is $p$. In the coordinates $u_i=1/x_i$, the full Jacobian is $-P$, where $P_{ii}=0$ and $P_{ij}=a_{ij}a_{ji}$. The vector

$$
v=P^{-1}e_a\in T_pY_J
$$

generically has no zero components. This can be verified by setting all off-diagonal entries equal to $1$, in which case $P^{-1}=\mathbf1\mathbf1^T/(n-1)-I_n$. Since $Y_J$ is smooth at $p$, the irreducible component $C$ cannot be contained in any of the hypersurfaces $u_i=0$. This completes the proof.

**Additional properties** At a general point of each irreducible component, the requirements on $A,B$ in Theorem 2 hold. For a component passing through a finite solution of the full system, this follows from Theorem 1 and openness. For a component passing through $p$, take a smooth arc with tangent vector $v$, written as $u=sv+O(s^2)$. In $M_j$, multiply every row except row $j$ by the corresponding $u_i$. The limiting kernel is $\langle e_j\rangle$, so the selected kernel lines are independent. After normalizing $(\beta_j)_j=1$, we obtain

$$
(\beta_j)_i=-s\,v_i a_{ij}+O(s^2)\quad(i\ne j).
$$

Along the arc, $A$ tends to the identity matrix after its rows are multiplied by the corresponding $u_i$. This gives the required open conditions. For each omitted index $a\notin J$, the extra equation cuts out $Y_{J\cup\{a\}}$ of dimension $n-m-1$, which cannot contain a component of $Y_J$. Remove the finite union of these closed sets.

## 3 Projection and counting

Consider the projection $\pi:Y_J\to(\mathbb P^1)^{I^c}$ that records the prescribed diagonal entries. If $m>k$, the dimension $n-m$ of the source is less than the dimension $n-k$ of the target, so the general fiber is empty.

Suppose that $m=k<n$. The source and target have the same dimension. The images of the nondominant irreducible components, the boundary, the singular locus, and the closed locus where the additional properties fail all lie in proper closed subsets. For each dominant irreducible component, the general fiber in characteristic zero consists of finitely many simple points. This also follows from the fact that the extension of function fields is finite and separable. Thus the general fiber lies entirely in the affine part, and its cardinality is

$$
[h_1\cdots h_n]\,
\prod_{j\in J}\left(\sum_{i\ne j}h_i\right)
\prod_{h\notin I}h_h,\qquad h_i^2=0.
$$

From each remaining equation we must select a distinct index $i\in I$ different from the index of the equation itself. Equivalently, we count bijections $\sigma:J\to I$ satisfying $\sigma(j)\ne j$. There are exactly $t$ forbidden positions, so inclusion–exclusion gives the first formula. Pair the remaining labels on the two sides arbitrarily and relabel them. Counting according to which of the $k-t$ permissible fixed points are actually fixed gives the second formula.

When $m=k=n$, the projection does not eliminate $p$. The original paper shows that this is the unique boundary point and that it is simple, so we subtract one only in this case. At a finite simple point, $\partial(F_j)_{j\in J}/\partial(x_i)_{i\in I}$ is invertible, and each $M_j$ has at least one nonzero minor of order $(n-1)$. Hence its kernel is exactly one-dimensional.

Suppose that $m<k$. Fix a further $k-m$ diagonal entries, leaving $I'\subset I$ with $|I'|=m$. We can always arrange that $R(m,|I'\cap J|)>0$. For $m\ge2$, use $D_m>0$. For $m=1$, leave free an index different from that of the required column. The case $m=0$ is immediate. Thus the original projection is dominant and its general fiber is nonempty. The general fiber of each dominant irreducible component has dimension $k-m$, and the fiber itself is defined by $m$ equations. By the height theorem, each of its irreducible components has dimension at least $k-m$. The same dimension argument shows that neither the boundary nor the exceptional locus contains an entire irreducible component of the general fiber. Requiring any additional column to be nonzero either lowers the dimension by at least one or makes the solution set empty. This proves the theorem. $\square$

## 4 Three corollaries

**Parity of the number of real solutions** Suppose that the given data are general real numbers and that $1\le k=m<n$. Nonreal solutions occur in conjugate pairs, so

$$
\#\{\text{real completions}\}\equiv R(k,t)\equiv
\begin{cases}
0&t\le k-2,\\
1&t=k-1,\\
k+1&t=k
\end{cases}\pmod 2.
$$

Only $0!,1!$ contribute to the inclusion–exclusion formula. In particular, if the index sets of the required columns and the variable diagonal entries differ by just one replacement, at least one real solution is guaranteed. For the full system, we have $D_n-1\equiv n\pmod2$, so there must be a real solution in every odd order. For each real completion, the kernel lines admit real representatives.

**A sharp upper bound for special data** Even for highly special fixed data, when $m=k$ the sum of the local multiplicities of the isolated affine complex solutions is at most $R(k,t)-\mathbf1_{k=n}$. Choose pairwise disjoint small balls around the isolated zeros such that the equations have no common zero on their boundary spheres. Small perturbations preserve the total multiplicity of the complex zeros in each ball by invariance of the local mapping degree. Perturbing to general data gives the upper bound. When positive-dimensional families of solutions occur, only isolated points are counted here.

**The curve obtained by omitting a single equation** Let $J=[n]\setminus\{a\}$. Fixing $x_i$ at a general value leaves the following number of points on the curve

$$
d_i=\begin{cases}
D_{n-1}&i=a,\\
D_{n-1}+D_{n-2}&i\ne a.
\end{cases}
$$

Thus the intersection number obtained by restoring $F_a$ is $\sum_{i\ne a}d_i=(n-1)(D_{n-1}+D_{n-2})=D_n$. The recurrence for the derangement numbers can therefore also be read off directly from the coordinate projections of a single curve.

By the adjunction formula for complete intersections, the class of the dualizing sheaf of the curve is the restriction of $(n-3)h_a+(n-4)\sum_{i\ne a}h_i$, so the arithmetic genus satisfies

$$
\boxed{2p_a-2=(n-3)D_{n-1}+(n-4)D_n.}
$$

For $n=3,4,5,6$, the arithmetic genera are $0,2,32,332$, respectively. Here we use the arithmetic genus $1-\chi(\mathcal O_C)$ without assuming that the curve is smooth or irreducible.

## 5 A weighted identity involving only solutions of the full system

Let $S$ be the set of finite solutions of the full system, and let $J_F(x)=\det(\partial F_j/\partial x_i)_{j,i=1}^n$. For any polynomial of degree at most $n-3$ in each variable, say $Q$, we have

$$
\boxed{\displaystyle
\sum_{x\in S}\frac{Q(x)}{J_F(x)}
=-\frac{[x_1^{n-3}\cdots x_n^{n-3}]Q}{\det P}.}
$$

**Proof** Consider the meromorphic differential form on $X$
$$
\omega=\frac{Q(x)\,dx_1\wedge\cdots\wedge dx_n}{F_1\cdots F_n}.
$$
The total homogenizing degree of the denominator in each variable is $n-1$. The differential accounts for two degrees, so there are no additional poles along the boundary. In the coordinate chart at $p$, the coefficient in the numerator is
$(-1)^n\prod_i u_i^{n-3}Q(1/u)$, the denominator is the product of the $\widehat F_j$, and the Jacobian determinant is $\det(-P)$. The residue at this point is therefore the indicated leading coefficient divided by $\det P$. The residue at a finite simple point is $Q/J_F$. The result follows from the [global residue theorem, Theorem 2.8](https://academicweb.nd.edu/~lnicolae/residues.pdf#page=10). $\square$

In order four, the sum of $1/J_F$ over the eight points is zero, whereas the sum weighted by $x_1x_2x_3x_4$ is $-1/\det P$.

**Value-avoidance corollary** Let $E_i\subset\mathbb C$ be arbitrary finite sets with $|E_i|\le n-3$. The conditions $x_i\notin E_i$ can be satisfied simultaneously by at least

$$
1+\sum_i(n-3-|E_i|)
$$

solutions of the full system. Take $Q=\prod_i\prod_{a\in E_i}(x_i-a)$ and bring the degree in each variable up to the bound by adjoining further linear factors of the same form. If the number of remaining solutions were no greater than the number of unused factors, we could use one factor to eliminate each remaining solution, making the left-hand side zero while the right-hand side would be $-1/\det P$. This is a contradiction.

This corollary requires only that the full system have the specified simple boundary point and that all other points be finite and simple. The forbidden values may be chosen after the solutions are known.
