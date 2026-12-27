# Components and exact point counts in order three

[Contents](../README.md) · D037 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/order-three.md)

We give independent proofs of the number of irreducible components in order three and the point count over finite fields. The former does not use point counting, and the latter does not presuppose the number of components.

For a matrix $A$, write

$$
M_j(A)=A-\operatorname{diag}(Ae_j),\qquad
F_j=\det M_j(A),\qquad d_j=\dim\ker M_j(A).
$$

If $B=[b_1,b_2,b_3]$, then $AB=A\circ B$ is equivalent to $M_j(A)b_j=0$ for all $j$. For fixed $A$, the number of degrees of freedom of $B$ is precisely $d_1+d_2+d_3$.

## 1 Exactly 21 irreducible components over the complex numbers

**Theorem 1.** Every irreducible component of the solution set in order three has dimension exactly 9. The following table lists all the components according to the properties of their general points. Each family described in the table is to be replaced by its closure.

| Properties of a general point | Number |
|---|---:|
| All off-diagonal entries of $A$ are nonzero, and the nonzero columns of $B$ are indexed by precisely the prescribed proper subset $S$ | 7 |
| Images of the preceding families under the flip $(A,B)\mapsto(B^T,A^T)$ | 7 |
| All off-diagonal entries of both $A,B$ are nonzero | 1 |
| In a prescribed ordering of the indices, $A$ is a general upper triangular matrix and $B$ is a general partner of it, also upper triangular | 6 |

Here the condition that “all off-diagonal entries are nonzero” imposes no restriction on the diagonal entries. The four descriptions serve only to distinguish general points. A single special solution may lie on several components.

### 1.1 It suffices to consider the case in which $A$ has no zero rows

This reduction applies in arbitrary order. If $A$ has a zero row, then every $M_j$ has the same zero row. Thus, for fixed $A$, each $b_j$ can be perturbed within the kernel to a nonzero vector, yielding a matrix $B$ with no zero columns. After the flip, the first matrix has no zero rows. Hence the solution set is the union of the closures of the open locus where $A$ has no zero rows and its image under the flip.

The system in order three consists of 9 equations in 18 variables, so every irreducible component has dimension at least 9. We now divide the locus where the first matrix has no zero rows into finitely many strata. To establish completeness, it suffices to prove that the listed families are irreducible of dimension 9 and that all remaining strata have dimension at most 8.

### 1.2 First consider the case in which every $M_j$ has rank at least 2

Write

$$
A=\begin{pmatrix}x&a&b\\ c&y&d\\ e&f&z\end{pmatrix},
\qquad u=ac,\quad v=be,\quad w=df,\quad h=bcf+ade.
$$

Direct expansion of the determinants gives

$$
\begin{aligned}
F_1&=h-v(y-c)-u(z-e),\\
F_2&=h-w(x-a)-u(z-f),\\
F_3&=h-w(x-b)-v(y-d).
\end{aligned}\tag{1}
$$

Write $S=\{j:F_j=0\}$ and set $s=|S|$. Let $t$ be the number of zeros among the six off-diagonal entries and $m$ the number of nonzero products among $u,v,w$. Under the assumptions of this subsection, $B$ has exactly $s$ degrees of freedom.

The coefficient matrix in $(x,y,z)$ is $-(J-I)\operatorname{diag}(w,v,u)$, where $J$ is the all-ones matrix. Select the rows indexed by $S$ and denote the rank of the resulting matrix by $\rho$. Once the positions of the off-diagonal zeros and $S$ are fixed, the dimension of the family of solution pairs is at most

$$
(6-t)+(3-\rho)+s.\tag{2}
$$

If there are additional compatibility conditions, their codimension must also be subtracted from this upper bound.

**All six off-diagonal entries are nonzero.** In this case, for each $M_j$, row $j$ is nonzero and its entry in position $j$ vanishes, whereas another row has a nonzero entry in position $j$. Thus the rank is automatically at least 2. Moreover, since $\det(J-I)=2$, we may use $(F_1,F_2,F_3)$ directly in place of $(x,y,z)$ as coordinates.

For each $S$, require that $F_j=0$ hold if and only if $j\in S$. The base is $(\mathbb C^\times)^6\times(\mathbb C^\times)^{3-s}$, and for each $j\in S$ we may independently choose a vector on the corresponding kernel line. The resulting vector bundle is irreducible of dimension $9-s+s=9$. Denote its closure by $X_S$. At a general point, the index set of the nonzero columns is precisely $S$. When $S=[3]$, each kernel line has a nonvanishing off-diagonal coordinate, and in fact both off-diagonal coordinates must be nonzero on every nonzero vector of the line. This follows from the equation for $M_j$ in row $j$ and the fact that $e_j\notin\ker M_j$. Consequently, $X_{[3]}$ is invariant under the flip.

