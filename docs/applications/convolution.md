# Global coordinates and the adjoint involution for positive convolution

[Contents](../README.md) · D015 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/convolution.md)

One limitation of the original problem is that an arbitrary matrix need not have any partner, and over the complex numbers the kernel lines may also degenerate. Under strict positivity and with a variable proportionality factor, the following two ways of prescribing the data are globally invertible.

1. Prescribe $A$ and allow one positive multiplier to be adjusted for each column. The relative multipliers, the common column spectral value, and the normalized partner are unique.
2. Prescribe the ratio $A/B$ entrywise. Both matrices and the common spectral value can be recovered, with the matrices determined up to a common factor. In logarithmic coordinates for the ratios, the transpose involution becomes a linear transformation.

Both results apply to finite groups, matrices, and matrices whose block multiplication is group convolution. We prove them together below. For an application to independent random variables, see [16](dice.md).

## 1 A Unified Operation and Scaling

Fix a finite group $G$ and a set of $m$ indices, and let $\Omega=\{(i,g,j):1\le i,j\le m,\ g\in G\}$. Write $N=m^2|G|$ and $d=m|G|$. Define

$$
(i,a,k)(k,b,j)=(i,ab,j),\quad
(i,g,j)^*=(j,g^{-1},i),\quad
(A*B)_x=\sum_{yz=x}A_y B_z.
$$

Every $x$ has exactly $d$ ordered factorizations. When $G$ is trivial, the operation is matrix multiplication, and when $m=1$, it is group convolution. We study

$$
A*B=\lambda\,A\cdot B,\qquad A_x,B_x>0 .
$$

The independent scalings that preserve the equation are $A_{igj}\mapsto s_i A_{igj}$ and $B_{igj}\mapsto B_{igj}t_j$. Interchange followed by inversion, $(A,B)\mapsto(B^*,A^*)$, is an involution, where $A^*_x=A_{x^*}$.

The arithmetic mean of the ratios $A_yB_z/(A_xB_x)$ over all factorizations is $\lambda/d$. Each element occurs $d$ times in each of the roles of first factor, second factor, and product, so the geometric mean is $1$. Hence

$$
\lambda\ge d.
$$

Equality holds if and only if $A$ depends only on the first index $i$ and $B$ depends only on the last index $j$. Necessity follows immediately from the two factorizations involving identities, $1_i x=x=x1_j$, where $1_i=(i,e,i)$.

## 2 Spectral Balancing for a Prescribed First Table

**Theorem 1** Given any strictly positive table $A$, there exists a positive vector $u=(u_1,\ldots,u_m)$ such that $\widetilde A_{igj}=A_{igj}u_j$ has the same positive eigenvalue $\lambda$ for every last index. The vector $u$ is unique up to a common factor, $\lambda$ is unique, and the strictly positive partner $B$ is unique up to independent scalings for the respective last indices.

**Proof** Fix the last index $j$ and regard $B_{\cdot\cdot j}$ as a column vector of length $d$. Form the positive matrix

$$
R_j(u)_{(i,g),(k,b)}
=\frac{A_{i,gb^{-1},k}}{A_{i,g,j}}\,u_k,\qquad
r_j(u)=\rho(R_j(u)).
$$

The equation reduces exactly to $R_j(u)B_{\cdot\cdot j}=\lambda u_j B_{\cdot\cdot j}$. Thus it suffices to solve $r(u)=\lambda u$. On the closed probability simplex, $r_j$ is continuous and strictly positive. Indeed, even if some coordinates vanish, choosing $u_k>0$ yields a positive diagonal entry. By Brouwer's theorem, $r/\sum_jr_j$ has a fixed point, which necessarily lies in the interior.

If $u\le c v$ without equality, then $R_j(u)\le c R_j(v)$, with strict inequality throughout at least one column. Strict comparison of the spectral radii of positive matrices gives $r_j(u)<c r_j(v)$. For two positive solutions, take $c=\max_i u_i/v_i$ and then reverse the comparison. If the solutions were not proportional, each eigenvalue would be strictly smaller than the other, a contradiction. Uniqueness of each column block of $B$ follows from Perron's theorem. $\square$

**Algorithm and error bounds** Starting from any $u>0$, iterate $u\leftarrow r(u)/\sum_jr_j(u)$. At each step one has the verifiable bounds

$$
\min_j r_j(u)/u_j\le\lambda\le\max_j r_j(u)/u_j.
$$

