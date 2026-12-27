# Critical scale and distance formulas in order five

[Contents](../README.md) · D049 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/critical-scale.md)

Consider real or complex matrices. Let $\mathcal M=M_5$, and let $\mathcal U$ be the block upper triangular matrix algebra corresponding to the partition $4+1$, so that only the first 4 entries of row 5 are required to vanish. Let
$$
\Gamma(\mathcal S)=\{(A,B)\in\mathcal S^2: AB=A\circ B\},\qquad
\mathcal S\in\{\mathcal M,\mathcal U\}.
$$
We define the squared distance between two matrix pairs as the sum of the squared Frobenius norms of the two matrix differences. Consider the explicit matrix
$$
Z_\varepsilon=\begin{pmatrix}
0&1&0&-1&\varepsilon\\
1&0&1&0&\varepsilon\\
0&-1&0&1&0\\
1&0&1&0&0\\
0&0&0&0&0
\end{pmatrix}
=Z_0+\varepsilon K,\qquad K=E_{15}+E_{25},\quad\varepsilon\ge0.
$$
Denote the target matrix pair and its distances to the two solution sets, respectively, by
$$
P(t,\varepsilon)=(I+tZ_\varepsilon,I-tZ_\varepsilon),\qquad
d_{\mathcal S}(t,\varepsilon)=\operatorname{dist}(P(t,\varepsilon),\Gamma(\mathcal S)).
$$
The parameter $t$ may be positive or negative. Both solution sets are closed, and nearest points exist. We neither require nearest points to be unique nor assume that they form smooth curves.

## 1 Main Results

**Restriction to the block upper triangular algebra.** For bounded $\varepsilon\ge0$, including the case in which it varies with $t$,
$$
\boxed{d_{\mathcal U}(t,\varepsilon)^2=8|t|^3+o(|t|^3).} \tag{1}
$$

**Allowing all matrix entries.** When $\varepsilon=0$, the leading term of the squared distance is still $8|t|^3$. For any fixed $\varepsilon>0$, we have
$$
\boxed{\lim_{t\to0}\frac{d_{\mathcal M}(t,\varepsilon)^2}{t^4}
=\varepsilon^4-2\varepsilon^3+2\varepsilon^2+6+\frac{16}{\varepsilon^2}.} \tag{2}
$$
In this case, every twice differentiable solution arc through $(I,I)$ with the prescribed velocity must use the previously forbidden return positions. The entries $(5,1),(5,2)$ of the first matrix are respectively $2t^2/\varepsilon+o(t^2)$ and $-2t^2/\varepsilon+o(t^2)$.

**The critical scale between the two regimes.** If $\varepsilon/\sqrt{|t|}\to\kappa\in[0,\infty)$, then
$$
\boxed{
\lim_{t\to0}\frac{d_{\mathcal M}(t,\varepsilon)^2}{|t|^3}
=f(\kappa)=
\begin{cases}
8-\dfrac43\kappa^2,&0\le\kappa\le \dfrac32,\\[3pt]
4(r-\kappa)^2+\dfrac{16}{r^2},&\kappa\ge\dfrac32,
\end{cases}
\qquad r-\kappa=\frac4{r^3},\quad r\ge2
} \tag{3}
$$
Here $r$ is used only in the second piece. Both $f$ and its first derivative are continuous, but the function is not twice differentiable at $\kappa=3/2$. In the optimal correction given in Section 4, when $\kappa<3/2$, one must also add a pair of positions joining vertices of the same color among the first four vertices. When $\kappa\ge3/2$, the optimal leading term can be attained using vertex 5 alone.

If $\varepsilon\to0$ and $\varepsilon/\sqrt{|t|}\to\infty$, we also have
$$
d_{\mathcal M}(t,\varepsilon)^2\sim 16t^4/\varepsilon^2 .\tag{4}
$$
This asymptotic equivalence requires a separate proof because the fixed-parameter asymptotic formula (2) does not itself provide such uniformity.

## 2 Local Elimination and Error Estimates

We give a self-contained proof below. For the general method, see [45](obstruction.md).

