# Classification in all orders with unit diagonal weights and nonzero off-diagonal weights

[Contents](../README.md) · D114 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/core/classification.md)

The original equation appears in [Copenhaver, Hiller, and Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/). We study the complex algebraic solution set when both matrices vary, under the entrywise weighting assumptions given below. For the scope of previous work, see the [literature comparison](../references.md).

We work over $\mathbb C$ throughout. We retain the diagonal entries and allow the weight at each off-diagonal entry to vary independently, including special values.

$$
\lambda_{ii}=1,\quad \lambda_{ij}\ne0,\qquad
H_{ij}=I-\lambda_{ij} e_je_i^T,\qquad
\Gamma(\lambda)=\{(A,B):AB=\lambda\circ A\circ B\}.
$$

**Theorem.** The following table holds for every such coefficient array. In the direction space $W$, the rows $a_i$ and columns $b_j$ must all be nonzero, and each is taken up to its own scalar factor.

| Order | Irreducible components of $W$ | Number of irreducible components of the affine solution set |
|---|---|---|
| $3$ | The closure of one family with all off-diagonal entries nonzero and the closures of six simultaneously triangular families | $21$ |
| $n\ge4$ | One, of dimension $n(n-2)$ | $2^{n+1}-1$ |

In both rows of the table, the affine solution set is a reduced complete intersection of pure dimension $n^2$. Apart from the components obtained by restoring the scales on the irreducible components of the direction space and taking closures, the remaining components are the closures of the solution families for which the set of nonzero columns of $B$ is precisely a prescribed proper subset $S$, together with their duals defined in terms of the nonzero rows of $A$. Interchanging the matrices and transposing them also requires transposing the weights. For $n\ge4$, one can invoke [111](directions.md) directly to obtain the result for every subgraph.

These are **sufficient conditions on the coefficients**. We also allow a change of basis at each vertex and multiplication by a nonzero scalar on each edge, so that the actual data are $c_{ij}P_i H_{ij}Q_j$, where $P_i,Q_j$ are invertible. Given these matrices, one can verify the conditions directly. The [recognition algorithm](recognition.md) addresses how to recognize this form from the original array of pairings.

The proof reduces the order on both sides. The key steps are to reconnect the components of the reducible order-three sections within a single component, to rule out the case of a common small subspace, and to recover conditions from the other side when the change of variables involving the coefficients loses rank. The argument does not rely on a computer-generated certificate in order four.

## 1 Notation and the base case of order three

Write
$$
K_j(A)=A-\operatorname{diag}(\lambda_{ij}A_{ij})_{i},\qquad
N_i(B)=B-\operatorname{diag}(\lambda_{ij}B_{ij})_{j}.
$$
Their rows and columns are $a_iH_{ij}$ and $H_{ij}b_j$, respectively. The equations are equivalent to $K_j b_j=0$ and also to $a_i N_i=0$. When only some columns of $B$ are retained, we retain only those columns of $N_i$ as well. Write $D_S$ for the diagonal indicator matrix. A matrix $\Lambda$ of linear relations among the rows of the Jacobian satisfies
$$
N_i(B)\Lambda_{i*}^T=0,\qquad \Lambda_{*j}^T K_j(A)=0. \tag{1}
$$

### 1.1 The determinants in order three

We incorporate the coefficients into the calculation in [37](../global/order-three.md). Let
$$
A=\begin{pmatrix}x&a&b\\c&y&d\\e&f&z\end{pmatrix},
\quad u=ac,\quad v=be,\quad w=df,\quad H=bcf+ade.
$$
Then the determinants $F_j=\det K_j$ are given by
$$
\begin{aligned}
F_1&=H-v(y-\lambda_{21}c)-u(z-\lambda_{31}e),\\
F_2&=H-w(x-\lambda_{12}a)-u(z-\lambda_{32}f),\\
F_3&=H-w(x-\lambda_{13}b)-v(y-\lambda_{23}d).
\end{aligned} \tag{2}
$$
First restrict to $A$ with no zero rows. If all three ranks are at least two, let $s$ be the number of vanishing determinants, $t$ the number of zeros among the six off-diagonal entries, and $l$ the number of nonzero elements among $u,v,w$. Once the $s$ equations have been selected, their rank with respect to $x,y,z$ is $\rho$, the rank of the corresponding rows of $-(\mathbf 1\mathbf 1^T-I)\operatorname{diag}(w,v,u)$. The total dimension is at most $9-t-\rho+s$.