In logarithmic variables, the gradient of $\log r_j(e^v)$ is a strictly positive row vector whose entries sum to one. Its components follow from the eigenvalue derivative formula in terms of the left and right Perron vectors and equal the sums of the stationary weights corresponding to the respective column blocks. The image of the simplex after one iteration is a compact subset of its interior. The normalized logarithmic coordinates and their convex hull are bounded. On this convex hull, all entries of the derivative have a common positive lower bound $\alpha$. By the integral form of the mean value theorem, one iteration multiplies the oscillation $\max h_i-\min h_i$ of the difference between the logarithms of two inputs by at most $1-m\alpha<1$. This proves convergence of the iteration. When $m=1$, no iteration is needed.

**First global description of the involution** Denote by $[A]$ the class of an arbitrary positive table modulo scalings in the left and right indices. Theorem 1 gives

$$
\mathcal D([A])=[B^*],\qquad
\mathcal D^2=\mathrm{id}.
$$

Changing the left scaling of the initial $A$ does not affect $R_j$, and a change in the right scaling can be absorbed into $u$. In the reverse direction, $B^*$ is already balanced and has partner $\widetilde A^*$. Thus the involution is defined on the entire positive quotient space. For matrices, the columns of $A$ may be adjusted in advance here. It does not follow that every unadjusted matrix has a partner.

## 3 The Inverse Problem for Prescribed Entrywise Ratios

**Theorem 2** For every real function $h:\Omega\to\mathbb R$, there exists exactly one positive solution satisfying

$$
\frac{A_x}{B_x}=e^{2h_x},\qquad
\sum_x\log(A_xB_x)=0 .
$$

If the second condition is omitted, the solutions differ precisely by a common factor. The quantities $\log A,\log B,\log\lambda$ all depend real analytically on $h$.

**Proof** Set $A_x=e^{z_x+h_x}, B_x=e^{z_x-h_x}$. Require $\sum_x z_x=0$. Define

$$
L_x(z,h)=\log\sum_{ab=x}
 \exp(z_a+z_b-2z_x+h_a-h_b).
$$

First solve the minimax problem

$$
\boxed{\quad\ell(h)=\min_{\sum z_x=0}\ \max_x L_x(z,h).\quad}
$$

**Existence of a minimizer.** If $L_x\le M$ for every index, then every factorization satisfies $z_a+z_b-2z_x\le M+2\|h\|_\infty=:K$. Starting at a minimum of $z$, one can reach either factor in one step, and its value exceeds the minimum by at most $K$. From $(i,g,j)$, first pass to a first factor with first index $i$ and arbitrary last index, and then take a second factor of that element. Any element can be reached in at most two steps. After the second step, the difference from the minimum is at most $3K$. Hence $\max z-\min z\le3K$, and the zero-mean constraint gives compact sublevel sets.

**All constraints are active at a minimizer.** Let $\mu_x(a,b)$ be the probability distribution obtained by normalizing the positive exponential terms in the sum, and set

$$
K_{xy}=\tfrac12\sum_{ab=x}\mu_x(a,b)(\mathbf1_{a=y}+\mathbf1_{b=y}).
$$

In what follows, $K$ denotes this stochastic matrix. Its directed graph is strongly connected, with a self-loop at every vertex. The Jacobian of $L$ with respect to $z$ is $2(K-I)$. At a minimizer, some convex combination of the gradients of the rows attaining the maximum is zero. This is the first-order condition for the maximum of convex functions. The multiplier for the zero-mean constraint vanishes because the entries of each row gradient sum to zero. Thus there exists a probability vector $\pi$ supported only on the active rows and satisfying $\pi^TK=\pi^T$. Strong connectivity forces $\pi_x>0$, so all $L_x$ are equal. Taking $\lambda=e^{\ell(h)}$ gives a solution.

**Uniqueness.** Suppose that another $z'$ gives a common value $\ell'$. At a maximum of $z-z'$, comparison of the individual exponential terms gives $\ell\le\ell'$. At a minimum, the reverse comparison holds, so the common values are equal. At a maximum, every factor must also attain the same maximum. Strong connectivity forces $z-z'$ to be constant, and normalization makes this constant zero.

**Analyticity.** The kernel of the linearization of the equations $L_x-\ell=0$ together with $\sum z_x=0$ is given by
$2(K-I)v=b\mathbf1,\ \sum v=0$. Multiplication by the stationary distribution gives $b=0$. Irreducibility then implies that $v$ is constant and hence zero. The implicit function theorem gives analyticity. $\square$

With the substitution $s_x=e^{z_x}$, the central equation can also be written as

$$
\sum_{ab=x} e^{h_a-h_b}s_as_b=\lambda s_x^2.
$$

