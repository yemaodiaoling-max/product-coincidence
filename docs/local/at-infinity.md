# Splitting of diagonal completions at infinity

[Contents](../README.md) · D053 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/at-infinity.md)

[06](../completion/generic-pairs.md) starts from general off-diagonal data and finds $D_n-1$ finite completions. [41](velocities.md) starts at the identity point and studies the velocities of solution arcs. The two problems may seem far apart, yet taking reciprocals of the diagonal entries to be completed yields exactly the same quadratic and cubic forms.

Throughout, assume $n\ge3$ and work over the complex numbers. By the point at infinity we mean the point of $(\mathbb P^1)^n$ at which **all** the diagonal entries to be completed are simultaneously infinite. We count solutions only near this point, excluding all other boundary points. We regard each nonzero partner column as a direction.

## 1 Two uses of the same elimination formula

Given a matrix $c$ with zero diagonal, we seek a completion satisfying
$$
A=\operatorname{diag}(d_i)+c,\qquad
\det(A-\operatorname{diag}(Ae_j))=0 \quad(1\le j\le n).
$$
Set $u_i=1/d_i,\ X=\operatorname{diag}(u)c$. When $u_i\ne0$ for every index, row scaling takes $A$ to $I+X$. The point $u=0$ corresponds precisely to the point at infinity just defined.

In the notation of [41](velocities.md), solve the off-diagonal equations for the normalized partner $I+Y(X)$ and set $F_j(X)=(XY(X))_{jj}$. Define
$$
P(c)_{ji}=c_{ji}c_{ij},\quad
G_j(u,c)=\frac{F_j(\operatorname{diag}(u)c)}{u_j}.
$$
In $X$, row $j$ is divisible by $u_j$, so this quotient is analytic and satisfies
$$
\boxed{
G(u,c)=-P(c)u+H_c(u)+O(\|u\|^3),\qquad
(H_c(u))_j=
\sum_{i,k}c_{ji}c_{ik}c_{kj}u_i u_k
-\sum_i c_{ji}c_{ij}^2u_i^2 .
} \tag{1}
$$
Here $H_c$ is quadratic in $u$. The forms $q,T$ of Chapter 41 give
$$
q(\operatorname{diag}(u)c)=\operatorname{diag}(u)P(c)u,\qquad
T(\operatorname{diag}(u)c)=\operatorname{diag}(u)H_c(u).
$$

**Why we must divide out $u_j$.** The unknown diagonal entry with index $j$ cancels in the original column equation. In this chart, the multihomogenization of the corresponding determinant is
$$
\widehat f_j(u)=\left(\prod_{i\ne j}u_i\right)
\det(A-\operatorname{diag}(Ae_j)).
$$
Multiply each row by $u_i$. For index $j$, take the Schur complement of the principal block $M_{\widehat j,\widehat j}$ obtained by deleting the corresponding row and column. Here $M=I+X-\operatorname{diag}((I+X)e_j)$. At the origin, this principal block is the identity matrix. Upon normalizing entry $j$ of the partner column to 1, the resulting scalar is precisely the residual of equation $j$, namely $F_j$. Hence
$$
\widehat f_j(u)=\det M_{\widehat j,\widehat j}\ G_j(u,c).
$$
The identity holds first where $u_i\ne0$ and then extends analytically. The prefactor is a unit. Thus $G=0$ defines precisely the local ideal used in the count. Failing to divide out $u_j$ would introduce a spurious degeneracy condition at infinity.

For general data, $P(c)$ is invertible and $u=0$ is a simple point, so we must subtract one from the total intersection number $D_n$. We now ask how many solutions can coalesce at this point when $P(c)$ is singular.

## 2 A necessary and sufficient condition in corank one

**Theorem 1.** Suppose that $\ker P(c)=\langle w\rangle$ and write
$$
Z=\operatorname{diag}(w)c,\qquad
\tau=w^T H_c(w)=\sum_jT_j(Z).
$$
Then $q(Z)=0$, and the point at infinity is an isolated double point if and only if $\tau\ne0$. If $\tau=0$, it is either nonisolated or of multiplicity at least three.

