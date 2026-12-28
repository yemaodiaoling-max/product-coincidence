# Product coincidence

[中文](digest.zh.md) · [Proof guide](sources.md) · [Bilingual PDF](coincidence.pdf)

**Reading note.** [Start here](README.md) for the two archived papers. The section counts in §3, projection ideal in §4 and complexity results in §§5–6 are working summaries. [Sources and scope](sources.md).

## Partners and multiplicative closure

Matrix multiplication pairs a row with a column. The entrywise product $\circ$ uses the same position in both matrices. Comparing their outputs one column $b_j$ of $B$ at a time gives

$$
AB=A\circ B\quad\Longleftrightarrow\quad K_j(A)b_j=0,\qquad K_j(A)=A-\operatorname{diag}(A_{\bullet j}).
$$

**Fixing one factor.** Write $V_j=\ker K_j(A)$. The partner space $\mathcal R(A)=\prod_j V_j$ has dimension $\sum_j\dim V_j$. A partner with no zero column exists exactly when all $f_j(A)=\det K_j(A)$ vanish. For an invertible partner each subset of columns needs sufficient room. The exact test is

$$
\dim\sum_{j\in J}V_j\ge |J|\quad(J\subseteq[n]).
$$

**Moving both factors.** With the matrix unit $E=E_{12}$, take $A=I+xE$ and $B=I+yE$. Comparing entry $(1,2)$ gives

$$
x+y=xy,\qquad y=-\frac{x}{1-x}.
$$

Each fixed-factor problem is homogeneous and linear in the other matrix. Varying both introduces the cross term $xy$. The line $y=-x$ has the correct initial velocity but leaves a residual $x^2E$.

**When the space is an algebra.** For any fixed $H$, closure under squares suffices for closure under all products of the same form.

$$
\forall X\in\mathcal R(A),\ XHX\in\mathcal R(A)
\quad\Longleftrightarrow\quad
\forall X,Y\in\mathcal R(A),\ XHY\in\mathcal R(A).
$$

Two columns suffice. For $i\ne j$, put $u\in V_i$ and $v\in V_j$ in columns $i,j$ of an otherwise zero matrix $Z$. Then $(ZHZ)_{\bullet j}=u(Hv)_i+v(Hv)_j$. If $(Hv)_i\ne0$, closure forces $V_i\subseteq V_j$. These inclusions keep every column of $XHY$ in the required kernel.

**Powers of a single matrix.** For a real square matrix, agreement of ordinary and entrywise powers at exponents two and three implies agreement at every positive integer exponent. This tests a different property of a single input.

