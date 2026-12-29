# Second-order cancellation for the dual determinant

[Dual determinant](index.md) · [中文对照](../../docs-zh/dual/second-order.md) · [Exact check](../../checks/dual/quadratic.py)

Over $\mathbb C$ use the entrywise bilinear pairing, without conjugation. The dual operator for ordinary–Hadamard product coincidence is

$$
 L_H(A)=A^TH-A\circ H,\quad D_n(H)=\det L_H,\qquad
 \langle L_H(A),B\rangle=\langle H,AB-A\circ B\rangle.
$$

At corank $k$, eliminate a maximal invertible block of $L_H$. Up to a unit the local equation is the determinant of a $k$-square matrix with zero constant term. Its linear part, called the first compression, pairs the right and left kernels by $(A,B)\mapsto\langle Z,AB-A\circ B\rangle$ in direction $Z$. If this entire pairing vanishes, the determinant has multiplicity at least $2k$.

**Theorem.** For each $n\ge8$ put

$$
 m=\lfloor n/2\rfloor,\quad a=\lceil m/2\rceil,\quad b=\lfloor m/2\rfloor,\quad
 k=(a-1)(b-1)=n^2/16+O(n).
$$

There exist invertible $H$ with every entry nonzero such that

$$
 \dim\ker L_H=k,\quad
 AB=A\circ B=0\quad(A\in\ker L_H,\ B\in\ker L_H^*),\qquad
 \operatorname{mult}_H D_n=2k.
$$

The degree-$2k$ initial form defines an integral normal hypersurface with canonical singularities. Hence the determinant germ has the same property. The theorem concerns a family in each size. The unrestricted question on all full-support matrices remains open.

## 1. Two copies of a rectangular space

Let $J$ denote an all-ones block and set $Q=J_m+\operatorname{diag}(2I_a,\tfrac12 I_b)$. Then

$$
 \ker L_Q=\left\{A(C)=\begin{pmatrix}0&C\\2C^T&0\end{pmatrix}
                 : C\in M_{a,b},\ C\mathbf1=C^T\mathbf1=0\right\}.
$$

Indeed write $s_i$ for column sums and $d_i$ for the diagonal increments. The equations are $A_{ii}=s_i$ and $A_{ij}=s_i+d_j A_{ji}$ for $i\ne j$. Across groups they force constant sums $u,-2u$ respectively. Within the two groups the off-diagonal entries are $-u,-4u$, and the lower-left rectangle equals $2C^T-2uJ$. Thus row and column sums of $C$ are $(a-1+2b)u/2$ and $4(b-1)u$. Equating their totals gives

$$
 \big[a(a-1+2b)-8b(b-1)\big]u=0 .
$$

The bracket equals $b(7-5b)$ or $b(11-5b)$, both nonzero for integral $b\ge2$. Thus $u=0$, and substitution proves the converse.

Put $\delta=n-2m$, $p=m+\delta$, and let $E$ include the first $m$ coordinates into dimension $p$. Define

$$
 (P,R)=
 \begin{cases}
 (Q,Q)&\delta=0,\\
 \left(\begin{pmatrix}Q&\eta\mathbf1\\\eta\mathbf1^T&1\end{pmatrix},
             [Q\;\mathbf1]\right)&\delta=1,
 \end{cases}
 \qquad
 H_\tau=\begin{pmatrix}P&\tau J_{p,m}\\ R&Q\end{pmatrix}.
$$

Use sufficiently small nonzero real $\eta$ when present. Both diagonal blocks are positive definite, so $H_\tau$ is invertible for general $\tau$ by evaluating at zero.

Choose a real orthonormal basis $C_i$ of the rectangular space, and write $A_i=A(C_i)$, $\widehat A_i=EA_iE^T$. The latter span $\ker L_P$. They survive the border by zero row and column sums. At $\eta=0$ the only extra kernel direction is the last diagonal entry. Set that entry to one, the old kernel coordinates to zero, and eliminate the complement by a fixed invertible minor. The lower-left equation gives top-right column $-\eta Q^{-1}\mathbf1+O(\eta^2)$. The final scalar equation has residual $-\eta^2\mathbf1^TQ^{-1}\mathbf1+O(\eta^3)$, excluding the extra direction for small $\eta\ne0$.

