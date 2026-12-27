# Velocity thresholds under a relaxed bound on the rank of the defect

[Contents](../README.md) · D047 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/relaxed-rank.md)

Following [41](velocities.md) and [43](linearization.md), we continue to use the defect of the original equation
$$
\Delta(A,B)=AB-A\circ B,\qquad
\Gamma_k=\{(A,B):\operatorname{rank}\Delta(A,B)\le k\}.
$$
We work only at $p=(I,I)$. The matrices may be real or complex, the curve parameter $t$ is real, and analytic solutions may be represented by convergent power series. We use the Frobenius norm for matrices and the following norm for pairs of matrices
$$
\|(H,K)\|^2=\|H\|_F^2+\|K\|_F^2.
$$
The distance considered here is **the distance from the pair of input matrices to the solution set**. Computing only the distance from the defect matrix to the low-rank set gives a different result.

## 1 Determining the attainable smoothness of a curve from first-order data

For a prescribed direction $z=(X,Y)$, the only quantities we need to compute at the outset are
$$
R=\operatorname{off}(X+Y),\qquad D=XY-X\circ Y,\qquad
r=\operatorname{rank}R,
$$
where $\operatorname{off}$ sets the diagonal entries to zero. Set
$$
Z=\{i:R_{i,*}=0,\ R_{*,i}=0\},\qquad
d=\sum_{i\in Z}|D_{ii}|.
$$

**Theorem 1.** Let $1\le k\le n$. The following table gives, case by case, the regularity attainable by curves passing through $p$ with initial velocity $z$ and taking values in $\Gamma_k$.

| Condition | Conclusion |
|---|---|
| $r>k$ | Not even a limiting secant direction |
| $r<k$ | There exists an analytic solution arc |
| $r=k,\ d=0$ | There exists an analytic solution arc |
| $r=k,\ d>0$ | There exists a $C^{1,1/2}$ solution arc. For every $1/2<\alpha\le1$, there is no $C^{1,\alpha}$ solution arc, and hence no $C^2$ solution arc |

$C^{1,\alpha}$ means that the first derivative is Hölder continuous with exponent $\alpha$ in a neighborhood. Thus every direction in [the tangent cone of Note 43](linearization.md) can actually be realized by a continuously differentiable curve. The corresponding entries $D_{ii}$ need to be checked only when the rank bound is attained and some index has both a zero row and a zero column.

**Theorem 2.** Let $\delta(t)=\operatorname{dist}(p+tz,\Gamma_k)$, and let $\sigma_k(R)$ denote the singular value of $R$ in position $k$ when the singular values are arranged in nonincreasing order. If $r=k\ge1$, then
$$
\boxed{\displaystyle
\lim_{t\to0}\frac{\delta(t)}{|t|^{3/2}}
=\sqrt{\sigma_k(R)\sum_{i\in Z}|D_{ii}|}.}\tag{1}
$$
When the right-hand side is positive, this gives the leading term of the distance. If $r<k$ or $r=k,\ d=0$, then $\delta(t)=O(t^2)$, with no claim that the second-order coefficient must be nonzero. If $r>k$, then
$$
\lim_{t\to0}\frac{\delta(t)}{|t|}
=\frac{1}{\sqrt2}\operatorname{dist}_F
\left(R,\{S:\operatorname{diag}S=0,\ \operatorname{rank}S\le k\}\right).\tag{2}
$$

**The smallest example.** Take $n=3,\ k=1$ and
$$
X=E_{13}+E_{31},\qquad Y=E_{12}-X .
$$
Here $R=E_{12}$, and 3 is the only index for which both the row and the column vanish. We have $D_{33}=-1$. Hence $\delta(t)=|t|^{3/2}+o(|t|^{3/2})$. Although the defect of $p+tz$ differs from the rank-one matrix $tE_{12}$ by only $O(t^2)$, perturbing the inputs to bring the rank of the defect back down to at most one requires a perturbation of the larger order $|t|^{3/2}$. More generally, for $1\le k\le n-2$, place a directed chain on the first $k+1$ indices by setting $R=\sum_{a=1}^k E_{a,a+1}$ and take $X=E_{1,k+2}+E_{k+2,1},\ Y=R-X$. This again gives coefficient 1.

