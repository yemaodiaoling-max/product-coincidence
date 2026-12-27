# Velocities at the identity and exceptions in low orders

[Contents](../README.md) · D041 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/velocities.md)

For the existing theory of the quadratic model, see [Bulois, Theorem 2.2](https://arxiv.org/pdf/1706.05456#page=7) and the [analysis at diagonal points](diagonal.md). Lifting directions that satisfy the initial form equations to solution arcs of the original equations requires a separate argument.

We study only the geometry of
$$
\Gamma_0=\{(A,B):AB=A\circ B\}
$$
near $(I,I)$. Three distinct questions arise.

1. In which directions does the equality continue to hold to first order?
2. Can such a direction occur as the velocity of an actual solution curve?
3. If so, can the motion follow a straight line? Can it follow a curve that is at least twice differentiable?

At this point, the three questions admit separate, explicit answers. When one matrix is fixed at $I$, the other must be diagonal. When both are allowed to vary, we already have solutions such as
$$
A=I+tE_{12},\qquad B=I-\frac{t}{1-t}E_{12}
$$
This can be verified by direct substitution. Replacing the second coefficient by $-t$ leaves the initial velocity unchanged but makes the defect equal to $t^2E_{12}$. Thus, although both sections are linear, the full solution set still admits directions that require curvature.

**Main results.** Throughout the following summary, branches and dimensions refer to the local solution set in the complex analytic sense. The table includes the diagonal degrees of freedom. The velocity criteria are the same over the reals.

| Order | Dimension allowed by the linearization | Dimension of the local solution set | Local analytic branches through $(I,I)$ |
|---|---:|---:|---|
| $1$ | 2 | 2 | One branch, with the equation satisfied identically |
| $2$ | 6 | 5 | Two branches, one consisting of pairs of upper triangular matrices and the other of pairs of lower triangular matrices |
| $3$ | 12 | 9 | Eight branches, six simultaneously triangular and the other two belonging to the same global principal component |
| $n\ge4$ | $n^2+n$ | $n^2$ | One branch, still singular |

**Why orders two and three are exceptional.** Assign a number $p_{ij}=p_{ji}$ to each pair of indices and require the numbers incident to each index to sum to zero. In order two there is only one edge. In order three there is only one triangle, and requiring all three sums to vanish still forces every edge value to be zero. Order four is the first in which one can assign $1,-1,1,-1$ alternately to four edges. These numbers represent the products of the velocities of two oppositely directed matrix entries.

Sections 1–3 give the velocity criteria and examples. Section 4 gives the exact local equations in orders two and three. Sections 5 and 6 establish the velocity criteria and the number of local branches in all orders. Sections 7 and 8 identify the principal component and describe what changes when diagonal entries vanish.

## 1 Eliminating the variables that can always be solved for

Multiplying the rows of $A$ and the columns of $B$ by independent nonzero constants preserves the equality. Near $(I,I)$ there is a unique representation
$$
A=D_A(I+X),\qquad B=(I+Y)D_B,\qquad
X_{ii}=Y_{ii}=0 ,
$$
where $D_A,D_B$ are the original diagonal parts of the two matrices. They may be chosen independently and contribute $2n$ degrees of freedom. We henceforth study only $X,Y$.

Write $\operatorname{off}$ for the operation of setting the diagonal entries to zero. The original equation is equivalent to
$$
X+Y+\operatorname{off}(XY)-X\circ Y=0,\qquad (XY)_{ii}=0\quad(1\le i\le n). \tag{1}
$$
The first system is linear in $Y$, and its coefficient operator at $X=0$ is the identity. Thus, for every sufficiently small $X$, there is a unique solution $Y=Y(X)$, and
$$
Y(X)=-X+\operatorname{off}(X^2)-X\circ X+O(\|X\|^3).
$$
**A formulation symmetric in the two matrices.** To avoid giving precedence to $X$, one may instead set $S=(X+Y)/2,\ Z_*=(X-Y)/2$. Then
$$
2S+S^2-Z_*^2+[Z_*,S]-S\circ S+Z_*\circ Z_*=0 .
$$
The off-diagonal part uniquely determines $S=S(Z_*)=\tfrac12(\operatorname{off}(Z_*^2)-Z_*\circ Z_*)+O(\|Z_*\|^3)$ because its linear part in $S$ is $2S$. It remains to substitute this expression into the diagonal equations. In these coordinates the involution $(A,B)\mapsto(B^T,A^T)$ is precisely $(S,Z_*)\mapsto(S^T,-Z_*^T)$. Below we use the $X$ coordinates, which facilitate columnwise elimination and agree with $Z_*$ to first order at the origin.

Only the $n$ conditions $F_i(X)=(XY(X))_{ii}=0$ remain. Expanding by degree gives
$$
\begin{aligned}
F_i(X)&=-q_i(X)+T_i(X)+O(\|X\|^4),\\
q_i(X)&=(X^2)_{ii}=\sum_{j\ne i}x_{ij}x_{ji},\\
T_i(X)&=(X^3)_{ii}-\sum_{j\ne i}x_{ij}x_{ji}^2 .
\end{aligned}\tag{2}
$$
Although the original equation contains only quadratic terms, eliminating the other variables introduces terms of degrees three, four, and higher. These terms determine which variations allowed by the quadratic conditions can be continued smoothly.

For the unnormalized velocity $(U,V)=(A'(0),B'(0))$, the **first-order condition** is precisely
$$
\operatorname{off}(U+V)=0 .
$$
Thus it suffices to record $Z=\operatorname{off}U=-\operatorname{off}V$ and choose the two diagonal parts arbitrarily. The linearization allows a total of $n(n-1)+2n=n^2+n$ degrees of freedom. The resulting space is indeed the tangent space of the actual solution set, since the preceding single-entry example, its relabelings, and arbitrary diagonal variations already furnish a spanning set of directions.

If $X(t)=tZ+o(t)$ is an actual solution arc, dividing (2) by $t^2$ and taking the limit gives the **quadratic conditions**
$$
\boxed{\quad q_i(Z)=\sum_{j\ne i}z_{ij}z_{ji}=0\qquad(\forall i).\quad} \tag{3}
$$
For example, $Z=E_{12}+E_{21}$ passes the first-order test but fails (3), so no differentiable solution arc has this velocity.

There is also the most restrictive criterion, the **straight-line condition**. For the unnormalized straight line $(I+tU,I+tV)$, direct expansion gives
$$
\operatorname{off}(U+V)=0,\qquad UV=U\circ V .
$$
A curved solution arc can compensate for the off-diagonal defect by a second-order displacement. A straight line has no such freedom.

## 2 Criteria for realizable velocities

Construct an undirected graph from $Z$. Draw an edge $\{i,j\}$ whenever at least one of the two directed entries $z_{ij},z_{ji}$ is nonzero. **The edge must be drawn even if only one direction is nonzero.** Assign the value $p_{ij}=z_{ij}z_{ji}$ to the edge. Equation (3) says precisely that the edge values incident to each vertex sum to zero.

If a connected component $C$ admits a two-coloring, meaning that every edge joins vertices of different colors, assign the signs $\sigma_i=1,-1$ to the two colors, respectively, and compute
$$
L_C(Z)=\sum_{i\in C}\sigma_i T_i(Z)
=\sum_{\substack{i\in C,\ \sigma_i=1\\j\in C,\ \sigma_j=-1}}
z_{ij}z_{ji}(z_{ij}-z_{ji}).\tag{4}
$$
The equality on the right uses the fact that a bipartite graph has no closed walk of length three, so $(Z^3)_{ii}=0$. Interchanging the colors merely reverses the sign. Isolated vertices automatically pass the test.

**Theorem 1.** At $(I,I)$, let $(U,V)$ be a prescribed velocity satisfying the first-order condition. The following criteria hold over both the reals and the complex numbers. Curves of class $C^k$ have a real parameter, and analytic arcs may be represented by convergent power series.

| Desired motion | Necessary and sufficient conditions |
|---|---|
| $C^1$ solution arc | All $q_i(Z)=0$ |
| $C^2$ solution arc | All $q_i(Z)=0$ and, for every bipartite connected component, $L_C(Z)=0$ |
| Analytic solution arc | Exactly the same as for $C^2$ |

In orders two and three, (3) forces every $p_{ij}=0$, so (4) holds automatically. Only from order four onward can a direction satisfy the quadratic conditions yet fail to be realizable along a twice differentiable solution curve. The threshold here is determined by the length of the shortest even cycle.

Equation (3) describes precisely the **tangent cone**, that is, the set of all limiting directions obtained by rescaling actual solutions as they approach the base point. Every such rescaled limit satisfies (3). Theorem 1 shows that every such direction can be realized by an actual $C^1$ curve. The tangent space is the linear span of this cone and is usually much larger.

## 3 Two examples verifiable by direct substitution

### The three-cycle direction in order three requires curvature

Set
$$
P=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix},
\quad
a(t)=\frac{2t}{(1+t)(1+t^2)},\quad
A(t)=I+a(t)(P+tP^2),\quad B(t)=A(-t).
$$
Since $P^3=I$ and $I,P,P^2$ have pairwise disjoint supports, direct multiplication gives $A(t)B(t)=A(t)\circ B(t)$. The velocity is $(2P,-2P)$. Along the straight line with this velocity the ordinary product is $I-4t^2P^2$ and the Hadamard product is $I-4t^2P$, giving defect $4t^2(P-P^2)$. On the curve the quadratic coefficients of the two matrices sum to $4(P^2-P)$ and cancel this defect. Replacing $P$ by $P^T$ gives the reversed three-cycle.

