# Attainable ranks of entrywise nonzero solution pairs

[Contents](../README.md) · D031 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/rank-pairs.md)

We consider only the ordinary coincidence equation, with the proportionality factor fixed at one. Entrywise nonzero means that every entry, including every diagonal entry, is nonzero. The entries need not be positive.

## 1 Main theorems

Let $F=\mathbb R$ or $\mathbb C$ and write

$$
\mathcal R_n(F)=
\{(\operatorname{rank}A,\operatorname{rank}B):
 A,B\in M_n(F),\ a_{ij}b_{ij}\ne0\ (\forall i,j),\ AB=A\circ B\}.
$$

**Theorem 1 (Complete classification of rank pairs).**

$$
\boxed{
\mathcal R_n(F)=
\begin{cases}
\{(1,1)\},&n=1,\\
\varnothing,&n=2,\\
\{(2,3),(3,2),(3,3)\},&n=3,\\
\{2,\ldots,n\}^2,&n\ge4.
\end{cases}}
$$

**Theorem 2 (Simultaneous realization).** For every admissible $(r,s)$, a single pair of real matrices can simultaneously satisfy

$$
\begin{gathered}
\operatorname{rank}(AB)=\operatorname{rank}(A\circ B)=\min(r,s),\\
R(A)=\{BD:D\text{ diagonal}\},\qquad
L(B)=\{DA:D\text{ diagonal}\}.
\end{gathered}
$$

Here $R(A)=\{X:AX=A\circ X\}$ and $L(B)=\{Y:YB=Y\circ B\}$. The diagonal entries may vanish. In other words, for fixed $A$, each column of a partner has only one possible direction, and for fixed $B$, each row of a partner likewise has only one possible direction. Theorem 2 strengthens the existence assertion. It does not assert that every given solution pair has these properties.

**Immediate corollary.** For every $n\ge3$, the minimum rank of an entrywise nonzero matrix $A$ admitting an invertible right partner is

$$
\boxed{r_{\min}(n)=2.}
$$

The answer remains unchanged if the partner is required to be entrywise nonzero. It remains unchanged even if the right partner is required to be unique up to column scaling. Moreover, in the notation of [Paper 26](partners.md), for every order at least four and any prescribed $2\le r,s\le n$, one can achieve

$$
\operatorname{rank}A=r,\qquad r(A)=s,\qquad d(A)=n
$$

with an entrywise nonzero right partner. This result shows that the one-dimensionality of the column kernels and the maximum rank attainable by assembling columns from them can be controlled independently.

### An example that can be checked by direct multiplication

$$
A=\begin{pmatrix}6&1&-4\\10&7&4\\5&1&-3\end{pmatrix},\qquad
B=\begin{pmatrix}4&2&4\\20&-30&-20\\5&-5&5\end{pmatrix}.
$$

$$
AB=A\circ B=\begin{pmatrix}24&2&-16\\200&-210&-80\\25&-5&-15\end{pmatrix}.
$$

We have $\det A=0$, the leading principal minor of order two is $32$, and $\det B=-1200$. Thus an entrywise nonzero example with one matrix of rank two already exists in order three.

## A short proof An explicit solution at the rank-two threshold

Readers interested only in existence over the complex numbers may begin with this section. The longer proof below extends the existence result to the real numbers and allows both ranks to be prescribed simultaneously.

**An exact criterion for difference matrices.** Take $n\ge2$, with $x_1,\ldots,x_n$ pairwise distinct, $y_1,\ldots,y_n$ pairwise distinct, and the two sets disjoint. Write

$$
A_{ij}=x_i-y_j,\quad C_{ij}=\frac1{x_i-y_j},\quad
B=\left(I-\frac{\mathbf1\mathbf1^T}{n-1}\right)C,
$$

$$
X(z)=\prod_i(z-x_i),\quad Y(z)=\prod_j(z-y_j),\qquad
w_i=x_i+(n-1)y_i-\sum_k y_k.
$$

The following three conditions are equivalent.