This is a nonnegative tensor eigenvalue problem. The existence and uniqueness result may be compared with [the theory of nonnegative polynomial maps due to Friedland, Gaubert, and Han](https://arxiv.org/abs/0905.1626). We retain an independent proof here because it also yields the equality conditions, curvature, and coordinates for the involution developed below.

## 4 Linear Coordinates for the Involution and Curvature of the Spectral Value

Write $\mathcal U=\{h_{igj}=a_i+b_j\}$ and let $W=\mathcal U^\perp$. Membership in $W$ means that the sum over each fixed first index and the sum over each fixed last index are both zero. Its dimension is

$$
D=N-2m+1.
$$

**Theorem 3** Positive solution pairs modulo the independent scalings of Section 1 are in one-to-one correspondence with $W$. The coordinate is the orthogonal projection of $h=\tfrac12\log(A/B)$ onto $W$. In these coordinates,

$$
\boxed{\Psi(h)=-h^*,\qquad \ell(\Psi h)=\ell(h).}
$$

The Hessian of $\ell=\log\lambda$ is everywhere positive definite on $W$. The unique minimum is attained at the origin and has value $\log d$. If $D>0$, then for every $\lambda>d$ the normalized solution pairs form a smooth manifold diffeomorphic to a sphere of dimension $(D-1)$.

**Proof** Apply the scalings of Section 1 to change $h$ by $a_i+b_j$ and simultaneously change $z$ by $a_i-b_j$. Conversely, by uniqueness in Theorem 2, these changes together with a common factor exhaust all degrees of freedom. Inversion and interchange directly yield the minus sign. Normalizing each row of the first table and each column block of the second to sum to one gives an analytic parametrization with analytic inverse.

Differentiate along $h+\tau k$. Write

$$
V_x(a,b)=z'_a+z'_b-2z'_x+k_a-k_b .
$$

The first derivative gives $\ell'=\mathbb E_{\mu_x}V_x$, the same for every $x$. In the second derivative, the term linear in $z''$ is precisely $2(K-I)z''$. Eliminating it by means of the stationary distribution gives

$$
\boxed{\ell''=\sum_x\pi_x\,\operatorname{Var}_{\mu_x}(V_x).}
$$

If this vanishes, every factorization satisfies $V_x=\ell'$. Taking $1_i1_i=1_i$ gives $\ell'=0$. Using $1_i x=x=x1_j$ in turn shows that $z'_x+k_x$ depends only on $i$ and $z'_x-k_x$ depends only on $j$, so $k\in\mathcal U$. Within $W$, the only possibility is $k=0$.

The origin attains the lower bound of Section 1. By strict convexity, on the unit sphere of $W$ the function $\ell-\log d$ has a positive lower bound. Extrapolating along rays by convexity shows that $\ell$ tends uniformly to infinity. Each ray intersects every higher level set exactly once, and the radial derivative is positive, so radial projection is a diffeomorphism. $\square$

At $h=0$, all factorizations have equal weight. For $k\in W$, we have $\ell'=0,z'=0$. The transition matrix here is doubly stochastic, so the stationary distribution is uniform. Average over the output first. Conditional on the intermediate index, the two factors are then independent and uniform on their respective admissible sets. Their $k$ values both have mean zero, so the averaged cross term vanishes. Thus we also have

$$
\log(\lambda(h)/d)=\|h\|_2^2/N+O(\|h\|^3).
$$

**Matrix case** When $G$ is trivial, $D=(n-1)^2$, $W$ is the space of real matrices with zero row and column sums, and $\Psi(h)=-h^T$. The fixed points correspond to the skew-symmetric matrices in $W$, a space of dimension

$$
D_+=\binom n2-(n-1)=\frac{(n-1)(n-2)}2.
$$

Thus, under row-stochastic normalization, for any $n\ge3,\lambda>n$ the positive self-pairings $PP^T=\lambda P\circ P^T$ form a sphere of dimension $D_+-1$. In particular, in order three there are exactly two such positive probability tables for every $\lambda>3$. In order two there are no such nonuniform fixed points. This conclusion is consistent with the rigidity of real fixed points at $\lambda=1$.

**Group case** When $m=1$, the space $W$ consists of zero-mean functions. For an abelian group, if one merely interchanges the inputs without also applying inversion, the partner involution on $W$ is $h\mapsto-h$. It is $h\mapsto-h^*$ only when one uses the groupoid operation of inversion and interchange. The two operations should be distinguished.

## 5 Research Context

There are established theories of positive tensor eigenvectors, logarithmic convexity, Perron spectral radii, and minimax principles. Specific topics for further investigation include the transition between the two global coordinate systems, the equality conditions for scaling, the fixed-point set of the transpose involution, the number of local branches of restricted coordinate projections, and the relationship of these structures to [the positive completion spectrum of 14](positive.md).

The preceding theorems hold under strict positivity. Allowing zeros can alter strong connectivity, and allowing complex phases destroys convexity. We do not extrapolate these conclusions to general complex solution varieties or make any claim of priority in the worldwide literature.
