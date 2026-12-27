# Symmetric monodromy and the component dominating the data space

[Contents](../README.md) · D036 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/monodromy.md)

Work over the complex numbers and fix $n\ge3$. Denote the off-diagonal entries of $A$ by $c$ and its diagonal by $x$. Given $c$, solve

$$
AB=A\circ B,\qquad B_{\bullet j}\ne0\quad(1\le j\le n).
$$

Each column $B_{\bullet j}$ is counted only up to scaling. Let $D_n$ denote the number of derangements and set $m_n=D_n-1$.

**Theorem.** As $c$ varies over a generic open set of parameters, the geometric monodromy group of the $m_n$ finite completions is

$$
\boxed{G_n=S_{D_n-1}.}
$$

More explicitly, starting from a general parameter value, one can realize any prescribed permutation by continuously tracking all solutions along a loop in complex parameter space that avoids multiple roots and escape to infinity. In particular, for $n\ge4$ one can interchange just two local branches while every other branch returns to its original solution.

**Significance for the original equation.** Among the solutions for which $B$ has no zero column, exactly one irreducible component dominates the space of off-diagonal data for $A$. We denote its closure by $\mathcal P_n$ throughout. It has dimension $n^2$, and at a general point both matrices are invertible and have no zero entries. We do not assert that every special solution lies in $\mathcal P_n$. The simultaneously triangular solutions of order three already show why this distinction is necessary.

**Dependencies.** We use the count, Lemmas K and S, and the block degeneration from [The Derangement Theorem and Its Proof](derangements.md), together with the nondegeneracy results of [06](generic-pairs.md). This paper establishes the induction from these results to the full symmetric group without assuming the group certificates for orders four and five. We use the standard framework of complex algebraic geometry for general parameters, irreducibility, and finite covers. The final section lists the points to check in the proof.

## 1 Splitting the problem into two smaller types of solutions

Set $n=N+1$. In order three there is only one finite completion, so the assertion holds. Henceforth let $N\ge3$ and assume that $G_N$ is transitive. Write