### A realizable velocity in order four with no corresponding twice differentiable solution arc

Set
$$
Z=\begin{pmatrix}
0&1&0&-1\\
1&0&1&0\\
0&-1&0&1\\
1&0&1&0
\end{pmatrix}.
$$
The edge values along the four-cycle $12,23,34,41$ are $1,-1,1,-1$. Every $q_i$ vanishes. On the other hand,
$$
T(Z)=(0,-2,0,-2)^T,\qquad
(1,-1,1,-1)T(Z)=4.
$$
Thus $(Z,-Z)$ can occur as the velocity of a $C^1$ solution arc but not of a $C^2$ solution arc. Adjoining an identity block in the lower right gives examples in every higher order.

One can see directly how fractional powers arise. Take $t=s^2>0$ and set
$$
X=s^2\big[Z+s(E_{13}+\lambda E_{31})+
s^2(aE_{12}+bE_{23}+cE_{34})\big].
$$
Dividing $F(X)$ by $s^6$ and evaluating at $s=0$ gives
$$
T(Z)-\lambda(e_1+e_3)-a(e_1+e_2)+b(e_2+e_3)-c(e_3+e_4).
$$
The choice $\lambda=2,\ a=c=-2,\ b=0$ makes this expression vanish, and the determinant of the four coefficient columns is $-2$. The implicit function theorem gives analytic solutions for these four parameters as functions of $s$. Returning to $t$ gives $X=tZ+O(t^{3/2})$. For $t<0$, take $s^2=-t$, replace $Z$ by $-Z$, and change the initial value of $\lambda$ to $-2$. The same argument gives a solution. The two sides join at zero to form a $C^1$ solution arc, with $Y$ uniquely determined by (1).