The left kernels have transposed bases by symmetry. On zero-sum vectors supported on either group, $Q$ and the corresponding part of $P$ act by reciprocal weights on the two groups. In particular

$$
 \langle A_j^T,A_i\rangle=4\delta_{ij},\quad Q^{-1}A_iQ^{-1}=A_i,\quad
 A_i^T R P^{-1}=A_i^TE^T,\quad Q^{-1}A_i E^TP^{-1}=A_i E^T .
$$

## 2. The first nonzero term

Write $T=\tau J_{p,m}$ for the upper-right block. For an unknown with blocks $U,V,W,Z$ in row order, the four equations are

$$
 \begin{aligned}
 L_P(U)+W^TR&=0, & U^T T+W^TQ-V\circ T&=0,\\
 V^TP+Z^TR-W\circ R&=0, & L_Q(Z)+V^T T&=0 .
 \end{aligned}
$$

At $\tau=0$ the off-diagonal equations give $W=0$ and $V^T=-Z^TRP^{-1}$. Eliminate these variables and the invertible complements of the diagonal operators. This leaves a $2k$-square matrix regular near zero. Use the indicated right bases in $U,Z$ and pair the diagonal equations directly with $\widehat A_j^T,A_j^T$ respectively, without renormalization.

For $Z=A_i$ the initial $V$ equals $-EA_i$. Differentiating in $\tau$ at zero with $U$ initially zero gives $W'^TQ=-EA_i$, hence $W'^TR=-\widehat A_i$. The upper-right reduced block is therefore $G=-4\tau I_k+O(\tau^2)$. The upper-supported right inputs and lower-supported left outputs survive exactly since they annihilate the ones block. Thus $G$ is the only nonzero block and is invertible for general $\tau$. The two full kernels are supported on disjoint diagonal blocks, so both products vanish.

Set $\tau=s^2$ and perturb $H_\tau$ by

$$
 \epsilon\begin{pmatrix}
 E(zI+sX)E^T&zE\\0&zI+sY
 \end{pmatrix}.
$$

Here $z$ is scalar and $X,Y$ are independent $m$-square matrices supported in the upper-right rectangle of size $a\times b$. Denote the small compression by

$$
 C(X)_{ji}=\langle A_j^T,L_X(A_i)\rangle
        =-2\sum_{u,v}X_{u,a+v}(C_i)_{uv}(C_j)_{uv}.
$$

Only the entrywise product contributes on that rectangle. In the same reduced coordinates the expansion is

$$
 \begin{pmatrix}
 \epsilon B_1+O(\epsilon^2)&G+O(\epsilon)\\
 \epsilon^2 N_2+O(\epsilon^3)&\epsilon F_1+O(\epsilon^2)
 \end{pmatrix}.
$$

The lower-left linear term is the zero first compression between the exact kernels. Dividing the lower rows and left columns by $\epsilon$ shows that the coefficient of degree $2k$ in the determinant equals, up to a unit, the determinant of the four displayed leading blocks. Their rescaled limits are

$$
 B_1/s\longrightarrow C(X),\quad F_1/s\longrightarrow C(Y),\quad
 G/s^2\longrightarrow-4I_k,\quad N_2\longrightarrow-4z^2 I_k.
$$

To verify the two diagonal limits, terms from varying $\tau$ are $O(s^2)$. Compute at $\tau=0$, keeping the perturbation fixed. For input $U=\widehat A_i$ the first correction satisfies $W_1^T Q=-z EA_i^T$. Thus $W_1^TR=-z\widehat A_i^T$ cancels the scalar diagonal term. For input $Z=A_i$, $zV^TE=-z A_i^T$ gives the other cancellation. The remaining first derivatives pair to $sC(X),sC(Y)$.

For the lower-left block set $s=0$ and use the upper input. The lower-right unknown has no first-order correction because the initial $V$ vanishes and its own kernel coordinates are fixed at zero. Hence

$$
 W_1=-zQ^{-1}A_i E^T,\qquad
 V_1^T=(W_1\circ R)P^{-1}=-z A_i E^T .
$$

