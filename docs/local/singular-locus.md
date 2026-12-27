# Local branches of the singular locus in order four

[Contents](../README.md) · D054 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/singular-locus.md)

We study $AB=A\circ B$ over the complex numbers. Fix the identity pair $(I,I)$ in order four. The [appendix to 46](diagonal.md) shows that the solution set has only one local branch at this point, of dimension 16, and that its singular locus has dimension 11. [51, Section 4](jacobian.md) directly constructs 70 branches of maximal dimension in the singular locus. We continue the enumeration of these branches here.

**Theorem.** Let $N$ denote the number of irreducible complex analytic branches of maximal dimension of the singular locus at the identity pair. Then
$$
\boxed{N=178.}
$$
The count of 178 branches identified so far treats different index labelings separately. Their tangent cones contain a total of 202 distinct three-dimensional direction spaces. Here and throughout, three-dimensional refers to the dimension after removing the diagonal parameters.

| Directed support of a general direction | Number of three-dimensional direction spaces | Number of branches identified |
|---|---:|---:|
| One isolated vertex and an oriented triangle on the other three vertices | 32 | 32 |
| Oriented star | 32 | 32 |
| Path on four vertices whose three edges are not all directed from one end to the other | 72 | 72 |
| Bipartite graph $K_{2,2}$ with all four edges directed from one part to the other | 6 | 6 |
| Diamond with two directed paths of length two from the source to the sink | 12 | 12 |
| Full chain of length three, and such a chain with an additional edge directed from its first vertex to its last | $24+24$ | 24 |
| Directed cycle with all four edges oriented consistently around the cycle | 0 | 0 |

The penultimate row of the table is particularly susceptible to double counting. Each full chain gives an irreducible three-dimensional branch, but this branch has two distinct tangent planes at the origin. All the other branches identified so far are smooth. We first construct the branches individually and then prove that each three-dimensional direction space belongs to at most one branch of maximal dimension. We do not count branches of lower dimension here.

## 1 Recasting singularity in terms of upper triangular equations

The two invertible diagonal parts can be rescaled freely. We therefore work throughout with
$$
A=I+X,\qquad B=I+Y,\qquad x_{ii}=y_{ii}=0 .
$$
For fixed sufficiently small $X$, the off-diagonal equations determine $Y=Y(X)$ uniquely and analytically. Write the four remaining equations as $f_i=-(XY)_{ii}=0$. By Paper 46, they define a reduced eight-dimensional complete intersection. Denote the singular locus in these normalized coordinates by $\Sigma$. Then $\dim_0\Sigma=3$. Restoring the diagonal parameters amounts to taking the product with a smooth eight-dimensional germ.

Start with an acyclic directed graph. Arrange the indices in topological order and allow off-diagonal entries only in positions corresponding to reachability by directed paths. Thus $A,B$ are both upper triangular. If we can find scalars $s_i$, all nonzero, such that
$$
x_{ij}=g_{ij} y_{ij},\qquad g_{ij}=s_j/s_i ,
\tag{1}
$$
the resulting exact solution is necessarily singular. Indeed, setting $S=\operatorname{diag}s$ gives $A^TS=SB^T$, whence
$$
C=A^{-T}S=SB^{-T},\qquad
A^TC=CB^T=S=A\circ C=B\circ C .
$$
The last two equalities use the fact that $C$ is lower triangular with diagonal $s$. By [51, equation (3)](jacobian.md), $C$ gives a nontrivial linear dependence among the differentials of the equations.

The off-diagonal equations for the matrix product now reduce to
$$
(1+g_{ij})y_{ij}-g_{ij}y_{ij}^2
       +\sum_{i\to k\to j}x_{ik}y_{kj}=0 .
\tag{2}
$$
Here the sum runs over all indices lying between the two endpoints in the reachability order. Both sides vanish automatically at positions not corresponding to reachability. If there is no intermediate index, we may choose any sufficiently small $x_{ij}$ and set
$$
y_{ij}=-\frac{x_{ij}}{1-x_{ij}},\qquad s_j=-(1-x_{ij})s_i .
\tag{3}
$$
If the longest directed path from $i,j$ has length two, the ratio $g_{ij}$ obtained by propagating (3) is close to 1. The derivative of (2) with respect to $y_{ij}$ at the origin is then 2, so (2) uniquely determines a small $y_{ij}$ whose expansion begins in degree two. We then obtain $x_{ij}$ from (1). This step also applies when there are two intermediate indices.

