# The normalized partner involution and its fixed points

[Contents](../README.md) · D012 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/involution.md)

Set $M_j(A)=A-\operatorname{diag}(Ae_j)$ and let $m_j(A)$ denote the principal minor obtained by deleting row $j$ and column $j$ from this matrix. Normalize the diagonal entries to one. If $\det M_j=0,m_j\ne0$ holds for every column index, take the unique column vector in each kernel whose coordinate in position $j$ is one and assemble these vectors into $\Phi(A)$. The candidate involution is $\Psi(A)=\Phi(A)^T$. Since transposing and interchanging the two matrices again yields a solution, uniqueness gives $\Psi(\Psi(A))=A$ whenever $\Psi(A)$ also lies in this domain.

## The domain and counterexamples in low orders

Let $\mathcal M_1$ be the domain defined above by the conditions $a_{ii}=1$, $\det M_j=0$, and $m_j\ne0$. It is more accurately called the canonical solution set.

**Counterexample 1** We have $I\in\mathcal M_1$, $m_j=1$, and $\Phi(I)=I$, so $I$ is indeed a fixed point over both the real and the complex numbers. The precise statement in order three is that the identity is the only canonical fixed point and that there are no fixed points on the open set where all entries are nonzero. Over the real numbers, $I$ is likewise the only fixed point in every order.

For a direct proof in order three over the complex numbers, put $X=A-I$. By the diagonal equations of $AA^T=A\circ A^T$, each row has either two nonzero off-diagonal entries or none. A zero row of $X$ forces the corresponding column to vanish by the off-diagonal equations, hence $X=0$. Otherwise, for distinct $i,j,k$ write $x_{ik}=\mathrm i\,\epsilon_{ij}x_{ij}$ with $\epsilon_{ij}=\pm1$ and $\epsilon_{ik}=-\epsilon_{ij}$. The off-diagonal equations become $x_{ij}^{-1}+x_{ji}^{-1}=1+\epsilon_{ij}\epsilon_{ji}$. Multiplying the three edge signs gives $-1$. After relabeling we can assume $\epsilon_{12}\epsilon_{21}=-1$, so $x_{21}=-x_{12}$ and $x_{13}=x_{23}$. The two remaining edge signs agree. The reciprocal equations then give $x_{31}=x_{32}$, contradicting the vanishing sum of squares in the third row.

Near $I$, all matrices $I+tE_{ik}$ with $i\ne k$ belong to the canonical solution set provided that $t$ is sufficiently small. Thus every off-diagonal coordinate direction is a tangent direction. Yet matrices $I+t(E_{12}+E_{21})$ arbitrarily close to $I$ fail to satisfy the first-column equation when $t\ne0$. If the solution set were a smooth manifold here, its full-dimensional tangent space would force it to contain a neighborhood, a contradiction. The condition $m_j\ne0$ ensures that the kernel vectors can be normalized but does not ensure that the parameter space is smooth.

In order three, general upper triangular matrices with unit diagonal form a three-dimensional family of solutions on which the row-ratio coordinates are undefined. A neighborhood of the identity also contains a lower triangular family. The row-ratio formulas therefore apply only on the open set where the coordinates and denominators are nonzero and the involution is defined at both ends. In order five, transitivity of the monodromy group controls the irreducible components that dominate the space of general off-diagonal data. It cannot by itself rule out all special components.

**Counterexample 2** Define $\operatorname{circ}(u)_{ij}=u_{i-j\bmod4}$ and take

$$
A=\operatorname{circ}(4,3,6,3),\qquad B=\operatorname{circ}(-4,3,-3,3).
$$

Then $AB=A\circ B=\operatorname{circ}(-16,9,-18,9)$. Both matrices are symmetric and have no zero entries, their determinants are $256,13$, respectively, and $m_j(A)=160,\ m_j(B)=32$. Dividing them by $4,-4$, respectively, gives a canonical pair. This example shows that symmetric partners do exist in higher orders and that the antisymmetrization phenomenon in order three does not extend universally to higher orders. It does not contradict the possibility that general symmetric data admit no symmetric partner.

**On unitarity** The original assertion holds and can be strengthened. If $A$ is unitary and every column of $B$ is nonzero, taking norms gives $\sum_i(1-|a_{ij}|^2)|b_{ij}|^2=0$. Each column of $A$ must contain an entry of modulus $1$. Thus $A$ is a monomial matrix, and $B$ has the same permutation support. Comparing the two products shows that the permutation is idempotent, so both matrices are diagonal. There is no need to assume that $B$ is also unitary.

## A theorem on complex fixed points in arbitrary order

**Theorem** For every $n\ge4$, there exist complex matrices $A$ arbitrarily close to the identity such that

$$
a_{ii}=1,\quad AA^T=A\circ A^T,\quad
\det A\prod_j m_j(A)\prod_{i,k}a_{ik}\ne0 .
$$

Near the points constructed here, the fixed-point set of $\Psi$ is smooth of complex dimension exactly $n(n-3)/2$. The transpose is taken without conjugation.

**Proof** Write $A=I+tX$, where $X$ has zero diagonal. For $t\ne0$, divide the diagonal equations by $t^2$ and the off-diagonal equations by $t$ to obtain

$$
\begin{aligned}
D_i(X)&=\sum_{k\ne i}x_{ik}^2=0,\\
G_{ij}(X,t)&=x_{ij}+x_{ji}
+t\left(\sum_{k\ne i,j}x_{ik}x_{jk}-x_{ij}x_{ji}\right)=0,\quad i<j.
\end{aligned}
$$

At $t=0$, the second system of equations is precisely $X=-X^T$. Assign complex weights $z_{ij}=z_{ji}$ to the edges of the complete graph subject to the conditions

$$
\sum_{k\ne i}z_{ik}=0\quad\text{and for every edge } z_{ik}\ne0.
$$

Such a weighting exists. Every edge lies on a four-cycle. Assigning the alternating weights $1,-1,1,-1$ around that cycle and zero to all other edges gives a solution that is nonzero on the specified edge. The linear solution space cannot be covered by finitely many proper coordinate hyperplanes. In order four, one may simply assign the weights $1,1,-2$ to the three pairs of opposite edges.

For $i<j$, choose $x_{ij}=\sqrt{z_{ij}}$ and set $x_{ji}=-x_{ij}$ to obtain $X_0$. At $(X_0,0)$, $d_XG$ has full rank, and its kernel consists of all skew-symmetric directions. Restricted to this kernel, $d_XD$ has columns

$$
2x_{ij}(e_i+e_j),\qquad i<j.
$$

These vectors span $\mathbb C^n$ because $2e_i=(e_i+e_j)+(e_i+e_k)-(e_j+e_k)$. Hence the combined Jacobian in $X$ has rank $\binom n2+n$. By the implicit function theorem, a continuation $X(t)$ exists for small nonzero $t$, the combined Jacobian retains full rank, and the off-diagonal entries remain nonzero. The quantities $\det A,m_j(A)$ all tend to $1$. Since $A^T$ is the unique canonical partner, we indeed have $\Psi(A)=A$. For any such fixed $t$, the dimension is

$$
n(n-1)-\binom n2-n=\frac{n(n-3)}2.
$$

This completes the proof.

**Scope** This proof gives smooth local branches. It does not establish that the entire complex fixed-point set is equidimensional or irreducible. Nor do we require the off-diagonal entries of $A$ to be generic among all complex parameters. The existence of the surface in order four therefore no longer depends on floating-point root finding.