**Some off-diagonal entry vanishes and $s\le 2$.** If $s=2$, every minor of $J-I$ obtained by selecting any two rows and any two columns is nonzero, so $\rho=\min(2,m)$. We also have $m\ge3-t$, whence $t+\rho\ge3$. If $s=1$ and $t=1$, at least one of the two remaining nonzero columns has a nonzero entry in the selected row, so $\rho=1$. For $s=1,t\ge2$ or $s=0,t\ge1$, apply (2) directly. All these strata have dimension at most 8.

**Some off-diagonal entry vanishes and $s=3$.** In this case $\rho=m$, and (2) becomes $12-t-m$. If both off-diagonal entries in some pair of opposite directions vanish, then $t+m\ge4$, which suffices. In the remaining cases, at least one direction in each pair is retained, and $t+m=3$.

For $t=1,2$, we may relabel the indices so that $a=0,c\ne0$. Equation (1) immediately gives

$$
0=F_1+F_2-F_3=b(c-d)(e+f).
$$

If $b\ne0$, this is not an identity for the prescribed positions of the zeros, so the dimension drops by at least one more. If $b=0$, then $d,f\ne0$, and $F_2=-dfx=0$ gives $x=0$, contradicting the assumption that $A$ has no zero rows.

When $t=3$, we have $u=v=w=0$. For each pair of indices, exactly one direction is nonzero. If the three directions form a cycle, then $h\ne0$. Each of the other six orientations admits a unique ordering that makes the matrix upper triangular, in which case $h=0$. For each ordering, $A$ has 6 degrees of freedom, and each $M_j$ generically has rank 2. For the latter assertion, one can use a nonzero diagonal matrix to verify that the relevant minors of order 2 do not vanish identically. For a general upper triangular $M_j$, only the diagonal entry with index $j$ vanishes, and all entries of a kernel vector below position $j$ vanish. Hence $B$ is also upper triangular. Each ordering gives an irreducible family of dimension 9, whose closure we denote by $T_\pi$. All diagonal entries of a general $B$ are nonzero.

### 1.3 The low-rank strata cannot give rise to additional components

Continue to assume that $A$ has no zero rows. If some $M_j$ has rank less than 2, we may relabel the indices so that $\operatorname{rank}M_1=1$. Rank zero is impossible because the transformation $R_i\mapsto R_i-a_{i1}e_i^T$ on rows 2 and 3 is invertible.

Let $R_i$ denote the row of $A$ with index $i$, and let $\ell=(p,b_0,r)$ represent the projective row direction of $M_1$, fixing a representative on one projective coordinate chart at a time. Every such $A$ has the form

$$
R_1=(\xi,0,0)+\eta\ell,\qquad
R_2=\beta(\ell+p e_2^T),\qquad
R_3=\gamma(\ell+p e_3^T),\qquad
p\eta=0,\quad \beta\gamma\ne0.\tag{3}
$$

When $p\ne0$, we have $\eta=0$, with two parameters for the direction and three for the rows. When $p=0$, there is one parameter for the direction and there are four for the rows. The two loci are irreducible, each of dimension 5.

If $M_1$ is the only matrix of rank 1, then $B$ has at most $2+1+1=4$ degrees of freedom. To attain 4, we must have $F_2=F_3=0$. But in (3) either $c=e=0$ or $a=b=0$, and on both loci we have $F_2=-df(x-a)$, which is generically nonzero. Thus, when 4 is attained, $A$ has at most 4 degrees of freedom, so the total dimension is still at most 8.

If another matrix also has rank 1, we may take it to be $M_2$ without loss of generality. We consider the two cases in (3) separately.

- When $p\ne0$, the first row of $M_2$ is the nonzero vector $\xi e_1^T$. The second and third rows must be parallel to it, requiring $r=0$ and $b_0=r+p-b_0=0$, respectively, a contradiction.
- When $p=0$, the second and third rows of $M_2$ are $\beta(0,0,r)$ and $\gamma(0,b_0,r-b_0)$, respectively, so $b_0r=0$. If $r=0$, then $b_0\ne0$, and the first row $(\xi-\eta b_0,\eta b_0,0)$ cannot be both nonzero and parallel to $(0,1,-1)$. The only remaining possibility is $b_0=0$, which in turn forces $\xi=0$.

Thus $A$ has nonzero entries only in the third column, and all three entries of that column are nonzero. In this case $\operatorname{rank}M_3=2$, and the total dimension is $3+(2+2+1)=8$.

