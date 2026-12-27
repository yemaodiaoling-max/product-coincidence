# Triangular solutions and independent bilinear pairings

[Contents](../README.md) · D082 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/triangular.md)

This short note has two aims. We first pose a matrix problem over the real numbers that can be verified directly, then derive a result over the complex numbers that serves as a benchmark for assessing the global classification. Both derivations are independent of the classification in all orders.

## 1. Fixing the original upper triangle

Fix $n\ge3$. Let $U$ be a strictly upper triangular matrix with a nonzero entry $u_{ij}$ at every position $i<j$. For a sufficiently small nonzero real number $t$, set
$$
A_0=I+tU.
$$
There is a unique upper triangular matrix $B_0$ with all diagonal entries equal to one and satisfying $A_0B_0=A_0\circ B_0$. Existence and uniqueness follow by back substitution one column at a time. See [the related paper](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) by Copenhaver, Hiller, and Sciortino. For example, when $u_{ij}=1$ throughout the strict upper triangle,
$$
(B_0)_{ij}=-\frac{t}{1-t}\left(\frac{1-2t}{1-t}\right)^{j-i-1}\quad(i<j).
$$

**Proposition.** Fix the entire upper triangle of $A$, including the diagonal, and fix the diagonal of $B$. In a neighborhood of $(A_0,B_0)$, the real matrix pairs satisfying $AB=A\circ B$ form a smooth real analytic manifold of dimension
$$
\binom n2-n=\frac{n(n-3)}2.
$$

- In order three, the original solution is isolated. In fact, even if the upper triangular data and both diagonals are allowed to vary slightly, both matrices in every sufficiently nearby coincidence pair remain upper triangular.
- For every $n\ge4$, there is a real analytic arc through the original solution along which, at all sufficiently small nonzero parameter values, both matrices are invertible and all their entries are nonzero. Indeed, every original zero below the diagonal can move away from zero with nonzero first derivative.

**Proof.** Write $A=I+X$, $B=I+Y$, and $X=t(U+L)$, where $L$ is strictly lower triangular and $Y$ has zero diagonal. Each index pair $i<j$ corresponds to the variable entry $L_{ji}$ below the diagonal. The off-diagonal equations are
$$
X+Y+\operatorname{off}(XY)-X\circ Y=0 .
$$
At the origin, the derivative with respect to $Y$ is the identity. Hence there is a unique analytic solution $Y=Y(X)$, and $Y(X)=-X+O(\|X\|^2)$. When $L=0$, this solution is precisely $B_0-I$. Write the remaining diagonal equations as
$$
G(t,L)=-t^{-2}\operatorname{diagvec}(XY(X))=0,
$$
where $\operatorname{diagvec}$ extracts the diagonal as a vector. The numerator is divisible by $t^2$, so $G$ extends analytically to $t=0$, with
$$
G(t,0)=0,\qquad
G(0,L)=\sum_{i<j}u_{ij}L_{ji}(e_i+e_j).
$$

Regard $w_{ij}=u_{ij}L_{ji}$ as edge weights on the complete graph. The equation $G(0,L)=0$ requires the sum of the weights of the edges incident to each vertex to vanish. This linear map has rank $n$. Indeed, the left kernel is defined by the conditions $c_i+c_j=0$ for every $i\ne j$, and the presence of three vertices already forces all $c_i=0$. Thus $D_LG(t,0)$ retains full rank for small $t$. The implicit function theorem gives the asserted dimension.

In order three, $D_LG(t,0)$ is square and invertible. If the upper triangular data are also treated as parameters, back substitution already supplies a solution in which both matrices are upper triangular, and local uniqueness accounts for all nearby solutions. The same holds if both diagonals are allowed to vary slightly, since the rows of $A$ and the columns of $B$ can be scaled independently to normalize both diagonals to one.

In order four, with the edges ordered as $12,13,14,23,24,34$, the edge weights
$$
(1,1,-2,-2,1,1)
$$
sum to zero at every vertex. For any $n\ge4$, every edge belongs to a four-cycle. Assigning the alternating weights $1,-1,1,-1$ around the cycle and zero to all other edges gives a kernel vector that is nonzero on the prescribed edge. A real vector space cannot be covered by finitely many proper coordinate hyperplanes, so there is a kernel vector $L_*$ with every entry below the diagonal nonzero.

By the full-rank condition, we can extend $L_*$ continuously to a family of kernel vectors for $D_LG(t,0)$, denoted by $L_*(t)$, for example by fixing the free coordinates and solving for the remaining $n$ coordinates. Fix a sufficiently small $t\ne0$ and choose an analytic arc on the manifold with this tangent vector. Along the arc,
$$
\dot X=tL_*(t),\qquad \dot Y=-tL_*(t)+O(t^2).
$$
Every entry below the diagonal in both matrices has nonzero derivative, and all the original entries on and above the diagonal are already nonzero. Invertibility persists by continuity. This completes the proof.