1. For each column position of $A$, there is a partner whose column in that position is nonzero.
2. $AB=A\circ B$。
3. $Y(x_i)=w_iX'(x_i)$ holds for every $i$.

Whenever these conditions hold, $B$ is necessarily invertible, and $R(A)$ consists precisely of the column scalings of $B$. We do not yet assert that $B$ is entrywise nonzero.

**Proof.** Fix $j$. The $j$th column $b$ of a right partner must satisfy

$$
(x_i-y_j)b_i=x_i\sum_k b_k-\sum_k y_k b_k.
$$

It follows that $b=s\mathbf1+tC_{\cdot j}$, where $s=\sum b_k$. For a nonzero solution, $t$ cannot vanish, since otherwise $s=ns$. After normalizing $t=1$, we must have $s=-\sum_i C_{ij}/(n-1)$, which gives the matrix $B$ above. The remaining equality of constant terms reduces to

$$
1+\sum_i\frac{w_i}{y_j-x_i}=0.
$$

For this to hold for every $j$ is equivalent to the following identity between two monic polynomials of degree $n$.

$$
Y(z)=X(z)+\sum_i w_i\,\frac{X(z)}{z-x_i}.
$$

Evaluating at $z=x_i$ gives the third condition. Conversely, the difference between the two sides has degree at most $n-1$ and vanishes at every $x_i$, so it vanishes identically. The Cauchy matrix $C$ is invertible because, upon bringing a linear combination of its columns to a common denominator, the numerator has degree at most $n-1$ and must vanish identically if it vanishes at every $x_i$. The left multiplier acts by $-1/(n-1)$ on the constant direction and as the identity on the subspace of vectors whose coordinates sum to zero. Hence $B$ is invertible.

**An equivalent spectral interpretation.** Let $D_x=\operatorname{diag}(x)$, $D_y=\operatorname{diag}(y)$, and $G=I-\mathbf1\mathbf1^T/(n-1)$. Since $A\circ B=D_x B-BD_y$, the partner equation takes the form

$$
(D_x-A)B=BD_y,\qquad
G^{-1}(D_x-A)G=D_x-\mathbf1 w^T.
$$

The second identity follows directly from $G^{-1}=I-\mathbf1\mathbf1^T$. Thus $B=GC$ is obtained by applying a fixed transformation to an eigenvector matrix of a rank-one perturbation of a diagonal matrix. Unlike in a general spectrum assignment problem, the perturbation vector $w$ is already determined by $x,y$ and cannot be chosen freely.

**A complex construction in every order.** Take $n\ge3$. Let $x_i$ range over all $n$th roots of unity and set $y_i=q x_i$, where

$$
\boxed{ q^n+n(n-1)q+(n-1)=0,\qquad -1<q<0.}
$$

The opposite signs at the endpoints guarantee the existence of a root. We then have $X(z)=z^n-1,\ Y(z)=z^n-q^n$, and the conditions above all reduce to $1-q^n=n(1+(n-1)q)$, which holds by construction. The matrix $A$ has rank two. If $B_{ij}=0$, then using $\sum_i C_{ij}=n y_j^{n-1}/(1-y_j^n)$ gives

$$
n y_j^{n-1}x_i=(n-1)+y_j^n=-n(n-1)q.
$$

Taking absolute values yields $|q|^{n-2}=n-1$, a contradiction. Thus the partner is also entrywise nonzero. This directly settles the first question in the original manuscript.

**A real example of order four.** In the same formula, take $t=\sqrt{1732/7}$ and

$$
x=(t,1,-1,-t),\qquad y=(-t/2,-24,24,t/2).
$$

Direct substitution verifies the polynomial identity above. The matrix $B$ is entrywise nonzero, and $\det B=-362678428/6495054395625$. This gives a real example requiring no limiting argument.

## 2 Small orders and necessary conditions

### 2.1 Exclusion of rank one

Suppose that $A=uv^T$ is entrywise nonzero. By $v^Tb_j=v_jb_{ij}$, every column $b_j$ is a constant vector, so $B$ has rank at most one. For $n>1$ this rules out an invertible right partner. If $B$ is also entrywise nonzero, cancelling the constant in each column gives $v_j=\sum_k v_k$ for every $j$. Thus all $v_j$ are equal, and $(n-1)v_1=0$, a contradiction when $n>1$. Since

