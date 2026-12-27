# Nondegeneracy of the generic completions

[Contents](../README.md) · D006 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/generic-pairs.md)

Let $n\ge3$. Fix the off-diagonal entries of $A$ in advance, writing $c=(a_{ij})_{i\ne j}$, and allow only $x_i=a_{ii}$ to vary. We require

$$
AB=A\circ B,\qquad B=[\beta_1,\ldots,\beta_n],\qquad \beta_j\ne0.
$$

The columns of $B$ may be scaled independently by nonzero constants. We count solutions modulo this equivalence. Throughout, “general” means on a nonempty Zariski open set, and the ground field is $\mathbb C$.

**Theorem 1** For general $c$, there are exactly $D_n-1$ solutions, where $D_n$ is the number of derangements. Every solution satisfies

$$
\boxed{\quad \det A\,\det B\ne0,\qquad
             \prod_{i,j}a_{ij}b_{ij}\ne0.\quad}
$$

Thus, even if we require in advance that both matrices be invertible and that all their entries be nonzero, the counts remain

$$
1,\quad 8,\quad 43,\quad 264,\quad 1853,\ \ldots.
$$

The [derangement theorem](derangements.md) establishes the solution count and uniqueness up to column scaling. Here we use the same degeneration to prove that both matrices are invertible and have no zero entries. The most delicate part is the treatment of $\det B$. Two columns do indeed approach the same vector in the degeneration, so we must compute their difference to one higher order.

The companion papers [The partial completion theorem](partial.md) and [Real solutions and the Galois group in order four](order-four.md) can be read independently. The latter provides a separate exact computational certificate for its results in order four.

## 1 Geometric facts from the counting proof

Write

$$
M_j=A-\operatorname{diag}(Ae_j),\qquad F_j=\det M_j.
$$

The condition reduces column by column to $M_j\beta_j=0$. Diagonal entry $j$ cancels in $M_j$. Homogenizing $F_j$ to degree one in each coordinate $i\ne j$ and degree zero in coordinate $j$ gives a section on $X=(\mathbb P^1)^n$. Let $p=(\infty,\ldots,\infty)$ and $Z=V(F_1,\ldots,F_n)$. Setting $u_i=1/x_i$, we obtain near $p$

$$
\widehat F_j=-\sum_{i\ne j}a_{ij}a_{ji}u_i+O(u^2),\qquad
P_{ji}=\begin{cases}a_{ij}a_{ji}&i\ne j,\\0&i=j.\end{cases}
$$

For general parameters, $P$ is invertible. Sections 2–6 of the original paper prove that for general parameters, $Z$ consists of $D_n$ simple points, of which only $p$ lies on the boundary. The intersection number comes from

$$
\prod_{j=1}^n\left(\sum_{i\ne j} h_i\right)=D_n h_1\cdots h_n,\qquad h_i^2=0.
$$

At a finite simple point, every row $\nabla F_j$ is nonzero, so $\operatorname{rank}M_j=n-1$. Thus $\ker M_j$ is a line. In what follows, we invoke the count and Lemmas K and S from the original paper. For ease of verification, we list the precise properties used.

Pass to order $N=n-1\ge3$ and use primes to denote the corresponding quantities for the smaller matrix. Omitting equation $j$ gives