Near $(I,I)$, we can write $A=D_A(I+X), B=(I+Y)D_B$, where $D_A,D_B$ are the respective diagonal parts and $X,Y$ have zero diagonal. Diagonal scaling preserves the equation. The off-diagonal conditions are
$$
X+Y+\operatorname{off}(XY)-X\circ Y=0.
$$
Here $\operatorname{off}$ denotes the operation of setting the diagonal entries to zero. The differential with respect to $Y$ at the origin is the identity, so there is a unique analytic solution $Y=Y(X)$. If $X\in\mathcal U$, the same equation restricted to $\mathcal U$ remains uniquely solvable, so $Y\in\mathcal U$. Direct expansion gives
$$
\begin{aligned}
Y(X)&=-X+H(X)+O(\|X\|^3),& H(X)&=\operatorname{off}(X^2)-X\circ X,\\
F_i(X)&=(XY(X))_{ii}=-q_i(X)+T_i(X)+O(\|X\|^4),\\
q_i(X)&=\sum_{j\ne i}x_{ij}x_{ji},&
T_i(X)&=(X^3)_{ii}-\sum_{j\ne i}x_{ij}x_{ji}^2 .
\end{aligned}
$$
Exactly five equations $F(X)=0$ remain. Write
$$
P_Z W=dq_Z(W)=\sum_{i<j}(z_{ij}w_{ji}+z_{ji}w_{ij})(e_i+e_j).
$$
Here $e_i$ denotes a standard column vector. For every $\varepsilon$, we have
$$
q(Z_\varepsilon)=0,\qquad T(Z_\varepsilon)=(0,-2,0,-2,0)^T=:T.
$$
The image of $P_{Z_0}$ is spanned by the vectors $e_i+e_j$ associated with the edges of the four-cycle. Its left kernel is spanned by
$\sigma=(1,-1,1,-1,0)^T$ and $e_5$. Choose any three edges of the four-cycle and, for each, select a variable whose reverse entry has a nonzero coefficient. The resulting columns form a basis of this image. We have $\sigma^TT=4$.

**Converting the normalized calculation back to the original distance.** In what follows, $\varepsilon$ is bounded. Suppose that a candidate solution lies at distance $O(\delta)$ from the target, where $t^2\le\delta=o(|t|)$. Then both diagonal matrices are $I+O(\delta)$, and $X=tZ_\varepsilon+R$ with $R=O(\delta)$. The off-diagonal errors relative to the target in the two matrices are respectively
$$
R+O(|t|\delta),\qquad -R+t^2H(Z_\varepsilon)+O(|t|\delta).
\tag{5}
$$
The diagonal errors can only increase the squared distance. Conversely, when constructing an upper bound, we may simply take $D_A=D_B=I$. For a lower bound, it suffices to consider sequences whose distances divided by the target order of magnitude remain bounded and then pass to a convergent subsequence of the rescaled errors. Thus no smooth dependence of nearest points on the parameters is required.

## 3 Attaining the Optimal Second-Order Correction for a Fixed Positive Parameter

Fix $\varepsilon>0$ and abbreviate $Z=Z_\varepsilon,\ H=H(Z),\ P=P_Z$. At $X=tZ+t^2W$, we have
$$
F(X)/t^3=T-PW+O(t).
$$
The map $P$ is surjective. In addition to the three independent vectors from the original four-cycle, the two new columns $\varepsilon(e_1+e_5)$ and $\varepsilon(e_2+e_5)$ yield an invertible matrix of order two when evaluated against the left-kernel basis $\sigma,e_5$. Thus every $W$ satisfying $PW=T$ extends to an exact analytic solution. Simply replace $W$ by $W+R_1$, restrict $R_1$ to a complement of the kernel of $P$ on which the map is invertible, and apply the implicit function theorem to the analytic extension of $F/t^3$ to obtain $R_1(0)=0$.

The fifth row of $PW=T$ and the alternating sum of its first four rows give, respectively,
$$
\varepsilon(w_{51}+w_{52})=0,\qquad
\varepsilon(w_{51}-w_{52})=4.
$$
Since the initial off-diagonal velocity in row 5 is zero, restoring the diagonal scaling does not change the quadratic coefficients of these two entries. Thus necessarily $w_{51}=2/\varepsilon,\ w_{52}=-2/\varepsilon$.