$$
(A,B)\longmapsto(B^T,A^T)
$$

preserves the coincidence relation, this also rules out rank one for $B$. The argument in order two is even more direct, as the $(1,1)$ entry forces $a_{12}b_{21}=0$. The case of order one is immediate.

### 2.2 A determinant identity in order three

Scaling the rows of $A$ by left multiplication by an invertible diagonal matrix and scaling the columns of $B$ by right multiplication by an invertible diagonal matrix both preserve the coincidence relation, the ranks, and the properties in Theorem 2. Normalize $A_{12},A_{23},A_{31}$ to one and write

$$
A=\begin{pmatrix}x&1&a\\b&y&1\\1&c&z\end{pmatrix},\qquad abc\ne0.
$$

Since $M_j=A-\operatorname{diag}(Ae_j)$ is singular, we have
$$
ay+bz=abc+ab+b+1,\quad
bz+cx=abc+bc+c+1,\quad
cx+ay=abc+ca+a+1.
$$

This is a nonsingular linear system in $ay,bz,cx$. Write

$$
u=\frac{bc-b+c+1}{2},\quad v=\frac{ca-c+a+1}{2},\quad
w=\frac{ab-a+b+1}{2}.
$$

Then $x=(a+1)u/c,\ y=(b+1)v/a,\ z=(c+1)w/b$. Each $M_j$ has rank exactly two, since any principal minor of order two involving index $j$ is $-a_{ij}a_{ji}\ne0$. Direct substitution verifies that representatives of the respective column kernels are given by the columns of

$$
B=\begin{pmatrix}
(a-1)u&c&-ac\\
-ab&(b-1)v&a\\
b&-bc&(c-1)w
\end{pmatrix}.
$$

Entrywise nonvanishing ensures that $a,b,c$ all avoid the values $\pm1$. Expanding the two determinants of order three gives

$$
\boxed{
\frac{\det B}{(a-1)(b-1)(c-1)}
-\frac{abc\det A}{(a+1)(b+1)(c+1)}=abc.}
$$

To facilitate verification, let $p_\pm=(a\pm1)(b\pm1)(c\pm1)$. Then

$$
\begin{aligned}
abc\det A&=p_+uvw+abc[1+abc-(a+1)u-(b+1)v-(c+1)w],\\
\det B&=p_-uvw+abc[1-abc+(a-1)u+(b-1)v+(c-1)w].
\end{aligned}
$$

Eliminating $uvw$ and substituting the expressions for $u,v,w$ gives the boxed identity above. Hence the two matrices cannot both be singular. The integer example in Section 1 and the pair obtained by transposing and interchanging its matrices realize $(2,3),(3,2)$, respectively. Taking two circulant matrices with first rows $(15,4,8),(5,4,-8)$, respectively, and each subsequent row obtained by a cyclic shift of one position to the right gives $(3,3)$. Their determinants are $2511,157$, respectively. In these examples, all the left and right kernels are exactly one-dimensional by the same argument using principal minors of order two. This completely settles the case of order three.

## 3 Reduction in arbitrary order to equations with multiplicities

Henceforth suppose that $n\ge4$. By transposing and interchanging the matrices, it suffices to realize $(r,k)$ for $2\le r\le k\le n$. Partition the indices into $k$ groups of sizes $m_i\ge1$, with $\sum_i m_i=n$. Let $U$ be the $n\times k$ group indicator matrix, with exactly one entry equal to one in each row, and set

$$
D=U^TU=\operatorname{diag}(m_1,\ldots,m_k),\qquad
A=UaU^T,\quad B=UbU^T.
$$

Here the lowercase letters $a,b$ denote matrices of order $k$. Since $U$ has full column rank,

$$
AB=A\circ B\iff aDb=a\circ b,\qquad
\operatorname{rank}A=\operatorname{rank}a,\quad
\operatorname{rank}B=\operatorname{rank}b.
$$