$$
C_j=V(F'_\ell:\ell\ne j)\subset(\mathbb P^1)^N.
$$

1. $C_j$ has pure dimension one, every irreducible component contains a point of $Z'$, and the boundary is finite. This is proved in Lemma S(a,b) of the original paper. We do not require $C_j$ to be irreducible.
2. For a general row vector $r$ and column vector $q$, the section $G=-r\operatorname{adj}(A')q$ cuts $C_j$ in exactly $D_N+D_{N-1}-1$ finite points. All these intersections are transverse, and $F'_j\ne0$ at every such point.
3. We may also arrange that these intersection points avoid any prescribed finite set of affine points on $C_j$. Indeed, Lemma K of the original paper gives $\operatorname{adj}(A')\ne0$ at these points, and each point excludes only a proper closed subset of the parameter space.

The word “prescribed” in item 3 is important. Conditions involving $q$ itself will be treated separately in Section 3.

## 2 Independence after deleting one column

Assume that Theorem 1 holds in order $N$. Then at a general affine point $z$ of each irreducible component of $C_j$, we have

$$
\det A'\ne0,\quad \prod_i x_i\ne0,\quad F'_j\ne0,\quad
\dim\ker M'_\ell=1\quad(\ell\ne j).
$$

Moreover, for arbitrary choices of $0\ne b_\ell\in\ker M'_\ell$, we have

$$
H(z)=\langle b_\ell:\ell\ne j\rangle,\qquad \dim H(z)=N-1.
$$

**Proof** The section $F'_j$ has only finitely many zeros on $C_j$. The remaining conditions are open. If an irreducible component passes through a finite solution of the full system, these conditions hold there by the induction hypothesis.

If an irreducible component passes through $p'$, multiply each row of $A'$ by the corresponding $u_i$ to obtain the identity matrix at $p'$. For $M'_\ell$, multiply only the rows indexed by $i\ne\ell$ by the corresponding $u_i$. At $p'$, these rows are $e_i^T$, and the entry in row $\ell$ and column $\ell$ is zero, so the kernel is precisely $\langle e_\ell\rangle$. These kernel lines are independent. Moreover, since the boundary is finite, all $x_i$ are nonzero at nearby affine points. This completes the proof.

The base case $N=3$ can be verified using a single rational example. Take

$$
A=\begin{pmatrix}47/16&1&2\\3&147/20&4\\5&6&55/6\end{pmatrix},
\quad
B=\begin{pmatrix}47/30&-4/3&-96/5\\-2&7/12&16\\1&1&1\end{pmatrix}.
$$

Direct substitution suffices, with $\det A=10549/128$ and $\det B=521/360$. The equations in order three form a nonsingular linear system whose unique solution depends rationally on the parameters, so a single example suffices.

## 3 Avoiding bad directions while intersecting the curve

On the open set of Section 2, write

$$
L=A'^{-1},\quad K=M_j'^{-1},\quad
T=L-K=-A'^{-1}\operatorname{diag}(A'e_j)M_j'^{-1}.
$$

The matrix $T$ is invertible because every entry in column $j$ is nonzero. The intersection condition $G=0$ is equivalent to

$$
rLq=0.
$$

**Lemma** For general $(r,q)$, all finite intersection points simultaneously satisfy

$$
(Lq)_i\ne0\quad (1\le i\le N),\qquad Tq\notin H(z).
$$

**Proof** First use item 3 of Section 1 to avoid the finite exceptional set of Section 2. Fix one of the remaining points $z$. Each bad condition forces $q$ to lie in a proper hyperplane because $L,T$ are invertible. Taking $q\ne0$, we see that $rLq=0$ imposes a further independent linear condition on $r$. The locus of bad triples $(z,q,r)$ has dimension at most

$$
1+(N-1)+(N-1)=2N-1<2N.
$$

The closure of its projection therefore cannot fill the parameter space. There are only finitely many irreducible components and conditions. This completes the proof.

## 4 The first-order difference between two coincident columns

Following the family in Section 6 of the original paper, take

$$
A_\varepsilon=\begin{pmatrix}A'&\varepsilon q\\r&y\end{pmatrix}.
$$

Consider first the solutions of the second type in the original paper. As $\varepsilon\to0$, we have $y\to r_j\ne0$, and $x'\to z$, where the limit is one of the intersection points above. Consequently, $\det A_\varepsilon\to r_j\det A'(z)\ne0$, and all diagonal entries are nonzero.

For $\ell\ne j,n$, the limit of column $\ell$ after suitable scaling is

$$
\binom{b_\ell}{-rb_\ell/(r_j-r_\ell)}.
$$

This follows directly by solving the last row. For columns $j,n$, normalize both last coordinates to $1$. The top $N$ rows give the exact formulas

$$
\beta_j=\binom{-\varepsilon M'_j(x')^{-1}q}{1},
\qquad
\beta_n=\binom{-\varepsilon (A'(x')-\varepsilon\operatorname{diag}q)^{-1}q}{1}.
$$

Both columns tend to $e_n$, but

$$
\lim_{\varepsilon\to0}\frac{\beta_j-\beta_n}{\varepsilon}
=\binom{Tq}{0}.
$$

In $B$, replace column $j$ by this difference quotient and then expand the limiting determinant along column $n$. Of the remaining $N$ columns, $N-1$ are the independent vectors $b_\ell$, and the other lies outside their span since $Tq\notin H$. Thus $\det B/\varepsilon$ has a nonzero limit. Moreover, since $(Lq)_i\ne0$, column $n$ has no zero entries.

## 5 Solutions coming in from infinity

The solutions of the third type in the original paper satisfy