Taking $\delta=t^2$ in (5) and using the extension property just established, we find that the limit of the squared distance divided by $t^4$ is precisely
$$
\min_{PW=T}\{\|W\|_F^2+\|H-W\|_F^2\}
=\tfrac12\|H\|_F^2+2\min_{PR=T-PH/2}\|R\|_F^2.
$$
More explicitly, for any sequence of nearest solutions, $(X-tZ)/t^2$ remains bounded, and every limit point satisfies $PW=T$. Thus the right-hand side also gives a lower bound.

The upper left block of order four of $H$ has the value $-1$ at the eight positions of the four-cycle and is zero elsewhere. The last row is zero, and the last column is $(\varepsilon-\varepsilon^2,\varepsilon-\varepsilon^2,-\varepsilon,\varepsilon,0)^T$. Hence
$$
\tfrac12\|H\|_F^2=4+2\varepsilon^2-2\varepsilon^3+\varepsilon^4,\qquad
T-PH/2=(1,-1,1,-1,0)^T.
$$
The two return entries of $R$ are still $\pm2/\varepsilon$ and contribute $8/\varepsilon^2$. The remaining right-hand side in the first four coordinates is $b=(-1,1,1,-1)^T$. Let $P_4$ denote the linear map corresponding to the four-cycle. Then $P_4P_4^*$ is the signless graph Laplacian with all edge weights equal to 2, that is, the sum of $2(e_i+e_j)(e_i+e_j)^T$ over the four edges. Direct calculation gives $P_4P_4^*b=4b$. Hence $P_4^*b/4$ is the minimum-norm solution, with squared norm $1$. Set all other entries to zero. Combining these results gives (2).

## 4 When $\varepsilon$ and $\sqrt{|t|}$ Have the Same Order of Magnitude

First fix $\kappa\ge0$ and set $\rho=\sqrt{|t|}$, $\eta=\operatorname{sgn}t$, and $\varepsilon=\kappa\rho$, so that $t=\eta\rho^2$. Write $P_0=P_{Z_0}$.

### 4.1 Reducing the Lower Bound to One Real Variable

Consider candidate solutions attaining a distance of order $O(\rho^3)$. Along a subsequence, write
$$
X=t(Z_0+\rho B_\rho),\qquad B_\rho\longrightarrow B_* .
$$
Here $B_\rho,B_*$ are merely increment coefficients, not the second matrix of the pair. Substituting into $F=0$ and dividing by $\rho^4$ gives
$$
0=-\rho P_0B_\rho-\rho^2q(B_\rho)+\eta\rho^2T+O(\rho^3).
$$
First take the first-order limit. Then multiply on the left by $\sigma^T,e_5^T$ in turn and take the second-order limits to obtain
$$
P_0B_*=0,\qquad \sigma^Tq(B_*)=4\eta,\qquad q_5(B_*)=0. \tag{6}
$$
By (5), the lower limit of the squared distance divided by $\rho^6$ is at least $2\|B_*-\kappa K\|_F^2$, where the subsequence may first be chosen to realize the lower limit.

Write $x_i=(B_*)_{i5}$, $y_i=(B_*)_{5i}$, $a=(B_*)_{13}(B_*)_{31}$, and $b=(B_*)_{24}(B_*)_{42}$. By (6), we have
$$
u=x_1y_1+x_3y_3=-(x_2y_2+x_4y_4),\qquad a-b=2\eta-u .
$$
The squared norm of the two internal pairs of entries is at least $2|a|+2|b|\ge2|2\eta-u|$.

Let $v=|u|$. For the vertex class $\{1,3\}$, set $r_+=\|(x_1,x_3)\|_2$. Since
$|x_1y_1+x_3y_3|\le r_+\|(y_1,y_3)\|_2$, the squared error for the entries going from this class to vertex 5 and back is at least
$$
(r_+-\kappa)^2+v^2/r_+^2.
$$
The other class $\{2,4\}$ gives a lower bound of the same form, with variable $r_-$. The two classes can independently attain the same minimum. Thus
$$
\|B_*-\kappa K\|_F^2
\ge\min_{r,v\ge0}\left\{2|2-v|+2(r-\kappa)^2+\frac{2v^2}{r^2}\right\}.
\tag{7}
$$
We adopt the convention that when $r=0$, only $v=0$ is allowed, and the fraction is then taken to be zero. The argument uses only absolute values and the triangle inequality, so complex corrections cannot lower this bound either.