**Qualification.** Here $t$ controls the distance of the initial matrices from the identity, and the arc has a separate parameter. The range of sufficiently small values may depend on $U,n$. We do not assert that every real upper triangular point admits such a perturbation. Nor can one substitute $t=0$ itself into the assertion that the solution is isolated.

**From a small parameter to general upper triangular solutions.** Fix both diagonals to be one and take all the strictly upper triangular entries of $A_0$ as the parameters $c$. On the open set where all denominators in the back substitution are nonzero, the entries of $B_0$ are rational functions of $c$. Now use the actual increments in the strictly lower triangular entries of $A$ as independent variables. Require the Jacobian of the off-diagonal equations with respect to $Y$ to be invertible and the Jacobian $J$ of the diagonal equations after elimination with respect to the lower triangular increments to have full row rank. Both requirements can be expressed as nonvanishing conditions on rational functions. Require in addition that all the original entries on and above the diagonal in both matrices be nonzero.

For $n\ge4$, require further that every entry below the diagonal be able to vary with nonzero velocity. The velocity at each position is a linear functional $\ell$ of the velocities of the lower triangular increments. For $B$, this functional is obtained by implicit differentiation, and its coefficients are again rational functions of $c$. Its restriction to $\ker J$ is not identically zero if and only if adjoining $\ell$ as a row to $J$ increases the rank by one. These are finitely many open conditions. The small-$t$ example above shows that they can hold simultaneously, so they hold on a nonempty Zariski open set. At each real point of this set, avoiding finitely many proper hyperplanes suffices to make all the velocities nonzero simultaneously. The real implicit function theorem then gives the required real analytic arc. In order three, only the conditions in the preceding paragraph are needed.

Thus both conclusions hold for general real upper triangular initial data. Here “general” means precisely that the data lie outside a proper algebraic exceptional set. If every entry of both initial diagonals is nonzero, first normalize them by the respective row and column scalings, then undo the scalings using the original factors. The prescribed entries remain fixed.

## 2. Independent general bilinear pairings

Let $x_i^T$ denote the row of $A$ with index $i$ and $y_j$ the column of $B$ with index $j$. Consider
$$
x_i^T H_{ij} y_j=0,\qquad 1\le i,j\le n.
$$
Here each $H_{ij}$ is an independently chosen complex matrix of order $n$. By “general” we mean that the coefficients lie in a nonempty Zariski open subset of the affine space of all coefficients. The following benchmark is derived using standard tools of algebraic geometry, and no claim of originality is made for it.

**Proposition.** For $n\ge3$ and general $H$, the affine solution set has $2^{n+1}-1$ irreducible components, each of dimension $n^2$. There is exactly one component at whose general point all $x_i,y_j$ are nonzero. The remaining components are indexed by the choice of a side and a proper support set on that side. The direction space with all rows and columns active is smooth and irreducible.

**Proof.** Fix the respective numbers $s,t$ of active positions on the two sides and specify their labels. First suppose that $s,t>0$ and take directions on both sides, so that the ambient space is $(\mathbb P^{n-1})^{s+t}$. Once a base point is fixed, each equation imposes one nonzero linear condition on its own block of coefficients $H_{ij}$. Hence the total incidence variety is a vector bundle over the ambient space and is smooth of codimension $st$. By generic smoothness in characteristic zero, if its image in the coefficient space is dense, the general fiber is a smooth complete intersection of the expected dimension. If the image is not dense, the general fiber is empty. There are only finitely many possible supports, so the coefficients can be chosen general for all of them simultaneously.

In either case, the Koszul complex of the equations resolves the structure sheaf of the zero locus. When the zero locus is empty, the complex is exact. Each summand in negative degree corresponds to a nonempty edge set $F\subseteq [s]\times[t]$, and the degree of its line bundle on each factor is $-\deg_F(v)$ for the corresponding vertex. By [the cohomology of line bundles on projective space](https://stacks.math.columbia.edu/tag/01XS) and the product formula, all cohomology groups of this summand vanish if some vertex has degree in $1,\ldots,n-1$. Otherwise, every nonisolated vertex must have degree $n$, which is possible only if $s=t=n$ and $F$ is the entire graph. This unique additional term occurs in total degree
$$
2n(n-1)-n^2=n(n-2)\ge3
$$
Thus the zeroth cohomology consists precisely of the constants $\mathbb C$, so the zero locus is nonempty and connected. Smoothness then implies irreducibility.

Restoring the scale factors, we find that the dimension of this support stratum is
$$
n(s+t)-st=n^2-(n-s)(n-t).
$$
If $s=0$ or $t=0$, choosing the vectors freely gives the same formula directly. The entire affine solution set is defined by only $n^2$ equations, so every irreducible component has dimension at least $n^2$. Consequently, the irreducible components are precisely the closures of the strata with $s=n$ or $t=n$. They have equal dimension and distinct generic supports, and their number is $2^n+2^n-1$. This completes the proof.