To obtain the properties of Theorem 2 simultaneously, it suffices to construct entrywise nonzero matrices $a,b$ satisfying

$$
\begin{aligned}
aDb&=a\circ b,\qquad \operatorname{rank}a=r,\quad \det b\ne0,\\
\operatorname{rank}\big(aD-\operatorname{diag}(a_{\cdot j})\big)&=k-1\quad(\forall j),\\
\operatorname{rank}\big(Db-\operatorname{diag}(b_{i\cdot})\big)&=k-1\quad(\forall i).
\end{aligned}\tag{1}
$$

Indeed, when solving for a fixed column of the larger matrix, the left-hand side of the equation is constant within each group, while the coefficients on the right-hand side are identical and nonzero within each group. Hence the unknown column is also constant within each group. Substitution gives precisely the column equation in (1). The same argument applies to a fixed row. Finally, $\operatorname{rank}(AB)=\operatorname{rank}(aDb)=r$.

### 3.1 An explicit solution for two groups

Take $m_1=p=n-2,\ m_2=q=2$. In the interval $0<h<\min(p(q-1),q(p-1))$, choose a real root of

$$
h=pq\left(p-\frac h{q-1}\right)\left(q-\frac h{p-1}\right)
$$

The difference between the two sides has opposite signs at the endpoints. Write $u=p-h/(q-1),\ v=q-h/(p-1)$ and set

$$
a=\begin{pmatrix}1&u\\v&1\end{pmatrix},\qquad
b=\begin{pmatrix}qu&qu\\1-p&u-p\end{pmatrix}.
$$

The coincidence relation follows from $pquv=(p-1)(q-v)=(q-1)(p-u)=h$. We have $0<uv<1$, and if $u=1$, the last two expressions for the common value give $v=1$, a contradiction. Thus $a,b$ are both invertible and entrywise nonzero. Both types of kernel equation admit nonzero solutions and have nonzero off-diagonal entries, so their solution spaces are automatically exactly one-dimensional.

## 4 A rank-two construction for three or more groups

This section establishes (1) in the rank-two case. In Section 5, a diagonal perturbation outside a principal block of order two will suffice to prescribe the rank of the left matrix as any integer in $2,\ldots,k$.

### 4.1 Parameters and small determinants

Suppose that $3\le k\le n$ and write $p=k-1,\ M=n-1$. Take

$$
(m_1,\ldots,m_k)=(n-k+1,1,\ldots,1).
$$

Throughout this section, $\sum_{i\le p}m_i=M$ and $m_p=m_k=1$. First choose $h_1,\ldots,h_{p-1}$ to be pairwise distinct positive real numbers close to one and set

$$
h_p=-\sum_{i<p}m_i h_i,\qquad
\mu=\frac1M\sum_{i\le p}\frac{m_i}{h_i}.
$$

We can arrange that all $h_i$ are distinct and nonzero and that $\mu\ne0,\ \mu\ne1/h_i$. Indeed, as the first $p-1$ terms tend to one, $h_p\to-(M-1)$ and $\mu\to(M-2)/(M-1)\in(0,1)$. This is precisely where we use $n\ge4$.

Fix a sufficiently small $\varepsilon>0$ and set

$$
z_i=\varepsilon h_i,\quad y_i=1-z_i/M\quad(i\le p),
\qquad y_k=0,\qquad T=\sum_{i\le p}m_i y_i=M.
$$

Then $z_i=T-My_i$, all $y_j$ are distinct, and $z_i\ne y_j$. Let $\nu_1=\cdots=\nu_p=1,\ \nu_k=v$. Use $x_1,\ldots,x_p,v$ as the $k$ variables to be adjusted, with $t$ a free small parameter. Define

$$
a_{ij}=
\begin{cases}
(x_i-y_j)\nu_j,&i\le p,\\
(1-t y_j)\nu_j,&i=k.
\end{cases}
\qquad
C_{ij}=
\begin{cases}
1/(x_i-y_j),&i\le p,\\
t/(1-t y_j),&i=k.
\end{cases}
\tag{2}
$$