For fixed $r$, there is no need to take $v>2$, and the optimal choice is $v=\min(r^2/2,2)$. Thus the right-hand side of (7) is the minimum of the following function
$$
G(r)=
\begin{cases}
4-r^2/2+2(r-\kappa)^2,&0\le r\le 2,\\[2pt]
2(r-\kappa)^2+8/r^2,&r\ge2.
\end{cases}
$$
The two pieces agree to first order at $2$ and are each strictly convex, so the global minimizer is unique. For $\kappa\le3/2$, it is $r=4\kappa/3$. For $\kappa\ge3/2$, it satisfies $r-\kappa=4/r^3$, which has a unique root in $[2,\infty)$. Substitution into $2G(r)$ gives the lower bound in (3).

### 4.2 Exact Solutions Attain the Leading Term of This Lower Bound

Take the optimal $r,v$ found above and set
$$
B_*=r(E_{15}+E_{25})
+\eta\,\frac{v}{r}(E_{51}-E_{52})
+\sqrt{2-v}(E_{13}+\eta E_{31}).
\tag{8}
$$
When $r=0$, interpret $v/r$ as zero. Direct verification shows that (6) holds and that $\|B_*-\kappa K\|_F^2=G(r)$. It remains to prove the existence of exact solutions with this leading term.