## 2 The 154 smooth branches

Each construction below gives a closed, smooth three-dimensional analytic germ. These germs lie in $\Sigma$, so equality of dimensions makes each an irreducible component of $\Sigma$. To distinguish the branches, it suffices to record their tangent planes in the $X$ coordinates.

**One isolated vertex.** Choose an index and set its row and column in $X$ equal to zero. The block structure gives the same conclusion for $Y$. The differential $df_i$ corresponding to this index vanishes. The remaining solution set of order three has eight smooth branches whose tangent planes correspond to the eight orientations of a triangle, as shown in [41](velocities.md). This gives $4\cdot8=32$ branches in all.

**Trees with no directed path of length three.** On four labeled vertices there are 4 stars and $4!/2=12$ paths. Each tree has eight orientations. For each path, two orientations give a directed path from one end to the other, and we reserve these for the next section. Choose any root, set $s=1$ at the root, and propagate (3) or its inverse along the tree. Since a tree has no cycles, the three edge values can be chosen independently. Equation (2) uniquely determines the entries at positions reachable in two steps. None of the additional entries has a linear term, so the tangent plane is precisely the coordinate space of the original three directed edges. This gives $4\cdot8+12\cdot6=104$ branches.

**Acyclic orientations in which all four edges are cover relations.** There are three ways to label the undirected graph $K_{2,2}$. Fix one of them. First take the two orientations in which all edges point from one part to the other, then the four diamond orientations. Each of the latter is determined by specifying the unique source, with the opposite vertex as the sink. None of the four original edges has an intermediate index. Propagate (3) along any spanning tree. The remaining edge must also satisfy (3), so its value is uniquely determined as an analytic function of the first three.

More explicitly, take the two color classes to be $\{1,2\}$ and $\{3,4\}$ and, in the order $13,14,23,24$, write
$$
\varepsilon=(1,-1,-1,1),\qquad
\tau_e=\begin{cases}1&\text{from the first color to the second},\\-1&\text{in the reverse direction}.\end{cases}
$$
Let $u_e$ denote the edge value in the chosen direction. The compatibility condition obtained by traversing all four edges once around the cycle is
$$
\prod_e(1-u_e)^{\tau_e\varepsilon_e}=1,\qquad
L(u):=\sum_e\tau_e\varepsilon_e u_e=0\quad\text{defines its tangent plane}.
\tag{4}
$$
A diamond has one additional position from the source to the sink. Its entry is determined by (2) and again begins in degree two. We thus obtain $3(2+4)=18$ smooth three-dimensional germs. A general vector in each tangent plane has four nonzero entries, and its support recovers precisely the chosen orientation.

The tangent planes above are pairwise distinct, giving a total of $32+104+18=154$ branches.

## 3 Each full chain gives one branch and two tangent planes

After relabeling, we may take the full chain to be $1\to2\to3\to4$. Set
$$
x_{12}=a,\qquad x_{23}=b,\qquad x_{34}=c .
$$
First use (3) and (2) to solve for the entries up to and including positions at distance two. Setting $z=y_{14}$, we have
$$
g=g_{14}=-(1-a)(1-b)(1-c),\qquad h=1+g,\qquad x_{14}=gz .
$$
The last equation is
$$
-g z^2+h z+R=0,\qquad R=a y_{24}+x_{13}y_{34}.
\tag{5}
$$
Since $g$ is a unit, we can recover $(a,b,c,z)$ analytically from $X$. It therefore suffices to study the hypersurface germ defined by (5).

Write $O(k)$ for terms of total degree at least $k$. For adjacent edge values $a,b$, the equation at distance two is
$$
\big(1+(1-a)(1-b)\big)y_{13}
 -(1-a)(1-b)y_{13}^2=\frac{ab}{1-b}.