When $k=n-1,\ n\ge3$, one may also place a permutation matrix with no fixed points on the first $n-1$ indices, set all remaining rows and columns to zero, and then take $X=E_{1n}+E_{n1},\ Y=R-X$. In the case of matrices of order two, $n=2$, a nonzero rank-one matrix with zero diagonal has no index at which both the row and the column vanish, so this obstruction does not arise.

### The same velocity at different rank levels

If $r=0$, then for $\Gamma_0$ Note 41 requires all diagonal entries of $(\operatorname{off}X)^2$ to vanish, and analyticity may require a further cubic test. As soon as a rank-one error is allowed, the same velocity always admits an analytic solution arc. If $r\ge1$, the smallest rank threshold admitting the velocity along a continuously differentiable curve is $r$, whereas the smallest threshold admitting it along a twice differentiable or analytic curve is
$$
r+\mathbf1_{d>0}.
$$
Thus, to realize the velocity of a continuously differentiable curve by an analytic curve, **it always suffices to increase the rank allowance by one**, even for velocities originally realized in $\Gamma_0$.

## 2 Analytic arcs and the second-order obstruction

Write $L(H,K)=\operatorname{off}(H+K)$. In what follows, $Q(H,K)=\Delta(H,K)$ and $Q(z)=D$. For any small increment $w$, the original equation gives
$$
\frac{\Delta(p+t(z+w))}{t}=R+Lw+tQ(z+w).\tag{3}
$$
By $\Delta(p+h)$ we mean that the two matrices in $p+h$ are substituted into $\Delta$. By closedness, a limiting secant direction must satisfy $r\le k$.

Choose a factorization $R=UV$, where $U$ is $n\times k$ and $V$ is $k\times n$. Write $u_i=U_{i,*}$ and $v_i=V_{*,i}$. The row–column products satisfy $u_i v_i=0$. If $r<k$, start with a rank factorization and pad it with zeros. Fill one spare column with ones, leaving the corresponding spare row zero. Then all $u_i$ are nonzero. If $r=k$, then $U$ has full column rank, $V$ has full row rank, and $u_i,v_i$ vanish simultaneously precisely when $i\in Z$. Set $Z_0=\{i:u_i=v_i=0\}$. Thus $Z_0=\varnothing$ whenever there is slack in the rank bound.

### Necessity

Suppose that $r=k$ and that there exists a twice differentiable solution arc $p+tz+t^2w+o(t^2)$. By (3), its defect divided by $t$ is
$$
M(t)=R+t(Lw+D)+o(t),\qquad\operatorname{rank}M(t)\le k.
$$
Choose any invertible submatrix of $R$ of order $k$, denoted by $R_{J,K}$. For $i\in Z$, the row and column with index $i$ lie outside the respective index sets. Since the rank is at most $k$, for sufficiently small $t\ne0$ we have
$$
M_{ii}(t)=M_{i,K}(t)\,M_{J,K}(t)^{-1}\,M_{J,i}(t)=O(t^2).
$$
But $(Lw)_{ii}=0$, so $D_{ii}=0$.

### Sufficiency

Suppose that $D_{ii}=0$ for every $i\in Z_0$. Take $A(t)=I+tX$ and $B(t)=I+tY+t^2 C(t)$, where $C$ has zero diagonal. Equate the right-hand side of (3) to $(U+tP)(V+tN)$. Subtract $R$ and divide by $t$ to obtain the equation to be solved
$$
C+D+t\Delta(X,C)=PV+UN+tPN .\tag{4}
$$
The matrices $P,N$ have the same respective sizes as $U,V$. Write $p_i=P_{i,*},\ n_i=N_{*,i}$. In the diagonal equations for $i\in Z_0$, both sides have a further common factor of $t$. Divide it out once more. At $t=0$, solve the resulting system in the following order.

