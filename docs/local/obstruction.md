# Obstructions to prescribed velocities and minimal bending

[Contents](../README.md) · D045 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/obstruction.md)

Over the real or complex field, set
$$
\Delta(A,B)=AB-A\circ B,\qquad
\Gamma_0=\{(A,B):\Delta(A,B)=0\},\qquad p=(I,I).
$$
For a pair of matrices, use the norm given by $\|(X,Y)\|^2=\|X\|_F^2+\|Y\|_F^2$. Over the complex field, the Frobenius norm uses squared moduli, whereas the products in the equations involve no conjugation. Throughout, $t$ is a real parameter that may approach zero from either side.

We quantify [the velocity criterion in 41](velocities.md). Given the line $p+t(U,V)$, we allow both matrices to vary and ask for the minimum distance to **the set of all exact solutions**
$$
d(t)=\min_{(A,B)\in\Gamma_0}\|(A,B)-p-t(U,V)\|.
$$
The set is nonempty and closed, so the minimum exists in finite dimensions. Nearest points need not be unique, nor do we assume that they vary smoothly with $t$.

## 1 Results

Write $\operatorname{off}$ for the operation of setting the diagonal entries to zero. We consider directions satisfying
$$
\operatorname{off}U=-\operatorname{off}V=Z,\qquad
q_i(Z)=\sum_{j\ne i}z_{ij}z_{ji}=0\quad(\forall i)
\tag{1}
$$
These are precisely the directions that occur as initial velocities of continuously differentiable solution arcs issuing from $p$. The diagonal velocities of both matrices are arbitrary.

On a graph with $n$ vertices, whenever at least one of the entries $z_{ij},z_{ji}$ is nonzero, draw the undirected edge $\{i,j\}$. For each bipartite connected component $C$, label its two color classes by $+1,-1$ and assign zero to the vertices of all other components to obtain the column vector $\sigma_C$ of signs. Define
$$
\begin{aligned}
T_i(Z)&=(Z^3)_{ii}-\sum_{j\ne i}z_{ij}z_{ji}^2,\\
L_C(Z)&=\sigma_C^TT(Z)
=\sum_{\substack{i,j\in C\\ \sigma_i=1,\ \sigma_j=-1}}
 z_{ij}z_{ji}(z_{ij}-z_{ji}),\\
\Lambda(Z)&=\sum_{C\ {\rm bipartite}} |L_C(Z)|.
\end{aligned}
$$
A bipartite component has no closed walk of length three, so the second identity follows by grouping the terms edge by edge. Interchanging the colors merely reverses the sign of $L_C$. Isolated vertices contribute zero.

**Theorem 1.** For every direction satisfying (1),
$$
\boxed{\lim_{t\to0}\frac{d(t)^2}{|t|^3}=2\Lambda(Z).} \tag{2}
$$
When $\Lambda>0$, the leading term of the minimum distance is $\sqrt{2\Lambda}\,|t|^{3/2}$. There exists a $C^{1,1/2}$ solution arc that attains this leading term, whereas for any $\alpha>1/2$ no $C^{1,\alpha}$ solution arc can have this initial velocity. Here $C^{1,\alpha}$ means that the first derivative is locally Hölder continuous with exponent $\alpha$.

When $\Lambda=0$, there exists an analytic solution arc with the prescribed velocity, and hence $d(t)=O(t^2)$. This is a statement about **the existence of some second-order correction**. It does not assert that every correction satisfying the cubic compatibility equation extends to a solution arc. Section 5 gives a further formula in the nondegenerate case.

If distance is measured only in the normalized off-diagonal coordinates of $A$, with the line $tZ$ and the target set defined by $F(X)=0$ below, then the coefficient in (2) is $\Lambda(Z)$. The coefficient depends on the chosen metric.