Take $x_i=z_i,\ v=1,\ t=0$ as the base point. In a neighborhood of this point, $a$ is entrywise nonzero and has rank exactly two. Indeed, all its rows lie in the span of $(\nu_j)$ and $(y_j\nu_j)$, and at the base point the block of order two formed by rows $1,k$ and columns $1,k$ has determinant $-y_1\ne0$.

Write $S=\sum_i m_i\nu_i=M+v$ and $\Delta_j=\operatorname{diag}(a_{\cdot j})$. To ensure that a partner is available in every column, we must solve

$$
G_j=\nu_j^2\det(I-\Delta_j^{-1}aD)=0,\quad 1\le j\le k.
$$

By (2),

$$
(\Delta_j^{-1}aD)_{i\ell}
=\frac{m_\ell\nu_\ell}{\nu_j}
\big[1+(y_j-y_\ell)C_{ij}\big].
$$

Its image therefore lies in the plane spanned by $\mathbf1,C_{\cdot j}$. Set $P_j=\sum_i m_i\nu_i C_{ij}$ and $Q_j=\sum_i m_i\nu_i(y_j-y_i)C_{ij}$. On this plane, the matrix of $\nu_j\Delta_j^{-1}aD$ in the indicated basis is

$$
\begin{pmatrix}S&P_j\\ y_j S-T&Q_j\end{pmatrix}.
$$

Note that $y_k=0$, so varying $v$ does not change $T$. Expansion gives

$$
G_j=\nu_j(\nu_j-S)
-\sum_i m_i\nu_i
  \big[\nu_j y_j+(S-\nu_j)y_i-T\big]C_{ij}.
\tag{3}
$$

Whenever $G_j=0$, the solution space for that column is exactly one-dimensional because $S-\nu_j\ne0$. We may take

$$
b_{\cdot j}=C_{\cdot j}+s_j\mathbf1,\qquad
s_j=-P_j/(S-\nu_j).
\tag{4}
$$

This also explains why the pure Cauchy ansatz in the new manuscript fails. The general rank-two equation also allows a constant to be added to each column, and the equation determines this constant.

### 4.2 The left and right kernels at the base point

At the base point, the first $p$ bracketed expressions in the sum in (3) are all $y_j-z_i$, and in the last term $C_{kj}=0$. Hence $G_j=-M+\sum_{i\le p}m_i=0$. Writing $w=(m_1,\ldots,m_p,0)^T$, we obtain from (4)

$$
b=\left(I-\frac{\mathbf1 w^T}{M}\right)C,\qquad w^Tb=0.
$$

The first $p$ rows of $C$ form a rectangular Cauchy matrix of row rank $p$. If there were a linear dependence among the rows, the numerator of the function $\sum_i c_i/(z_i-y)$ would have degree at most $p-1$ but would have $k$ distinct zeros, forcing $c_i=0$ for every index. The last row of $C$ is zero, and its column space does not contain $\mathbf1$. Thus the projection on the left does not lower the rank of $C$, and $\operatorname{rank}b=p=k-1$.

We must also verify entrywise nonvanishing and the left-kernel condition in (1). Fix $h$ and let $\varepsilon\to0$. For $j\le p$ we have

$$
b_{ij}=-\varepsilon h_i+O(\varepsilon^2)\quad(i\le p),
\qquad b_{kj}=1+O(\varepsilon).
$$

This follows by expanding $1/(z_i-y_j)$ and subtracting the weighted mean over the first $p$ rows. The last column is given exactly by

$$
b_{ik}=\frac{1/h_i-\mu}{\varepsilon}\quad(i\le p),\qquad
b_{kk}=-\frac{\mu}{\varepsilon}.
$$

Every entry is nonzero. For a fixed row $i$, consider the matrix $Db-\operatorname{diag}(b_{i\cdot})$ and its leading principal block of order $p$. If $i\le p$, this block divided by $\varepsilon$ tends to

$$
h_i I_p-g\mathbf1_p^T,\qquad
g=(m_1h_1,\ldots,m_ph_p)^T.
$$