$$
u_i=1/x_i=\varepsilon w_i+O(\varepsilon^2),\qquad y\to y_0,\qquad
s_i=r_iq_i,\qquad
v_i=\frac{s_i}{y_0-r_i},\qquad
w=-P'^{-1}v,\quad s^Tw=0.
$$

The original paper proves that for general parameters there are $N-1$ simple roots $y_0$, none equal to any $r_i$. Here we establish two additional nonvanishing conditions.

Fix a general $s$, vary $r$, and set $q_i=s_i/r_i$. On the open set where all denominators are nonzero, we can pass between $(r,y_0)$ and $(v,y_0)$ using $r_i=y_0-s_i/v_i$. Imposing $y_0=0$ together with $s^TP'^{-1}v=0$ gives a bad locus of dimension at most $N-1$. If $w_i=0$ for some index, then

$$
s^TP'^{-1}v=e_i^TP'^{-1}v=0.
$$

The two linear constraints are independent. Even allowing $y_0$ to vary freely, the dimension is still at most $N-1$. Thus for general $r$, every root satisfies $y_0\prod_i w_i\ne0$.

In $A_\varepsilon$, multiply each of the first $N$ rows by the corresponding $u_i$. The limit is
$\left(\begin{smallmatrix}I&0\\r&y_0\end{smallmatrix}\right)$, so $A_\varepsilon$ is invertible and all diagonal entries are nonzero. The formula for column $n$ is the same as before, and

$$
(\beta_n)_i=-\varepsilon^2w_iq_i+O(\varepsilon^3)\quad (i\le N),
\qquad(\beta_n)_n=1.
$$

For $\ell\le N$, consider $M_\ell$ and scale only those of its first $N$ rows indexed by $i\ne\ell$. The limiting conditions give the kernel vector

$$
\beta_\ell\longrightarrow
\binom{e_\ell}{-r_\ell/(y_0-r_\ell)}.
$$

Thus $B$ tends to a unit lower triangular matrix, whose determinant is nonzero.

## 6 From one column to all columns

The two types of finite solutions above account for a total of

$$
N(D_N+D_{N-1}-1)+(N-1)=D_n-1.
$$

There is also the fixed simple point $p$. The implicit function argument in the original paper allows all these points to be continued simultaneously. Alternatively, one may choose general parameters within the Euclidean neighborhood on which the continuations exist and use the total count to rule out further solutions.

On the open set of parameters for which the full system has only simple points and $p$ is its only boundary point, removing the fixed section $p$ leaves a finite étale cover parametrizing the finite solutions. More explicitly, the projective projection is proper, its fibers are finite, the invertible Jacobian locally gives disjoint branches of solutions, and the fixed section is both open and closed. The kernel lines vary regularly with the solutions, the bad conditions are closed, and the finite projection is a closed map. Thus the properties just verified hold on a nonempty Zariski open set.

We have now proved that for every solution both $A,B$ are invertible, all diagonal entries are nonzero, and every entry of $\beta_n$ is nonzero. By simultaneously permuting the row and column indices, we can move any column to the last position. Intersecting these $n$ nonempty open sets and then excluding zero entries in $c$ proves Theorem 1. $\square$

## 7 Three points to check in the original paper

- **Lemma K** The four limiting cases exhaust all possibilities. Near the point with all coordinates infinite, one can also give an algebraic proof of uniform isolation. Taking $r=q=e_i$ gives $N$ equations whose linear part in $u$ is $-I$. Write the equations as $H(c',u)u=0$. In the neighborhood where $\det H\ne0$, the only possibility is $u=0$. After removing this fixed section, the remaining bad locus is still closed, so one can use the projective projection.
- **Lemma S(a)** The argument can be simplified using the Segre embedding. If the omitted equation is nowhere zero, the projective image obtained by forgetting coordinate $j$ lies in the complement of a hyperplane. An irreducible variety that is both projective and affine must be a point. The original paper proves that each irreducible component is generically reduced. This does not imply irreducibility.
- **Solutions of the third type** The leading terms in the original paper are consistent with the root count. If one is merely counting simple projective points, it suffices to continue them directly in the $u$ chart. If one claims that every coordinate $x_i$ diverges like $1/\varepsilon$, however, one needs $w_i\ne0$. Section 5 supplies this additional condition.

The conclusion is restricted to general parameters. This strengthening depends on the counting proof and lemmas of the original paper and has not yet undergone independent peer review.