**An example in size four.** Take
$$
Z=\begin{pmatrix}
0&1&0&-1\\
1&0&1&0\\
0&-1&0&1\\
1&0&1&0
\end{pmatrix}.
$$
The edge values around the four-cycle are $1,-1,1,-1$, so $q=0$. The alternating sign vector is $(1,-1,1,-1)$, and we have $T=(0,-2,0,-2)^T$ and $\Lambda=4$. Thus
$$
\operatorname{dist}\big((I+tZ,I-tZ),\Gamma_0\big)
=2\sqrt2\,|t|^{3/2}+o(|t|^{3/2}).
$$
One way to realize this leading correction is to modify the two previously zero entries in opposite positions $(1,3),(3,1)$. On the positive side, add $\sqrt2\,t^{3/2}$ to each of these entries in $A$ and subtract the same amount from each in $B$. The remaining corrections needed for an exact solution begin at order $t^2$. On the negative side, the signs of the two corrections at one of the positions must be reversed. Examples in larger sizes are obtained simply by padding $Z$ with zeros.

## 2 Separating the Quadratic and Cubic Errors

Near $p$, the matrices admit unique representations
$$
A=D_A(I+X),\qquad B=(I+Y)D_B,\qquad
X_{ii}=Y_{ii}=0,
$$
where $D_A,D_B$ are their respective diagonal parts. Since $\Delta(D_AP,QD_B)=D_A\Delta(P,Q)D_B$, we may first work in normalized coordinates.

The off-diagonal condition is
$$
X+Y+\operatorname{off}(XY)-X\circ Y=0.
$$
At the origin, the derivative with respect to $Y$ is the identity, so there is a unique small analytic solution
$$
Y(X)=-X+H(X)+O(\|X\|^3),\qquad
H(X)=\operatorname{off}(X^2)-X\circ X.
$$
The remaining diagonal equations are
$$
F_i(X)=(XY(X))_{ii}=-q_i(X)+T_i(X)+O(\|X\|^4).
\tag{3}
$$
If a differentiable solution arc exists, then after normalization we have $X=tZ+o(t)$ and $Y=-tZ+o(t)$. Substitution gives (1). Conversely, once we have constructed any such $X(t)$, we recover the prescribed velocity by using $Y(X(t))$ together with $D_A=I+t\operatorname{diag}(U)$ and $D_B=I+t\operatorname{diag}(V)$. Here $\operatorname{diag}$ denotes the diagonal part of a matrix.

Write
$$
P_Z W=dq_Z(W)=\sum_{i<j}(z_{ij}w_{ji}+z_{ji}w_{ij})(e_i+e_j).
$$
Its image is spanned by the vectors $e_i+e_j$ associated with the edges of the graph. Since at least one orientation of each edge has a nonzero entry, the entry in the opposite position can be varied independently for that edge. Membership in the left kernel requires opposite values at the endpoints of every edge, so the left kernel is spanned precisely by the vectors $\sigma_C$ of the bipartite components. On a connected component containing an odd cycle, the left kernel is zero.

## 3 The Lower Bound Holds for Every Nearby Exact Solution

First consider an arbitrary sequence in normalized coordinates of the form $X=tZ+R$, where $F(X)=0$ and $R=o(|t|)$. For each bipartite component, using $q(Z)=0$ and $\sigma_C^TP_Z=0$, we have **exactly**
$$
\sigma_C^T q(tZ+R)=\sigma_C^T q(R).
$$
By (3),
$$
\sigma_C^T q(R)=t^3 L_C(Z)+o(|t|^3).
\tag{4}
$$
For a fixed edge $\{i,j\}$, the total weight contributed by these sign vectors satisfies
$\sum_C|\sigma_{C,i}+\sigma_{C,j}|\le2$, even when $i,j$ belong to different components. Hence
$$
\sum_C|\sigma_C^T q(R)|
\le 2\sum_{i<j}|r_{ij}r_{ji}|
\le \|R\|_F^2 .
\tag{5}
$$
This step also allows corrections across components, so it does not exclude any potentially shorter path.

