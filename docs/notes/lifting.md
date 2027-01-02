# Lifting a line of matrix pairs to higher order

**Working note · Core geometry** · [Research map](index.md) · [Exact checks](../../checks/chord_geometry.py) · [中文对照](../../docs-zh/notes/lifting.md)

Two solutions determine a line. How many new rows and columns make every point on it a solution, with both old matrices left intact? The answer changes if the new rows and columns must participate.

Work over the complex numbers. Write $F(X,Y)=XY-X\circ Y$ and $E=-F$. A pair is **active** if the first matrix has no zero row and the second has no zero column. A lift preserves both leading principal blocks. A polynomial lift uses one formula on the entire affine line, including the endpoints.

## 1. The cost of a chord

Take exact pairs $P,Q$, put $(C,D)=Q-P$ and $(X,Y)=P+t(Q-P)$. The constant and linear terms of the expansion are fixed by the two zeros.

$$
F(X,Y)=t(t-1)F(C,D),\qquad \delta(P,Q)=\operatorname{rank}F(C,D).
$$

**Theorem.** The minimum increase in order for an affine lift is exactly $\delta$, allowing zero borders. Factor $F(C,D)=UV$ with inner dimension $\delta$. The following pair works.

$$
\widehat X=\begin{pmatrix}X&tU\\0&0\end{pmatrix},\qquad
\widehat Y=\begin{pmatrix}Y&0\\(1-t)V&0\end{pmatrix}.
$$

The added product cancels the error. Conversely any border of width $k$ contributes a product of rank at most $k$ to the old block. This also proves the ordinary pointwise minimum for arbitrary pairs. The endpoints have different borders. If both cross blocks must vanish at even one endpoint, a differentiable lift is impossible for $\delta>0$ since their product would vanish to second order.

## 2. When one new index must be active

Suppose the old pair is active throughout and $E=f(t)uv^T$ with fixed nonzero vectors and a quadratic $f$ with two distinct roots. Put $D_u=\operatorname{diag}(u)$. Form

$$
p(t,s)=v^T\operatorname{adj}(sY-fD_v)\operatorname{adj}(X-sD_u)u .
$$

**Test.** There is an active polynomial lift by one index precisely when $p(t,cg(t))$ vanishes identically for some nonzero constant $c$ and monic divisor $g$ of $f$. Thus there are four divisor types. A lift at the generic point alone requires a root in $\mathbb C(t)^\times$.

Indeed the cross blocks must be $su,(f/s)v^T$, so polynomiality forces the divisor condition. Write the added row and column as $(a,c_0)$ and $\binom b{d_0}$. The remaining equations are

$$
a(sY-fD_v)+c_0 f v^T=0,\qquad
(X-sD_u)b+sud_0=0,\qquad ab=0 .
$$

Over the function field both kernels are nonzero. If each has dimension one, maximal minors give generators whose pairing is $sf p$ up to sign. A larger kernel makes all its maximal minors vanish and accommodates the extra orthogonality constraint. Clear denominators of each new direction separately and divide out its polynomial gcd. The equations are separately homogeneous in these directions. The resulting vectors never vanish at a finite parameter, including at a zero of the cross block.

## 3. One residual entry

For $E=fE_{ij}$ the test simplifies to

$$
H(t)=\det (XY)_{\widehat i,\widehat j}\equiv0.
$$

Delete row $i$ from $X$ and column $j$ from $Y$, obtaining $M,N$. The old parts of the new row and column must satisfy $aN=0,Mb=0,ab=0$. The remaining coordinates follow from the omitted equations. If either kernel is larger than one, compatibility is automatic and $MN$ is singular. Otherwise orthogonality means $\ker M\subseteq\operatorname{im}N$, again equivalent to singularity. Apply the preceding primitive-vector argument. At a single nonroot the same test is pointwise.

In the [quadratic chart](chord-chart.md), only one changing row and one changing column survive deletion. Hence $H$ has degree at most two. Its roots test lifting. The roots of $f$ test coincidence at the original order. The two worked examples give opposite answers to the whole-line test.

## 4. Two extra indices always suffice for rank one

Write $E=uw^T$ with polynomial factors. Choose a nonzero polynomial solution of $(X-D_u)b+ua=0$ and remove its common factor. This is a homogeneous system with one more unknown than equations. Direct multiplication verifies

$$
\widehat X=\begin{pmatrix}X&u&-u\\0&0&1\\0&0&1\end{pmatrix},\qquad
\widehat Y=\begin{pmatrix}Y&b&0\\w^T&a&1\\0&0&1\end{pmatrix}.
$$

This completes the polynomial minimum for active rank-one lines. A failed test in Section 2 costs exactly one extra index. For an affine construction in all ranks see [the rank interval](border-ranks.md).

## 5. Pointwise choices need not fit together

$$
X=\begin{pmatrix}2+2t&t\\1-t&5-2t\end{pmatrix},\qquad
Y=\begin{pmatrix}2t-4&t\\1-t&-2t-1\end{pmatrix}.
$$

Here $E=t(t-1)\mathbf1\mathbf1^T$. The scale test, divided by two, is

$$
3s^2+(4t^2-6t-7)s-3t(t-1)=0.
$$

Every nonendpoint admits a nonzero complex root. At the endpoints append a scalar unit. Yet the discriminant $16t^4-48t^3+16t^2+48t+49$ is coprime to its derivative. A loop around a simple root exchanges the scales. No rational section exists. On the real interval $[0,1]$ the discriminant is at least 40 and the larger root is positive. Real analytic kernel directions extend across isolated zeros by dividing by their common order of vanishing.

The [six-sheeted case](scale-cover.md) studies the same question for a full-support chord of order four. The [preprint](../../paper/lifts.md) proves the all-order result on a dominant family.