$$
Hence
$$
\begin{aligned}
y_{13}&=ab/2+ab(a+3b)/4+O(4),\\
x_{13}&=ab/2+ab(-a+b)/4+O(4),\\
y_{24}&=bc/2+bc(b+3c)/4+O(4).
\end{aligned}
$$
Substituting $y_{34}=-c/(1-c)$, we find that the cubic terms cancel exactly, giving
$$
R=\tfrac14abc(a+c)+O(5).
$$

**Irreducibility.** The discriminant of (5) is
$$
D=h^2+4gR=h^2-abc(a+c)+O(5).
$$
If it were an analytic square, we could choose the sign of its square root so that the linear term was $a+b+c$. Comparing cubic terms shows that the difference between the square root and $h$ must be $O(3)$. The quartic term of $D-h^2$ would then have to be divisible by $a+b+c$. But on substituting $c=-a-b$, we find that $-abc(a+c)$ is not the zero polynomial, a contradiction. After division by its leading coefficient, (5) is a quadratic Weierstrass polynomial in $z$. If the analytic germ were reducible, the Weierstrass preparation theorem would force this polynomial to split into two linear factors, making the discriminant an analytic square. Thus (5) is irreducible.

This gives a three-dimensional branch of the singular locus. Its tangent cone has equation
$$
z(z+a+b+c)=0 .
$$
Since $x_{14}=-z+O(2)$, the two planes in the $X$ coordinates are respectively
$$
x_{14}=0,\qquad x_{14}=a+b+c ,
\tag{6}
$$
All entries not listed are zero. A general direction in the first plane has precisely a full chain of length three as its support. In the second plane, the support is the full chain with an additional edge directed from its first vertex to its last, in accordance with the linear relation in (4). The two planes belong to the same irreducible germ. The germ itself is singular at the origin and has multiplicity two.

There are $4!=24$ full chains on four labeled vertices. The three-edge planes in their tangent cones distinguish them from one another, and none coincides with a smooth branch from the preceding section. We have now established the lower bound $154+24=178$.

## 4 All possible three-dimensional direction spaces

We now work in the twelve off-diagonal coordinates of $X$. Write $R=(r_{ij})$ and set
$$
\Phi(t,R)=f(tR)/t^2=q(R)-tT(R)+O(t^2),
$$
where
$$
q_i=\sum_{j\ne i}r_{ij}r_{ji},\qquad
T_i=(R^3)_{ii}-\sum_{j\ne i}r_{ij}r_{ji}^2 .
$$
When $t\ne0$, the condition $tR\in\Sigma$ is equivalent to $\Phi=0$ together with the condition that $d_R\Phi$ have rank less than four. Passing to the limit shows that every direction in the tangent cone satisfies $q=0$ and $\operatorname{rank}dq<4$.

By the stratification in [46, Appendices A, C, and D](diagonal.md), three-dimensional families of directions can occur only in the following cases. We count a pair of indices as an undirected edge if at least one of $r_{ij},r_{ji}$ is nonzero.

1. **Three edges.** The graph is a tree or a triangle together with an isolated vertex. The three columns of its unsigned incidence matrix are linearly independent, so the three products $p_{ij}=r_{ij}r_{ji}$ must all vanish. Each edge has exactly one nonzero direction, and taking the closure gives a three-dimensional coordinate space.
2. **Four edges.** The graph is $K_{2,2}$. With the ordering in (4), the condition $q=0$ requires $p_e=\lambda\varepsilon_e$. Choose a nonzero direction on each edge and denote its coordinate by $u_e$, thereby determining $\tau_e$. Set $\sigma=(1,1,-1,-1)^T$. Then on this stratum
   $$
   G=\sigma^TT=\lambda L(u)-\lambda^2 M(u),\qquad
   M(u)=\sum_e\tau_e/u_e .
   \tag{7}
   $$
   Directions arising from actual singular points must also satisfy $dG=0$. If $\lambda\ne0$, then $u_e^2=-\lambda\varepsilon_e$, so the locus has dimension at most one. If $\lambda=0$, we must have $L(u)=0$. The closure of the latter locus is precisely a three-dimensional hyperplane in the four oriented coordinates.