Indeed $R$ is one on the support of $W_1$. Pairing $zV_1^TE=-z^2 A_i$ with $A_j^T$ gives the last limit. Dividing the upper rows and right columns of the leading block matrix by $s$ now specializes its determinant to

$$
 \det\begin{pmatrix}C(X)&-4 I_k\\-4z^2I_k&C(Y)\end{pmatrix}
        =\det\big(C(Y)C(X)-16z^2 I_k\big).
$$

## 3. Joining two determinants

The polynomial $f(X)=\det C(X)$ is irreducible and multiaffine. By Cauchy–Binet its monomials are exactly the bases of the coordinate evaluations on the rectangular space. Each coefficient is a common nonzero factor times a squared minor. Equivalently these bases are complements of spanning trees of $K_{a,b}$, since a set of $a+b-1$ edges supports no nonzero circulation precisely when it is a tree.

In a factorization the homogeneous factors would use disjoint sets of variables. Each basis would then have a fixed number of members in each set. No minimal dependence can cross such a partition. Indeed delete one member of the dependence, extend the rest to a basis, and exchange a member across the partition with the deleted one. Each row sum is a minimal dependence since any zero-sum row can be balanced by a second row. The same holds for columns, so all variables must belong to one factor. The [multiaffine theorem](foundations.md) gives rational singularities of $f=0$.

**Joining lemma.** For any square linear pencil $C$ containing the identity, if $f=\det C$ defines an integral hypersurface with rational singularities, then so does

$$
 P(X,Y,w)=\det(C(Y)C(X)-w^2 I).
$$

Indeed $P(X,Y,0)=f(X)f(Y)$, and the irreducible crossing $T=\{f(X)=f(Y)=w=0\}$ lies in the singular locus. Choose $e$ with $C(e)=I$. The derivative of $f$ along $e$ is nonzero at $e$ and has smaller degree than $f$. Hence at some zero $X_*$ this derivative is nonzero. The zero eigenvalue of $C(X_*)$ is simple and remains simple after squaring. At $X=Y=X_*$ the coefficient of $w^2$ is therefore nonzero. The Hessian transverse to $T$ has rank three there. Thus $T$ is a component of the singular locus.

Let $M$ be the ambient dimension. Suppose a component of length-$l$ jets on $P=0$ centered in the singular locus has dimension at least $(M-1)l$. Its center closure $S$ is irreducible. Simultaneous dilation of all variables preserves the component by homogeneity and contracts it to zero. Cutting by $w(t)=0\bmod t^l$ therefore leaves dimension at least $(M-2)l$, with one extra dimension if $S\subseteq\{w=0\}$.

On this section $\operatorname{ord} f(X(t))\ge h$ and $\operatorname{ord} f(Y(t))\ge l-h$ for some $0\le h\le l$. For each $h$ the resulting product is irreducible of dimension $(M-2)l$ by the [jet criterion](foundations.md) for the two factors, with unused tails free. Equality requires the cut to contain a whole product. At either endpoint this includes smooth centers of $P=0$, impossible. Otherwise $S$ contains $T$, hence equals it. This gives the extra dimension just ruled out. The resulting strict jet bound at length two implies regularity in codimension one, hence normality by the hypersurface property. Every homogeneous component meets the origin, so the hypersurface is integral. The strict bound at every length proves the lemma.

In our pencil, setting each rectangular entry to $-1/2$ gives the identity. Apply the lemma with $w=4z$. The nonzero specialization has rational singularities. By [deformation and lifting of sections](foundations.md) so do the restricted form for general nonzero $s$, the full initial form and finally the germ. In particular the degree-$2k$ term is nonzero, proving the theorem.

## 4. An explicit multiplicity certificate

At $n=41$ take $\eta=3,\ \tau=2$. The [verification program](../../checks/dual/quadratic.py) with arguments $(20,1)$ works modulo $1009$. It checks invertibility of $H_\tau$, exact corank $81$ by a bordered solve, and invertibility of the second compression in the identity direction. Nonzero minors lift to characteristic zero, and disjoint support kills the first compression exactly. Thus the multiplicity is $162$. The certificate verifies multiplicity at this parameter pair. The proof of canonicity uses general parameters.