We now transfer the lower bound back to the original matrix pair. If the lower limit of $d(t)^2/|t|^3$ is infinite, the bound follows. Otherwise choose a subsequence approaching this finite lower limit. The quotient is bounded along it. Along any such sequence, choose arbitrary solution pairs attaining the minimum distance. Necessarily,
$$
D_A=I+t\operatorname{diag}U+O(|t|^{3/2}),\qquad
D_B=I+t\operatorname{diag}V+O(|t|^{3/2}).
$$
It follows that $R=X-tZ=O(|t|^{3/2})$, and the off-diagonal parts of the errors in the two matrices are respectively
$$
R+O(t^2),\qquad -R+O(t^2).
$$
The squared norms of the diagonal errors are nonnegative, so
$$
d(t)^2\ge 2\|R\|_F^2+o(|t|^3)
\ge 2\Lambda(Z)|t|^3+o(|t|^3).
$$
We have not assumed that an optimal solution preserves the prescribed diagonals, retains the original zero pattern, or belongs to a specified local branch.

## 4 Attaining the Lower Bound with a Two-Term Correction

Construct block diagonal matrices according to the connected components of the graph of $Z$. Each block satisfies the equation independently, and all entries outside the blocks remain zero. Take constant solutions at isolated vertices. On a two-vertex component, (1) allows only one orientation to have a nonzero entry. Set $X=tZ$ and use $y_{ij}=-x_{ij}/(1-x_{ij})$ to obtain an analytic solution. For the remaining components, suppose that the component has $m\ge3$ vertices and first take $t>0$.

**Components containing an odd cycle.** In this case, $P_Z$ is surjective. Choose $m$ independent variables as entries of $W$. Substituting $X=tZ+t^2W$, we see from (3) that $F(X)/t^3$ extends analytically to zero, where its value is $T(Z)-P_ZW$. The derivative with respect to the chosen variables is invertible, so the implicit function theorem gives an analytic solution. The correction on this block is $O(t^2)$.

**Bipartite components.** Write $\sigma$ for the sign vector and set $L=\sigma^TT(Z)$. Choose a spanning tree and, on each tree edge, select a variable whose coefficient in $P_Z$ is nonzero. Let $W_0$ denote a matrix whose only variable entries are in these positions. The $m-1$ vectors $e_i+e_j$ associated with the tree edges are linearly independent, as one verifies by successively removing leaves. Thus $P_Z$ maps these variables isomorphically onto $\sigma^\perp$. Choose two vertices $a,b$ of the same color. Both entries between them are zero.

When $L\ne0$, set $t=s^2$ and take
$$
X=s^2\big[ Z+s(\alpha E_{ab}+\beta E_{ba})+s^2W_0\big].
$$
Since $E_{ab},E_{ba}$ both lie in the kernel of $P_Z$, the expression $F(X)/s^6$ is analytic at $s=0$, where its value is
$$
T(Z)-\alpha\beta(e_a+e_b)-P_Z W_0.
$$
First fix the positive real number $\alpha=\sqrt{|L|/2}$ and take $\beta(0)=L/(2\sigma_a\alpha)$. Then $|\beta(0)|=\alpha$, and the remaining vector lies in $\sigma^\perp$. The tree edges uniquely determine $W_0(0)$. Since $\sigma^T(e_a+e_b)=2\sigma_a\ne0$, the derivative with respect to $\beta,W_0$ is invertible. The implicit function theorem gives analytic functions of $s$ and hence an exact solution. Thus on this component,
$$
\|X-tZ\|_F^2=(|\alpha|^2+|\beta(0)|^2)t^3+o(t^3)
=|L|t^3+o(t^3).
$$