## 4 The exact local geometry in orders two and three

So far we have used only the first few terms of the equations. In small orders, an analytic change of coordinates can eliminate all higher-order terms.

### Order two

Write $x_{12}=a,\ x_{21}=b$. Equation (1) gives directly
$$
y_{12}=-\frac a{1-a},\qquad y_{21}=-\frac b{1-b}.
$$
Both diagonal conditions are equivalent to $ab=0$. Thus there are exactly two branches, each consisting of a coordinate axis together with the four diagonal parameters of the two matrices and having dimension $5$. The point lies on both triangular branches.

### Order three

After normalization, write
$$
I+X=\begin{pmatrix}1&a&b\\ c&1&d\\ e&f&1\end{pmatrix},
\quad u=(a,d,e),\quad v=(c,f,b).
$$
Set $p_i=u_iv_i$, $U_*=u_1u_2u_3$, $V_*=v_1v_2v_3$, and $h=U_*+V_*$.

Near the identity, given $A=I+X$, normalize the $j$th entry of the partner's $j$th column to 1. The other two entries are then uniquely determined by the other two rows. Since the principal submatrix of $M_j=A-\operatorname{diag}(Ae_j)$ obtained by deleting row and column $j$ is the identity at the base point, the last equation is equivalent to $\det M_j=0$. Expanding the three determinants using [equation (1) of 37](../global/order-three.md) gives
$$
\begin{pmatrix}
1-e&0&1-c\\
1-f&1-a&0\\
0&1-b&1-d
\end{pmatrix}
\begin{pmatrix}p_1\\p_2\\p_3\end{pmatrix}
=h\begin{pmatrix}1\\1\\1\end{pmatrix}.
$$
Denote the coefficient matrix on the left by $M$. Its determinant at the origin is 2. Set $g=M^{-1}\mathbf1$, so that $g_i(0)=1/2$. The equations become
$$
R_i=p_i-g_i h=0.
$$
We now make an invertible analytic change of coordinates. Set
$$
G=g_1g_2g_3,\qquad
\lambda=\frac{1+\sqrt{1-4Gh}}2,\qquad \lambda(0)=1.
$$
For $\{i,j,k\}=\{1,2,3\}$, take
$$
\widehat u_i=u_i-\frac{g_i}{\lambda}v_jv_k,\qquad
\widehat v_i=v_i-\frac{g_i}{\lambda}u_ju_k.
$$
The differential of this change of coordinates at the origin is the identity. Using $\lambda^2-\lambda+Gh=0$, direct multiplication gives
$$
\widehat u_i\widehat v_i
=R_i+\frac{g_i^2}{\lambda^2}(p_jp_k-g_jg_k h^2)
=R_i+\frac{g_i^2}{\lambda^2}(p_kR_j+g_jhR_k).
$$
The right-hand side is the product of an analytic matrix equal to the identity at the origin and the vector $R$. Thus, in the new coordinates, the solution set is given **exactly** by
$$
\boxed{\widehat u_1\widehat v_1=\widehat u_2\widehat v_2
=\widehat u_3\widehat v_3=0.}
$$