[Sources and scope](sources.md#partners)

## Global components and order three

Work over the complex numbers. An irreducible component of $\Gamma_n=\{(A,B):AB=A\circ B\}$ is a maximal algebraic subset that cannot be written as the union of two proper closed subsets. Components may intersect.

**Generic supports.** For $n\ge3$ each component has dimension $n^2$. Each proper subset specifies the nonzero columns of $B$ or the nonzero rows of $A$. Closing these strata gives two families. The remaining components generically have no zero row of $A$ and no zero column of $B$.

$$
\#\operatorname{Irr}\Gamma_n=(2^n-1)+(2^n-1)+1+6\cdot\mathbf1_{n=3}.
$$

The first five counts are $1,4,21,31,63$. In order one the equation is automatic. In order two the two triangular families have dimension five and the two coordinate planes have dimension four.

**Six extra components.** Make both matrices upper triangular in a common order. A general triangular $A$ has $n(n+1)/2$ parameters. Back substitution leaves $n$ column scales for $B$. The dimension deficit is

$$
n^2-\frac{n(n+1)}2-n=\frac{n(n-3)}2.
$$

Each of the six orders gives a component at $n=3$. Starting at four the dimension is too small. Excluding other components also requires bounds on the extra freedom when kernels grow.

**Near the identity pair.** Write $Z$ for the off-diagonal velocity of $A$. That of $B$ must be $-Z$. A differentiable solution arc also requires $\sum_{j\ne i}z_{ij}z_{ji}=0$. On a triangle zero incident sums force all edge weights to vanish. A four-cycle admits alternating signs. At order three there are eight local analytic branches at the identity pair. Two lie in the same global main component.

**Deleting scalar equations.** For $n\ge3$, if $r$ rows and $s$ columns are untouched, the count becomes $2^r+2^s-1+\ell$. Only at order three does $\ell$ count orders satisfying $i\prec j$ for each deleted cell $(i,j)$. Otherwise $\ell=0$. All entries remain variables.

[Sources and scope](sources.md#geometry)

## Recovering the original equation

Place the four order-$n$ blocks below in two matrices of order $2n$. The only nontrivial equations come from the upper right block.

$$
A=\begin{pmatrix}P&Q\\0&0\end{pmatrix},\quad B=\begin{pmatrix}0&X\\0&Y\end{pmatrix}
\quad\Longrightarrow\quad PX+QY=Q\circ X.
$$

For $n\ge2$ the four blocks trace the intersection of a row and a column component. It is irreducible of dimension $3n^2$ and lies in exactly $2^{n+1}-1$ ambient components.

**Fix the lower right block.** Let $P,Q,X$ vary. If $Y$ has exactly $k$ zero columns, the section has $2^k$ components, each of dimension $2n^2$. For instance $(\begin{smallmatrix}1&0\\0&0\end{smallmatrix})$ and $(\begin{smallmatrix}1&1\\0&0\end{smallmatrix})$ have the same rank but give two components and one, respectively.

**Identify rows in turn.** With $Y=0$ the equation $PX=Q\circ X$ has $2^n$ components indexed by the generic column support of $X$. Follow only the closure of the locus where every column is nonzero. As more rows satisfy $P_i=Q_i$, its component count changes as follows.

$$
\begin{array}{c|rrrrr}
 &0&1&2&3&4\\\hline
 n=3&1&2&4&14&-\\
 n=4&1&2&4&8&16
\end{array}
$$

The top row counts the rows identified. At full equality the other $2^n-1$ column labels contribute one component each. The totals are $7+14=21$ and $15+16=31$.

**Fixed differences.** Set $P-Q=D$. Count the rows with $D_{ii}=0$ and constant off-diagonal entries in that row. If their number is $r$, the section of the full column component has the following count for $n\ge3$.

$$
2^r+6\cdot\mathbf1_{\{n=3,\ \operatorname{diag}D=0\}}
$$

A diagonal change of coordinates in $P$ absorbs each such row constant. For a single-cycle permutation matrix $D$, we have $r=0$. Seven components survive in order three, only one in order four.

**Reducing to a line of perturbations.** Set $P-Q=tD$. For $t\ne0$, dividing $P$ and $Q$ by $t$ recovers the fixed difference. The central fiber has dimension $n^2$, one too few to contain a component of the family. This argument uses the central classification.

[Sources and scope](sources.md#sections)

## Elimination and completion counts

The same conditions $f_j(A)=0$ apply when filling a row or filling the diagonal. The location of the free coordinates determines how to solve them.

**A missing row.** Fix all but row $i$, and write $u$ for its transpose. Each determinant is linear in that row.

$$
(f_1,\ldots,f_n)^T=M_i u,\qquad \det A=q^Tu.
$$

Evaluating on standard basis vectors gives $M_i$. A nonzero row exists exactly when $\Delta_i=\det M_i=0$. An invertible completion exists exactly when $q^T$ lies outside the row space of $M_i$. Both statements require a partner with no zero column.

**Projection of the main component.** For $n\ge4$, the prime ideal of the closure of its projection onto $A$ has the following minimal generators.

$$
f_1,\ldots,f_n,\quad\Delta_1,\ldots,\Delta_n.
$$

The first group accepts every matrix with a zero row. The second tests which such matrices are limits from the nonzero rows. Each $\Delta_i$ is irreducible of degree $n(n-1)$. In order three the corresponding polynomial splits into factors of degrees $1,1,4$. The projected variety in order four has degree $4^4-4=252$.

**A missing diagonal.** With generic complex off-diagonal entries and $n\ge2$, exactly $!n-1$ finite diagonals admit a partner with no zero column. Here $!n$ counts derangements. In order four there are $9-1=8$ choices, each with a partner unique up to column scales.

**Coupled shifts.** Instead take a generic complex $P$ and fixed $C$ with $c_{ii}\ne0$. Impose the following equation for every $j$.

$$
\det\!\left(P-\operatorname{diag}_i(P_{ij}+c_{ij}t_i)\right)=0.
$$

Set $M_{ij}=\mathbf1_{c_{ij}\ne0}$. The number of distinct shifts equals the permanent $\operatorname{per}M$, the number of perfect matchings of this mask. A dense mask in order four gives $4!=24$ shifts. The same parameter enters several tests here, unlike the diagonal completion above.

[Sources and scope](sources.md#counts)

## The complexity of real completion

In a matrix template $A$ each blank is a separate unrestricted real variable. Constants are rational and the order can grow. Seek a completion with a real partner having no zero column. Allowing the zero partner would make every instance feasible.

**One row and two rows.** With blanks in one row the preceding linear system suffices. Two rows already give an $\exists\mathbb R$-complete problem. This means polynomial-time reductions in both directions between this problem and feasibility of general real polynomial equations and inequalities.

Store variables of type $x$ and $y$ in separate rows. After eliminating auxiliary coordinates, two of the tests are

$$
\det\begin{pmatrix}z&x\\y&1\end{pmatrix}=z-xy,\qquad
\det\begin{pmatrix}x&1\\y&1\end{pmatrix}=x-y.
$$

One implements multiplication and the other copies a value between independent slots. The main construction realizes all tests inside one $A$ and ensures that the remaining columns automatically have kernels. Fixed entries are zero or one, each column has at most one blank, and $\det A=1$ for every filling. A separate hard family uses diagonal blanks only.

**Geometry of a section.** For any system of rational polynomial equations, the feasible completions can be made polynomially isomorphic to its real solution set. Fixing one designated entry in each partner column to one gives the same set of normalized pairs up to isomorphism. All feasible pairs are smooth on the main component of the full equation. The coordinate section itself may be singular.

**Using the classification.** For $n\ge4$ and $A$ without zero rows, let $s(A)$ count the singular matrices $K_j(A)$. The number of global components through $(A,0)$ is

$$
2^{s(A)}.
$$

For complete data, rank computations suffice. With blanks in just two rows, deciding whether a filling can attain all $2^n$ column-side components is already $\exists\mathbb R$-complete. The zero partner is given throughout.

[Sources and scope](sources.md#decision)

## Shared parameters and elimination

Each blank affects one row of $K_j$, so its coefficient matrix has rank at most one. Each $f_j$ has degree at most one in each variable. More generally one can ask for simultaneous singularity of

$$
F_j(x)=C_j+\sum_a x_a u_{ja}v_{ja}^T .
$$

**Find the actual dependencies.** Form a bipartite graph on variables and tests. An edge means that $\det F_j$ depends on $x_a$ after all cancellations. In the original problem a linear independence selection test detects these edges. Conversely a shared diagonal block and private auxiliary blocks realize the tests above within the original equation.

**Forests.** Eliminate from the leaves. Each subtree reports the possible values of its parent variable. With unrestricted reals these sets are empty, a single rational point, or the real line with finitely many rational points removed. This gives a deterministic polynomial-time test for forests, including a single test.

**Cycles.** Two tests that share two variables can change the form of the answer.

$$
xy=1,\quad x+y=2t
\quad\Longleftrightarrow\quad
\{x,y\}=\{t\pm\sqrt{t^2-1}\}.
$$

Real solutions exist exactly for $|t|\ge1$, excluding an entire open interval. A family of disjoint four-cycles joined by bridges to a central test can encode MaxCut. Bounding both degrees by three still permits $\exists\mathbb R$-completeness in a separate construction. A single cycle, exactly two tests, and an invertible partner remain unresolved here.

**A separate control problem.** Let $M=[A\ B]=M_0+\sum_a\theta_a M_a$ with independent unrestricted real parameters. Ask if $M-\lambda[I\ 0]$ can have left nullity at least $h$. Fix positive integers $h,r$ and require $\operatorname{rank}M_a\le r$. Set $d=1$ for real frequencies or $d=2$ for nonreal ones. The problem is in P when $dhr=1$ and $\exists\mathbb R$-complete otherwise. This table does not directly classify product coincidence.

[Sources and scope](sources.md#algorithms)