1. If $i\notin Z_0$, then $p_i v_i+u_i n_i=D_{ii}$. For each $i$, choose one component with a nonzero coefficient to solve for and fix all other components at zero.
2. The off-diagonal equations uniquely determine $C=\operatorname{off}(PV+UN-D)$.
3. If $i\in Z_0$, then $p_i n_i=\Delta(X,C)_{ii}$. Since $v_i=0$, substitution from step 2 gives precisely
$$
\left(p_i-\sum_{a\ne i}X_{ia}u_a\right)n_i
=-\sum_{a\ne i}X_{ia}D_{ai}.
$$
Fix the row in parentheses to be the first standard basis row and take $n_i$ to be a multiple of the first standard basis column. Its coefficient is then uniquely determined. This step uses $k\ge1$.

These choices leave exactly as many unknowns as equations. After eliminating $C$ as in step 2, the derivative of the equations in step 3 with respect to the corresponding coefficients is the identity matrix, so the full Jacobian is invertible. The analytic implicit function theorem yields analytic solutions for $C,P,N$ for small $t$, and (4) ensures that the defect has rank at most $k$. In this construction, the left factor can even move along a straight line.

## 3 Attaining the Hölder exponent one-half and the sharp upper bound on the distance

Now assume $r=k$. For $t=s^2\ge0$, set
$$
(A,B)=p+s^2 z+s^3(C/2,C/2),\qquad C_{ii}=0 .
$$
Equate the defect divided by $s^2$ to $(U+sP)(V+sN)$, cancel the constant terms, and divide once more by $s$ to obtain
$$
C+sQ\big(z+s(C/2,C/2)\big)=PV+UN+sPN .\tag{5}
$$
In the diagonal equations for $i\in Z$, divide once more by $s$. Setting $s=0$ gives
$$
p_i v_i+u_i n_i=0 \ (i\notin Z),\qquad
p_i n_i=D_{ii}\ (i\in Z),\qquad
C=\operatorname{off}(PV+UN).
$$
Outside $Z$, take the initial values $p_i=n_i=0$ and leave one component with a nonzero coefficient free in each equation. For indices in $Z$, choose $p_i\ne0$ and take $n_i$ so that the product has the prescribed value. Fix $p_i$ and leave one component of each $n_i$ free, choosing a position with nonzero coefficient in the fixed row. With the off-diagonal entries of $C$ included among the unknowns, the Jacobian is block triangular and invertible. We therefore obtain an analytic $C(s)$.

Returning to $t$, we obtain the right-hand arc $p+tz+t^{3/2}(C(\sqrt t)/2,C(\sqrt t)/2)$. For the left-hand arc, apply the same construction to $-z$, noting that $R$ changes sign while $D$ remains unchanged. On either side, the derivative is $z$ plus a convergent power series in $\sqrt{|t|}$ with zero constant term. Thus the two arcs join to form a $C^{1,1/2}$ curve. This also proves that every direction in the tangent cone can indeed occur as a velocity.

**Choosing initial values of minimum cost.** Over the reals or the complex numbers, take a compact singular value decomposition $R=P_0\Sigma Q_0^*$, where $P_0,Q_0$ have orthonormal columns and the star denotes conjugate transpose. Set $U=P_0\Sigma^{1/2}, V=\Sigma^{1/2}Q_0^*$ and $\sigma=\sigma_k(R)>0$. For $i\in Z$, put $p_i=a_i e_k^T,\ n_i=b_i e_k$ so that
$$
a_i b_i=D_{ii},\qquad |a_i|=|b_i|=\sqrt{|D_{ii}|}\quad(D_{ii}\ne0).
$$
One may take $a_i=\sqrt{|D_{ii}|},\ b_i=D_{ii}/a_i$. If $D_{ii}=0$, take $a_i=\varepsilon>0,\ b_i=0$ to keep the Jacobian nonsingular. No conjugation is used in multiplying the factors here.

$PV$ can be nonzero only in rows indexed by $Z$ and columns indexed outside $Z$. $UN$ can be nonzero only in rows indexed outside $Z$ and columns indexed by $Z$. Hence
$$
\frac12\|C(0)\|_F^2=\frac{\sigma}2\sum_{i\in Z}(|a_i|^2+|b_i|^2).
$$
This is precisely the squared norm of the coefficient $(C(0)/2,C(0)/2)$ of the input correction. For fixed $\varepsilon$, first take the upper limit as $t\to0$, then let $\varepsilon\to0$. This gives the upper bound $\sqrt{\sigma d}$ in (1).

## 4 No curve or discrete choice of points can come closer