$$
A=\begin{pmatrix}A'&\varepsilon q\\ r&y\end{pmatrix},
\qquad M_i'=A'-\operatorname{diag}(A'e_i),\qquad F_i'=\det M_i'.
$$

The off-diagonal entries of $A'$ are $c'$, and its diagonal entries are $x'$. Here $r$ is a row vector, $q$ is a column vector, and $s_i=r_iq_i$. Set

$$
P_{ik}=c'_{ik}c'_{ki}\ (i\ne k),\quad P_{ii}=0,\quad V=P^{-1}.
$$

Generically, every entry of $V$ is nonzero, as one sees by taking $P=J-I$, where $J$ is the all-ones matrix.

For $\varepsilon\ne0$, the original equation is equivalent, in the diagonal variables, to

$$
(y-r_i)F_i'-\varepsilon r\,\operatorname{adj}(M_i')q=0\quad(1\le i\le N),
\qquad G_\varepsilon=-r\,\operatorname{adj}(A'-\varepsilon\operatorname{diag}q)q=0. \tag{1}
$$

Compactify each $x_i'$ to $\mathbb P^1$, denote the point at which all coordinates are infinite by $p$, and set

$$
C_j=V(F_i':i\ne j)\subset(\mathbb P^1)^N.
$$

Here $V(\cdot)$ denotes the zero locus. We retain the numbering of Section 6 of the original manuscript. Type I consists of the fixed point at which all coordinates are infinite and is not counted among the finite solutions. For general parameters, the solutions of the other two types are all simple, as shown in the following table.

| Degeneration type | Limiting equations | Count |
|---|---|---:|
| $\mathrm{II}_j$, one group for each $j$ | $y=r_j,\ x'\in C_j$ in the affine chart, $G_0=0$ | $L=D_N+D_{N-1}-1$ |
| $\mathrm{III}$ | $u_i=1/x_i'=\varepsilon w_i$，$w=-V(s_i/(y-r_i))_i$，$h(y)=0$ | $N-1$ |

Here

$$
h(y)=\sum_i\frac{g_i}{y-r_i},\qquad g_i=s_i(Vs)_i.
$$

Take the $r_i$ to be pairwise distinct and nonzero. For type III, retain only roots that are not poles. The total count is

$$
NL+N-1=m_n .
$$

**Proof strategy.** We first show that, at the limiting parameters, any ordered pair consisting of a solution from a given group $\mathrm{II}_j$ and a solution of type $\mathrm{III}$ can be joined by continuation to any other such pair. We then construct a loop that interchanges just one solution of type $\mathrm{II}_j$ and one solution of type $\mathrm{III}$. Conjugating by loops of the first kind gives all transpositions between the two groups.

## 2 Irreducibility of the curve obtained by omitting one equation

This is where the induction hypothesis enters. For general $c'$, the curve $C_j$ is irreducible. More precisely, we first prove geometric irreducibility over an algebraic closure of $K=\mathbb C(c')$.

By Lemma S of the original manuscript, $C_j$ is of pure dimension one, every irreducible component meets the solution set $Z'=V(F_1',\ldots,F_N')$ of the full system, and the boundary is finite. Every solution of the full system is simple. At any such solution, omitting one equation still leaves $N-1$ independent differentials, so the point lies on only one irreducible component of the curve.

We must also rule out an irreducible component that meets the full solution set only at $p$. In the coordinates $u_i=1/x_i'$, the homogenized equations satisfy

$$
f_i(u)=-(Pu)_i+O(\|u\|^2).
$$

The irreducible component through $p$ has tangent direction $v=Ve_j$, all of whose coordinates are nonzero. Its projection to each factor $\mathbb P^1$ is therefore nonconstant. On the normalization of this component, the line bundle of which $F_j'$ is a section has degree at least $N-1$, since the section has degree one in every coordinate except $j$. The section $F_j'$ vanishes to order only one at $p$, and $N-1>1$, so the component also contains a finite solution of the full system.

Every geometric irreducible component now contains a finite solution of the full system. The induction hypothesis gives a transitive action on these finite solutions, so the geometric irreducible components are also permuted transitively. On the other hand, $p$ is a smooth $K$-rational point, so the component through it is fixed. Hence there is only one component. Here we use the agreement between the monodromy action of a finite cover of complex parameter space and the geometric Galois action over the function field. It also suffices to use the implication from transitivity of monodromy to transitivity over the function field.

## 3 Transitivity on pairs in the limit

We now allow $c',r,q$ to vary together. Shrink the generic open set to avoid the zeros of all denominators, multiple roots, and unwanted boundary points. These finitely many conditions can be satisfied simultaneously. If the total space of a finite unramified cover is irreducible, any two points in the total space can be joined by a path. Projecting such paths between points of the same fiber gives a transitive action on that fiber.

**Individual groups.** The solutions of type $\mathrm{II}_j$ for which $A'$ is invertible are given by

$$
x'\in C_j,\qquad r(A')^{-1}q=0
$$

All solutions of type $\mathrm{II}_j$ over a general base point lie in this locus, by [06, Section 2](generic-pairs.md) and Lemma S. For $q\ne0$, the admissible $r$ form a hyperplane, so the total space is irreducible. In the variables $s_i,\ b_i=s_i/(y-r_i),\ y$, type III is given by

$$
s^TVb=0 .
$$

The inverse change of variables is given by $r_i=y-s_i/b_i$ and $q_i=s_i/r_i$. This locus also arises from a family of hyperplanes and is therefore irreducible.

Transitivity on each group separately does not automatically imply transitivity on pairs from the two groups. We now prove that, for fixed $j$, the fiber product $\mathrm{II}_j\times_{\rm base}\mathrm{III}$ is irreducible over a generic open subset of the base.

### $N\ge5$

First choose $(c',x'\in C_j,r,y)$ with $A'$ invertible, the $r_i$ nonzero and pairwise distinct, and $y\ne r_i$. This base is irreducible over the locus of general $c'$. Set $D=\operatorname{diag}(1/(y-r_i))$. The remaining variables $s$ satisfy precisely

