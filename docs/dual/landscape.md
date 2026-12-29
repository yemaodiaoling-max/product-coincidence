# From column kernels to coupled matrix equations

[Dual determinant](index.md) · [Six-page introduction](../../paper/guide/README.md) · [中文对照](../../docs-zh/dual/landscape.md)

Start with the data. Prescribing a factor, withholding a few rows, and prescribing only the support of a solution lead to different questions about the same space. The sections below give short derivations for each. We use complex numbers unless we explicitly ask for a real solution.

| Given data | Relevant calculation |
|---|---|
| One factor or one missing row | [Column and row elimination](#elimination) |
| One fixed block in a larger matrix | [Splitting into components](#blocks) |
| Main diagonal and adjacent entries | [Two-sided triangular completion](#triangular) |
| Directions of the rows in order three | [Two partner operations and discrete dynamics](#dynamics) |
| Shared real unknowns or sparse measurements | [Compatibility and lost rank](#observations) |
| A pair and its possible motions | [Local branches, velocities and higher orders](#orders) |

<a id="elimination"></a>

## 1. Column kernels and a missing row

For $n$-square matrices define $K_j=A-\operatorname{diag}(Ae_j)$ and $f_j=\det K_j$. The equation $AB=A\circ B$ means $K_j b_j=0$ for each column of $B$. Asking that every column be nonzero amounts to $f_j=0$ for all $j$. Requiring invertibility adds [independent representative conditions](../algebra/partners.md).

Replace row $i$ of $A$ by $u^T$. Each determinant is linear in this row, including its diagonal correction. Compute the coefficient matrix and the vector below by substituting the standard basis vectors for $u$.

$$
 (f_1,\ldots,f_n)^T=M_i u,\qquad \det A=q^T u.
$$

A nonzero row works exactly when $\det M_i=0$. An invertible left factor works exactly when $q^T$ lies outside the row space of $M_i$, since that space annihilates precisely $\ker M_i$. If some entries of the row are already known, solve the resulting affine system and test whether the determinant vanishes identically on it.

Changing which coordinates are unknown changes the degree. In order four [generic diagonal completion](../completion/derangements.md) gives $!4-1=8$ finite diagonals. In the [coupled-shift problem](../core/coupled-shifts.md), a shift in one row can enter several determinant tests. A dense support mask gives $4!=24$ shifts. The counts concern different input maps.

<a id="blocks"></a>

## 2. Splitting a component intersection by fixing a block

For $n\ge2$, substitute blocks of size $n$ into the original equation in doubled order.

$$
 A=\begin{pmatrix}P&Q\\0&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&X\\0&Y\end{pmatrix},\qquad
 PX+QY=Q\circ X.
$$

With all four blocks variable this is the [intersection of a row and a column component](../global/intersections.md). It is irreducible of dimension $3n^2$. On the open where $Q$ is invertible the first three blocks are free and determine $Y=Q^{-1}(Q\circ X-PX)$.

**Fixed-block theorem.** Fix any $Y$ and vary $P,Q,X$. Let $Z$ index the zero columns of $Y$. The resulting set has $2^{|Z|}$ irreducible components, each of dimension $2n^2$. In order two, the matrices below have the same rank and give two components and one component, respectively.

$$
 \begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
 \begin{pmatrix}1&1\\0&0\end{pmatrix}.
$$

**Proof.** Put $x_j=X_{\bullet j}$, $w_j=-Y_{\bullet j}$ and $M_j=P-\operatorname{diag}(Q_{\bullet j})$. Introduce $n$ independent scalars and consider

$$
                        M_jx_j=t_j Q w_j.
$$

First set $t=0$. Stratify by the set of nonzero columns of $X$, of size $h$. On each stratum with all entries in these columns nonzero, $P$ and these columns are free and determine the corresponding entries of $Q$ by division. The other columns of $Q$ are free. This gives an irreducible open of dimension $2n^2$. Any zero pattern with extra zeros loses as many coordinates in $X$ as it gains in $Q$, and imposes at least one genuine linear equation on a row of $P$ because the column of $X$ is nonzero. Such a pattern has smaller dimension. The $nh$ equations on the active columns force every component of this stratum to have dimension at least $2n^2$. Thus the closures indexed by column supports give all central components.

The total family is a homogeneous cone in $P,Q,X,t$. Every component contains the origin and has dimension at least $2n^2+n$ by equation count. Cutting by $t=0$ shows that each must contain a whole central component. They all pass through a single point with $P=I$, $X=0$, $t=0$, $Q_{jj}=1$ and general off-diagonal entries of $Q$. Indeed each $x_j$ can approach zero along $e_j$.

Near that point, eliminate all but coordinate $j$ in each column, since the complementary principal block of $M_j$ is invertible. The remaining equation is $u_j X_{jj}=t_j v_j$. The Schur complement $u_j$ replaces $Q_{jj}$ as a coordinate since it is $-Q_{jj}$ plus a function independent of all diagonal entries of $Q$. The transformed right hand coefficient $v_j$ is identically zero for $j\in Z$ and otherwise a unit because its value there is $(Qw_j)_j\ne0$. Thus we can eliminate $t_j$ outside $Z$. Inside $Z$ there are two choices per equation. This open meets every component, and on each component all parameters can be nonzero simultaneously. On that torus, replacing $x_j$ by $t_j x'_j$ gives the fixed-block problem times a torus. This proves the count and dimension.

<a id="triangular"></a>

## 3. Requiring a common left and right partner

In the [two-sided problem](../algebra/triangular-partners.md) require $AB=BA=A\circ B$ with $B\ne0$. Let $A$ be upper triangular with prescribed diagonal $d_i$ and superdiagonal $h_i$. Assume the $d_i$ are distinct and $h_i\notin\{0,d_i,d_{i+1}\}$. A commuting matrix is upper triangular because the simple spectrum makes it a polynomial in $A$. The adjacent equations determine the diagonal $e_i$ of $B$ up to scale.

$$
 e_1=1,\qquad e_{i+1}=e_i\frac{h_i-d_i}{h_i-d_{i+1}}.
$$

If the first diagonal entry were zero, all would vanish, forcing the commuting matrix to be zero by interpolation. Assume also that these normalized $e_i$ are distinct. Fill successive diagonals outward. For $x=A_{ij}$, $y=B_{ij}$ with $j-i\ge2$, the two interior sums $U,V$ are already known.

$$
 d_i y+e_j x+U=e_i x+d_j y+V=xy .
$$

The first equality expresses $y$ as an affine function of $x$ of nonzero slope. The second gives a quadratic. There are at most $2^{\binom{n-1}{2}}$ completions of $A$.

**Every branch can stay real.** Set $d_i=20^{i-1}$ and $h_i=d_i+d_{i+1}$. Then $e_i=d_i$ and we can keep $B=A$. All earlier entries satisfy $|A_{ik}|<2d_k$. In the next equation $x^2-(d_i+d_j)x-U=0$,

$$
 |U|<4d_j\sum_{i<k<j}d_k<\frac4{19}d_j^2,\qquad
 (d_i+d_j)^2+4U>\frac3{19}d_j^2 .
$$

Both roots are strictly between $-2d_j$ and $2d_j$ since the upward parabola is positive at these endpoints and its vertex lies between them. This closes the induction for both choices at once. All choices stay distinct on a real open neighborhood by continuity. Counting completions of fixed input data supplies no lower bound on square roots after arbitrary reparametrization.

<a id="dynamics"></a>

## 4. Two partner operations and the fourth q-Painlevé equation

In [order three](../global/order-three.md) work on the principal component, away from zero denominators. Up to row scales take

$$
 A=\begin{pmatrix}a&1&x\\1&b&y\\1&z&c\end{pmatrix},\qquad
 \begin{aligned}
 a&=\frac{(x+1)(yz+y+z-1)}{2yz},\\
 b&=\frac{(y+1)(xz+x-z+1)}{2x},\\
 c&=\frac{(z+1)(1+x+y-xy)}2 .
 \end{aligned}
$$

These are obtained by solving the three linear equations $f_j=0$ for the diagonal. Taking the right kernel columns, transposing and normalizing gives $\Psi(x,y,z)=(-1/x,-1/y,-1/z)$ by the $j$th row of each $K_j$. For the other operation form the matrix of left kernel columns

$$
 H=\begin{pmatrix}
 z-b+1&-z&y\\
 1&z(a-1)-1&-x\\
 -1&1&x-y(a-x)
 \end{pmatrix},\qquad A^TH=A\circ H .
$$

Solve $U^T H^T=U\circ H^T$ and take the row directions of $U$. Call the resulting map $\Theta$. The linear system must have rank eight. This holds generically, since $A^TH=A\circ H$ implies singularity of the transposed pencil by duality, and at $(x,y,z)=(2,3,1)$ elimination gives precisely the line generated by the matrix with rows $(1,2,-1),(3,2,-1),(1,1,0)$. Substitution gives

$$
 \Theta(x,y,z)=
 \left(\frac{x+y-xy}{xz-z+1},
       \frac{z(x+y-xy)}{y+z-1},
       \frac{y(xz-z+1)}{x(y+z-1)}\right).
$$

For verification, writing $(X,Y,Z)=\Theta(x,y,z)$, the displayed left kernel matrix at the output is $\operatorname{diag}(-xZ/y,-1/z,-1/y)H^T\operatorname{diag}(1,y/x,zX)$. Row scales of the output absorb the left diagonal. Set $g=(x,z,1/y)$ and $L_j=1+g_j+g_jg_{j+1}$ with indices modulo three. Composing in the order $\Theta\circ\Psi$ gives

$$
 g'_j=-g_{j+1}\frac{L_{j+2}}{L_j},\qquad
 g'_0g'_1g'_2=-g_0g_1g_2.
$$

This is [Kajiwara, Noumi and Yamada, equation (1)](https://arxiv.org/pdf/nlin/0012063#page=2) with all three parameters $a_j=\mathrm i$ and $g_j=a_j f_j$ in their notation. Here their $f_j$ are dynamical variables. The recurrence is known. The matrix calculation identifies two concrete operations giving that step on their common domain.

<a id="observations"></a>

## 5. Shared real variables, sparse measurements and rank loss

**Dependency.** Each unknown entry of $A$ affects only one row of each $K_j$, so each $f_j$ is affine in each unknown separately. Sharing two variables between tests can already exclude an interval of possible data.

$$
 xy=1,\qquad x+y=2t
 \quad\Longleftrightarrow\quad
 \{x,y\}=\{t+\sqrt{t^2-1},t-\sqrt{t^2-1}\}.
$$

For real solutions one needs $|t|\ge1$. This example concerns multiaffine tests. The additional work in a complexity reduction is to realize many tests in a **single** matrix without creating unwanted constraints in the other columns. The [proof-status guide](../../paper/guide/sources.md) separates the outlines on two-row completion, shared parameters and controllability from the public proofs.

**Rank-one measurements.** In a separate model write $Z=xy^T$. Measure individual entries or sums of two entries in one row or one column. Each used cell occurs once and the target readings are all one. If every row and column contains at most two used cells, there is always a positive solution. Set a factor to $1/2$ if it is shared by a pair and to $1$ otherwise. A shared factor has exhausted its two cells. Hence no opposite endpoint of such a pair can itself be shared by another pair.

With single cells and horizontal pairs alone, equate all readings in each used row before multiplying by $x_i$. This is a linear system $y_j=s_i$ or $y_j+y_k=s_i$. Test whether any $s_i$ is forced to zero. If none is, a finite union of proper linear subspaces cannot cover the solution space, so one can set $x_i=1/s_i$ simultaneously. Allowing vertical pairs lets the row and column factors exchange roles.

**Exact loss of partner rank.** For a direct calculation in the coincidence equation put $A=T$ lower triangular with unit diagonal. In partner column $j$ the earlier entries vanish and, for $i>j$,

$$
 (1-T_{ij})b_i=-\sum_{j\le k<i}T_{ik}b_k .
$$

Assume every subdiagonal entry above the last row differs from one. Start with $b_j=1$. When $j<n$ and $T_{nj}=1$, call this column a failure if the right hand side at the last row is nonzero. If there are $f$ failures, the maximum possible partner rank is $n-f$. Every failing column is forced into the line of $e_n$, already available from the last column. Every other column can keep its own pivot. This rank calculation requires the stated triangular hypotheses. A single singular determinant supplies no such deficit formula.

**Calibration.** For a model of a reconfigurable reflecting surface, let $\beta$ list the chosen loads, $D=H+\operatorname{diag}\beta$ be invertible, and $Y=Y_0+U D^{-1}V$ be the measured response. Changing only load $i$ by $h$ gives

$$
 \Delta Y=-\frac{h}{1+h(D^{-1})_{ii}}\,(UD^{-1}e_i)(e_i^TD^{-1}V).
$$

Multiply by the updated matrix to check the inverse formula whenever the denominator is nonzero. Repeated changes of this one load from the same baseline must give proportional matrices of rank at most one. This is a check on the model before fitting a network. It does not require component counting and does not establish an optimal measurement budget.

<a id="orders"></a>

## 6. Global components, singular branches and truncated motions

The [classification](../core/classification.md) gives $2^{n+1}-1$ global components in order $n\ge4$. In order four this gives $31$. At the identity pair, the [local computation](../local/singular-locus.md) counts $178$ branches of maximal dimension of the singular locus. Neither count describes all possible motions through a given point.

Write $F(A,B)=AB-A\circ B$ and replace the entries by polynomials modulo $t^L$. For $A(t)=\sum_{r<L}A_rt^r$ and likewise for $B(t)$ the exact conditions are

$$
 \sum_{r=0}^d F(A_r,B_{d-r})=0,\qquad 0\le d<L.
$$

At length two the new condition is linear in the two velocities once the base point is given. Length three introduces $F(A_1,B_1)$. For example, with $E=E_{12}$ the pair $I+tE,I-tE$ leaves residual $t^2E$. The exact motion replaces the second matrix by $I-tE/(1-t)$. See the [velocity analysis](../local/velocities.md) for the obstruction to lifting other directions.

One useful count requires only the first nonzero orders $u_i,v_j$ of rows and columns, assigning order $L$ to a zero vector. The number of labels satisfying $\max_i u_i+\max_j v_j\le L$ is

$$
 \sum_{a=0}^L\big((a+1)^n-a^n\big)(L+1-a)^n .
$$

Group the choices by $a=\max_i u_i$. In order four the first three values are $31,386,2686$. The calculation counts labels only. To identify them with components one must prove that their strata have irreducible closures and that no other stratum contributes a component. [The dual determinant](index.md) addresses the extra difficulty of controlling cancellations to every order.