When $r>0$, treat the coefficients of $E_{51},E_{52}$ in (8) as two independent variables and denote the resulting matrix by $B'$. Let $W$ have just one free variable on each of three selected edges forming a spanning tree of the four-cycle, and set
$$
X=t(Z_0+\rho B'+\rho^2 W).
$$
Since $P_0B'\equiv0$, the expression $F(X)/\rho^6$ is analytic at zero, where its value is
$$
\eta T-q(B')-P_0W .
$$
When $B'=B_*$, condition (6) guarantees that $W$ is uniquely determined by the tree-edge variables. The differential of $q(B')$ with respect to the two adjustable return variables has columns $r(e_1+e_5)$ and $r(e_2+e_5)$. After projection by $\sigma^T,e_5^T$, their determinant is $2r^2\ne0$. Together with the three tree-edge variables, they give an invertible differential for the five equations. The implicit function theorem yields an analytic choice in $\rho$, hence an exact matrix pair attaining the leading term in (3).

When $r=0$, necessarily $\kappa=0$. In this case, work only with the upper left block of order four. Treat the coefficient of $E_{31}$ in (8) as a variable and retain the coefficient $\sqrt2$ of $E_{13}$. Its projected differential is $2\sqrt2\ne0$, giving an invertible differential together with the three tree-edge variables. The equations for the upper left block of order four can likewise be solved analytically. Complete the matrices by adjoining an identity block. This also proves the result for $\varepsilon=0$.

If $\varepsilon/\sqrt{|t|}\to\kappa$ without exact equality being required, the norm of the difference between the two targets is $2|t||\varepsilon-\kappa\sqrt{|t|}|=o(|t|^{3/2})$. Since the distance to a closed set is 1-Lipschitz, the same leading term still holds.

### 4.3 Regularity at the Threshold

At $\kappa=3/2$, both pieces have value $5$ and derivative $-4$. Differentiating the second piece using $r-\kappa=4/r^3$ gives
$$
f'(\kappa)=-8(r-\kappa),\qquad r'(\kappa)=\frac1{1+12/r^4}.
$$
Thus the left and right second derivatives at the threshold are respectively $-8/3$ and $24/7$. This concerns the regularity of the leading term of the minimum distance as a function of the parameter. It must not be confused with the regularity of a solution arc in $t$ along a fixed direction.

In the optimal expression (8), as $\kappa$ reaches $3/2$, the variable $v$ reaches exactly $2$, and the coefficients of both internal entries drop to zero simultaneously. If $\kappa<3/2$, the uniqueness of the optimal $r,v$ in (7) implies that every limiting coefficient matrix attaining the optimal leading term satisfies $|a-b|\ge 2-v>0$. Thus the internal positions joining vertices of the same color cannot all be omitted.

## 5 Distance in the Block Upper Triangular Algebra

If both matrices remain block upper triangular, their upper left blocks of order four must satisfy the exact equality independently. The direction of the line in this block is precisely the upper left block of order four of $Z_0$. The leading term of its minimum squared distance is $8|t|^3$. This follows from the upper bound in Section 4 for $\kappa=0$, constructed directly in the block of order four, and the lower bound there, since adjoining an identity block to a solution of order four gives a solution of order five. Hence the lower bound in (1) holds for arbitrary $\varepsilon$.

Conversely, take the normalized exact solution $(A_4,B_4)$ of order four constructed in Section 4. For the upper right column in the block upper triangular form, set $x=t\varepsilon w$, where $w=(1,1,0,0)^T$. Take
$$
A=\begin{pmatrix}A_4&x\\0&1\end{pmatrix},
\quad B=\begin{pmatrix}B_4&y\\0&1\end{pmatrix},
\qquad y=-(A_4-\operatorname{diag}x)^{-1}x .
$$
Here $\operatorname{diag}x$ denotes the matrix with $x$ on its diagonal. Since $A_4=I+O(|t|)$, the inverse exists for bounded $\varepsilon$, and $y=-t\varepsilon w+O(t^2)$ holds uniformly. This formula accounts for all the equations in the upper right column exactly. The additional squared distance is $O(t^4)$, proving (1).

## 6 Between the Critical Scale and the Fixed-Parameter Regime

Suppose that $\varepsilon\to0$ and $|t|/\varepsilon^2\to0$. Write $\lambda=t/\varepsilon$, so that $\lambda\to0$.

**Upper bound.** Take $V=uE_{51}+vE_{52}$, with $W$ again supported on the three tree edges. Set
$$
X=tL,\qquad L=Z_\varepsilon+tW+\lambda V,\qquad t=\varepsilon\lambda.
$$
Since $q(V)=0$ and no edge of $V$ is the reverse of an edge of $W$, the exact expansion is
$$
q(L)=t\big(P_0W+u(e_1+e_5)+v(e_2+e_5)\big)+t^2q(W).
$$
Consequently, as a function of the two independent parameters $\varepsilon,\lambda$, the expression $F(tL)/t^3$ extends analytically to $(0,0)$. Its value there is
$$
T-P_0W-u(e_1+e_5)-v(e_2+e_5).
$$
The differential with respect to the three tree-edge parameters and $u,v$ is invertible. Solving gives $u\to2,\ v\to-2$, with $W$ bounded. By the implicit function theorem, these leading terms arise from exact solutions. The normalized correction is
$$
X-tZ_\varepsilon=\frac{t^2}{\varepsilon}(2E_{51}-2E_{52}+o(1)).
$$
Using (5) and $t^2=o(t^2/\varepsilon)$, we find that the combined squared distance for the two matrices is at most $(16+o(1))t^4/\varepsilon^2$.

**Lower bound.** Take any nearest point. By the upper bound and (5), write $X=t(Z_\varepsilon+R)$ with $R=O(|t|/\varepsilon)$. From $F(X)=0$, we obtain
$$
P_{Z_\varepsilon}R/t+q(R)/t=T+o(1).
$$
The crucial estimate is precisely $\|q(R)/t\|=O(|t|/\varepsilon^2)=o(1)$. Multiplying on the left by $\sigma^T,e_5^T$ in turn gives
$$
\frac{\varepsilon}{t}R_{51}\to 2,\qquad
\frac{\varepsilon}{t}R_{52}\to-2 .
$$
These two positions alone require a squared error of at least $(8+o(1))t^4/\varepsilon^2$ in the first matrix. By (5), the same lower bound holds for the second matrix. This proves (4).

## 7 Interpretation and Scope

The [common algebra in 48](motion-algebra.md) compares which directions can be realized within a specified algebra. Here we recast the same choice in terms of nearest-point distance. Every fixed positive $\varepsilon$ permits an $O(t^2)$ correction in the full matrix space, whereas the block upper triangular constraint retains a cost of order $|t|^{3/2}$. When the two additional entries tend to zero with $t$, formula (3) determines exactly how the transition between the two correction mechanisms occurs.

We have chosen two additional positions with the same orientation and equal strength, together with a fixed Frobenius metric on matrix pairs. The threshold $3/2$ and the coefficients $8,16$ are specific to these data. We do not claim that they are universal constants for all directions of order five. The derivation above is the work of this project, and no independent determination of publication priority has been made.