Since $\mathbf1_p^Tg=0$, the determinant is $h_i^p\ne0$. If $i=k$, the principal block itself tends to $-I_p$. Moreover, $aDb=a\circ b$ provides a nonzero vector in each left kernel, so all the left kernels are exactly one-dimensional. The nonzero minors above remain nonzero under sufficiently small perturbations.

### 4.3 A variation preserving all the column equations

We now examine the Jacobian of (3) with respect to $x_1,\ldots,x_p,v$. At the base point,

$$
\begin{aligned}
\partial_{x_i}G_j&=-m_i/(z_i-y_j),\qquad
\partial_tG_j=T-y_j,\\
\partial_v G_j&=
\begin{cases}
-1-\displaystyle\sum_{i\le p}m_i y_i/(z_i-y_j),&j\le p,\\
-M,&j=k.
\end{cases}
\end{aligned}\tag{5}
$$

The first $p$ columns are linearly independent. To check the last column, use the partial fraction decomposition

$$
\frac{\prod_{i\le p}(X-z_i)}{\prod_{j\le k}(X-y_j)}
=\sum_{j\le k}\frac{\ell_j}{X-y_j},\qquad
\ell_j=\frac{\prod_{i\le p}(y_j-z_i)}
                 {\prod_{d\ne j}(y_j-y_d)}.
$$

Evaluating at $X=z_i$ and comparing the coefficients of $X^{-1},X^{-2}$ at infinity gives

$$
C\ell=0,\qquad
\sum_j\ell_j=1,\qquad
\sum_j\ell_j y_j=\sum_j y_j-\sum_{i\le p}z_i,\qquad
\ell_k=\frac{\prod_{i\le p} z_i}{\prod_{i\le p} y_i}=O(\varepsilon^p).
$$

The row vector $\ell^T$ annihilates the first $p$ columns of the Jacobian, whereas

$$
L=\ell^T\partial_v G
=-1+\ell_k\left(1-M+\sum_{i\le p}\frac{m_i y_i}{z_i}\right)
=-1+O(\varepsilon^{p-1})\ne0.
$$

Hence the Jacobian is invertible. Fix such a small $\varepsilon$. By the real implicit function theorem, we can solve uniquely for $x_i(t),v(t)$ near the base point so that all $G_j$ remain zero. Differentiating along the solution curve at $t=0$ and using $\ell^T$ to eliminate $x_i'(0)$ gives

$$
v'(0)=-\frac{T-\sum_j y_j+\sum_{i\le p}z_i}{L}=O(1).
\tag{6}
$$

The estimate is taken as $\varepsilon\to0$, with the order and multiplicities fixed. Boundedness is needed here. The mere existence of the derivative for each fixed $\varepsilon$ does not suffice.

### 4.4 The determinant of the partner does indeed become nonzero

At $t=0$, we have $w^T b=0,\ b\ell=0$ and $\operatorname{rank}b=k-1$. It suffices to prove that

$$
w^T b'(0)\ell\ne0.
$$

Indeed, the classical adjugate $\operatorname{adj}(b)$ is then a nonzero multiple of $\ell w^T$, so the derivative of the determinant is precisely the quantity above multiplied by a nonzero constant.

For all sufficiently small $t$, equation (4) gives

$$
w^Tb_{\cdot j}=-v C_{kj}-(v-\nu_j)s_j.
$$

We have $C_{kj}(0)=0,\ C_{kj}'(0)=1$ and, at the base point, $\sum_j s_j\ell_j=0$. Differentiating column by column and pairing with $\ell$ gives

$$
w^Tb'(0)\ell=-1+v'(0)s_k(0)\ell_k
=-1+O(\varepsilon^{p-1}).
$$

The last step uses $s_k(0)=-\mu/\varepsilon$ and (6). Since $p\ge2$, we can choose $\varepsilon$ sufficiently small at the outset to ensure that this expression is also nonzero. Thus, for sufficiently small $t\ne0$, the matrix $b$ is invertible, while entrywise nonvanishing and the kernel dimensions on both sides are preserved. This establishes (1) for $r=2$.

## 5 Raising the rank of the left matrix to any prescribed value