$$
\ell s=0,\quad s^TVDs=0,\qquad
\ell=r(A')^{-1}\operatorname{diag}(r_i^{-1}). \tag{2}
$$

We have $\ell\ne0$. Applying the congruence transformation by $P$ to twice the symmetric matrix of the quadratic form gives $DP+PD$. This matrix has zero diagonal and off-diagonal entries $P_{ab}(D_{aa}+D_{bb})$. Since the $D_{aa}$ are pairwise distinct, no two missing edges share a vertex. Among at least five vertices, one can always choose three that are pairwise adjacent. The corresponding principal minor of order three is twice the product of the three edge weights and is therefore nonzero. Thus the quadratic form has rank at least three and cannot vanish identically on any hyperplane.

For general $y$, the quadratic form is nondegenerate, since its symmetric matrix, after multiplication by $y$, tends as $y\to\infty$ to $V$. Restriction to a hyperplane lowers the rank by at most two. The generic restriction therefore has rank at least $N-2\ge3$, so the corresponding quadratic polynomial is geometrically irreducible.

Every fiber has dimension $N-2$. Imposing one further equation in the hyperplane bundle gives every irreducible component dimension at least the dimension of the base plus $N-2$. Thus no component lies over a proper closed subset of the base. Irreducibility of the generic fiber now implies irreducibility of the total space. It remains only to pass to the required open subset.

### $N=4$

The two groups have $10$ and $3$ points, respectively. Every orbit on pairs projects surjectively onto both groups, and the fibers of each projection have equal cardinality. Hence the orbit size is divisible by both $10$ and $3$ and can only be $30$.

### $N=3$

Both groups are double covers. It suffices to verify that the two quadratic extensions are distinct. After relabeling, take $j=1$. The affine part of $C_1$ is defined by two linear equations and can generically be parametrized by $x=x'_1$. Taking $c'_{ab}=1\ (a\ne b)$ gives $x'_2=x'_3=4-x$. Further take $r=(1,2,3)$ and $q=(1,2,t)^T$.

For $\mathrm{II}_1$, use the discriminant of $r\,\operatorname{adj}(A')q$ with respect to $x$, and for type III, use the discriminant of $h(y)\prod_i(y-r_i)$ with respect to $y$. We obtain, respectively,

$$
73t^2+102t+33,\qquad
\tfrac94(t-1)(3t-1)(3t^2-20t+49).
$$

Their product has a simple zero at $t=1$. The product of the two discriminants cannot be the square of a rational function in the generic parameters. More precisely, first work on the parameter open set where the denominators arising from solving the two linear equations are nonzero and $P$ is invertible. The specialization above lies in this open set. At this point the derivative of the product with respect to $t$ is nonzero, so its zero divisor has a component of multiplicity one. Since the action on each group is transitive, the two groups correspond to distinct quadratic extensions, and the action on pairs is transitive.

**Returning to small nonzero $\varepsilon$.** All the preceding actions can be realized simultaneously for the original equation. Choose a general base point and loops realizing the finitely many permutations required. The images of the loops are compact, and every limiting solution is simple in its respective chart. By the implicit function theorem and a finite covering argument, we can choose a uniformly sufficiently small nonzero $\varepsilon$ so that continuation along the loops produces no collisions and realizes the same permutations.

## 4 Constructing a loop that interchanges just two local branches

Fix $j$. Write $v=Ve_j$ and $D_0=\operatorname{diag}v$. On the open set of nonzero parameter entries, specialize to a general smooth point of the hypersurface

$$
\eta=(Vs)_j=rD_0 q=0 .
$$

Throughout, take $c'$ general and make the following choices of $r,q$. The matrix $D_0$ is invertible, and the bilinear form is irreducible. Equivalently, one may take $s$ general on $(Vs)_j=0$, then freely choose general nonzero $r_i$ and set $q_i=s_i/r_i$.

### 4.1 Ruling out simultaneous ramification on other branches

**Type III.** We have $g_j=0$. Generically, the remaining $s_i$ and $(Vs)_i\ (i\ne j)$ are all nonzero, as is $s_j$. Moreover, $s^TVs\ne0$ because a nondegenerate quadratic form of rank $N\ge3$ cannot vanish identically on a hyperplane. Thus

$$
h_*(y)=\sum_{i\ne j}\frac{g_i}{y-r_i}
$$

generically has $N-2$ simple roots, and $h_*(r_j)\ne0$. Simplicity follows from generic smoothness and the fact that on the root locus the partial derivative with respect to $r_i$ is $g_i/(y-r_i)^2\ne0$. Once $s$ is fixed, these roots are independent of $r_j$, whereas each $w_i$ contains a term $-V_{ij}s_j/(y-r_j)$. Thus a general choice of $r_j$ also makes all the $w_i$ nonzero. Type III loses only one root.

**Finite points of type II.** On each curve $C_k$, first remove $p$. The remaining boundary points, singular points, solutions of the full system, and finite points at which $\det A'=0$ together form a finite set. By Lemma K, the homogenization of $G_0$ is a nonzero bilinear form at each such point. Its coefficient matrix cannot be proportional to $D_0$. At a boundary point it has a zero row or a zero column, whereas at a finite point the adjugate is either singular or proportional to the nondiagonal matrix $(A')^{-1}$. Thus even after restriction to $\eta=0$, general $r,q$ can still avoid all these points simultaneously.

At the remaining points, write $L_x=(A')^{-1}$ and consider

$$
rD_0q=rL_xq=0.
$$

If $D_0q,L_xq$ are linearly independent, the differentials of the two equations with respect to $r$ are independent, and the incidence variety is smooth. For the projection to $\eta=0$, generic smoothness in characteristic zero implies that the zero-dimensional intersections in a general fiber are simple. If the two vectors are dependent, $q$ belongs to an eigenspace of $D_0^{-1}L_x$. Its dimension is at most $N-2$. Otherwise, for some nonzero $\lambda$, the matrix $L_x-\lambda D_0$ would have rank at most one. Consequently, $A'-\lambda^{-1}D_0^{-1}$ would also have rank at most one, forcing

$$
c'_{12}c'_{23}c'_{31}=c'_{13}c'_{32}c'_{21},
$$

contrary to genericity. The locus of bad parameters has dimension at most $1+(N-2)+(N-1)=2N-2<2N-1$, where the first term accounts for the point on the curve and the last two terms account for $q,r$, respectively. We have already imposed $q\ne0$. Hence all the remaining finite intersections are transverse.

**Type II at $p$.** On $C_k$, take the local parameter $t=f_k(u)$. Then $u=-Ve_k t+O(t^2)$, and the linear term of the homogenization of $G_0$ is $-s^Tu$. Thus the intersection remains simple for $k\ne j$. On $C_j$, write $u=-vt+t^2b+O(t^3)$, where $b$ depends only on $c'$. Let $C'$ denote the matrix obtained from $A'$ by setting its diagonal to zero, and put $U=\operatorname{diag}u$. We have

$$
\widehat G_0=-\det(I+UC')\,r(I+UC')^{-1}Uq
=-s^Tu+rUC'Uq+O(\|u\|^3).
$$

The coefficient of the quadratic term is therefore

$$
\beta=-s^Tb+\sum_{a\ne b'} r_a q_{b'}c'_{ab'}v_av_{b'} .
$$

This bilinear form has nonzero off-diagonal coefficients and is not a multiple of $\eta$. Thus at a general point of $\eta=0$ we have $\beta\ne0$, and the intersection at $p$ has multiplicity exactly two. The total number of zeros of $G_0$ on each curve, counted with multiplicity, is constant and equal to $L+1$. Hence $\mathrm{II}_j$ loses one finite solution, while the other groups remain unchanged. We have now obtained $(NL-1)+(N-2)=m_n-2$ simple solutions, each of which continues individually.

### 4.2 How the two missing solutions are interchanged

Write $\delta=y-r_j$ and $t=f_j(u)$. Let $R_i(u)$ denote the expression obtained by homogenizing $r\operatorname{adj}(M_i')q$ in all the variables $x'_a\ (a\ne i)$ and writing the result near $p$. We have $R_i(0)=s_i$. The first $N$ equations of (1) become

$$
\varepsilon=\frac{\delta t}{R_j(u)},\qquad
f_i(u)=\frac{\delta t R_i(u)}{R_j(u)(r_j+\delta-r_i)}
\quad(i\ne j),\qquad f_j(u)=t.
$$

Since $df(0)=-P$ is invertible, we can express $u$ uniquely as an analytic function of $t,\delta$ and the parameters. We have $u(0,\delta)=0$, so $u=t\,a(t,\delta)$, where

$$
a(0,\delta)=-V\left(e_j+\frac{\delta}{s_j}
\sum_{i\ne j}\frac{s_i e_i}{r_j+\delta-r_i}\right).
$$

In particular, every entry of $a(0,0)=-v$ is nonzero. Homogenize the last equation, substitute $u,\varepsilon$, and divide out the fixed factor $t$. Denote the result by $W=\widehat G_\varepsilon/t$. Direct expansion gives

$$
W(0,\delta)=\eta+\frac{\delta}{s_j}h_*(r_j+\delta),\qquad
W(t,0)=\eta+\beta t+O(t^2).
$$

At the chosen point of $\eta=0$, we have $W_t=\beta\ne0$ and $W_\delta=\gamma=h_*(r_j)/s_j\ne0$. Along $W=0$ we obtain

$$
\delta=-\frac{\beta}{\gamma}t+O(t^2),\qquad
\varepsilon=-\frac{\beta}{\gamma s_j}t^2+O(t^3).
$$

Thus the map to the $\varepsilon$-line has ramification index two here. A single circuit around $\varepsilon=0$ interchanges precisely two local branches. Since every entry of $a(0,0)$ is nonzero, both branches give finite completions in a punctured neighborhood. By the preceding subsection, the remaining $m_n-2$ branches admit single-valued continuation in their respective charts.

One can check the partial derivatives using a small matrix of order three. Take $j=1$ and
$$
C'=\begin{pmatrix}0&1&2\\3&0&1\\1&4&0\end{pmatrix},\quad
r=(1,2,3),\qquad q=(7,4,4/3)^T .
$$
Here $Vs=(0,1,2)^T$, so $\eta=0$. Expanding along $C_1$ in the parameter $t=f_1$ gives
$b=(-55/36,5/18,7/24)^T$ and hence $\beta=44/9,\ \gamma=-12/7$. This example serves only to check the local formulas.

**Identifying the two labels.** Move $\eta$ from zero to a sufficiently small general nonzero value and take $\varepsilon$ smaller still. Then $W=0$ intersects both coordinate axes transversely.

- $\delta=0,\ t\ne0$ corresponds to $y=r_j$ with $x'$ finite, precisely type $\mathrm{II}_j$.
- When $t=0,\ \delta\ne0$, it does not suffice to consider only $u=0$. Setting $w=u/\varepsilon=aR_j/\delta$ gives $w=-V(s_i/(y-r_i))_i$, and $W(0,\delta)=\delta h(y)/s_j$. This is precisely type $\mathrm{III}$.

These two labels belong to the same local double cover. More explicitly, eliminating $\delta$ gives $\varepsilon=\phi(t,\eta)$, with $\phi_t(0,0)=0,\ \phi_{tt}(0,0)\ne0$. The critical point varies analytically with $\eta$. For fixed small nonzero $\eta$, a single circuit around the corresponding critical value still interchanges only these two local branches. The critical value is distinct from zero because at $\varepsilon=0$ the two axes give two distinct simple points. The remaining solutions continue single-valuedly in a small neighborhood.

By path connectedness of the generic open set of limiting parameters, we can join the small neighborhoods for the various $j$ to a common base point. Along the connecting paths, first preserve the grouping in the limit and then choose a uniformly small nonzero $\varepsilon$. If necessary, perturb the paths slightly in complex parameter space to avoid any additional excluded algebraic closed sets. Finitely many implicit function charts along the compact paths ensure that the permutations remain unchanged. For $\varepsilon\ne0$, the actual parameters are $(c',r,\varepsilon q)$, so all the loops constructed here give loops in the original parameter space.

## 5 Consequences for the group, irreducible components, and omission of equations

For each $j$, we have a transposition interchanging just one solution of type $\mathrm{II}_j$ and one of type $\mathrm{III}$. By transitivity on pairs from Section 3, conjugation gives all transpositions between these two groups. Taking the solutions as vertices, these edges form a connected graph. Conjugating along paths realizes the transposition of any two vertices, so $G_n=S_{m_n}$. This completes the induction.

Returning to the original equation, over the locus of general $c$ the finite completions form an irreducible cover of degree $m_n$, and each $M_j(A)$ has a kernel of dimension exactly one. Choosing a nonzero vector on each kernel line adds only $n$ independent scaling parameters. The total space is irreducible of dimension $n(n-1)+n=n^2$. Its closure is precisely the stated $\mathcal P_n$. The Jacobian at each solution of the finite cover is invertible, so no other irreducible component passes through this family over the given open set.

The induction also gives an intermediate result. For every order $n\ge3$ and general off-diagonal entries, the projective curve remaining after any one equation $F_j=0$ is omitted is geometrically irreducible. The proof in Section 2 uses only transitivity in that order.

**Corollary.** For general complex off-diagonal entries, take any $J\subsetneq[n]$. Require the columns of $B$ indexed by $j\in J$ to be nonzero and allow the remaining columns to be zero. The admissible finite diagonals form an irreducible algebraic set of dimension $n-|J|$.

**Proof.** Set $Y_J=V(F_j:j\in J)\subset(\mathbb P^1)^n$, with all equations multihomogenized. By [07, Section 2](partial.md), this set has pure dimension $n-|J|$, and for any $a\notin J$, every irreducible component contains an irreducible component of $Y_{J\cup\{a\}}$. We use this property at each step of codimension one. The initial case $|J|=n-1$ has already been proved. If $|J|\le n-2$, then $Y_{J\cup\{a\}}$ is irreducible by induction, so every irreducible component of $Y_J$ contains it and in particular contains $p$. At $p$, however, the differentials corresponding to any $|J|$ rows are independent. Hence $Y_J$ is smooth at $p$ and can have only one irreducible component. Removing the boundary leaves a nonempty irreducible set. This assertion concerns the set of possible diagonals. It cannot be applied directly if one also wishes to retain every vector in a higher-dimensional kernel. $\square$

## 6 A single number distinguishes all completions

Let $n\ge4$ and fix general $c$. Each of the following observables, specified in advance, takes pairwise distinct values on the $m_n$ completions.

1. Any diagonal entry $a_{ii}$.
2. In any one column of $B$, any ratio $b_{ij}/b_{kj}$ of off-diagonal entries, where $i,k,j$ are pairwise distinct.

**Proof.** The full symmetric group acts transitively on ordered pairs of distinct solutions. Thus if a rational observable agrees identically on two local branches over the generic fiber, it takes the same value on all solutions. If this holds for one diagonal entry, simultaneous permutations of the indices imply that it holds for every diagonal entry, contradicting the distinctness of the completions.

If this holds for one ratio of off-diagonal entries, simultaneous permutations of the indices imply that it holds for all such ratios in every column. We can therefore rescale the columns of $B$ in the two solutions so that their off-diagonal parts agree. Let $X,Y$ denote the off-diagonal parts shared by the two solutions for the first and second matrices, respectively, with zeros on the diagonals. Let $d,e$ denote the corresponding differences between the diagonal vectors of the two solutions. Then

$$
y_{ij}d_i+x_{ij}e_j=0\quad(i\ne j),\qquad
\sum_{i\ne j}x_{ji}y_{ij}=0 .
$$

Here $x_{ij}=c_{ij}$. If $d,e$ are not both zero, every entry of both vectors is nonzero because the off-diagonal entries are nonzero and the bipartite graph $K_{n,n}$ remains connected after removal of the matching between equally indexed vertices. Substitution gives $(X\circ X^T)(1/d_i)_i=0$. For general $X$, the matrix $X\circ X^T$ is invertible, a contradiction. Finally, intersecting finitely many generic open sets ensures that all the specified positions distinguish the completions simultaneously. $\square$

Thus a single scalar distinguishes all candidates, although explicitly recovering the remaining data from one number may still require polynomials of very high degree. For a more practical recovery method, see [Recovery from One and Two Columns](two-columns.md). For another way of prescribing the data that requires solving only quadratic equations, see [Completion from Two Rows and Two Columns](mixed.md).

## 7 Scope of verification

- The principal new arguments in this paper are in Sections 2 through 5. When one equation is omitted, the existence of finite solutions of the full system requires a separate proof. Transitivity on the two groups separately cannot replace transitivity on pairs, and a double intersection at one point cannot replace a check of single-valued continuation for every other root.
- The [exact verification program](../../checks/solutions.py) checks the low-order discriminants, the group counts, and examples of the local expansions. The result in all orders rests on the proof above. The existing certificates for [order four](four-certificate.md) and [order five](five-certificate.md) provide independent cross-checks in low orders.
- This is a working proof within the project. No assessment of publication priority has been made. The result concerns loops in complex parameter space. The connected regions of real parameter space, the number of real solutions, and other irreducible components occurring only for special data still require separate study.

## Relation to general sparse systems

[Esterov](https://arxiv.org/abs/1801.08260) studies systems with prescribed supports and general coefficients. [Orzech and Rinard](https://arxiv.org/abs/2605.27257) construct two-strategy games realizing the full symmetric group in degree $D_n$, the number of derangements. Here the equations share matrix parameters, and there is a prescribed point at infinity. What requires separate study is how the remaining $D_n-1$ solutions are permuted as these parameters vary.