Setting one variable in each of the three pairs to zero gives a total of $2^3=8$ branches. Each has three free off-diagonal parameters and six diagonal parameters and is a smooth nine-dimensional analytic branch. The dimension of the intersection of two branches is 6 plus the number of edges on which the two choices agree.

- The six mixed orientations are all transitive and correspond to the six triangular orderings. The change of coordinates preserves these planes. For example, when $v_1=v_2=u_3=0$, the corresponding three hatted variables also vanish. The converse follows from local invertibility.
- The other two branches satisfy $\widehat v=0$ and $\widehat u=0$, respectively. On the first branch, $v_i=g_i u_ju_k/\lambda$, with lowest-degree term $u_ju_k/2$. The other branch is obtained by interchanging $u,v$. At a general point of either branch, all six off-diagonal entries are nonzero. The two three-cycle curves of Section 3 also lie on these two branches, respectively.

By the [global classification in 37](../global/order-three.md), the latter two branches belong to the same global principal component. Within this neighborhood they intersect only along the family of diagonal solutions. Thus $(I,I)$ lies on **7 global irreducible components and 8 local analytic branches**. The two counts answer different questions.

## 5 Proof of the velocity criteria

**Necessity.** The first-order and quadratic conditions have already been established. If $X(t)=tZ+t^2W+o(t^2)$, substitution into (2) gives the cubic condition
$$
dq_Z(W)=T(Z),\qquad
dq_Z(W)=\sum_{i<j}(z_{ji}w_{ij}+z_{ij}w_{ji})(e_i+e_j). \tag{5}
$$
Multiply (5) on the left by the alternating sign vector of any bipartite connected component, extended by zero on the other components. The left-hand side vanishes identically, so the condition $L_C=0$ in (4) is necessary. This argument uses only a second-order expansion and does not require the curve to be three times differentiable.

**Sufficiency.** The connected components can be reassembled as diagonal blocks, so it suffices to treat a single connected component with $m$ vertices. For an isolated vertex, take the constant solution. The two-vertex case follows from the exact formulas in order two. Henceforth assume $m\ge3$. For each edge $\{i,j\}$, choose a matrix entry as a variable whose coefficient in $dq_Z$ is a nonzero multiple of $e_i+e_j$. This is always possible because at least one direction is nonzero.

**The nonbipartite case.** If a vector $w$ satisfies $w_i+w_j=0$ on every edge, traversing an odd cycle gives $w_i=-w_i$, and connectivity then gives $w=0$. Hence $dq_Z$ has full rank. Choose $m$ independent variables to form $W$ and set all remaining entries to zero. Put
$$
X=t(Z+tW).
$$
The quotient $F(X)/t^3$ extends analytically across $t=0$, where its value is $T(Z)-dq_Z(W)$. Its derivative with respect to the chosen variables is invertible, so the implicit function theorem gives an analytic solution arc.