For all other graphs, the corresponding directions form a locus of dimension at most two, or there is no rank deficiency at all. In particular, a graph with five or more edges is connected and contains an odd cycle, so $dq$ has full rank.

The tangent cone of each branch of maximal dimension has dimension three. By the finite stratification above, it contains at least one entire three-dimensional candidate plane. This gives a total of
$$
4\cdot 8 + (4+12)\cdot 8 + 3\cdot16=208
$$
distinct candidate planes. To use this number as an upper bound on the number of branches, we must rule out the possibility that distinct branches are tangent along the same plane.

## 5 Each three-dimensional direction space belongs to at most one branch

Fix a general point $R_0$ of a candidate plane whose support contains all the edges specified by that plane. We prove that, near $(0,R_0)$, all points satisfying $t\ne0$ and $tR\in\Sigma$ lie on a single smooth four-dimensional analytic graph. The graph gives only necessary conditions. It need not satisfy the singularity equations everywhere.

### 5.1 Why four dimensions suffice

Suppose we have obtained such a graph $\mathcal G$. If the tangent cone of a three-dimensional irreducible branch $W$ contains the plane, we can choose $t_\nu\ne0$ with $t_\nu\to0$ and $R_\nu\to R_0$ such that $t_\nu R_\nu\in W$. After shrinking the neighborhoods, take a representative of $W$ of pure dimension three and a small connected patch of $\mathcal G$.

At each such nonzero $t_\nu$, the coordinate change $(t,R)\mapsto(t,tR)$ is biholomorphic, so the condition $tR\in W$ defines a four-dimensional analytic set. This set lies locally in the smooth four-dimensional graph $\mathcal G$ and therefore contains a relatively open patch of $\mathcal G$. By the identity theorem, the entire patch of $\mathcal G$ satisfies $tR\in W$.

If another branch $W'$ has the same tangent plane, the same argument shows that everywhere on $\mathcal G$ we have $tR\in W\cap W'$. But two distinct irreducible three-dimensional germs intersect in dimension at most two. For sufficiently small representatives, even after adjoining the free parameter at $t\ne0$, namely $t$, the resulting set has dimension at most three and cannot contain the four-dimensional open patch above. This proves uniqueness. The extra dimension comes precisely from leaving the scale of the direction free.

### 5.2 Eliminating three independent equations

For a triangle together with an isolated vertex or for a tree, take all three edges. For $K_{2,2}$, take the three edges of any spanning tree. Each selected edge is nonzero in the specified direction. Replace its two original directed coordinates by the coordinate $u_e$ in that direction and the product $p_e$. Since $u_e$ is a unit, this is a valid local change of coordinates.

The coefficient columns of these three products in $q$ are three linearly independent vectors $e_i+e_j$. Choose three linear combinations of $\Phi$ whose restrictions to the three selected columns form an invertible matrix, and use the implicit function theorem to solve for the three products. For the last combination take $\sigma^T\Phi$, where $\sigma$ is the standard basis vector corresponding to the isolated vertex in the case of a triangle together with an isolated vertex, and the vector assigning opposite signs to the two color classes in the case of a tree or $K_{2,2}$. This combination annihilates the three selected columns. After substituting the expressions obtained for the products, denote the remaining equation by $g(t,\cdot)=0$.

For fixed $t$, a drop in the rank of $d_R\Phi$ is equivalent to the vanishing of the differential of $g$ with respect to the remaining nine coordinates. We do not differentiate with respect to $t$ here. In what follows, we use only some of these partial derivative equations.

### 5.3 An isolated vertex and a star

For a triangle together with an isolated vertex, $g(0,\cdot)$ is the sum of the three products of opposite directed coordinates on the pairs joining the isolated vertex to the other three indices. For a star, $g(0,\cdot)$ is the sum of the three products of opposite directed coordinates on the pairs of leaves, multiplied by $2$ or $-2$. This follows from the identity
$$
\sigma^T q=\sum_{i<j}(\sigma_i+\sigma_j)r_{ij}r_{ji}.
$$
In both cases, the six coordinates vanish at $R_0$, and the Hessian with respect to them is invertible. The six corresponding partial derivative equations uniquely determine these six coordinates. The only free parameters left are $t$ and the coordinates $u_e$ of the three original edges, giving the required four-dimensional graph.