Fix a sufficiently small $t\ne0$ obtained in Section 4. For $2\le r\le k$, replace (2) by

$$
a^{(\sigma)}=a+\sigma\sum_{i=2}^{r-1}E_{ii}.
$$

The sum is empty when $r=2$. Redefine $\Delta_j$ and $G_j=\nu_j^2\det(I-\Delta_j^{-1}a^{(\sigma)}D)$ using $a^{(\sigma)}$. We no longer need to assume that (3) remains valid in its original form. Since the Jacobian in (5) is invertible at the base point, it remains invertible for the chosen small $t$. Applying the implicit function theorem once more, we can adjust $x_1,\ldots,x_p,v$ so that all $G_j$ remain zero for small $\sigma$.

Each column kernel remains exactly one-dimensional because there was originally a nonzero minor of order $k-1$. Normalize by fixing a nonzero component and choose the kernel vectors continuously along the parameter, for example by back substitution using the same nonzero minor. The resulting $b^{(\sigma)}$ remains invertible and entrywise nonzero. The left-kernel equations also retain their original nonzero minors and still admit nonzero solutions by the coincidence equation, so their solution spaces are exactly one-dimensional.

It remains to check the rank. Even after $x_i,v$ have changed, the matrix $a$ obtained by removing the explicit perturbation still has rank two, and its principal block indexed by $\{1,k\}$ remains invertible. Move this principal block to the upper left. Its Schur complement in the unperturbed matrix is zero. The perturbation affects only the other diagonal block, so the new Schur complement is exactly

$$
\sigma\,\operatorname{diag}(I_{r-2},0_{k-r}).
$$

For $\sigma\ne0$, the total rank is exactly $r$. Combining this construction with the lifting by groups and the operation of transposing and interchanging the matrices completes the proofs of Theorems 1 and 2.

### How many degrees of freedom remain?

The construction above also yields a local dimension count. For $k\ge3$, near the smaller matrix $a$ of order $k$ obtained above, with the multiplicity matrix $D$ and rank $r$ fixed, the matrices admitting a solution in every column form a locally smooth family of real dimension

$$
\boxed{2kr-r^2-k.}
$$

Near an invertible subblock of order $r$, a matrix of rank exactly $r$ can be specified freely by that block and the two adjacent rectangular blocks. The remaining block is determined by the Schur complement, so the local dimension is $2kr-r^2$. Keeping $\sigma$ fixed and varying $x_i,v$ gives $k$ directions along which the matrix remains in the stratum of rank $r$. Along these directions, the derivative of the $k$ determinant constraints has full rank, so we subtract a further $k$. The conditions that the specified minors be nonzero, that all entries be nonzero, and that an invertible partner exist all persist locally. This number is the local dimension of the constructed family of smaller matrices, not the global dimension of all solutions of order $n$.

In particular, when $k=n$, no rows or columns need to be repeated. The real matrices $A$ of rank two admitting an entrywise nonzero invertible partner contain at least one smooth local family of dimension $3n-4$ ($n\ge4$). Modulo independent row scalings, its dimension is $2n-4$.

## 6 Verification and scope

- The [exact verification script](../../checks/rank_spectrum.py) checks (5) by differentiating the original determinants and independently checks Section 4.4 by differentiating the kernel equations. It also verifies the identity in order three, the real example in order four, and the two-group construction.
- The [high-precision construction script](../../coincidence/rank_pairs.py) can generate numerical samples with prescribed ranks. For example, run `python -m coincidence.rank_pairs 5 2 5`. The output reports the numerical ranks and coincidence residual before rounding. The script uses a particular choice of small parameters to solve the equations numerically and may encounter ill-conditioning in higher orders. In the proof, sufficiently small parameters are chosen separately for each order, first $\varepsilon$, then $t$, and finally $\sigma$. No universal step size is given. Do not use matrices truncated for printing to determine ranks exactly.
- All admissible rank pairs can already be realized over the real numbers. The results do not address strictly positive matrices, finite fields, or the classification for a given matrix $A$, nor do they determine all possible ranks of the common product.
