# Linearization and strata of different defect ranks

[Contents](../README.md) · D043 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/linearization.md)

Let $\Delta(A,B)=AB-A\circ B$ and $\Gamma_k=\{(A,B):\operatorname{rank}\Delta(A,B)\le k\}$. We work over the real or complex field. The set $\Gamma_0$ is the exact solution set.

Throughout, $C_p\Gamma_k$ denotes the tangent cone at $p$, defined by secant limits. Specifically, take $p_m\in\Gamma_k$ and $t_m\to0$ with $t_m\ne0$ such that $(p_m-p)/t_m$ converges, and collect all such limits. This definition does not automatically guarantee that every direction can be realized by a twice differentiable curve.

## 1 How the Linear Spaces on the Two Sides Fit Together

Take $p=(A,B)\in\Gamma_0$. Write

$$
U(X)=\Delta(X,B),\qquad V(Y)=\Delta(A,Y),\qquad
D_p(X,Y)=U(X)+V(Y).
$$

Fixing $B$ gives $\ker U$, while fixing $A$ gives $\ker V$. When both sides vary simultaneously, the following exact sequence describes the complete structure of the first-order condition

$$
0\longrightarrow\ker U\oplus\ker V
\longrightarrow\ker D_p
\xrightarrow{\ (X,Y)\mapsto U(X)\ }
\operatorname{im}U\cap\operatorname{im}V
\longrightarrow0 .
$$

Indeed, on $\ker D_p$ we have $U(X)=-V(Y)$. Given any matrix $C$ in the common image, solve $U(X)=C,\ V(Y)=-C$ separately to obtain a preimage. The ambiguity in the solutions consists precisely of the kernels on the two sides. Hence

$$
\dim\ker D_p=\dim\ker U+\dim\ker V+
\dim(\operatorname{im}U\cap\operatorname{im}V). \tag{1}
$$

The last term counts precisely the independent ways in which the two sides can each produce a nonzero change while their changes cancel each other. The involution $(A,B)\mapsto(B^T,A^T)$ interchanges the two sides and transposes the common image.

Take $n\ge3$ and work on the open set where the column and row kernels on the two sides are all one-dimensional and the diagonal completion Jacobian is invertible. At a general point of the principal irreducible component in [36](../completion/monodromy.md) and [39](../completion/mixed.md), we have $\ker U=\{DA:D\text{ diagonal}\}$ and $\ker V=\{BE:E\text{ diagonal}\}$, each of dimension $n$, and $D_p$ is surjective. Surjectivity can be verified using the diagonal completion Jacobian. For each column, $M_j(A)$ has rank $n-1$. Varying $B$ spans $n-1$ dimensions in each column, and a left null vector detects the remaining dimension. If $\operatorname{adj}M_j=b_j\ell_j^T$, then

$$
d(\det M_j)[X]=\ell_j^T\Delta(X,B)_{\bullet j}.
$$

Invertibility of the diagonal Jacobian is precisely what ensures that varying the diagonal of $A$ supplies these $n$ remaining directions. Thus, of the $n^2$ degrees of freedom at a general point, $2n$ arise from independent scalings on the two sides, and the remaining $n(n-2)$ come from the common image.

## 2 An Exact Local Solution Method Beyond First Order

Set $z=(X,Y)$ and $Q(z)=\Delta(X,Y)$. For every increment, we have the identity

$$
\Delta(p+z)=D_pz+Q(z).
$$

For $z\in\ker D_p$, there are three distinct levels of analysis.

- We have $Q(z)=0$ if and only if the entire line $p+tz$ lies in $\Gamma_0$.
- If a solution arc $p+tz+t^2w+o(t^2)$ exists, then $D_pw=-Q(z)$, and hence $Q(z)\in\operatorname{im}D_p$.
- If $D_p$ is surjective, every first-order direction extends to an analytic solution arc. When $D_p$ is not surjective, higher-order obstructions may remain even if the second-order term can be eliminated.

**A symmetric construction of exact solutions.** Use the same Frobenius inner product on both sides. Let $D^+$ be the Moore–Penrose pseudoinverse of $D=D_p$ and let $P=DD^+$ be the orthogonal projection onto $\operatorname{im}D$. Decompose a small increment as $z+w$, where $z\in\ker D$ and $w\perp\ker D$. First solve

$$
w=-D^+Q(z+w).
$$

The derivative of the right-hand side with respect to $w$ vanishes at the origin, so for sufficiently small $z$ there is a unique small analytic solution $w(z)$. One may also iterate from zero, since the quadratic term defines a contraction on a sufficiently small ball. The exact solutions in a neighborhood are then precisely

$$
\boxed{p+z+w(z),\qquad (I-P)Q(z+w(z))=0.}
$$

This is the equation that must still be satisfied after eliminating everything that can be eliminated linearly. We have $w(z)=-D^+Q(z)+O(\|z\|^3)$, where the quadratic term is the normal correction relative to the chosen inner product. In the surjective case, no residual equation remains. This local solution method treats $A,B$ on an equal footing and can also be restricted to a prescribed subspace of admissible increments.

**A second-order check is sometimes insufficient.** At $p=(I,0)$, we have $D_p(X,Y)=\operatorname{off}(Y)$. Take $Y=I$. Then for any $X$, the second-order error $\operatorname{off}(X)$ can be canceled. If there is indeed a solution with $A(t)=I+tX+O(t^2)$ and $B(t)=tI+t^2Z+o(t^2)$, we must have $Z_{ki}=-X_{ki}$ for $k\ne i$. The diagonal equations involve only products of off-diagonal entries, so the next term requires

$$
0=\sum_{k\ne i}A_{ik}(t)B_{ki}(t)
=-t^3\sum_{k\ne i}X_{ik}X_{ki}+o(t^3).
$$

