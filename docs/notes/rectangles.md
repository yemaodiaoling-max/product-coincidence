# Two observations can be as informative as the entire orbit

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/rectangles.md)

A state consists of two coordinates. Given either coordinate, there are at most two possible states. A time step switches to the other choice first at fixed left coordinate, then at fixed right coordinate. Only the left coordinate is observed.

## The observation rule

Let $S\subset X\times Y$ have projections $\pi,\rho$. Let $a,b$ exchange the two points in their respective fibers and fix singletons. Put $f=ba$. Since $afa=f^{-1}$, for distinct candidates $P,aP$ at time zero,

$$
\pi(f^tP)=\pi(f^taP)
\iff f^taP=af^tP
\iff f^{2t}P=P .
$$

The first equivalence uses injectivity of time evolution. For observations including zero and at least one nonzero time, let $g$ be the gcd of the latter. Bézout's identity makes persistent ambiguity equivalent to $f^{2g}P=P$. In particular, times zero and one already detect every distinction visible at any integer time. A fixed point would have $aP=bP$, hence both equal $P$ by joint injectivity. Permanent ambiguity therefore requires least period two.

If $aP=fP$, the two points are fixed by $b$. Otherwise the four distinct points below give a rectangle. Each row has the same left coordinate and each column the same right coordinate.

$$
\begin{array}{c|cc}
 &y_1&y_2\\ \hline
x_1&P&aP\\
x_2&afP&fP
\end{array}
$$

Indeed $baP=fP$ and $bafP=P$. Conversely a rectangle fills all incident fibers. Its diagonals are two cycles exchanged by time reversal. Each rectangle contributes two ambiguous initial pairs.

## Counting rectangles with a matrix pencil

Over the complex numbers take smooth quadrics $X\subset\mathbf P(V)$ and $Y\subset\mathbf P(W)$ with $\dim V=\dim W=4$. Assume both projections of the following incidence are finite.

$$
S=\{(x,y)\in X\times Y:x^tFy=x^tGy=0\},\qquad D=sF+tG .
$$

Every projective pencil member has rank at least three. Otherwise a kernel line meets a quadric, leaving at most one linear constraint on the opposite quadric and hence an infinite fiber. Likewise any left or right kernel point avoids the corresponding quadric. The projected fibers are intersections with lines, so have at most two points.

Some member is invertible. Otherwise $C=\operatorname{adj}D=yx^t$ has rank one everywhere. For defining symmetric matrices $B_X,B_Y$, the binary sextic below would never vanish on the projective line, which is impossible.

$$
\operatorname{tr}(B_XC^tB_YC)=(x^tB_Xx)(y^tB_Yy).
$$

Choose $G$ invertible by recombination and set $T=-G^{-1}F$. For the spans $M,L$ of a rectangle's left and right coordinates,

$$
FL+GL\subset M^\perp\iff M=(GL)^\perp,\quad TL\subset L .
$$

Indeed $GL$ already fills the two-dimensional annihilator. Thus enumerate invariant planes and retain exactly those for which both projective lines cut the respective quadrics in two distinct points. Each eigenspace is one-dimensional by the rank bound. Polynomial spectral projections split an invariant subspace across the generalized eigenspaces. A single Jordan block has one invariant subspace per dimension. For multiplicities $m_i$ the candidate count is

$$
[u^2]\prod_i(1+u+\cdots+u^{m_i})\le [u^2] (1+u)^4=6.
$$

For four simple roots, choose two right kernel points. The complementary two left kernel points span the other plane by orthogonality across distinct roots. The test for each span is

$$
D_Q(v,w)=(Q(v+w)-Q(v)-Q(w))^2-4Q(v)Q(w)\ne0.
$$

The [Wehler surface setting, §4.4](https://nyjm.albany.edu/j/2010/16-8p.pdf) in $\mathbf P^2\times\mathbf P^2$ has equations of bidegrees $(1,1),(2,2)$. With finite projections its bilinear matrix $N$ is invertible, since a kernel point leaves a plane curve. A rectangle would require $NL\subset M^\perp$ with dimensions two and one. Hence no rectangle occurs. Ambiguities at singleton fibers still need separate analysis.

## Two tests from matrix completion

At order four, write rows and columns as $a_i^t,c_j$. The equation $AB=A\circ B$ becomes $a_i^tH_{ij}c_j=0$ for $H_{ij}=I-e_je_i^t$. Fix the first two rows as

$$
\begin{pmatrix}-p&1&r&0\\1&-q&0&r\end{pmatrix},\qquad r=pq-1\ne0.
$$

Each column has a two-dimensional kernel. Choose a projective coordinate in each. A hidden row $h=3,4$ exists precisely when $\det[H_{hj}c_j]_j=0$. Both determinants are multilinear. Group the four columns in pairs and use coordinates $(1,s,t,st)$ on each pair, homogenizing at infinity. The two forms become the pencil above with $Q(v)=v_0v_3-v_1v_2$. These states record column directions. A hidden row direction is unique only when its matrix has rank three.

[Two arithmetic examples](../../checks/rectangle_pencil.py) verify the following data after reduction. The last column lists the nonautomatic discriminant remainders modulo the cubic.

$$
\begin{array}{c|c|c|c|c}
(p,q)&\text{pairs}&\text{mod}&\det(F+tG)&\text{remainders}\\\hline
(2,3)&12,34&7&t(t^3+4t^2+4t+4)&2+3t+3t^2,\ 6+5t+3t^2\\
(3,1)&14,23&5&3t(t^3-t^2-t-1)&2+3t
\end{array}
$$

Each cubic is irreducible. Frobenius groups the six pairs into triples containing zero and their complements. To check both triples it suffices to check the pairs containing zero for $x,y,G^tx,Gy$, where $x,y$ are left and right kernels. Indeed the dual of the Segre form is proportional to itself, and nondegeneracy on a plane is equivalent to nondegeneracy of the dual on its annihilator. If the zero-root vector is isotropic, failure forces all three conjugates orthogonal to it, impossible since the four vectors form a basis. The remaining tests use $v(t)=v(0)+tu(t)$ and $D_Q(v(0),u(t))$.

For the second example the four columns giving the first constant term, reduced to least nonnegative representatives, have determinant $-1$ before applying the minus sign. These nonvanishing tests lift to characteristic zero by reducing the simple roots and their kernel lines at the indicated primes. They establish six secant candidates for each pencil. Both reductions have a right kernel on the quadric at zero. They cannot certify finite projections. The orbit conclusions require that additional hypothesis. No count of branch collisions follows.