* When $t=0$, we can replace the diagonal entries directly by the three $F_j$. Each $K_j$ has rank at least two because row $j$ is nonzero, its entry in position $j$ is zero, and the entries in position $j$ of the other rows are nonzero. The kernel at each singular position is a line. Thus each prescribed set of singular positions gives a nine-dimensional irreducible family. When all three matrices are singular and each column is a nonzero kernel vector, the other two coordinates in each such vector are nonzero. The flip therefore carries this open family to its counterpart for the transposed weights.
* When $t>0,\ s\le2$, the nonvanishing of every minor of order two of $\mathbf1\mathbf1^T-I$, together with $l\ge3-t$, gives $t+\rho>s$ (when $s=t=1$, at least two columns remain). When $s=3$, we have $\rho=l$, so it suffices to examine $t+l=3$, meaning that at least one entry remains in each pair of opposite positions.
* Suppose $s=3$ and $t=1,2$. Relabel so that $a=0,c\ne0$. If $b\ne0$, then
$$
0=F_1+F_2-F_3=b(cf+\lambda_{21}ce-\lambda_{23}de-\lambda_{13}df).
$$
On every stratum obtained by setting at most one further entry among $d,e,f$ to zero, at least one monomial survives, so the dimension drops by one more. If $b=0$, then $df\ne0$, and $F_2=-dfx$ forces the first row to vanish.
* When $s=t=3$, a cycle of the three oriented edges gives $H\ne0$. The remaining possibilities are precisely the six total orders. We may choose $A$ freely among matrices that are upper triangular with respect to the given order. Generically, each kernel is one-dimensional, and back substitution gives an upper triangular $B$. Near an invertible diagonal matrix, normalize by $b_{jj}=1$. Then $b_{ij}=-A_{ij}/A_{ii}+O(\|\operatorname{offdiag}A\|^2)$ for $i<j$, so the strictly upper triangular entries are generically nonzero, and the flip again gives one of these six families.

### 1.2 All possibilities of rank one

If $K_1$ has rank less than two, its rank is one because the transformations of rows 2 and 3 are invertible. Let $L=(p,q,r)$ be its projective row direction. The three rows of $A$ are then
$$
\xi e_1^T+\eta L,\qquad \beta(L+\lambda_{21}p e_2^T),\qquad
\gamma(L+\lambda_{31}p e_3^T),\qquad p\eta=0,\quad\beta\gamma\ne0 .
$$
The loci $p\ne0$ and $p=0$ are each irreducible of dimension at most five. If only one matrix has rank one, attaining total dimension nine further requires $F_2=F_3=0$. On both loci, however, $F_2=-df(x-\lambda_{12}a)$, which is generically nonzero.

Suppose $K_2$ also has rank one. When $p\ne0$, the first row lies along $e_1^T$, forcing $r=q=0$ and $\lambda_{31}p=0$. When $p=0$, the second and third rows give $qr=0$. If $r=0$, the last coordinate of the first row is zero, so this row cannot be parallel to $(0,q,-\lambda_{32}q)$. Thus $q=0$, and we further obtain $\xi=0$. Now only the third column of $A$ is nonzero, with all three entries nonzero, and $K_3$ has rank two. The total dimension is at most $3+2+2+1=8$.

If there is a zero row, all the $K_j$ are singular, so we can perturb the zero columns within their kernels to make them nonzero and then apply the flip. Every component cut out by the nine equations has dimension at least nine, so the preceding list is complete. There are seven components with proper support labels on each side, together with seven full-support families in the direction space, giving $21$ in all. The stratum with a prescribed proper column support is itself irreducible because every component in the ambient space of that stratum still has dimension at least nine, and only the listed component with the same label can attain this bound. The same holds on the row side. Full Jacobian rank at a general point follows from the independent diagonal coordinates in (2) and elimination using the kernel lines. For the triangular families near an invertible diagonal matrix, the leading terms in the differentials of the three $F_j$ with respect to the three vanishing entries in the reverse positions have the corresponding forward entries as factors, multiplied by nonzero constants. The coefficient matrix is obtained from $\mathbf1\mathbf1^T-I$ by permuting and scaling rows and columns, so it is generically invertible. Here one may first set all three forward entries equal to $\varepsilon$ and the diagonal entries equal to one. Thus the complete intersection is generically reduced and hence reduced.

### 1.3 Two details about the principal family in low order

In the dense family of order three, $A,B$ are generically invertible, and the projection to any single row or column is dominant. Consider $A$, for example. Set $P_1=H+v\lambda_{21}c+u\lambda_{31}e$ and define the other two expressions analogously, so that $P_i$ is the constant term of the corresponding equation in (2). Then
$$
2wx=P_2+P_3-P_1,\quad 2vy=P_1+P_3-P_2,\quad 2uz=P_1+P_2-P_3.
$$
Fix the other five off-diagonal entries and let $a$ tend to infinity. The leading coefficient of each of the three numerators contains a unique occurrence of the monomial $de$. Thus, generically, $x,y$ grow linearly, $z$ tends to a nonzero constant, and the quadratic term of the determinant is nonzero. In the first column, we can vary $x$ while holding $c,e$ fixed. In the first row, with $a,b$ fixed, we can vary $c$ because the coefficient of $bcf$ in $2wx$ is one. Relabeling and applying the flip give the remaining assertions. We do not assume in what follows that this family passes through the pair of identity matrices.

## 2 Codimension bounds from lower orders

Assume inductively that the results have been proved for orders $3$ through $m=n-1$, including all principal subarrays and their transposes. For a $q\times\mu$ matrix $C$ with column labels $S\subseteq[q]$, where $3\le q\le m$, set $D_i=\dim\ker N_i(C)$ at a general point of an irreducible family. All kernels here are **right kernels**. Then
$$
\operatorname{codim}\{C\}\ \ge\ \sum_{i=1}^q D_i. \tag{3}
$$
Indeed, after adjoining zero columns, pairing the resulting matrix with all possible left kernel vectors adds $q(q-\mu)+\sum D_i$ dimensions. In the case of equality, the closure of the resulting family is an entire lower-order component.