The choice $X=E_{12}+E_{21}$ fails this condition. Even at a point where the linearization is singular, one can still distinguish eliminable changes from genuine obstructions order by order.

## 3 How a Single Line Links the Various Sets $\Gamma_k$

For every first-order direction $z\in\ker D_p$ and every $t\ne0$, we have the identity

$$
\boxed{\operatorname{rank}\Delta(p+tz)=\operatorname{rank}Q(z).}
$$

Thus, to determine which stratum a line occupies once it leaves $\Gamma_0$, we need only compute the defect rank of the direction itself once.

If we allow the arc to bend, however, a lower rank may suffice. For arcs of the form $p+tz+t^2w+o(t^2)$, the second-order leading coefficient ranges over $Q(z)+\operatorname{im}D_p$. Consequently,

$$
\min_{H\in\operatorname{im}D_p}\operatorname{rank}(Q(z)+H)
$$

is a lower bound on $k$ for such an arc to remain in $\Gamma_k$. Higher-order terms may impose additional restrictions.

For example, at $p=(I,I)$ we have $D_p(X,Y)=\operatorname{off}(X+Y)$, whose image is the space of all matrices with zero diagonal. The only possible values of the minimum rank above are $0,1$. If the prescribed diagonal vanishes, the minimum is zero. Otherwise, any prescribed diagonal $d$ is the diagonal of the rank-one matrix $d\mathbf1^T$. The next section shows that there is also a clear distinction at the level of tangent cones.

## 4 All Rank Strata at the Identity Matrices

**Theorem.** For $p=(I,I)$ and $1\le k\le n$,

$$
\boxed{\ C_p\Gamma_k
=\{(X,Y):\operatorname{rank}\operatorname{off}(X+Y)\le k\}.\ } \tag{2}
$$

By contrast, [41](velocities.md) proves that

$$
C_p\Gamma_0=\{(X,Y):\operatorname{off}(X+Y)=0,\
\operatorname{diag}((\operatorname{off}X)^2)=0\}.
$$

In particular, formally replacing $k$ by $0$ in (2) gives too many directions when $n\ge2$. The quadratic balance condition for $\Gamma_0$ must be retained separately.

**Proof.** Every secant-limit direction must make the first-order matrix $R=\operatorname{off}(X+Y)$ have rank at most $k$, since all minors of order $k+1$ still vanish when we divide the defect by the secant parameter and pass to the limit.

Conversely, write $R=LM^T$, where $L,M$ are both $n\times k$ matrices, padding with zero columns if the rank is deficient. Denote the two vectors corresponding to row $i$ by $\ell_i,m_i$. They satisfy $\ell_i^Tm_i=0$. First suppose that for every $i$ these two vectors do not vanish simultaneously.

Set $A(t)=I+tX,\ B(t)=I+t(Y+C(t))$, where $C$ has zero diagonal and $C(0)=0$. We seek to solve

$$
R+C+t\Delta(X,Y+C)=L(t)M(t)^T,\qquad L(0)=L,\ M(0)=M.
$$

At $t=0$, the matrix $C$ can vary all off-diagonal entries independently. The diagonal entry of index $i$ on the right-hand side is $\ell_i^Tm_i$. Its partial derivative with respect to some coordinate is nonzero, and varying this pair of row vectors leaves the other diagonal entries unchanged. Choose one such variable for each $i$ and combine these variables with all the off-diagonal variables of $C$. The full derivative is an invertible block triangular matrix. The implicit function theorem gives the required analytic curves. The actual defect is $tL(t)M(t)^T$, whose rank is always at most $k$.

If for some index both vectors $\ell_i,m_i$ vanish, replace $\ell_i$ by an arbitrarily small nonzero vector and retain $m_i=0$. The resulting $R'$ still has zero diagonal and rank at most $k$, and it approaches $R$. Replacing $Y$ by $Y+R'-R$ gives a direction covered by the case already proved. The set of secant limits is closed, so passing to the limit once more gives the original direction. This last step guarantees only membership in the tangent cone. $\square$

**A concrete distinction.** Take $X=E_{12}+E_{21}$. The defect along the line $(I+tX,I-tX)$ is

$$
t^2(E_{12}+E_{21}-E_{11}-E_{22}).
$$

For $t\ne0$, this matrix has rank exactly one, so the entire line lies in $\Gamma_1$. Its first-order defect vanishes, but $q_1=q_2=1$, so there is not even a differentiable curve in $\Gamma_0$ with the same initial velocity.

## 5 The Difference Between Neighborhoods of Surjective Points and of the Identity Matrices

If $p\in\Gamma_0$ and $D_p$ is surjective, we may use the components of $\Delta$ as one half of the local coordinates, numbering $n^2$ in all, and linear coordinates on $\ker D_p$ as the other half. The inverse function theorem gives **a single change of variables** valid simultaneously for all $k$

$$
(\Gamma_k,p)\ \simeq\
(\mathbb F^{n^2},0)\times
\big(\{R\in M_n(\mathbb F):\operatorname{rank}R\le k\},0\big).
$$

Thus, at such a point, $\Gamma_0$ is obtained by setting all coordinates in the second half to zero, while $\Gamma_k$ is obtained by allowing the second half to range over matrices of rank at most $k$. In the original coordinates, $\Gamma_0$ may still be curved, with the second-order correction given in Section 2. At $(I,I)$, the derivative of the defect misses the entire space of diagonal directions, so this change of variables is unavailable. Section 4 instead gives the first-order limits of the different rank strata at this point.

[The discussion of relation recovery in 33](../algebra/rank-threshold.md) concerns recovering the original relation from the entire rank-threshold relation. Here we study the local geometry at a single point. Knowing all the local directions at one point is still not equivalent to knowing the global threshold relation.