When $L=0$, we may take an analytic arc of the form $X=tZ+t^2W$, where $W=W_0+\alpha E_{ab}+\beta E_{ba}$. We give the details to rule out higher-order obstructions. Denote the homogeneous term of degree four in $F$ by $F_4$. Then
$$
F(X)/t^3=T(Z)-P_ZW_0+
t[-q(W)+dT_Z(W)+F_4(Z)]+O(t^2).
$$
Project onto $\sigma^\perp$ to obtain $m-1$ equations. Divide the remaining expression $\sigma^T F(X)/t^3$ by a further factor of $t$, since its constant term vanishes for every choice of the variables. At $t=0$, first solve for $W_0$. The last equation then becomes
$$
-2\sigma_a\alpha\beta+c_1\alpha+c_2\beta+c_3=0 .
$$
It suffices to choose $\alpha$ to avoid the single value at which the coefficient of $\beta$ vanishes. The derivative of the entire system with respect to $W_0,\beta$ is an invertible block lower triangular matrix. Another application of the implicit function theorem gives the desired analytic arc.

**Assembling the blocks.** When $t<0$, repeat the construction on each obstructed block using $-Z$ and $s=\sqrt{-t}$. We have $L_C(-Z)=-L_C(Z)$, so the modulus is unchanged. On the remaining blocks, simply use the negative side of the analytic arc. Take both diagonals to agree exactly with the target line and recover $(A,B)$ as in Section 2. The off-diagonal parts of the errors are still $R+O(t^2),-R+O(t^2)$. This attains the lower bound of Section 3 and proves (2). The same argument also proves the distance formula for a single normalized matrix.

The first-order terms agree on the two sides, and the remainder is $|t|^{3/2}$ times a locally analytic function of $\sqrt{|t|}$, with possibly different functions on the two sides. Consequently, the first derivative is Hölder continuous in $t$ with exponent $1/2$, even across zero. If there were another solution arc of class $C^{1,\alpha}$ with $\alpha>1/2$, its difference from the target line would be $O(|t|^{1+\alpha})=o(|t|^{3/2})$, contradicting the lower bound when $\Lambda>0$. $\square$

## 5 Minimal Second-Order Corrections for Nondegenerate Directions

We give the following further result only when $P_Z$ is surjective. Equivalently, every connected component of the graph contains an odd cycle. For a prescribed velocity in its general form, write $D=\operatorname{diag}U,\ E=\operatorname{diag}V$ for the diagonal velocities of the two matrices. Set
$$
W_*=\tfrac12\big(H(Z)-DZ-ZE\big).
$$
Then
$$
\boxed{
\lim_{t\to0}\frac{d(t)^2}{t^4}
=\tfrac12\|H(Z)+DZ-ZE\|_F^2+
2\left\|P_Z^+\big(T(Z)-P_ZW_*\big)\right\|_F^2 .
} \tag{6}
$$
Here $P_Z^+$ denotes the Moore–Penrose pseudoinverse with respect to the Frobenius inner product and the Euclidean inner product on vectors.

**Proof.** Write the normalized expansion as $X=tZ+t^2W+o(t^2)$. By (3), we necessarily have $P_ZW=T(Z)$. Since $P_Z$ is surjective, every $W$ satisfying this equation extends to a solution arc. Specifically, substitute $X=tZ+t^2(W+R)$ into $F/t^3$, restrict $R$ to a complement of the kernel of $P_Z$ on which the map is invertible, and apply the implicit function theorem to obtain $R(t)$ with $R(0)=0$.

The second-order off-diagonal corrections to the two matrices relative to the target line are respectively
$$
W+DZ,\qquad H(Z)-W-ZE.
$$
The sum of their squared norms is therefore
$$
\tfrac12\|H(Z)+DZ-ZE\|_F^2+2\|W-W_*\|_F^2 .
$$
Minimizing subject to $P_Z W=T(Z)$ gives (6). A minimizing $W$ extends to a solution arc as in the preceding paragraph, with the diagonals chosen to agree exactly with the target. Conversely, take any sequence of nearest points. We already have the upper bound $d(t)=O(t^2)$, so $(X-tZ)/t^2$ is bounded. Pass to a convergent subsequence. Its limit still satisfies $P_ZW=T(Z)$. Since diagonal errors can only increase the distance, the minimum obtained is also a lower bound. $\square$