* If $S$ is proper and $C$ has no zero columns, equality implies that all $D_i=0$. To verify full column rank on this stratum, take $b_j=e_j+t e_l$ with $l\notin S$, avoiding $t=0$ and the finitely many values $1/\lambda_{lj}$.
* If $S=[q]$ and there are no zero columns, equality implies that all $D_i\le1$. Except for the dense family of order three, all the families contain some $(D_R,I)$. For the dense family of order three, use the flip of (2). In all these families, $C$ is generically invertible, and any prescribed linear functional whose coefficient at the corresponding diagonal position is nonzero takes a generically nonzero value on the column in question. On the proper row strata containing $(D_R,I)$ and on the full-support family for $q\ge4$, the projection to any single column direction is dominant. Specifically, take
$$
 C=I+\nu e_j^T,\quad \nu_j=0,\qquad
 A=D_R(I+\omega e_j^T),\quad \omega_j=0,\quad
 \omega_i=-\nu_i/(1-\lambda_{ij}\nu_i)\ (i\ne j).
$$
For the dense family of order three, use §1.3. We treat the triangular families separately. On a proper row stratum, for each missing row $i$, the matrix $N_i(C)$ is generically invertible. Otherwise, we could freely adjoin a row over that stratum, increasing the dimension by one and exceeding $q^2$.

**Appended-row estimate.** In $C$, decrease the entry in column $j$ and row $j$ by $\alpha_j w_j$, where $\alpha_j\ne0$, and then append the row $w$. For fixed $C$ and total rank at most $r$, the choices of $w$ depend on at most $r$ parameters. Indeed, for any $r+1$ coordinates, the highest-degree term of the corresponding minor is a nonzero multiple of their product. If $r<\mu$ and the sums $s_j=\sum_l\rho_l C_{lj}$ are all nonzero, where $\rho_j=1/\alpha_j$ for $j\in S$, then there are at most $r-1$ parameters. Add the upper rows, weighted by $\rho$, to the last row to obtain $s$. Choose any $r$ coordinates and one additional column. In the minor involving the last row, the coefficient of the highest-degree term contains the entry $s_j$ of that additional column as a factor.

**We first prove the result for proper support labels in the current order.** Suppose $n\notin S$ and write the nonzero columns as $C=\binom Gw$. Set $d_i=\dim\ker N_i(C)$ and $D_i=\dim\ker N_i(G)$ for $i\le m$. By the appended-row estimate and (3),
$$
\operatorname{codim}\{C\}\ge\operatorname{codim}\{G\}+d_n
\ge \sum_{i\le m}D_i+d_n\ge\sum_{i\le n}d_i.
$$
If equality holds throughout, $w$ annihilates every $\ker N_i(G)$, so $G$ cannot have a zero column. In the lower-order equality families, the weighted column sums with $\rho_l=1/\lambda_{nl}$ are generically all nonzero (for a proper column label, $G$ is then unrestricted). If $d_n>0$, the appended-row estimate is strict. If $d_n=0$ but some $D_i>0$, then $w$ cannot vary freely either. Hence equality is possible only when all $d_i=0$. After adjoining the row vectors, every stratum of less than full rank has dimension strictly less than $n^2$, while the full-rank stratum is a vector bundle over a nonempty irreducible base. Every component has dimension at least $n^2$, proving the result for proper support labels. The dual assertion follows in the same way.

## 3 Uniqueness of the component meeting any row or column in its own coordinate direction

In $W$, fix $[a_n]=[e_n^T]$ to obtain a closed subset $\mathcal F$. Use representatives of the form
$$
 A=\begin{pmatrix}C&x\\0&1\end{pmatrix},\qquad
 B=\begin{pmatrix}D&y\\0&\beta\end{pmatrix},\qquad
 (C,D)\in\Gamma_m,\quad c_i y=(\lambda_{in} y_i-\beta)x_i. \tag{4}
$$
The matrix $D$ has no zero columns. Let $T$ be the set of nonzero rows of $C$, and put $J=\{i:\lambda_{in}y_i=\beta\}\supseteq T^c$ and $f=m^2-m$.

**List of large pieces.** After quotienting out $|T|+m$ scalings, the lower-order solutions have dimension at most $m^2-|T|-m$. The parameter $[y:\beta]$ has dimension $m-|J|$. For indices in $T^c$, we can normalize $x_i$. For those in $T\setminus J$, it is determined, and for those in $T\cap J$, it is free but subject to $c_i y=0$. If the intersection is nonempty, at least one of these conditions is nontrivial. For proper support labels, the triangular families and the unique full-support direction family for $m\ge4$, substitute $C=D_T,D=I,\beta=1$. Then $c_i y=1/\lambda_{in}\ne0$ for $i\in T\cap J$, so the equation really lowers the dimension. For the dense family of order three, use §1.3. Thus only $J=T^c$ can give dimension $f$. In this case, each lower-order component, together with the corresponding open parameter set, gives an irreducible large piece with closure $\mathcal F_{T,\alpha}$. The index $\alpha$ is needed only when $m=3,T=[m]$, in which case it takes seven values. If $y=0$, then $x=0$, leaving only $W_m$, of dimension $f-m$.