Now let $c(s)=c+sE+O(s^2)$ be an analytic perturbation with zero diagonal and put $\dot P=dP_c(E)$. If $\tau\ne0$ and $\gamma=w^T\dot P w\ne0$, then, apart from the persistent solution at infinity, there is exactly one solution near $u=0$. It is given by
$$
\boxed{u(s)=s\frac{\gamma}{\tau}w+O(s^2).} \tag{2}
$$
If all $w_i$ are nonzero, this solution gives a finite completion for sufficiently small nonzero $s$, and
$$
d_i(s)=\frac{\tau}{s\gamma w_i}+O(1),\qquad
\operatorname{diag}(u(s))c(s)=s\frac{\gamma}{\tau}Z+O(s^2).
$$
The last formula gives the normalized velocity with which this family of completions returns to the identity point.

**Proof.** The image of the symmetric matrix $P$ is $\ker(w^T)$. We do not require $w^Tw\ne0$. In the source space, choose for $\langle w\rangle$ an arbitrary direct complement $U$ and write $u=aw+v$ with $v\in U$. Project $G$ onto $\operatorname{im}P$ along any complementary subspace. The differential with respect to $v$ is invertible, so we can solve uniquely for $v(a,s)$. Since $G(0,c(s))=0$, we have $v(0,s)=0$. Moreover, $\partial_a v(0,0)=0$, so $v=O(|a|^2+|as|)$.

The remaining scalar equation is
$$
w^TG(aw+v(a,s),c(s))
=a[-\gamma s+\tau a+O((|s|+|a|)^2)]=0 .
$$
At $s=0$, the order of vanishing in the single variable gives the assertion about multiplicity. Factoring out the persistent solution $a=0$ and applying the implicit function theorem gives (2) and simultaneously excludes all other nearby solutions. $\square$

**Applicability.** If $w$ has full support and $c$ has at least one nonzero directed edge, changing the entry in the reverse position suffices to make $\gamma\ne0$. For every $n\ge4$, the cycle-weight example in [Chapter 41, Section 7](velocities.md) gives data with $w=\mathbf1$, $\operatorname{rank}P=n-1$, and $\tau\ne0$. Thus the quantity $\sum T_j$ that controls the leading term of the diagonal Jacobian there also controls the multiplicity of the point at infinity and the velocity of the escaping completion.

Here $\tau$ is the sum of **all** the $T_j$. In Chapter 41, $L_C$ is the **alternating sum** over a particular bipartite component. The former corresponds to fixing the off-diagonal data and varying only the row scales, whereas the latter allows a second-order correction to the entire velocity matrix. The two projections have different cokernels.

## 3 A fourfold splitting in order four

Consider the following family of examples with real coefficients and parameter $x\ne0$
$$
c_x=\begin{pmatrix}
0&x&0&-1\\
1/x&0&1&0\\
0&-1&0&1\\
1&0&1&0
\end{pmatrix}.
$$
All members have the same $P$, with weights $1,-1,1,-1$ on the four edges of the cycle and zero on the other two edges. Let $e_+=(1,0,1,0)^T,\ e_-=(0,1,0,1)^T$. Then
$$
\ker P=\langle e_+,e_-\rangle,\qquad q(c_x)=0 .
$$
Project by summing over each color class and write
$$
A_+=e_+^TT(c_x)=1-1/x,\qquad A_-=e_-^TT(c_x)=-x-3.
$$

**Theorem 2.** If $x\notin\{0,1,-3\}$, the point at infinity is an isolated point of multiplicity four. Under a general linear perturbation $c_x+sE$, exactly **three** finite completions approach this point in addition to the persistent solution at infinity. All three are simple for sufficiently small nonzero $s$. General data in order four have eight finite completions in all, so these three account for only part of the total.