**The bipartite case.** Let $\sigma$ be the alternating sign vector of the two colors. Choose a spanning tree. The vectors $e_i+e_j$ associated with its $m-1$ edges are linearly independent, as one sees by considering the leaves successively. They span the hyperplane $\sigma^\perp$. Choose the corresponding $m-1$ matrix entries according to the preceding rule, and let $W_0$ denote a matrix whose only free entries are in these positions.

Since $m\ge3$, there are always two vertices $a,b$ of the same color. There is no edge between them, so $z_{ab}=z_{ba}=0$. Variations in these two positions do not affect the left-hand side of (5).

Suppose $\sigma^TT(Z)=0$. We seek an analytic solution. Take
$$
W=W_0+\alpha E_{ab}+\beta E_{ba},\qquad X=t(Z+tW).
$$
Denote the homogeneous part of degree four of $F$ by $H_4$. Then
$$
\frac{F(X)}{t^3}
=T(Z)-dq_Z(W_0)
+t\big[-q(W)+dT_Z(W)+H_4(Z)\big]+O(t^2).
$$
Retain these equations after projection onto $\sigma^\perp$ and divide the equation in the $\sigma$ direction by one further factor of $t$. All the resulting expressions are analytic. At $t=0$, the first $m-1$ equations determine $W_0$ uniquely. The remaining equation has the form
$$
-2\sigma_a\alpha\beta+c_1\alpha+c_2\beta+c_3=0 .
$$
Here the $c_i$ are independent of $\alpha,\beta$. Indeed, $q$ involves only the product of a pair of oppositely directed entries on each edge, whereas $dT_Z$ is linear. Choose $\alpha$ to avoid the single value at which the coefficient of $\beta$ vanishes. We can then solve for $\beta$. The Jacobian of the full system with respect to $W_0,\beta$ is an invertible block lower triangular matrix, so the implicit function theorem gives an analytic solution arc.

Finally, even when $\sigma^TT(Z)\ne0$, we must still construct a $C^1$ solution. Take
$$
X=s^2\big[Z+s(E_{ab}+\lambda E_{ba})+s^2W_0\big].
$$
Now $F(X)/s^6$ is analytic at zero, with value
$$
T(Z)-\lambda(e_a+e_b)-dq_Z(W_0).
$$
The additional vector $e_a+e_b$ has inner product $\pm2$ with $\sigma$ and supplies precisely the one missing direction. The derivative with respect to $\lambda,W_0$ is therefore invertible, and we can solve for these variables as analytic functions of $s$. Setting $t=s^2$ gives a right-hand curve with velocity $Z$. On the left, apply the same construction to $-Z$. After the linear term, the power series begin at order $|t|^{3/2}$, so the first derivatives on the two sides join continuously.

Recover $Y$ from (1) and restore the diagonal scalings. This allows the two diagonal velocities to be prescribed arbitrarily. Theorem 1 follows.

## 6 Why there is only one local analytic branch from order four onward

We explain how the irreducibility of the tangent cone determines the number of local branches. Count only the normalized off-diagonal variables and write $E=\binom n2$. First project the $2E$ directed variables onto the $E$ undirected edge values
$$
\pi: Z\longmapsto (p_{ij})_{i<j},\qquad p_{ij}=z_{ij}z_{ji}.
$$
Let $D$ be the $n\times E$ matrix whose columns are $e_i+e_j$. The tangent cone is given by $D\pi(Z)=0$.

For $n\ge3$, the complete graph contains a triangle, so the odd-cycle argument of the preceding section gives $\operatorname{rank}D=n$. Thus the number of degrees of freedom in the edge values is
$$
\dim\ker D=E-n=\frac{n(n-3)}2 .
$$
This number is zero in order three. From order four onward, every edge lies on a four-cycle. Assigning $1,-1,1,-1$ alternately along that cycle and zero to all other edges gives a kernel vector that is nonzero on the chosen edge. Thus $\ker D$ is contained in no coordinate hyperplane, and all edge values are nonzero at a general point.