### 1.4 The number of components

All the preceding strata and their images under the flip have dimension at most 9, so every irreducible closed family of dimension 9 is an entire component. The remaining strata, of dimension at most 8, cannot give rise to additional components.

The general points of the various $X_S$ are distinguished by the index sets of the nonzero columns. For $S\subsetneq[3]$, the first matrix in the flipped family has a zero row, so these seven flipped families are distinct new components. The triangular families are distinguished by the nonzero directions, and their general points have no zero rows or columns. The flip reverses the ordering that makes the matrices upper triangular. More explicitly, every strictly upper triangular entry of a general upper triangular partner is nonzero, as can be seen by a first-order perturbation about a diagonal matrix with pairwise distinct nonzero diagonal entries. If $A=D+\varepsilon C$, with $C$ strictly upper triangular, and we impose $b_{jj}=1$, then for $i<j$ we have $b_{ij}=-\varepsilon c_{ij}/D_{ii}+O(\varepsilon^2)$. At $\varepsilon=0$ we have $B=I$, so after perturbation each $M_j(B^T)$ generically has rank 2, and the flipped family is still one of the six triangular families. The total number of components is therefore $7+7+1+6=21$. $\square$

## 2 Exact point counts over finite fields

**Theorem 2.** Let $P(q)$ be the polynomial

$$
21q^9+42q^8-276q^7+496q^6-519q^5
+372q^4-179q^3+48q^2-3q-1.
$$

For any prime power $q$, set $l=q-1$. The number of solution pairs of the system in order three over $\mathbb F_q$ is

$$
\boxed{
\begin{cases}
P(q),&q\text{ odd},\\
P(q)+l^3\left[q\big(l^6-l^3(l-1)^3\big)-l^6\right],
  &q\text{ even}.
\end{cases}}
$$

We now reduce the task of directly enumerating $q^9$ left factors to eight counts. Zero rows are allowed here, and all matrices have entries in $\mathbb F_q$.

### 2.1 Weighting by kernel dimensions

Write $D_i=\{F_i=0\}$ and $R_i=\{\operatorname{rank}M_i\le1\}$. We use the notation in the following table for the cardinalities of the indicated intersections.

| Notation | Set counted |
|---|---|
| $N_1,N_{12},N_{123}$ | $D_1,\ D_1\cap D_2,\ D_1\cap D_2\cap D_3$ |
| $U,U_2,U_{23}$ | $R_1,\ R_1\cap D_2,\ R_1\cap D_2\cap D_3$ |
| $V,V_3$ | $R_1\cap R_2,\ R_1\cap R_2\cap R_3$ |

For the moment, use $g_i=1+l\,\mathbf 1_{D_i}+ql\,\mathbf 1_{R_i}$ in place of $q^{d_i}$. A correction is needed only when $M_i=0$. We also have $R_1\cap R_2\subset D_3$. Indeed, this is clear when $A$ has a zero row, and the case of no zero rows was proved in Section 1.3 by an argument valid in both odd and even characteristic. Expanding $\sum_A g_1g_2g_3$, using symmetry under permutations of the indices, and then adding the correction terms gives the following number of solution pairs

$$
\begin{aligned}
& q^9+3lN_1+3l^2N_{12}+l^3N_{123}\\
&\quad +3ql(U+2l U_2+l^2U_{23})
       +3(ql)^2 q V+(ql)^3V_3\\
&\quad +(q^9-q^6)+3l(q^7-q^6).
\end{aligned}\tag{4}
$$

The two terms in the last line arise respectively from $A=0$ and from matrices $A$ with a single nonzero diagonal entry and all other entries zero. These exhaust the possibilities for which some $M_i=0$.

### 2.2 Counting the three determinant conditions

Retain the notation $u,v,w,h,m$ from (1) and the definition of the count in Section 1. Set $H=q^3[(2l+1)^3-2l^3]$. Then

$$
\begin{aligned}
N_1 &=q^8+l(2l+1)^2q^4-2l^3q^4,\\
N_{12}&=q[l^6+3l^4(2l+1)]
       +q^2l^2[q^2+l+2((2l+1)^2-2l^2)]+H,\\
N_{123}&=K+3ql^3(4l-1)+3q^2l^2(q^2+l)+H,
\end{aligned}\tag{5}
$$

where $K=l^6$ in odd characteristic and $K=q[l^6-l^3(l-1)^3]$ in even characteristic.

