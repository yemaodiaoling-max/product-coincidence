# Invertible solutions with terminal singularities in every order

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/terminal.md)

For $n=6$ the example below has local dimension $36$, tangent dimension $40$ and multiplicity $16$. Both matrices are invertible and every entry is nonzero. The large tangent space is already present on a single local branch.

**Theorem.** Over the complex numbers put $\Phi(A,B)=AB-A\circ B$. For every $n\ge4$ there is such a pair in $\Phi^{-1}(0)$ with

$$
c=n^2-\operatorname{rank}d\Phi=\left\lfloor (n-2)^2/4\right\rfloor,\qquad
\dim T=n^2+c,\qquad \operatorname{mult}=2^c.
$$

The germ is a terminal complete intersection of dimension $n^2$. Its ordinary tangent cone is an integral intersection of $c$ quadrics in the tangent space. The same local conclusions hold after projectivizing the rows of $A$ and the columns of $B$, subtracting $2n$ from both dimensions. This corank concerns the derivative of the original equations. We make no maximality claim.

Terminality means that the normal germ has a rationally Cartier canonical divisor and every exceptional divisor over it has strictly positive discrepancy. The proof reduces the germ to a classical matrix product with zero right hand side. A large multiplicity alone does not obstruct this reduction.

## 1. Constructing the rectangle

In fact every ordered split $n=k+l$ with $k,l\ge2$ gives an example with $c=(k-1)(l-1)$. Taking the two sizes as equal as possible gives the theorem. Write $J$ for an all-ones block of whichever size is needed. Set

$$
a=\frac1{2k},\quad b=\frac1{2l},\quad C=(k-1)a^2,\quad D=(l-1)b^2,\quad H=1+aD+bC,
$$

$$
A=\begin{pmatrix}I-aJ&J\\ U&I+bJ\end{pmatrix},\qquad
B=\begin{pmatrix}I+aJ&J\\ V&I-bJ\end{pmatrix}.
$$

In the upper right the product is $(2-ak-bl)J=J$. The diagonal equations require column sums $C$ in $V$ and row sums $D$ in $U$. The lower left product is then $U+V+(aD+bC)J$. It remains to choose $w=J-U$ with

$$
J-V=H/w,\qquad \operatorname{rank}(H/w^2)>1 .
$$

Here division and powers are entrywise. Only the first condition enforces the equation. The rank condition will free the other three blocks in the local calculation. Write

$$
t=1-D/k,\qquad s=t(1-C/l)/H.
$$

Since $C,D\le1/16$ and $a,b\le1/4$, we have $1>s\ge(31/32)^2/(33/32)>9/10$. Divide each dimension into two groups as evenly as possible. Let $f$ be the fraction of rows in the first group and $q$ the ratio of the first column group size to the second.

$$
f=\lfloor l/2\rfloor/l,\qquad q=\lfloor k/2\rfloor/\lceil k/2\rceil,\qquad
\alpha=s+f-1,\quad\beta=s-f,\quad L=(q-1)(1-s)/q .
$$

Fill the four rectangles with constants as follows.

$$
w=t\begin{pmatrix}1+x&1-qx\\1+y&1-qy\end{pmatrix},
\qquad xy=\frac{1-s}{sq},\qquad \alpha x+\beta y=L .
$$

These equations admit nonreal $x,y$. Indeed $1/3\le f\le1/2$ and $1/2\le q\le1$, so $\alpha,\beta>1/5$ and $|L|\le1-s$. The quadratic for $x$ has discriminant $L^2-4\alpha\beta(1-s)/(sq)<0$. Also $\operatorname{Re}x=L/(2\alpha)$ and $\operatorname{Re}y=L/(2\beta)$ are both in $(-1/4,0]$.

The row sum is $kt=k-D$. For $z=1,-q$, the numerator after clearing denominators in the equation below is $sxy(z-1)(z+q)$, hence vanishes. Thus the columns of $H/w$ sum to $l-C$.

$$
s=\frac f{1+zx}+\frac{1-f}{1+zy}.
$$

The products $(1+x)(1-qy)$ and $(1-qx)(1+y)$ differ by $(1+q)(x-y)\ne0$. Each has real part at least $3/4-(1-s)/s>0$, so they cannot be opposite either. Their squares differ, which proves the rank condition.

All entries of both matrices are nonzero. The Schur complements of the top left of $A$ and bottom right of $B$ are $I+(b-2D)J$ and $I+(a-2C)J$. The exceptional eigenvalues are $1+1/(2l)$ and $1+1/(2k)$ respectively, so both matrices are invertible.

## 2. Eliminating three blocks

Use increments

$$
X=\begin{pmatrix}E&R\\ X_{21}&X_{22}\end{pmatrix},\qquad
Y=\begin{pmatrix}Y_{11}&S\\ Y_{21}&T\end{pmatrix}.
$$

The upper right depends only on $E,R,S,T$. The derivative of the three other blocks in the remaining variables is onto. First solve at the upper left using columns of $Y_{11}$ and at the lower right using rows of $X_{22}$. The two operators are

$$
(1+a)I_k-e_je_j^t-aJ,\qquad(1+b)I_l-e_ie_i^t-bJ .
$$

For the first, the determinant lemma gives the nonzero factor $1-a(1/a+(k-1)/(1+a))$. The second works identically. Now use $X_{21}$ with zero row sums and $Y_{21}$ with zero column sums. This preserves both solved blocks and gives at the lower left

$$
(J-V)\circ X_{21}+(J-U)\circ Y_{21}.
$$

If a nonzero $Z$ annihilated this image under entrywise pairing, then $Z\circ(J-V)$ would be constant on each row and $Z\circ(J-U)$ constant on each column. The weights are all nonzero, so one nonzero entry forces every entry to be nonzero. Division forces the ratio $H/w^2$ to have rank one, a contradiction.