When all edge values are nonzero, choose $z_{ij}\ne0$ arbitrarily for each pair of indices and then set $z_{ji}=p_{ij}/z_{ij}$. Thus this part of the tangent cone is isomorphic to the product of a nonempty open subset of $\ker D$ with $(\mathbb C^\times)^E$. It is irreducible and has dimension
$$
(E-n)+E=n(n-2).
$$
If some edge values vanish, each pair satisfying $z_{ij}z_{ji}=0$ still has only one degree of freedom, while the dimension of the base drops by at least one. Stratifying by the set of zero-valued edges shows that the remaining locus has strictly smaller dimension. Since the tangent cone is defined by only $n$ equations, every irreducible component has dimension at least $2E-n$. Hence the tangent cone is irreducible.

**From the tangent cone to the original solution set.** We must still rule out the possibility that several analytic branches have exactly the same tangent cone. Set $d=2E-n$. Every local analytic branch $W$ of the normalized solution set has dimension at least $d$. By the basic fact that an analytic set and its tangent cone have the same dimension, the tangent cone of $W$ is contained in the irreducible cone of dimension $d$ described above and must therefore equal the entire cone.

Choose a point $Z_0$ on the cone at which all edge values are nonzero. Consider the rescaled equations
$$
\mathcal F(t,Z)=F(tZ)/t^2=0 .
$$
They extend analytically across $t=0$ by (2). Since $dq_{Z_0}$ has full rank, these equations define a smooth analytic set of dimension $d+1$ near $(0,Z_0)$. The tangent cone of every branch $W$ contains $Z_0$, so there are points satisfying $t\ne0,\ tZ\in W$ arbitrarily close to $(0,Z_0)$. When $t\ne0$, the change of coordinates $(t,Z)\leftrightarrow(t,tZ)$ is invertible, so near these points the condition $tZ\in W$ defines an analytic subset of dimension $d+1$. Since it has the same dimension as the smooth ambient space, it contains a nonempty open subset. By the analytic identity principle, throughout a single sufficiently small connected smooth neighborhood of $(0,Z_0)$, the point $tZ$ must belong to every $W$.

If there were two distinct branches, their intersection would have dimension less than $d$. Yet fixing a sufficiently small nonzero $t$ in the preceding neighborhood would give an open piece of dimension $d$ common to both, a contradiction. Thus there is only one local analytic branch. Restoring the $2n$ free diagonal parameters gives dimension $n^2$.

The single-branch conclusion concerns only a neighborhood of $(I,I)$ and does not imply that the whole of $\Gamma_0$ is irreducible. Row and column scalings send any pair of invertible diagonal matrices to $(I,I)$, so the local conclusions of this paper also apply at every such diagonal point.

## 7 From order four onward, this branch does arise from generic completion

Local uniqueness alone does not show whether the branch projects onto general off-diagonal data. We now verify that it does, so by [36](../completion/monodromy.md) this branch belongs precisely to $\mathcal P_n$. The proof also reveals a direct connection between quadratic balance and the Jacobian of diagonal completion.

Fix $n\ge4$. In the complete graph, choose a cycle that passes through each vertex exactly once. Give the cycle edges weight $n-3$ and all remaining edges weight $-2$. Let $P$ be the symmetric zero-diagonal matrix of these edge weights, $C$ the adjacency matrix of the cycle, and $J$ the all-ones matrix. Then
$$
P=(n-1)C-2(J-I),\quad P\mathbf1=0,\quad\operatorname{rank}P=n-1 .
$$
If there were a further nonzero kernel vector in $\mathbf1^\perp$, the integer matrix $C$ would have the nonintegral rational eigenvalue $-2/(n-1)$, contradicting the rational root theorem for monic polynomials with integer coefficients.

Choose $z_{ij}z_{ji}=P_{ij}$. For each pair, take either direction as a free nonzero variable. The choices can be made so that
$$
\sum_i T_i(Z)=\operatorname{tr}Z^3-\sum_{i\ne j}P_{ij}z_{ji}\ne0 .
$$
Indeed, the second sum contains nonzero Laurent monomials involving only one edge, whereas every term arising from a closed walk of length three involves three edges and cannot cancel them. The graph is complete, so Section 5 gives an actual analytic solution $X(t)=tZ+O(t^2)$.