### 5.4 Paths and four-edge graphs

For both types of graph, each color class contains two indices. Denote the four directed coordinates on the two pairs of indices of the same color by $\xi$ and the other five remaining coordinates by $\eta$. After relabeling, we have
$$
g(0,\xi,\eta)=2r_{12}r_{21}-2r_{34}r_{43}.
$$
The four partial derivative equations $\partial_\xi g=0$ uniquely determine $\xi=\xi(t,\eta)$, with $\xi(0,\eta)=0$. Substitution gives
$$
\widetilde g(t,\eta)=g(t,\xi(t,\eta),\eta)
                   =-tG(\eta)+O(t^2).
\tag{8}
$$
To identify the linear term, note that $\sigma^Tq$ does not involve the three products eliminated earlier and is purely quadratic in $\xi$. Thus the substitution $\xi=O(t)$ affects this term only from degree two onward. The function $G$ is precisely the value obtained at $t=0$ by setting $\xi=0$ and solving for the three products in $\sigma^TT$. By the chain rule, actual singular points must satisfy $\partial_\eta\widetilde g=0$. For $t\ne0$, we may first divide $\widetilde g$ by $-t$. The resulting function extends analytically to $t=0$, where it is precisely $G$.

**All four edges nonzero.** Take $\eta=(u_e,\lambda)$, where $\lambda$ is the product on the unselected edge divided by the corresponding $\varepsilon_e$. Equation (7) holds throughout the coordinate chart. Use $L$ in place of one of the $u_e$. Then at $\lambda=L=0$, the Hessian of $G$ with respect to $(\lambda,L)$ is
$$
\begin{pmatrix}-2M&1\\1&0\end{pmatrix}.
$$
The two corresponding partial derivative equations uniquely determine these two coordinates, leaving $t$ and three free parameters.

**Only the three edges of a path nonzero.** Denote these three edges by $T_0$. Write the two directed coordinates on the fourth pair $e_0$ joining the two color classes as $z,w$, with $z$ taken in the direction from the first color class to the second. We now have $\eta=(u_e\ (e\in T_0),z,w)$. At $t=0$ and $\xi=0$, the balance equations give
$$
\lambda=\varepsilon_{e_0}zw,\qquad
p_e=\lambda\varepsilon_e\quad(e\in T_0).
$$
Both directed coordinates of the missing edge vanish at $R_0$, so we cannot divide by either of them. Retaining the contribution of this edge to $G$ directly in the form $zw(z-w)$ gives
$$
G=zw\left(
\varepsilon_{e_0}\sum_{e\in T_0}\tau_e\varepsilon_e u_e
+z-w-zw\sum_{e\in T_0}\tau_e/u_e
\right).
$$
At $z=w=0$, the expression in parentheses is a nonzero linear form in the three free edge values, so we may choose a general $R_0$ at which it does not vanish. The Hessian of $G$ with respect to $z,w$ is therefore also invertible. The two corresponding partial derivative equations uniquely determine $z,w$. Again, $t$ and three free parameters remain.

All three-dimensional candidate planes now satisfy the graph condition required in Section 5.1. Each plane belongs to at most one branch of maximal dimension.

## 6 Narrowing the gap between the bounds to six labelings

All the three-dimensional planes corresponding to a triangle together with an isolated vertex and to oriented trees have already occurred. For each undirected $K_{2,2}$, the sixteen orientations fall into four groups.

- Two orientations have two sources and two sinks.
- Four orientations have a source and a sink at opposite vertices, forming a diamond.
- Eight orientations have a source and a sink at adjacent vertices, forming a full chain with an additional edge joining its endpoints.
- Two orientations form a directed cycle around all four edges.