Since $\Gamma_k$ is closed, nearest points exist. First take $t>0$ and set $s=\sqrt t$. By the upper bound, along any sequence of parameter values tending to zero we can write the nearest points as $p+s^2z+s^3w_s$ with $w_s$ bounded. Pass to a subsequence realizing the lower limit of the normalized distance in (1) and such that $w_s\to w=(H,K)$. Write $C=Lw$. Then
$$
M_s=\frac{\Delta(p+s^2z+s^3w_s)}{s^2}
=R+sLw_s+s^2Q(z+sw_s),\qquad \operatorname{rank}M_s=k
$$
holds for all sufficiently small $s$, since $R$ has a nonzero minor of order $k$. For each $i\in Z$, the diagonal entry of $M_s$ at index $i$ is $s^2(D_{ii}+o(1))$, while row $i$ and column $i$ are $s(C_{i,*}+o(1))$ and $s(C_{*,i}+o(1))$, respectively.

Use the identity $M_s=M_sM_s^+M_s$. Here $+$ denotes the Moore–Penrose pseudoinverse, and $M_s^+\to R^+$. This continuity also follows directly from the nonzero minor used just above. Set $U_s=(M_s)_{*,K}$ and $V_s=(M_s)_{J,K}^{-1}(M_s)_{J,*}$. Then $M_s=U_sV_s$ is a full-rank factorization, and the pseudoinverse is
$$
V_s^*(V_sV_s^*)^{-1}(U_s^*U_s)^{-1}U_s^*,
$$
where all factors remain well defined at the limit. For $i\in Z$, taking the diagonal entry and dividing by $s^2$ gives
$$
D_{ii}=C_{i,*}R^+C_{*,i}.
$$
The same identity gives $(M_s)_{i,j}=O(s^2)$ for all $i,j\in Z$, so $C_{Z,Z}=0$. Thus no nonzero entry in the rows and columns indexed by $Z$ is counted twice in the following sum. Since $\|R^+\|_2=1/\sigma$, we have
$$
\begin{aligned}
\sigma \sum_{i\in Z}|D_{ii}|
&\le \sum_{i\in Z}\|C_{i,*}\|_2\|C_{*,i}\|_2\\
&\le \tfrac12\|C\|_F^2
\le \|H\|_F^2+\|K\|_F^2.
\end{aligned}
$$
The last step uses $C=\operatorname{off}(H+K)$. Thus the lower limit of the normalized distance in (1) is at least $\sqrt{\sigma d}$, matching the upper bound. Treating the negative side using $-z$ gives (1).

If $d>0$, every $C^{1,\alpha}$ curve differs from its own tangent line by $O(|t|^{1+\alpha})$. For $\alpha>1/2$, this contradicts the positive coefficient in (1). This proves Theorem 1.

If $r>k$, let $\mathcal H_k$ be the set of matrices with zero diagonal and rank at most $k$. The distance from $p$ to a nearest point is at most $2|t|\|z\|$. Take a limiting secant direction $z'$. Then $Lz'\in\mathcal H_k$. Since $\|L\|\le\sqrt2$, the lower limit of the normalized distance in (2) from $p+tz$ to the solution set is at least $\operatorname{dist}_F(R,\mathcal H_k)/\sqrt2$. Conversely, take a nearest matrix to $R$ in $\mathcal H_k$ and denote it by $S$. The direction $z'=z+((S-R)/2,(S-R)/2)$ satisfies $Lz'=S$ and is realized as the velocity of an actual differentiable curve, giving the reverse inequality. This proves (2).

## 5 Which parts actually depend on the original equation?

**First order.** The key to the zero-diagonal low-rank tangent cone formula in Note 43 is that the image of the differential of the defect is precisely the space of zero-diagonal matrices. The formula applies to many maps. For another analytic map $f$, provided that $f(p)=0$ and its differential has this space as its image, one can use a linear right inverse in place of $(C/2,C/2)$ in (5). If the homogeneous quadratic term of $f(p+h)$ is substituted for $Q$, the terms of degree three and higher contribute only $O(s^3)$ after substitution into (5) and leave all the equations to be solved at $s=0$ unchanged.