**Connecting the pieces one row at a time.** Take $S=T\cup\{i\}$ with $i\notin T$. On any lower-order component of the stratum labeled by $S$, choose a general $(C',D)$ and replace $c_i'$ by zero to obtain $C$. Take $\beta=1$ and arrange that $J=T^c$. Determine $x_T$ from (4) and choose the remaining $x_k$ arbitrarily but nonzero. We may simultaneously impose the conditions
$$
D\text{ invertible},\qquad c'_iy\ne0,\qquad N_i(D)D^{-1}y\ne0 .
$$
For a component containing $(D_S,I)$, verify these conditions at that point, noting that since $m\ge3$, we can choose $y$ with at least two nonzero coordinates. The dense family of order three can arise only when $S=[3]$. In this case, only $y_i$ is fixed at a nonzero value, and the remaining coordinates are general, so the same conclusion holds. The resulting point $p$ belongs both to the large piece labeled by $T$ and to the chosen large piece labeled by $S$. Indeed, replace row $i$ by $\varepsilon c_i'$, keep $x_i$ fixed, solve (4) for $y_i$, and adjust $x_T$ accordingly. As $\varepsilon\to0$, we recover $p$.

We check that $p$ is smooth. Write the matrix of relations in (1) as $\begin{pmatrix}\Pi&q\\r^T&s\end{pmatrix}$. The conditions from the first $m$ rows imply that $q$ is supported on $T^c$. The last-column condition gives $q^T(C-\operatorname{diag}(\lambda_{in}x_i))=0$, whence $q=0$. The matrix $\Pi$ satisfies (1) for the lower-order pair $(C,D)$. It vanishes in the rows indexed by $S^c$ because the corresponding $N_k(D)$ are generically invertible. Setting row $i$ of $\Pi$ to zero as well gives a matrix satisfying (1) for $(C',D)$, which must vanish by generic smoothness in the lower order. Only row $i$, denoted by $\pi^T$, remains, with $N_i(D)\pi=0$. The conditions from the first $m$ columns and the condition from the last row give $r=-x_i\pi$ and $Dr+sy=0$, respectively. Hence $x_i\pi=sD^{-1}y$, and the open conditions imply $s=0,\pi=0$. The full Jacobian has full rank, so the two large pieces lie on the same irreducible component, and this point lies on no other component. Every large piece has such a neighboring piece. Deleting rows one at a time down to the empty set connects all of them.

**Ruling out components that meet only small pieces.** If a component $Z$ meets $\mathcal F$, then $\delta=\dim Z\ge n(n-2)=f+m-1>f$. Write $a_n=[u:\alpha]$. Away from $\mathcal F$, record $[u]\in\mathbb P^{m-1}$ and take the closure of the graph. The inverse image of $\mathcal F$ is nonempty and is cut out locally by the vanishing of one chosen coordinate of $u$, the remaining coordinates being determined by their ratios. It has dimension $\delta-1$. The diagonal equation $uy=0$ still imposes $[u]y=0$ in the limit, so
$$
\delta-1\le\max\{\dim(Z\cap\mathcal F)+m-2,\ f-m+m-1\}.
$$
Thus $Z$ contains an entire large piece. The smooth intersection points from the preceding step ensure that it can only be the component $W^0$. This component contains $(I,I)$ and has dimension $n(n-2)$. Repeat the argument for every row and every column. Since all the resulting components pass through $(I,I)$, uniqueness shows that they are the same component.

## 4 The codimension required of an additional component

Suppose there is another component. After restoring the scales, denote it by $Z$, with $\dim Z\ge n^2$. Throughout what follows, we work at general points of irreducible families and take closures of projections. Set
$$
U_i=\ker_{\rm left}N_i(B),\quad V_j=\ker K_j(A),\quad
u_i=\dim U_i,\quad v_j=\dim V_j,\quad h=\min\{u_i,v_j\}\ge1 .
$$
For fixed general $A$, the columns $b_j$ are independently general in their respective spaces $V_j$. Indeed, over a dense open subset of the projection, adjoining all possible kernel vectors gives an irreducible family containing the component. The same holds on the other side. Consequently,
$$
\operatorname{codim}Z_B\le\sum_i u_i . \tag{5}
$$
The single-column cone $Z_j$ does not contain $e_j$ because the projection in the direction space is a closed map and §3 has ruled out this direction. Thus $Z_j$ is not dense, and $H_{ij}$ is injective on $V_j$. In fact, $V_j$ contains no coordinate vector $e_l$. If $l\ne j$ and $K_j e_l=0$, then $Ae_l$ is parallel to $e_l$, so $K_l e_l=0$, a contradiction.

We use the following selection fact. Suppose that each of $N$ linear subspaces has dimension at least $\rho$ and that independently chosen general vectors, one from each subspace, have rank $\rho<N$. Then all the subspaces coincide and have dimension $\rho$. Set aside one index and choose $\rho$ linearly independent vectors from the remaining subspaces. The omitted subspace must equal their span. If two subspaces were distinct, we could first choose a vector in one but outside the other and then complete the selection to full rank, a contradiction.

Let $s=\min_i(u_i+v_i)$. Then $s\le n-1$. Indeed, put $v=\min v_j$. By the same selection argument, $N_i$ has rank at least $v$, so $s\le n$. If $s=n$, then at an index with $v_i=v$ the rank is exactly $v$, forcing all the spaces $H_{ij}V_j$ to coincide. It follows that $v_j=v$ for every index, and the same coincidence occurs in every row. But the common subspace for row $i$ has zero coordinate $i$ because of the diagonal projection, whereas the off-diagonal transformations preserve that coordinate. Hence $V_j\subseteq\langle e_j\rangle$, a contradiction.

### 4.1 Deleting a column and taking limits in a fiber

Relabel any chosen index as $n$ and put $a=u_n,b=v_n$. After deleting the last column, write $C=\binom Gw$, where $G$ is of order $m$. Set
$$
M_i=N_i(G),\ W_i=\ker M_i,\ D_i=\dim W_i\quad(i\le m),\qquad
d_i=\dim\ker N_i(C)\quad(i\le n),\quad z=d_n,\quad r=m-z.
$$
The matrix $G$ has no zero columns, since otherwise the original column would lie along $e_n$. We have $d_i\ge u_i-1$ and $d_i\le u_i$. The difference $D_i-d_i$ is either zero or one. We call the index ordinary in the former case, which is equivalent to $wW_i=0$, and exceptional in the latter. Put
$$
\theta=\operatorname{codim}Z_G-\sum_{i\le m}D_i,\quad
\ell=\sum_{i\le m}(D_i-d_i),\quad
\phi=\dim Z_C-\dim Z_G,\quad e=r-\phi.
$$
Then
$$
\theta,\ell,e\ge0,\qquad
\theta+\ell+e=\operatorname{codim}Z_C-\sum_{i\le n}d_i\le b. \tag{6}
$$
Nonnegativity follows from (3) and the appended-row estimate. In projecting $(A,B)$ to $(A,C)$ we retain $A$. The missing column lies in $V_n$, so the general fiber has dimension at most $b$, and for fixed $C$ each row has at most $1+d_i$ degrees of freedom. This gives the inequality on the right.

Let $W_*=\sum_{i\text{ ordinary}}W_i$. There exists a set $K\subseteq[m]$ such that, writing $T=[m]\setminus K$ and $p=\dim\operatorname{pr}_K W_*$, we have
$$
 |K|\le r,\qquad p\le |K|-\phi\le e,\qquad |T|\le z+e-p . \tag{7}
$$
If $|K|=r$, then
$$
G_{TT}\text{ diagonal},\qquad
(\rho^T G)_T=0,\quad \rho_l=1/\lambda_{nl}. \tag{8}
$$

To prove this, fix a general $G$. If $\phi=0$, take $K=\varnothing$ (we have $r\ge1$ because the transformations defining $N_n(C)$ are invertible and $C\ne0$). Otherwise, on a component of maximal dimension of the fiber, choose $\phi$ algebraically independent coordinates $w_I$. The image contains an open set, so we may follow a general line $w_I=\tau c$ as $\tau\to\infty$ and pass to a subsequence along which every coordinate converges in $\mathbb P^1$. Let $K\supseteq I$ be the set of divergent coordinates. Dividing the rows of the principal $K$-block of $G-\operatorname{diag}(\lambda_{nj}w_j)$ by their respective $w_j$ gives a matrix tending to an invertible diagonal matrix, so $|K|\le r$. If $x\in W_*$ and $x_{K\setminus I}=0$, then $wx=0$ gives $cx_I=0$. For each candidate $K$, the vectors $x_I$ in question form a fixed subspace determined in advance. We can choose $c$ to avoid simultaneously the annihilators of all the nonzero such subspaces. Thus for any $K$ that occurs, we must have $x_I=0$. This proves (7). When $|K|=r$, replace the last row by $\rho^TG$ and eliminate the principal $K$-block. The remaining block vanishes identically. The inverse of the principal block tends to zero, so taking limits gives (8). There are finitely many candidates, so we may take the same $K$ to occur for a dense set of $G$. The required rank bounds and identities therefore hold at a general point.

### 4.2 Ruling out $h=1$, including the case $n=4$

Apply the flip and relabel so that $b=1$. Then $\theta+\ell+e\le1$. Nondominance of every column projection also gives $\operatorname{codim}Z_C\ge m$.

**The case $\theta=0$.** First consider the lower-order triangular families. Here $m=3$, generically $D_i=1$, and the three $W_i$ span the whole space, as can be checked at $G=I$. If $\ell=0$, then necessarily $w=0$, so $e=m$. If $\ell=1$, then $e=0$. The weighted column sums are generically nonzero, so the appended-row estimate forces $z=0$. Thus $\phi=m$, and a general $w$ annihilates none of the $W_i$, a contradiction.

For the other equality families, §2 shows that every column projection of $G$ is dominant. Since $(G_{*j},w_j)$ satisfies a nontrivial polynomial relation, for general $G$ there are only finitely many choices of $w_j$. Hence $\phi=0$ and $1\le r=e\le1$. When $m\ge4$, the condition that $N_n(C)$ have rank one has codimension $m(m-1)$, whereas (6) gives the upper bound $1+m+(m-1)=2m$, a contradiction. The case $m=3$ requires a separate argument. The rank-one condition implies that the matrix obtained by stacking $G-\operatorname{diag}(\lambda_{nj}w_j)$ above $\rho^TG$ has rank one. The six off-diagonal entries of the dense family of order three vary freely, so they cannot satisfy $G_{12}G_{23}G_{31}=G_{13}G_{21}G_{32}$ identically. For a proper row label, use $G=I+\nu e_j^T$ from §2, taking only one $\nu_i\ne0$ and choosing $k\notin\{i,j\}$. The minor of row $i$ and the weighted-sum row in columns $j,k$ is $\nu_i\rho_k\ne0$, which is again impossible.

**The case $\theta=1$.** Now $\ell=e=p=0$ and $|K|=r,\ |T|=z$, so (8) holds and $W_i\subseteq\mathbb C^T$. Write $R=G_{KT}$ and $d'_j=G_{jj}=-\rho_j^{-1}\sum_{l\in K}\rho_l R_{lj}$. The matrix $R$ has no zero columns. If $z>0$, every $W_i$ must satisfy $Rx=0$, so $D_i\le z-1$. For $i\in K$, we have the stronger bound
$$
E_i=\{j\in T:\lambda_{ij}R_{ij}=d'_j\},\qquad
D_i\le |E_i|-\mathbf1_{E_i\ne\varnothing}.
$$
Equation (8) first gives $z^2$ independent conditions. Now consider, column by column in $R$, the equations defining membership in the sets $E_i$. Their coefficient matrix is the sum of an invertible diagonal matrix and a rank-one matrix. Since all the $\rho_l$ are nonzero, every proper subset of the rows is linearly independent (consider a column indexed by an omitted row). Only when all the rows are taken can one condition be lost. Let $b_0$ be the number of columns in which one condition is lost, and let $t_0$ be the number of nonempty $E_i$. Then
$$
1=\theta\ge z^2+\sum_{i\in K}|E_i|-b_0-z(z-1)-\sum_{i\in K}|E_i|+t_0=z+t_0-b_0.
$$
If $b_0=0$, then $z\le1$. If $b_0>0$, then $t_0=|K|,\ b_0\le z$, so necessarily $|K|=1$. In this case every $d'_j\ne0$, and for $i\in T$ the space $W_i$ can be supported only at $i$. Since it is also annihilated by $R$, we have $D_i=0$. We may therefore omit the deduction of $z(z-1)$ in the preceding bound, giving $z\le1$. In summary, $z=0$ or $1$, and in either case all $D_i=0$. Thus $\operatorname{codim}Z_C=1+z\le2<m$, a contradiction.

Consequently, $h\ge2$. Since $2h\le s\le n-1$, the proof in order four is complete. Henceforth $m\ge4$. If $\theta=0$ upon deleting any column, then $1\le u_i-1\le d_i\le D_i\le1$, so $w$ annihilates every $W_i$. The lower-order equality family contains $G=I$, and the kernels generically span the whole space. Hence $w=0$, and generic invertibility of $G$ gives $z=0$, contradicting $z\ge h-1$. Thus
$$
\theta\ge1,\qquad p\le e\le b-1-\ell . \tag{9}
$$

## 5 The case of a common small subspace

There is no $T\subsetneq[n]$ such that $t=|T|\ge c$, $u_i=c$ for $i\in T$, and $V_j=L$ for $j\in T$, with $g=\dim L<t$ and with all coordinates of $L$ indexed by $T$ equal to zero.

Suppose otherwise. Put $J=T^c,\ j_0=|J|$ and let $S\subseteq J$ be the actual support of $L$. Then $d=|S|\ge g+1\ge3$ because $L$ contains no coordinate axis. Ordering the indices as $J,T$, write
$$
B=\begin{pmatrix}Q&Y\\ M&0\end{pmatrix}.
$$
The columns of $Y$ are independently chosen general vectors in $L$ and hence span $L$. This also shows that when we fix a general $B$ and vary $A$, the space $L$ is still determined by $Y$. Write $\delta_i=\dim\ker N_i(Q)$ for $i\in J$. By (3), the codimension of $Q$ is at least $\sum\delta_i$, even if $Q$ has zero columns.

For $i\in S$, substitute $a_i=(x,\zeta)$ into the equations pairing this row with $T$. Since for fixed general $A$ each column can range over all of $L$, we have $xy=\lambda_{il}\zeta_l y_i$ for every $l\in T,y\in L$. Thus $\lambda_{il}\zeta_l$ is independent of $l$. By the full row fiber over a fixed general $B$, this holds throughout $U_i$. For fixed $\zeta$, the solution space of $x N_i(Q)=-\zeta M$ has dimension at most $\delta_i$. Hence
$$
u_i\le\delta_i+1\ (i\in S),\qquad u_i\le\delta_i+t\ (i\in J\setminus S).
$$

For $i\in T$, put $\rho_{il}=1/\lambda_{il}$ ($l\in J$). If $\rho_i^T L\ne0$, set $\epsilon_i=1$, and otherwise set it to zero. For fixed $Q,L,Y$, row $i$ of $M$, denoted by $\zeta$, depends on at most $j_0+t-c-\epsilon_i$ parameters. Only the case $t=c,\epsilon_i=1$ requires proof. From $N_i(B)$, extract the rows indexed by $J$ and row $i$, and use a weighted row operation to eliminate $\zeta$ from the last row. This gives
$$
\operatorname{rank}\begin{pmatrix}
 Q-\operatorname{diag}(\lambda_{il}\zeta_l)&Y\\
 \rho_i^TQ&\rho_i^TY
\end{pmatrix}\le n-c=j_0.
$$
Take the first $j_0$ columns and one column of the last block whose final entry is nonzero. The resulting minor has a nonzero highest-degree term proportional to $\prod_l\zeta_l$.

If $\epsilon_i=0$ for at least one index, put $\eta=1$. Otherwise put $\eta=0$. Choosing $L$ requires at most $g(d-g)-g\eta$ dimensions because a single nonzero linear functional already constrains $L$ to lie in a hyperplane of its support space. Choosing $Y$ then requires $gt$ dimensions. Substituting the upper bounds for $Q,L,Y,M$ into (5) gives
$$
0\ge\operatorname{codim}Z_B-\sum u_i
\ge(d-g)(t-g-1)-g+g\eta+\sum_{i\in T}\epsilon_i\ge0.
$$
If all the indicators are one, the final terms together contribute at least $t-g>0$. Thus all $\epsilon_i=0$, and equality must hold in every upper bound. In particular, $t=c$, and $M$ must have the full $tj_0$ free parameters. But for any $i\in S$, we have $\delta_i=u_i-1\ge1$, and the image of $U_i$ under projection onto $\zeta$ is precisely a line. Consequently,
$$
(1/\lambda_{il})_{l\in T}M\in\operatorname{Row}N_i(Q).
$$
As $M$ varies freely, the left-hand side ranges over the entire ambient space of row vectors, whereas the right-hand side has codimension at least one, a contradiction. Here we have not identified row sums formed with different weights.

## 6 The kernels on both sides must have equal dimension

Among the indices attaining $s$, choose one with the smallest $v$ and label it $n$. Let $c$ be the maximum of $u_i$ over the ordinary rows, and choose $i$ attaining it. Ordinary rows exist because $\ell\le b-1<m$. By (7) and (9),
$$
|T|\le s-1-\ell-p,\qquad
\kappa=\dim\ker N_i(B)[*,T]=\dim(W_i\cap\mathbb C^T)\ge c-1-p .
$$
Here $wW_i=0$, and $\dim\operatorname{pr}_K W_i\le p$. By rank–nullity, imposing zero coordinates on $K$ within $W_i$ costs at most $p$ dimensions. Every ordinary $j\in T$ satisfies $\dim H_{ij}V_j=v_j\ge s-c$.

If $\ell>0$ and $c\ge b$, then $\kappa\ge\ell$, whereas the rank is at most $s-c-\ell<s-c$. From $T$, first choose one exceptional index if there is one, and then choose the ordinary indices successively. By the dimension bound, each ordinary index can increase the rank by one. Thus $\kappa$ is either zero or at most $\ell-1$, a contradiction.

If $\ell=0$ and $c\ge p+2$, then $\kappa\ge1$, and the rank is at most $g=s-c$. Every subspace has dimension at least $g$, so the rank is exactly $g<|T|$. By the selection fact, all the $H_{ij}V_j$ coincide with a single subspace of dimension $g$. Hence every $j\in T$ satisfies $v_j=g,u_j=c$. Repeating the argument for each $i\in T$ gives $H_{ij}V_j=L_i$ for all $i,j\in T$. The diagonal projection forces coordinate $i$ of $L_i$ to vanish. Thus when $j\ne i$, that coordinate of $V_j$ vanishes and $V_j=L_i$. Since $g\ge h\ge2$, we have $|T|\ge3$. Any two indices can be compared using a third, so all the $V_j$ coincide and vanish on $T$. By the choice of $n$, we have $g\ge b\ge p+1$, and therefore $|T|=g+\kappa\ge g+c-1-p\ge c$. This is precisely the case excluded by §5.

Thus every ordinary index satisfies $u_i\le b$, with strict inequality if there are exceptional indices. If there are none, we have the stronger bound $u_i\le p+1$. Among the indices attaining $s$, denote the minimum of $v$ by $b_*$ and the minimum of $u$ by $a_*$, attained at $n,n'$, respectively. Apply the flipped argument at the second index. The sum of the numbers of exceptional indices on the two sides is at most $a_*+b_*-2\le s-2\le n-3$. Hence some $i\ne n,n'$ is ordinary on both sides and satisfies
$$
 s\le u_i+v_i\le b_*+a_*\le s.
$$
It follows that neither side has exceptional indices, and every index attaining $s$ has $(u,v)=(a_*,b_*)$. But the chosen $i$ also satisfies $(u_i,v_i)=(b_*,a_*)$, so the two minima are equal. Equality holds for the remaining indices as well. We may now repeat the argument with any choice of index. Combining (6), (7), and (9) gives
$$
u_i=v_i=h,\quad m\ge2h,\quad \ell=0,\quad p=e=h-1,\quad
\theta=1,\quad k:=|K|=r,\quad |T|=z\in\{h-1,h\}. \tag{10}
$$

## 7 When the weights make the change of variables singular, the other equations recover exactly the missing conditions

Continue to use (8), and write $R=G_{KT}$, $d'_j=-\rho_j^{-1}\sum_{l\in K}\rho_l R_{lj}$, and $G_{TT}=\operatorname{diag}d'$. For $j\in T$ and general $A$, the projection of $V_j$ onto $K$ is injective. Indeed, (8) gives linear identities on the column. If the $K$ coordinates vanish, then all the $T$ coordinates vanish as well, leaving only the direction $e_n$, which has already been excluded. Each projected subspace has dimension $h$, the columns can be chosen independently, and $z\le h$, so $R$ has full column rank. Consequently, the projection of $W_i$ onto $K$ is injective (consider just the $K,T$-block of $M_i$). Moreover, $D_i\ge h-1=p$, and all the projections lie in a common subspace of dimension $p$. Hence
$$
D_i=p,\qquad\operatorname{pr}_K W_i=L_0,\qquad
\operatorname{codim} Z_G=m(h-1)+1. \tag{11}
$$

The space $L_0$ has full coordinate support. For $j\in K$, §4.1 shows that for a dense set of $G$, the coordinate $w_j$ is unbounded. Thus $G_{*j}$ is not dominant, since otherwise there would generically be only finitely many choices of $w_j$, as in §4.2. If $L_0$ lacked coordinate $j$, deleting column $j$ of $G$ would leave all the right kernel dimensions equal to $D_i>0$. By the strict inequality in (3) for proper support labels, the retained columns have codimension at least $1+\sum_iD_i$. The deleted column itself costs at least one further dimension, contradicting (11).

Choose $l\in L_0$ with full support and normalize one coordinate to one. Each $W_i$ contains a unique vector $(l,x_i)$. Put $Y=G_{KK}l$. Taking the rows indexed by $K$ and $T$ in $M_i(l,x_i)^T=0$ gives
$$
 G_{ij}=\frac{Y_j+(Rx_i)_j}{\lambda_{ij}l_j}\quad(j\in K),\qquad
 G_{TK}l=0,\qquad (d'_j-\lambda_{ij}G_{ij})x_{ij}=0\quad(j\in T). \tag{12}
$$
The middle identity follows by taking coordinate $i$ for each $i\in T$ and using $\lambda_{ii}=1$. At this point, all the rows can be recovered.

For $i\in K$, let $E_i=\{j\in T:\lambda_{ij}R_{ij}=d'_j\}$. As in §4.2, at most one condition can be lost in each column. Let $b_0$ be the number of columns in which a condition is actually lost. In every such column, all the equations must be present, and $d'_j\ne0$, since otherwise $R$ would have a zero column. For $i\in T\setminus\{j\}$, equation (12) then forces $x_{ij}=0$. We therefore obtain the following table.

| Data | Upper bound on the number of free parameters |
|---|---:|
| $R$, including the already determined $d'$ | $kz-\sum_{i\in K}\vert E_i\vert +b_0$ |
| $x_i$，$i\in K$ | $\sum_{i\in K}\vert E_i\vert $ |
| $x_i$，$i\in T$ | $z^2-b_0(z-1)$ |
| $l$ | $k-1$ |
| $Y$ | $k-1$ |

The last row of the table also saves one parameter. Choose any $i\in T$ and substitute the reconstruction formula into $G_{iK}l=0$ to obtain $\sum_{j\in K}(Y_j+(Rx_i)_j)/\lambda_{ij}=0$. This is indeed a nontrivial linear condition on $Y$, which has yet to be chosen.

Since these data determine $G$, the resulting lower bound on its codimension exceeds the codimension in (11) by at least
$$
 (m-2)k-m(h-1)+1+b_0(z-2).
$$
When $z\ge2$, since $k\ge m-h$, this lower bound is at least $(m-1)(m-2h)+1>0$. When $z=1$, we have $h=2,k=m-1,b_0\le1$, and the lower bound is at least $m^2-4m+2\ge2$. Both cases give contradictions. Thus there are no additional components, and the induction is complete. The smooth points of §3 and generic full rank on the proper support strata give generic reducedness, which also follows directly from the direction space theorem. $\square$

## 8 What the exception in order three depends on

Fix a total order and let $A$ be a general upper triangular matrix with respect to that order. Back substitution uniquely determines the direction of each column of $B$. Restoring all the scales gives $n(n+1)/2+n$ parameters. The difference from $n^2$ is
$$
 n^2-\big(n(n+1)/2+n\big)=n(n-3)/2.
$$
The difference is exactly zero in order three and already two in order four. This dimension formula explains why each of the six total orders can give a separate component in order three. Sections §§3–7 additionally prove that no other families fill the gap in higher orders. Both arguments are essential. To see from the form of the original coefficients alone what is special about them, the key is that $H_{ii}$ erases its own coordinate, whereas $H_{ij}$ shears only along axis $j$ and preserves coordinate $i$. The shear parameters need not be equal.

## 9 The complete list in orders one and two

The preceding expected-dimension count does not apply in order two. Let
$$
A=\begin{pmatrix}x&a\\b&y\end{pmatrix},\qquad B=\begin{pmatrix}u&c\\d&v\end{pmatrix}.
$$
The four equations are $ad=bc=0$, $xc+av=\lambda_{12}ac$, and $bu+yd=\lambda_{21}bd$. There are exactly four irreducible components.

| Equations | Dimension |
|---|---:|
| $a=c=0,\ bu+yd=\lambda_{21}bd$ | 5 |
| $b=d=0,\ xc+av=\lambda_{12}ac$ | 5 |
| $A=0$ | 4 |
| $B=0$ | 4 |

The remaining quadratic forms in the first two cases both have rank four and are therefore irreducible. The equations $ad=bc=0$ give four ways to select entries that vanish. Apart from the first two cases, if $a=b=0$ and $c,d$ are both nonzero, then $x=y=0$. Otherwise, the point already belongs to one of the first two components. The case $c=d=0$ is analogous. None of the four components contains another. Only the first two families remain in the direction space, and both are one-dimensional. What distinguishes order two is that the dimension already exceeds the expected dimension. In order three, the dimension is exactly as expected, but the full-support locus is still reducible. Only from order four onward does the full-support locus form a single component. In order one, the equation is an identity, the affine solution set is a single two-dimensional plane, and the direction space is a point.