**One condition.** When $u,v$ are not both zero, the first equation in (1) has $q^2$ solutions for the diagonal entries. If $u=v=0$, there are $(2l+1)^2q^2$ choices for the off-diagonal entries. Of these, $h\ne0$ holds for $2l^3q$ choices, since at most one of $bcf$ and $ade$ can be nonzero. Each remaining choice admits $q^3$ solutions for the diagonal entries. Thus

$$
N_1=q^2[q^6-(2l+1)^2q^2]+q^3[(2l+1)^2q^2-2l^3q].
$$

**Two conditions.** We distinguish cases according to $m$.

- When $m\ge2$, the two equations are independent. There are $l^6+3l^4(2l+1)$ choices for the off-diagonal entries, each admitting $q$ solutions for the diagonal entries.
- When $u\ne0$ and the other two products vanish, the two equations are compatible if and only if $e=f$. If $e=f=0$, then $b,d$ are arbitrary. If $e=f\ne0$, then $b=d=0$. Hence there are $l^2(q^2+l)$ choices for the off-diagonal entries.
- When $v\ne0$ and the other two products vanish, we need $h=0$, or equivalently $cf=ad=0$. Subject to $ac=df=0$, there are $(2l+1)^2$ choices for $(a,c,d,f)$. Discard those for which $cf\ne0$ or $ad\ne0$, numbering $2l^2$ in all, and then multiply by the number of choices for $b,e$, namely $l^2$. The same argument applies when $w\ne0$ and the other two products vanish. For $m=1$, every compatible case admits $q^2$ solutions for the diagonal entries.
- When $m=0$, we need only $h=0$, which amounts to excluding the two directed 3-cycles. Including the diagonal entries, the total count is $H$.

**Three conditions.** The contribution from $m=0$ is still $H$. For $m=1$, it suffices to consider the case $u\ne0$. The preceding condition $e=f$ already guarantees $h=0$.

When $m=2$, suppose that $u=0$, so that $b,d,e,f$ are all nonzero. The compatibility condition is $F_1+F_2-F_3=0$. If $a=0$, it becomes $b(c-d)(e+f)=0$, and if $c=0$, it becomes $d(a-b)(e+f)=0$. When $e+f=0$, there are $l^3(2l+1)$ choices for the off-diagonal entries. When $e+f\ne0$, the only possibilities for $(a,c)$ are $(0,d)$ and $(b,0)$, giving $2l^3(l-1)$ choices. This yields $l^3(4l-1)$ choices in all. Multiply by the $q$ solutions for the diagonal entries and then by the number of possible positions of the zero among $u,v,w$, which is 3.

When $m=3$, there is a unique solution for the diagonal entries in odd characteristic. In even characteristic, $J-I$ has rank 2, and the sole compatibility condition is

$$
0=F_1+F_2+F_3=(a+b)(c+d)(e+f).
$$

There are $l^3(l-1)^3$ incompatible choices for the off-diagonal entries, and each remaining choice admits $q$ solutions for the diagonal entries. This accounts for the two values of $K$ and is the sole source of the correction in even characteristic.

### 2.3 One rank condition with upper bound 1

Use (3) again, dropping $\beta\gamma\ne0$ to allow zero rows. If $M_1=0$, only $a_{11}$ can be chosen freely, giving $q$ choices. If $M_1$ has rank 1, impose $(\eta,\beta,\gamma)\ne(0,0,0)$ in (3) to ensure uniqueness of the row direction.

- When $p=1$, we have $\eta=0$. There are $q^2$ choices for the direction $\ell=(1,b_0,r)$ and $q^2-1$ choices for $(\beta,\gamma)$, while $\xi$ is arbitrary. In this case $F_2=F_3=-\beta\gamma b_0r\xi$, and the common value is nonzero for $l^5$ choices.
- When $p=0$, there are $q+1$ possible directions and $q^3-1$ choices for $(\eta,\beta,\gamma)$, while $\xi$ is arbitrary. In this case

$$
F_2=\beta\gamma b_0r(\eta b_0-\xi),\qquad
F_3=\beta\gamma b_0r(\eta r-\xi).
$$

For $F_2\ne0$, the condition $b_0r\ne0$ leaves $l$ possible directions, and $\beta\gamma\ne0$ gives $l^2$ choices. We may choose $\eta$ arbitrarily and must have $\xi\ne\eta b_0$. This gives $ql^4$ choices in all. If instead we require at least one of $F_2,F_3$ to be nonzero, there is one direction with $b_0=r$, for which we exclude $q$ pairs $(\eta,\xi)$. For each of the remaining $l-1$ directions, we need only exclude $(0,0)$. The total is $l^2[lq^2-q-(l-1)]=l^3(q^2-2)$.

It follows that