First fix the off-diagonal entries of $A$ to be $X(t)$, and let $r_i$ denote the reciprocals of the diagonal entries to be filled in. After row normalization, the matrix is $I+\operatorname{diag}(r)X(t)$. The equations to be solved are precisely
$$
F(\operatorname{diag}(r)X(t))=0.
$$
Let $L(t)$ be the Jacobian with respect to $r$ evaluated at $r=\mathbf1$. The quadratic terms of (2) and the condition $q(Z)=0$ give
$$
L(t)=-t^2P+O(t^3).
$$
Scaling all rows simultaneously and differentiating according to homogeneous degree also gives
$$
L(t)\mathbf1=-2q(X(t))+3T(X(t))+O(t^4)=t^3T(Z)+O(t^4).
$$
The last step uses $F(X(t))=0$. Since $\operatorname{adj}(-P)=c\mathbf1\mathbf1^T$ with $c\ne0$, the first-order expansion of the determinant gives
$$
\det L(t)=c\,t^{2n+1}\sum_iT_i(Z)+O(t^{2n+2}).
$$
Thus at sufficiently small nonzero $t$ the implicit function theorem gives a unique local continuation of the completed diagonal under small perturbations of the given off-diagonal data. Recover the partner from (1). The image contains a nonempty Euclidean open set, so the projection of the containing global component is Zariski dense. Uniqueness here is local to a neighborhood of the chosen completion.

## 8 How the number of branches increases when diagonal entries vanish

Fix a base point $(I,D)$, where $D=\operatorname{diag}b^0$ may have arbitrary zero entries. Write $T_0=\{i:b_i^0\ne0\}$ and $z=n-|T_0|$. For nearby solutions, we may still write $A$ as $D_A(I+X)$. There is no longer any need to divide the columns of $B$ by potentially vanishing diagonal entries. The off-diagonal equations for column $j$ uniquely determine the remaining entries of that column, with the right-hand side proportional to $b_j=B_{jj}$. Thus the exact local form is
$$
B=(I+Y(X))\operatorname{diag}b,\qquad
\boxed{b_j F_j(X)=0\quad(1\le j\le n).}
$$
Here $Y,F$ are precisely the analytic functions of Section 1. Each zero diagonal entry gives two possibilities. We may retain a zero column or impose $F_j(X)=0$ to allow that column to become nonzero. The entire local solution set is the union of the following families
$$
T_0\subseteq S\subseteq[n],\qquad
b_j=0\ (j\notin S),\qquad F_j(X)=0\ (j\in S).
$$

**The numbers of local analytic branches over the complex numbers are as follows.**

| Order | Number of local analytic branches through $(I,D)$ |
|---|---:|
| 1 | $1$ |
| 2 | $2+\mathbf1_{D=0}$ |
| 3 | $2^z+7$ |
| $n\ge4$ | $2^z$ |

**Proof.** For $n\ge4$, retain only the rows indexed by $S$ in the incidence matrix of Section 6. The resulting matrix still has full row rank, and its kernel still contains a vector with all edge values nonzero. The same holds when $n=3$ and $S$ is a proper subset. It suffices to consider the two-row case. For example, for $S=\{1,2\}$ take $p_{12}=1,\ p_{13}=p_{23}=-1$. The same choice works with fewer rows. In both cases, therefore, the quadratic zero locus considered first is irreducible of dimension $2E-|S|$, by the same argument as in Section 6. The tangent cone of each actual branch is contained in this locus and has dimension at least $2E-|S|$, so each tangent cone equals the entire locus. The same rescaling and implicit function argument then shows that the local analytic branch of $F_j=0\ (j\in S)$ is unique.

After restoring the $n$ diagonal parameters of $A$ and the $|S|$ diagonal parameters of $B$, each corresponding family of solution pairs has dimension exactly $n^2$. At a general point of each family, the set of nonzero columns is $S$. The families are therefore distinct, and none contains another. In order three, when $S=[3]$, replacing one branch by the eight branches of Section 4 increases the total by seven. In order two, every nonempty $S$ forces $x_{12}x_{21}=0$, and all resulting families are contained in the two branches for $S=[2]$. If $D=0$, there is also the entire family $B=0$ corresponding to $S=\varnothing$, with $X$ unrestricted. Finally, order one is verified directly. $\square$

For example, in order four there is only one branch when $D=I$, two when $D=\operatorname{diag}(1,1,1,0)$, and sixteen when $D=0$. These three points lie in the same linear section with $A=I$ fixed. Thus comparing the dimensions of the two sections does not suffice to determine the geometry of the entire solution set nearby. One must also examine which equations cease to impose constraints at the base point.