**Proof.** Decompose $u$ as the sum of $a e_++b e_-$ and a vector in a complementary subspace. As in Theorem 1, first eliminate the latter vector. In the absence of a perturbation, its expansion starts in degree two. Multiply (1) on the left by each of $e_+^T,e_-^T$ in turn. Since the support graph is bipartite, the terms from closed walks of length three vanish identically, giving the two remaining equations
$$
A_+ b^2+O((|a|+|b|)^3)=0,\qquad
A_- a^2+O((|a|+|b|)^3)=0.
$$
The leading quadratic forms constitute a regular sequence, and the associated graded ring of the quotient is $\mathbb C[a,b]/(b^2,a^2)$. It has length four, so the local multiplicity is four.

Set $\gamma=e_+^T\dot P e_-$. For each of the two missing edges, the coefficients in both directions vanish, so $\dot P$ vanishes within each color class. Varying any one of the cycle edges allows us to achieve $\gamma\ne0$. After perturbation, put $R=|a|+|b|$. The eliminated component in the complementary subspace is $O(R^2+|s|R)$. The two remaining equations are
$$
A_+ b^2-\gamma sb+O(R(R+|s|)^2)=0,\qquad
A_- a^2-\gamma sa+O(R(R+|s|)^2)=0.
$$
Every nonzero solution must satisfy $R=O(|s|)$. Otherwise, along a sequence with $R/|s|\to\infty$, dividing by $R^2$ and passing to a convergent subsequence would force $a/R,b/R$ both to tend to zero, a contradiction.

Set $a=s\alpha,\ b=s\beta$ and divide by $s^2$. At $s=0$ there are exactly four simple solutions
$$
\alpha\in\{0,\gamma/A_-\},\qquad
\beta\in\{0,\gamma/A_+\}.
$$
Each solution extends uniquely and analytically, and the preceding bound excludes any other solutions approaching the point. The solution $(0,0)$ corresponds to the persistent point at infinity. Choose a general $E$ so that $\gamma\ne0$ and the line meets the open set of general parameters used in Chapter 06. The exceptional parameter values on the line form a finite set, so there are no other boundary solutions for sufficiently small nonzero $s$. The other three solutions must therefore be finite completions. A vanishing leading term for one color class merely means that the corresponding diagonal entries diverge faster. It is not a reason to discard the solution. $\square$

## 4 The same completion multiplicity but different velocities

Take $c_x$ itself as the velocity on the $A$ side at the identity point, and on the $B$ side take $-c_x$. Its graph is connected and bipartite, so all the cubic tests of Chapter 41 reduce to the single expression
$$
L=A_+-A_-=x+4-1/x .
$$

| Parameter | Multiplicity at infinity | Realizability of the velocity $(c_x,-c_x)$ |
|---|---:|---|
| $x=\sqrt5-2$ | 4 | $L=0$, realized by an analytic solution arc |
| $x=2$ | 4 | $L=11/2$, realizable by a $C^{1,1/2}$ arc but not by a $C^2$ arc |

This can also be seen directly from the splitting formula. Only when both color classes have nonzero leading terms can $u'(0)$ be proportional to $\mathbf1$. In that case, the precise requirement is $A_+=A_-$. Thus, in this four-cycle family with $x\notin\{0,1,-3\}$, the cubic condition of Chapter 41 is also equivalent to the following statement. **Of the three completions that split off under a general perturbation, one has the same nonzero first-order coefficient in all four reciprocal diagonal entries.**

The case $x=1$ is the original order-four counterexample in Chapter 41. Here $A_+=0$, so the fourfold multiplicity result does not apply. This is why the comparison table deliberately uses two other values. These calculations concern local intersection numbers and specific parameter perturbations. They do not classify the global number of finite completions for all degenerate data. Elimination by the implicit function theorem, regular sequences, and local intersection numbers are standard methods. The contributions of this chapter are the explicit formulas for this problem and the correspondence between the two velocities.