$$
\begin{aligned}
U&=q+q^3(q^2-1)+q(q+1)(q^3-1),\\
U_2&=U-l^5-ql^4,\qquad
U_{23}=U-l^5-l^3(q^2-2).
\end{aligned}\tag{6}
$$

### 2.4 Two or three rank conditions with upper bound 1

Even when zero rows are present, we can classify the possibilities directly using (3) without $\beta\gamma\ne0$. In the following table, “nonzero rows” means that precisely the indicated rows are nonzero. The notation $e_i^T$ denotes the coordinate row vector with index $i$.

| Nonzero rows of $A$ | Contribution to $V$ | Contribution to $V_3$ |
|---|---:|---:|
| At most one row | $1+3(q^3-1)$ | $1+3(q^3-1)$ |
| Rows 1 and 2 | $2(q+1)l^2$ | $2l^2$ |
| Rows 1 and 3 or rows 2 and 3, combined | $4l^2$ | $4l^2$ |
| All three rows | $l^3$ | $0$ |

The last row was established in Section 1.3. To verify the two middle rows, first suppose that the nonzero rows are rows 1 and 2, and set $\gamma=0,\beta\ne0$ in (3). Write $L_1,L_2$ for the first and second rows, respectively. In what follows, “parallel” always requires both vectors to be nonzero.

Requiring both $M_1,M_2$ to have rank 1 gives precisely the following three mutually exclusive cases.

1. $p\ne0$. Proportionality of the two rows of $M_2$ gives $r=0$. Thus $L_1$ is parallel to $e_1^T$, and $L_2$ has zero third entry and nonzero first entry. There are $ql^2$ choices.
2. $p=0,r=0$. In this case $L_2$ is parallel to $e_2^T$, and $L_1$ is an arbitrary nonzero vector in the plane spanned by the first two coordinate vectors. There are $l(q^2-1)$ choices.
3. $p=0,r\ne0$. In this case the second row of $M_2$ is parallel to $e_3^T$, forcing $b_0=\xi=0$. Both rows are parallel to $e_3^T$, giving $l^2$ choices.

The three counts sum to $2(q+1)l^2$. Now consider the case in which, with the same two nonzero rows, we require both $M_1,M_3$ to have rank 1.

- When $p\ne0$, the second row of $M_3$ is parallel to $e_1^T$, forcing $r=0,b_0=-p$. Hence $L_1,L_2$ are both parallel to $e_1^T$.
- When $p=0$, the two rows of $M_3$ are $(\xi-\eta r,\eta b_0,\eta r)$ and $\beta(0,b_0-r,r)$, respectively. If $r\ne0$, the third entries determine the proportionality factor. Comparing the second entries then gives $\eta=0$ and hence $\xi=0$, a contradiction. Thus $r=\xi=0$, and $L_1,L_2$ are both parallel to $e_2^T$.

These two cases give $2l^2$ choices in all, and in both cases $M_2$ automatically has rank 1. This gives the last cell of the second row of the table and, after relabeling, both counts in the third row. Consequently,

$$
\begin{aligned}
V&=1+3(q^3-1)+l^3+2(q+3)l^2,\\
V_3&=1+3(q^3-1)+6l^2.
\end{aligned}\tag{7}
$$

Substituting (5), (6), and (7) into (4) and expanding proves Theorem 2. $\square$

### 2.5 Verification by direct enumeration

Enumerate the matrices $A$ of order three one by one, use ranks over the finite field to test the eight conditions above, and sum $q^{d_1+d_2+d_3}$. The actual results for small fields are given in the following table and agree term by term with (4) through (7).

| $q$ | $N_1$ | $N_{12}$ | $N_{123}$ | $U$ | $U_2$ | $U_{23}$ | $V$ | $V_3$ | Number of solution pairs |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 368 | 296 | 280 | 68 | 65 | 65 | 33 | 28 | 6018 |
| 3 | 9315 | 5475 | 4699 | 531 | 451 | 443 | 135 | 103 | 346481 |

## 3 Reusable steps and limitations

Fix one factor and stratify by the dimensions of the kernels associated with the individual columns. On each stratum, first count the degrees of freedom of the parameter matrix and then add the sum of the kernel dimensions. To determine whether a special family can form a component in its own right, the key is to control the loss of parameters when several low-rank conditions hold simultaneously. Counting the parameters of a family in isolation generally does not suffice to establish that it is a component.

The special simplification in order three comes from (1). It reduces all the determinant constraints to linear equations in the diagonal entries, so that both the rank and the compatibility conditions can be read off directly. Quadratic terms appear starting in order four. The 21 components and the counting formula given here apply only to order three.