The planes in the first three groups also belong to branches constructed in Sections 2 and 3. In particular, each of the $3\cdot8=24$ planes in the third group already belongs to the same irreducible branch as a plane corresponding to a full chain of length three. Thus, of the $208$ candidate planes, $202$ belong to the $178$ branches already identified. By Section 5, each remaining branch must contain in its tangent cone a plane that has not yet occurred, so there can be at most six additional branches.

The six directed-cycle planes are permuted transitively by permutations of the indices. The count above alone yields only $178\le N\le184$. To determine $N$, we must still check whether general directions in the directed-cycle planes extend to actual singular points. We now rule out this possibility directly.

## 7 A conservation law for directed four-cycles

We now treat the six choices in which all four edges are oriented consistently around the cycle. In this section we work directly with the original matrix equations. The conclusion holds even if the sequence approaching the singularity admits no power series expansion of any kind.

**Lemma.** Suppose that $X=tZ+o(t)$ tends to zero along a sequence of normalized singular points, with $t\to0$. Suppose that the support of $Z$ is precisely a directed four-cycle, with successive nonzero edge values $a_i=z_{i,i+1}$, where indices are taken modulo four. If $\sum_i a_i=0$, then
$$
a_1=a_3,\qquad a_2=a_4=-a_1 .
$$

**A conservation identity.** Take a nonzero dependence matrix $C$ as in [51, equation (3)](jacobian.md) and set $W=C^T$. Then
$$
WA=A^T\circ W,\qquad BW=B^T\circ W .
$$
Expanding the two sides of $(BW)A=B(WA)$ at the $i$th diagonal entry using the two equations above, respectively, gives
$$
\sum_{j\ne i}\tau_{ji}=\sum_{j\ne i}\tau_{ij},
\qquad \tau_{ij}=x_{ij}y_{ij}W_{ji}. \tag{A}
$$
This identity also holds for normalized solutions of arbitrary order and their corresponding first-order dependencies. It uses the linear dependencies on both the left and the right. Solving for the column kernel alone does not reveal this constraint.

**Computing the two-step entries first.** Normalize $W$ to have unit norm, and pass to a convergent subsequence. The limit must be diagonal. Write $s_i=W_{ii}$. Since $Y=-X+O(t^2)$, the off-diagonal entries of the two equations give
$$
W_{ij}=-s_i x_{ij}+O(t^2)=s_j x_{ij}+O(t^2).
$$
Propagating around the four-cycle shows that $s_i\to\sigma_i$. After rescaling by a common constant, we may take $\sigma=(1,-1,1,-1)$. It follows that the entries joining indices of the same color satisfy $x_{i,i+2}=O(t^2)$. Write $d_i=x_{i,i+2}$. From $AB=A\circ B$ and $WA=A^T\circ W$, in turn, we obtain
$$
y_{i,i+2}=-d_i+t^2a_i a_{i+1}+o(t^2),\qquad
W_{i,i+2}=\sigma_i(-d_i+t^2a_i a_{i+1})+o(t^2).
$$
Next, $BW=B^T\circ W$ gives
$$
W_{i,i+2}=-\sigma_{i+2}y_{i,i+2}
 +t^2a_i a_{i+1}\sigma_{i+2}+o(t^2)=\sigma_i d_i+o(t^2).
$$
Comparing the two expressions yields
$$
x_{i,i+2}=y_{i,i+2}+o(t^2)=\tfrac12 t^2 a_i a_{i+1}+o(t^2),
\qquad W_{i,i+2}=\tfrac12 t^2\sigma_i a_i a_{i+1}+o(t^2). \tag{B}
$$

**Controlling the reverse entries without assuming at the outset that they are of order three.** Set
$$
m=\max\{|t|^3,\max_i|x_{i,i-1}|\}=o(|t|).
$$
In the matrix product at position $(i,i-1)$, once the diagonal terms are excluded, there are only two types of two-step path, either a forward step followed by a chord or a chord followed by a forward step. By (B), their leading cubic terms in $XY$ are
$$
\tfrac12t^3a_i a_{i+1}a_{i+2},\qquad
-\tfrac12t^3a_i a_{i+1}a_{i+2}.
$$
The two terms cancel. Likewise, the two contributions from off-diagonal positions in $WA$ are the same product multiplied by $-\sigma_i/2,\sigma_i/2$, respectively. Hence
$$
y_{i,i-1}=-x_{i,i-1}+o(m),\qquad
W_{i,i-1}=-\sigma_i x_{i,i-1}+o(m). \tag{C}
$$
Here solving for the left-hand side of the first equation requires division by $1-x_{i,i-1}$, and solving for that of the second requires division by $1-x_{i-1,i}$. Both divisors tend to 1.