If $D=E=0$, the right-hand side in the second term of (6) can be written componentwise as
$$
\big(T(Z)-\tfrac12 P_ZH(Z)\big)_i
=\tfrac12\sum_{j\ne i}z_{ij}z_{ji}(z_{ij}-z_{ji}).
$$
The matrix $P_ZP_Z^*$ is the signless graph Laplacian with edge weights $|z_{ij}|^2+|z_{ji}|^2$, since each edge contributes its weight times $(e_i+e_j)(e_i+e_j)^T$. Thus the minimal correction can be computed by solving a linear system of size $n$.

## 6 A Geometric Threshold and an Essential Qualification

**The threshold for analytic straightening.** In sizes one through three, an invertible analytic change of variables near $p$ takes the solution set to its own tangent cone. In size one, the equation holds identically. For sizes two and three, see [Section 4 of 41](velocities.md). The construction there first replaces the uniquely determined off-diagonal part $Y$ by its difference from $Y(X)$ and then makes a change of variables whose derivative is the identity. To obtain the tangent cone in the original coordinates, compose at the end with the inverse of the initial linear change of variables.

From size four onward, there is not even a local $C^{1,\alpha}$ diffeomorphism of the ambient space ($\alpha>1/2$) taking the germ of this solution set at the point in question to a cone with vertex at the origin. If there were, the derivative of the map from the cone to the solution set would map the cone onto the actual tangent cone. This follows directly from secant limits and invertibility. Thus the velocity in the size-four example of Section 1, padded with zeros in larger sizes, would come from a line in the cone. Its image would be a $C^{1,\alpha}$ solution arc, contradicting Theorem 1. This does not assert the existence of such a diffeomorphism at the critical regularity $\alpha=1/2$.

**A restriction on second-order coefficients.** The assertions “a velocity can be realized” and “it can be realized with a prescribed second-order coefficient” are distinct. For example, in size three, take $Z=E_{12}$ and prescribe $W=E_{13}+E_{31}$. We have $q(Z)=0$, $T(Z)=0$, and $P_ZW=0$. But if $X=tZ+t^2W+o(t^2)$, then $x_{31}=x_{13}=t^2+o(t^2)$ and $x_{32}=x_{23}=o(t^2)$, and we have $H(Z)=-E_{12}$. Hence
$$
F_3(X)=x_{31}Y_{13}(X)+x_{32}Y_{23}(X)=-t^4+o(t^4),
$$
This is a contradiction. Thus the extension argument used in (6) cannot be carried over directly to degenerate directions.

## 7 Which Tools Are Established and Which Step Requires the Original Equation

- For the distinction between second-order directions and feasible corrections, see Bonnans, Cominetti, and Shapiro, [Second Order Optimality Conditions Based on Parabolic Second Order Tangent Sets](https://epubs.siam.org/doi/10.1137/S1052623496306760). For the argument using the implicit function theorem to realize a prescribed second-order coefficient for an analytic complete intersection when the gradients of the initial forms have full rank, see Le Cong Trinh’s [Proposition 4.6 in the preprint](https://arxiv.org/pdf/2601.09991#page=15). The full-rank extension in Section 5 is an instance of this method.
- The problem of exact equality of the two matrix products has already been studied directly. See [Copenhaver, Hiller, and Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/). We do not claim either the formulation of the original equation or its bilinear expansion as a contribution.
- The fraction $3/2$ is not special in itself. Even the plane cusp $y^2=x^3$ exhibits a similar one-sided order of vanishing of the distance. What distinguishes the present result is the **classification of all directions and the exact leading coefficient** for this equation. The lower bound uses the bipartite components to eliminate $P_Z$. The upper bound uses a missing edge between vertices of the same color to supply two new variables, together with the fact that the matrix equation permits independent assembly of the connected blocks. These steps do not follow from bilinearity alone.
- The proof above applies only to the equation and metric specified here. No identical distance formula was found in the cited literature, but no claim of priority is made on that basis.