**Analyticity.** This substitution introduces additional constant and linear terms into the last group of equations in (4). Specifically, steps 1 and 2 still determine the variables selected outside $Z_0$ and the matrix $C$, respectively. Substituting this $C$ into the last step gives
$$
p_i n_i=\text{an affine function of all }p_j,n_j\ (j\in Z_0)\quad(i\in Z_0).
$$
This is because the differential of the homogeneous quadratic term at the prescribed direction is linear in $C$, while the homogeneous cubic term takes a fixed value at that direction. Set $p_i=\lambda e_1^T,\ n_i=h_i e_1$. The coefficient matrix for the unknowns $h_i$ is then $\lambda I-M$, with $M$ independent of $\lambda$. Avoiding finitely many values makes this matrix invertible. Thus the structure of Theorem 1 depends only on the image of the differential specified above and the diagonal entries of the quadratic term in the prescribed direction. The argument does not carry over to the case $k=0$ of Note 41, since there is then no first coordinate vector $e_1\in\mathbb F^k$ available. Likewise, for a remainder $O(|t|^{1+\alpha})$ after the velocity term, with $\alpha>1/2$, apply the invertible submatrix identity above to the defect divided by $t$. At a zero row and column both outer factors are $o(|t|^{1/2})$ and the middle inverse stays bounded. The diagonal entry is therefore $o(|t|)$, forcing the corresponding quadratic diagonal term to vanish.

**Distance.** The constant in (1) also uses the fact that the minimum-norm right inverse of $L(H,K)=\operatorname{off}(H+K)$ is precisely $(C/2,C/2)$. Knowing only that a general differential has the same image does not justify using the same constant. For the original equation, the explicit data are $D_{ii}=\sum_{a\ne i}X_{ia}Y_{ai}$. For $i\in Z$, we also have $Y_{ai}=-X_{ai}$ whenever $a\ne i$. Therefore
$$
\boxed{D_{ii}=-\sum_{a\ne i}X_{ia}X_{ai}\qquad(i\in Z).}
$$
These are precisely the quadratic balance conditions of Note 41. When the rank bound is attained, these conditions need to be checked only at indices for which both the row and the column vanish. The sum of the absolute values of these terms, together with the smallest nonzero singular value, controls the minimum cost of departing from the tangent line.

## 6 Relation to the existing literature

- Algebraic geometry already provides tools for studying the low-rank cone of zero-diagonal matrices as a matrix variety. Conca and Welker treat determinantal ideals with a prescribed graph of zero entries in [Lovász–Saks–Schrijver ideals and coordinate sections of determinantal varieties, Theorem 1.3 and Proposition 7.4](https://arxiv.org/pdf/1801.07916#page=16). When the graph of zero entries is a perfect matching, its positive matching decomposition number is 1. In characteristic zero, it follows directly that the corresponding ideal of minors of order $(k+1)$ defines a reduced scheme of the expected codimension and is prime for $k\ge2$. Here we take $1\le k<n$. We make no claim of originality for the properties of these cones themselves.
- In their preprint [Variational analysis of determinantal varieties, Assumption 2, Theorem 2 and Remark 4](https://arxiv.org/pdf/2511.22613v3#page=22), Yang, Gao, and Yuan give rules for first- and second-order tangent sets of intersections involving low-rank sets under the relevant regularity assumptions. The low-rank factorizations and block elimination used here are standard methods for such problems. We cannot assume the linear distance error bound used in Remark 4 of that paper. Specifically, take the example of order three in Section 1 and consider $M=\{(a,T):\operatorname{rank}T\le1\}$ and $K=\{(a,T):T=\Delta(a)\}$ in the product space. The point $(p+tz,tR)$ already belongs to $M$ and lies at distance at most $O(t^2)$ from $K$, whereas its distance to $M\cap K$ is at least $\delta(t)\sim |t|^{3/2}$. The ratio of the latter distance to the former is unbounded.
- The present literature search on low-rank constraints, coincidence of matrix products, second-order tangent sets, and Hölder error bounds did not identify a single statement directly giving both the full velocity classification obtained here and (1). The analytic lifting and the input-space distance coefficient are results proposed in this note for further verification. Section 5 lists the precise dependencies. These findings do not establish international priority.