Pass to a subsequence such that $x_{i,i-1}/m\to b_i$ and $t^3/m\to\theta$, and set
$$
P=\prod_i a_i\ne0,\qquad r_i=b_i a_{i-1}/P .
$$
Dividing $(XY)_{ii}=0$ by $tm$ and using (B) and (C), we obtain
$$
r_i+r_{i+1}=\theta/4 . \tag{D}
$$
Divide (A) by $t^2m$. The reverse-edge flows are $O(m^2|t|)$ and the chord flows are $O(|t|^6)$, so both tend to zero after division. The limit for each forward edge is $-\sigma_i a_i^2 b_{i+1}$. Consequently, around the cycle we must have
$$
\sigma_i a_i r_{i+1}\quad\text{independent of }i\text{ }. \tag{E}
$$
If this constant were zero, all $r_i$ would vanish, and (D) would then give $\theta=0$. This contradicts the definition of $m$, since the maximum of $|t^3/m|$ and the four quantities $|x_{i,i-1}/m|$ is identically 1. Thus all $r_i$ are nonzero. Equation (D) gives $r_i=r_{i+2}$, and (E) then gives $a_i=a_{i+2}$. Finally, using $\sum a_i=0$ proves the lemma. $\square$

Appendix D of Paper 46 has already shown that, on a $K_{2,2}$ with four unidirectional edges, directions arising from actual singular points must satisfy the condition $L=0$ in (4). If all four edges are oriented consistently around the cycle, this becomes $\sum a_i=0$, since the coefficients $\tau_e\varepsilon_e$ all have the same sign in the direction of traversal. The lemma further restricts the possible directions from a three-dimensional plane to a one-dimensional line. Thus none of the six orientations forming a directed four-cycle contributes a branch of maximal dimension.

Combining the constructions and the upper bound above, we conclude that the number of local analytic branches of maximal dimension of the singular locus at the identity pair in order four is **exactly 178**. Of these, 154 are smooth and 24 have two tangent planes, giving a total of $154+2\cdot24=202$ three-dimensional direction spaces. The original solution set itself still has only one local analytic branch. The three numbers count different objects.

**Multiplicity.** If the singular locus is given its reduced structure, its multiplicity at the identity pair is also exactly $202$. By the additivity formula for multiplicities, it suffices to sum the multiplicities of the irreducible components of maximal dimension, giving $154\cdot1+24\cdot2$. This is not the multiplicity $16$ of the original solution set at that point. Nor have we computed the multiplicity of the possibly nonreduced structure defined directly by the Jacobian minors.

This paper uses standard tools including the Jacobian criterion for complete intersections, the implicit function theorem, the Weierstrass preparation theorem, and the equidimensionality of tangent cones. For the distinction from the existing zero-fiber theorem for tori, see [46](diagonal.md). The exact count depends on the product relations for upper triangular solutions, the quartic discriminant calculation, and the conservation law (A).

## Objects counted and scope of the count

| Object | Number | Calculation |
|---|---:|---|
| Candidate planes that can still accommodate a three-dimensional family of general directions after the cubic criticality test | 208 | $160+48$ |
| Three-dimensional tangent-cone planes that actually occur | 202 | $208-6$ |
| Analytic branches of maximal dimension | 178 | $202-24$ |

An irreducible germ can have two tangent-cone components, so the number of direction spaces cannot be used directly as the number of branches.

We count the complex analytic branches of maximal dimension of the singular locus at the identity pair in order four, retaining the index labels. We make no claim that the singular locus is equidimensional, nor do we identify the multiplicity of the reduced singular locus with that of the ideal of Jacobian minors.