The implicit function theorem leaves free smooth coordinates and exactly the following equation, where $\mathbf1$ denotes a column of ones of the required length.

$$
(E\mathbf1-bR\mathbf1)\mathbf1^t+
\mathbf1(\mathbf1^tT-a\mathbf1^tS)+ES+RT-R\circ S=0.
$$

The linear image consists of a row constant plus a column constant, of dimension $k+l-1$. Thus $c=kl-(k+l-1)=(k-1)(l-1)$.

## 3. Separating the two orders of vanishing

Put $P=I_k-J/k$, $Q=I_l-J/l$. The linear image is the kernel of $M\mapsto PMQ$. Eliminate the independent linear equations, using $EP,QT,R,S,h$ as free coordinates. The linear relations, with one scalar $h$, are

$$
E\mathbf1=bR\mathbf1+h\mathbf1,\qquad
\mathbf1^tT=a\mathbf1^t S-h\mathbf1^t.
$$

Corrections to these relations start in ordinary degree two. The projection kills the whole linear term, so corrections enter the remaining equations only from degree three onwards. Their ordinary quadratic part is

$$
(PEP)(PSQ)+(PRQ)(QTQ)
+\frac1{kl}(PR\mathbf1)(\mathbf1^t SQ)-P(R\circ S)Q.
$$

Indeed $b/k+a/l=1/(kl)$. Every obstruction direction is attained. For $Z=PZQ$ take $E=P,S=Z,R=T=0$ and complete the other three blocks to a tangent vector. The quadratic value is $Z$. A nonzero value prevents a lift to second order.

Give $EP,QT$ weight two and $R,S,h$ weight three. Ordinary terms of degree at least three have weight at least six. Only the first two products have weight five. Set $r=k-1,u=l-1$ and choose bases on the zero-sum spaces. The four compressed blocks are independent coordinates. Concatenating them gives the initial equations

$$
MN=0,\quad M=(PEP\ \ PRQ)\in\operatorname{Mat}_{r,r+u},
\qquad N=\begin{pmatrix}PSQ\\QTQ\end{pmatrix}\in\operatorname{Mat}_{r+u,u}.
$$

## 4. A small resolution and the return to the germ

For background see [De Concini and Strickland on varieties of complexes](https://iris.uniroma1.it/handle/11573/454036). Here is the argument for these sizes. Add a subspace $L$ of dimension $u$ satisfying $\operatorname{im}N\subseteq L\subseteq\ker M$. The incidence space is a vector bundle over the Grassmannian, of total dimension $ru+r^2+u^2$. Forgetting $L$ is projective and surjective, with regular inverse wherever either matrix has full rank.

Thus the image is irreducible of codimension $ru$. The $ru$ equations form a complete intersection, smooth generically and hence reduced. On each bundle fiber the two maps are independent square matrices. Simultaneous rank loss has codimension two there, so the image is regular in codimension one and hence normal by the complete intersection property. There are no exceptional divisors on this smooth resolution. Since the base is Gorenstein, its canonical class pulls back to the canonical class of the resolution. Every exceptional divisorial valuation over the base has center of codimension at least two on this smooth resolution and has positive discrepancy. The zero-product variety is terminal.

Scale every coordinate by $z$ raised to its weight and divide the remaining equations by $z^5$. The family is analytic at zero. Its central fiber is the above complete intersection times a smooth factor. In the regular ambient local ring, $z$ followed by the equations is a regular sequence. Permuting this sequence shows that $z$ is a nonzerodivisor on the total space. Torsion freeness over the discrete valuation ring of the parameter gives flatness and makes the central fiber Cartier.

By [Fujino, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/deformations5.pdf) the total space is terminal near this central point. For $z\ne0$ inverse scaling identifies it locally with the original germ times a smooth curve, along the zero section. Terminality descends since taking a product with a smooth curve preserves discrepancies of lifted divisors. The regular sequence also gives the asserted dimension. Row and column scalings split off a smooth torus locally.

Apply the same weighted family to the ordinary quadrics alone. It has the same central fiber. Hence these quadrics define an integral complete intersection at the vertex and, by homogeneity, on the whole cone. They generate the ordinary initial ideal because their initial forms are a regular sequence. Indeed at each quotient a nonzerodivisor in the graded ring makes orders additive on multiplication by its lift. Thus the associated graded ring is the quotient by these quadrics. Its Hilbert series is

$$
\frac{(1-t^2)^c}{(1-t)^{n^2+c}}=\frac{(1+t)^c}{(1-t)^{n^2}} .
$$

This proves the multiplicity. The argument applies to this family only. Controlling all singularities in [the proposed induction](coverage.md) remains open. [Exact checks](../../checks/terminal_blocks.py) compute the original Jacobian through order ten.

## 5. Scope of the local reduction

The small resolution above is for the weighted limit. The ordinary tangent cone retains two further terms. No small resolution of the original germ is asserted.

The calculation also applies whenever both upper right blocks are $J$, the other three equations have the surjectivity in §2, and $A_{11}=I+\mathbf1 v^t$, $B_{22}=I+d\mathbf1^t$ with $1+\sum v_i+\sum d_j=0$. The linear constraints now read

$$
E\mathbf1+Rd=h\mathbf1,\qquad \mathbf1^tT+v^t S=-h\mathbf1^t .
$$

The ordinary cross term in §3 becomes $-(PRd)(\mathbf1^t SQ)/k-(PR\mathbf1)(v^t SQ)/l$, still of weight six. To attain $Z=PZQ$, take $E=P,R=0,S=Z,T=-\mathbf1 v^tZ/l$. These choices solve the new constraints and still give quadratic value $Z$.
