# Generic diagonal completion and derangement numbers

[Contents](../README.md) · D000 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/derangements.md)

| $n$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| $D_n$ | 1 | 2 | 9 | 44 | 265 |
| Number of finite completions $D_n-1$ | 0 | 1 | 8 | 43 | 264 |

## 0. The Theorem

Throughout, we work over $\mathbb C$ (any algebraically closed field of characteristic 0 will do), with $n\ge2$. Write $A=(a_{ij})$, denote the diagonal entries separately by $x_i=a_{ii}$, and collect the off-diagonal entries into $c=(a_{ij})_{i\ne j}\in\mathbb C^{n^2-n}$.

By “for general $c$” we mean that there exists a nonzero polynomial $\Delta(c)$ such that the assertion holds whenever $\Delta(c)\neq0$. A sample $c$ from an absolutely continuous distribution satisfies the assertion with probability 1. Finitely many generic conditions may be imposed simultaneously.

> **Theorem.** For general $c$, there are exactly $D_n-1$ distinct choices of diagonal entries $x\in\mathbb C^n$ for which there exists a matrix $B$ with every column nonzero satisfying $AB=A\circ B$. For each such choice of $x$, the matrix $B$ is unique up to column scaling.

**The proof proceeds in three steps.**

1. Reduce the problem to $n$ equations, the $j$th of which does not involve $x_j$ (Section 1).
2. Count the solutions with multiplicity. There are $D_n$ in total, exactly one of which lies at infinity (Sections 2 and 3).
3. Prove that the solutions are distinct. Scale one column of $A$ down to zero, examine how the solutions split into three types, and proceed by induction on $n$ (Sections 4 through 6).

Step 2 is the core of the proof and explains where derangements arise. Step 3 is more technical.

---

## 1. Reduction to $n$ Equations

The $j$th column of $AB=A\circ B$ reads $\sum_k a_{ik}b_{kj}=a_{ij}b_{ij}$ (for all $i$), or equivalently,

$$
M_j\,\beta_j=0,\qquad M_j:=A-\operatorname{diag}(a_{1j},a_{2j},\dots,a_{nj}),
$$

where $\beta_j$ is the $j$th column of $B$. The columns are independent of one another. (In physical terms, $\beta_j$ is a zero-energy state of $A$ after subtraction of a potential given by the $j$th column of $A$ itself.) Thus a matrix $B$ with every column nonzero exists if and only if

$$
F_j(x):=\det M_j=0,\qquad j=1,\dots,n .
$$

The diagonal entries of $M_j$ are $x_i-a_{ij}$ for $i\neq j$, whereas the $j$th diagonal entry is $x_j-a_{jj}=0$. Consequently,

> **Key fact.** $F_j$ does not involve $x_j$ and has degree at most 1 in each of the remaining variables $x_i$.

For an index set $T$ containing $j$, let $M_j[T]$ denote the principal submatrix with rows and columns indexed by $T$, and let $M_j^0$ denote the matrix obtained by setting $x=0$ in $M_j$. Expansion in the diagonal entries gives

$$
F_j=\sum_{S\subseteq[n]\setminus j}\Big(\prod_{i\in S}x_i\Big)\,\det M_j^0\big[[n]\setminus S\big].\tag{1}
$$

We shall repeatedly use the two coefficients corresponding to the smallest principal submatrices. Write $p_{jk}=a_{jk}a_{kj}$.

$$
\det M_j^0[\{j\}]=0,\qquad \det M_j^0[\{j,k\}]=\det\begin{pmatrix}0&a_{jk}\\a_{kj}&-a_{kj}\end{pmatrix}=-p_{jk}.\tag{2}
$$

---

## 2. The Total Count Is the Derangement Number

Compactify each $x_i$ to a projective line by writing $x_i=[u_i:x_i]\in\mathbb P^1$, where $u_i=0$ represents $x_i=\infty$. Homogenizing $F_j$ in each $x_i$ with $i\ne j$ gives a section of a line bundle on $(\mathbb P^1)^n$. Unless the section vanishes identically, its zero divisor has class $H_j=\sum_{i\neq j}h_i$, where $h_i$ is the class of a point on the $i$th factor and $h_i^2=0$. Denote the common zero scheme by $Z_c$.

The intersection number is given by

$$
\prod_{j=1}^n\sum_{i\neq j}h_i=\#\{\sigma\in S_n:\ \sigma(j)\ne j\ \ \forall j\}\cdot h_1\cdots h_n=D_n\,h_1\cdots h_n .
$$

Since $h_i^2=0$, each equation must contribute a different $h_i$ in the expansion, and the $j$th equation contains no $h_j$. **This is precisely the hat-check problem. No one may receive their own hat.**

By the multihomogeneous Bézout theorem, **whenever $Z_c$ is finite, it consists of exactly $D_n$ points counted with multiplicity.**

---

## 3. Exactly One Solution Lies at Infinity

Write $\infty=(\infty,\dots,\infty)$.

> **Proposition 1.** For general $c$, the scheme $Z_c$ is finite, $\infty$ is a point of multiplicity 1, and all coordinates of every other point are finite. Hence there are exactly $D_n-1$ finite solutions counted with multiplicity.

*Proof.* We proceed by induction on $n$.

**(a) $\infty$ is a simple point.** Near $\infty$, use the coordinates $u_i=1/x_i$. By (1) and (2), the homogenization of $F_j$ is

$$
-\sum_{k\neq j}p_{jk}u_k+O(|u|^2).
$$

The constant term vanishes, so $\infty\in Z_c$. The matrix of the linear part is $-P$, where $P=(p_{jk})$ is symmetric with zero diagonal. When all $p_{jk}=1$, we have $\det P=(-1)^{n-1}(n-1)\neq0$, so for general $c$ we have $\det P\ne0$. Thus $\infty$ is an isolated point of multiplicity 1.

**(b) There are no other points on the boundary.** Suppose that $z\in Z_c$, put $U=\{i:u_i=0\}$ and $T=[n]\setminus U$, and assume that both $U$ and $T$ are nonempty. Setting $x_i=\infty$ for $i\in U$ in (1) reduces the equations to

$$
\det M_j[T\cup\{j\}]=0\qquad\text{for all }j.\tag{3}
$$

Write $m=|T|$.

- If $m=1$ and $T=\{k\}$, take $j\in U$. The left-hand side of (3) is $-p_{jk}\neq0$, a contradiction.
- If $m=2$ and $T=\{k,l\}$, take $j=k$. The left-hand side of (3) is $-p_{kl}\ne0$, a contradiction.
- If $m\ge3$, the equations with $j\in T$ are precisely the analogous system for $A[T]$. By the induction hypothesis, for general $c_T$ this system has only finitely many finite solutions $y$. Now take $j\in U$ and write $\rho=(a_{ij})_{i\in T}$ (a column) and $\omega=(a_{ji})_{i\in T}$ (a row). Equation (3) requires
$$
\det\begin{pmatrix}A_T(y)-\operatorname{diag}\rho&\rho\\ \omega&0\end{pmatrix}=0 .
$$

  The parameters $\rho,\omega$ are independent of $c_T$ and $y$. Take $\rho=s\cdot\mathbf 1$ with $s\ne0$ and not an eigenvalue of $A_T(y)$. The left-hand side equals $-s\det(A_T-s)\cdot\omega(A_T-s)^{-1}\mathbf 1$, which is nonzero for a suitable choice of $\omega$. Thus the left-hand side is a nonzero polynomial in $(\rho,\omega)$. For general fixed $c_T$ there are only finitely many choices of $y$. Their exceptional sets have a proper closed union. The incidence of bad parameters therefore has strictly smaller dimension, a contradiction for general $c$.

**(c) Finiteness.** If $Z_c$ had a positive-dimensional irreducible component, that component would be projective and could not lie entirely in the affine space $\mathbb C^n$. It would therefore meet the boundary. By (b), it could meet the boundary only at $\infty$. But $\infty$ is isolated, a contradiction.

Applying Bézout's theorem from Section 2 now gives $D_n-1$ finite solutions counted with multiplicity. $\blacksquare$

> **We have now proved that** there are exactly $D_n-1$ finite completions counted with multiplicity. It remains to prove that they are generically distinct.

---

## 4. Distinctness of the Solutions and Tools for the Proof

> **Proposition $\mathbf P(n)$.** For general $c$, the scheme $Z_c$ consists of $D_n$ distinct points, each of which is a simple zero (the Jacobian matrix is invertible).

**It suffices to find one example.** If for some $c_0$ we can find $D_n$ distinct simple zeros, then by the implicit function theorem there are at least as many for nearby $c$. Choose a nearby $c$ satisfying Proposition 1. Since there are only $D_n$ zeros in total, all of them are simple. The condition that every point of $Z_c$ be a simple zero is open in $c$ (the nonsimple zeros form a closed set and projection along $(\mathbb P^1)^n$ is proper, hence closed). Hence it holds for general $c$.

**Small cases.**

- For $n=2$, we have $F_1=F_2=-p_{12}$. The only point is $\infty$, and $D_2=1$. The assertion follows.
- For $n=3$, the polynomials $F_j$ are linear in $x$, and the determinant of the linear part is $\pm2p_{12}p_{13}p_{23}\ne0$. There is exactly one finite simple zero, which together with $\infty$ gives $D_3=2$ points. The assertion follows.

Henceforth assume that $n\ge4$, put $N=n-1\ge3$, and suppose that $\mathbf P(2),\dots,\mathbf P(N)$ have already been established.

**Notation.** Write $A$ in block form as

$$
A=\begin{pmatrix}A'&q\\ r&x_n\end{pmatrix},
$$

Here $A'$ has order $N$, diagonal entries $x'=(x_1,\dots,x_N)$, and off-diagonal entries $c'$. Let $F'_j,M'_j$ be the corresponding quantities for $A'$, with $j\le N$. Direct expansion along the last row and column gives

$$
F_j=(x_n-r_j)F'_j(x')-r\,\mathrm{adj}(M'_j)\,q\quad(j\le N),\qquad F_n=-r\,\mathrm{adj}(A'-\operatorname{diag}q)\,q.\tag{4}
$$

In Section 6 we shall replace $q$ by $\varepsilon q$ and then let $\varepsilon\to0$. Under this specialization, $F_j\to(x_n-r_j)F'_j$ and $F_n/\varepsilon\to G$, where

$$
G(x'):=-r\,\mathrm{adj}(A')\,q=\det\begin{pmatrix}A'&q\\r&0\end{pmatrix}.\tag{5}
$$

We must therefore first determine how many solutions the system has when one of $F'_1,\dots,F'_N$ is omitted and replaced by $G$.

---

## 5. Two Lemmas

Fix $j\le N$ and let $Y_j\subset(\mathbb P^1)^N$ be the scheme defined by $\{F'_{j'}=0:\ j'\le N,\ j'\neq j\}$. It is cut out by $N-1$ equations, so every irreducible component has dimension at least 1.

We also need to evaluate $G$ at boundary points. If the set of indices of the finite coordinates of $z$ is $T$, then the value of $G$ at $z$ is $-r_T\,\mathrm{adj}(A'_T)\,q_T$. When $T=\varnothing$ (that is, $z=\infty$), the value is 0. We adopt the convention that the $\mathrm{adj}$ of a matrix of order 1 is 1.

### Lemma K (Absence of Bad Points)

> For general $c'$ and every $j$, there is no point of $Y_j$ other than $\infty$ at which $\mathrm{adj}(A'_T)=0$.

*Proof.* We proceed by induction on $N$, starting with $N\geq2$. Call $\{z\in Y_j:\ G_{r,q}(z)=0\ \forall r,q\}$ the bad locus. It is closed in the $c'$-parameter space $\times(\mathbb P^1)^N$ and always contains $\infty$. Near $\infty$, taking $r=q=e_k$ gives $G=-u_k+O(|u|^2)$. Thus $\infty$ is an isolated point of the bad locus, locally uniformly in $c'$. Indeed, locally write this vector of functions $G$ as a matrix times $u$. The matrix is invertible along the section at infinity, so this section is both open and closed in the bad locus. Its complement has closed image under the proper projection. Consequently, the condition that the bad locus consist solely of $\infty$ is open, and it suffices to find one such $c'$.

For $N=2$, when $T$ has two elements, the off-diagonal entries of $\mathrm{adj}(A')$ are $-a_{12},-a_{21}$, which are nonzero. When $|T|=1$, we have $\mathrm{adj}=1$. The assertion follows.

For $N\ge3$, the lemma is invariant under permutations of the indices, so we may assume that $j=N$. Thus the column to be scaled down has precisely the index of the omitted equation. Write $A'$ in turn as $\begin{pmatrix}A^-&\varepsilon\hat q\\ \omega&x_N\end{pmatrix}$ and let $\varepsilon\to0$. If there were bad points other than $\infty$ for arbitrarily small $\varepsilon\ne0$, compactness would yield, on passing to a limit, a bad point $z\neq\infty$ at $\varepsilon=0$. We show that this is impossible. At $\varepsilon=0$ the matrix is block lower triangular, and the equations become

$$
(x_N-\omega_{j'})\,F^-_{j'}(x^-)=0,\qquad j'=1,\dots,N-1 .
$$

Choose $c^-$ general and $\omega_1,\dots,\omega_{N-1}$ pairwise distinct, nonzero, and general.

Let $T^-$ be the set of indices of the finite coordinates of $z$ with $N$ removed.

1. **$T^-=\varnothing$ and $x_N$ is finite.** In this case $T=\{N\}$ and $\mathrm{adj}=1\ne0$, so the point is not bad.
2. **$x_N=\infty$.** The equations give $F^-_{j'}=0$ for all $j'$, and the bad-point condition gives $\mathrm{adj}(A^-_{T^-})=0$ (or $T^-=\varnothing$). By the induction hypothesis, $x^-=\infty$, hence $z=\infty$, a contradiction.
3. **$x_N$ is finite and nonzero, and $T^-\neq\varnothing$.** The minor obtained by deleting a row and a column indexed by $T^-$ from the block triangular matrix equals $x_N$ times the corresponding minor of $A^-_{T^-}$. Hence $\mathrm{adj}(A^-_{T^-})=0$. Moreover, since the entries of $\omega$ are pairwise distinct, there is at most one $j_0$ such that $x_N=\omega_{j_0}$, and all the remaining equations $F^-_{j'}=0$ hold. If no such index exists, choose any $j_0$. Thus $x^-$ is a bad point of $Y^-_{j_0}$. By the induction hypothesis, $x^-=\infty$, contradicting $T^-\ne\varnothing$.
4. **$x_N=0$ and $T^-\ne\varnothing$.** All entries of $\omega$ are nonzero, so all the equations $F^-_{j'}=0$ hold and $x^-\in Z_{c^-}$. By Proposition 1, $x^-$ is one of finitely many finite points. The bad-point condition states that the rank of $\begin{pmatrix}A^-&0\\ \omega&0\end{pmatrix}$ is at most $N-2$. If $\det A^-\ne0$, the rank is $N-1$, a contradiction. If $\det A^-=0$, the induction hypothesis gives $\mathrm{adj}A^-\neq0$, so $A^-$ has rank $N-2$. Since $\omega$ is general, it does not lie in the row space of $A^-$, and the rank is again $N-1$, a contradiction.

(For $N=3$, case 4 is empty because $Z_{c^-}$ consists solely of $\infty$.) $\blacksquare$

### Lemma S (The Count after Substitution of $G$)

> For general $(c',r,q)$ and every $j\le N$, the system $\{F'_{j'}=0\ (j'\ne j),\ G=0\}$ has exactly $D_N+D_{N-1}-1$ distinct finite solutions, all of which are simple zeros. Moreover, $F'_j\neq0$ at each of these points.

*Proof.* Choose $c'$ so that Proposition 1, $\mathbf P(N)$, and Lemma K hold for it, and so that Proposition 1 and $\mathbf P(N-1)$ hold for the subcollection obtained by deleting the index $j$.

**(a) $Y_j$ is a generically reduced curve.** Let $C$ be an irreducible component of $Y_j$.

*Suppose that $C$ contains a point $z$ such that $F'_j(z)=0$.* Then $z\in Z_{c'}$, and by $\mathbf P(N)$ it is a simple zero. Thus $\mathcal O_{Y_j,z}/(F'_j)$ is a field, and the maximal ideal of $\mathcal O_{Y_j,z}$ is generated by one element. Since $\dim C\ge1$, the scheme $Y_j$ is a smooth curve at $z$, and $C$ is one-dimensional and generically reduced.

*Suppose that $F'_j$ is nowhere zero on $C$.* Since $F'_j$ is a section of $\bigotimes_{i\neq j}\mathrm{pr}_i^*\mathcal O(1)$, its being nowhere zero implies that the restriction of this line bundle to $C$ is trivial. Hence each $x_i$ with $i\ne j$ is constant on $C$, and $C=\{x''\}\times\mathbb P^1_{x_j}$. For $j'\neq j$, write $F'_{j'}$ as $x_jP_{j'}+Q_{j'}$. Both coefficients must vanish at $x''$. The equations $P_{j'}=0$ for all $j'$ imply that $x''$ belongs to the zero locus of the order-$N-1$ problem obtained by deleting the index $j$. Thus either $x''=\infty$ or it is one of finitely many simple zeros $y$.

- If $x''=\infty$, then by (2) we have $Q_{j'}=-p_{jj'}\neq0$, a contradiction.
- If $x''=y$, let $M''_{j'}$ be the matrix obtained by deleting the index $j$. We have $\det M''_{j'}(y)=0$, so $Q_{j'}(y)=-\omega\,\mathrm{adj}(M''_{j'}(y))\,\rho$, where $\rho,\omega$ consist of the entries of column $j$ and row $j$, respectively, and are independent of $M''_{j'}(y)$. Since $y$ is a simple zero, $\nabla\det M''_{j'}(y)\ne0$, whence $\mathrm{adj}(M''_{j'}(y))\neq0$. For general $\rho,\omega$, we have $Q_{j'}(y)\ne0$, a contradiction.

**(b) $Y_j$ meets the boundary in only finitely many points.** Otherwise, some irreducible component $C$ would be contained in a hypersurface $\{x_i=\infty\}$. By (a), $C$ contains a point of $Z_{c'}$. By Proposition 1, this point can only be $\infty$. The curve $Y_j$ is smooth at $\infty$, and its tangent direction $u$ satisfies $(P'u)_{j'}=0$ for $j'\neq j$, or equivalently $u\propto P'^{-1}e_j$, where $P'$ is the matrix $(p_{jk})$ associated with $c'$. For general $c'$, every entry of $P'^{-1}$ is nonzero (when $p_{jk}\equiv1$, we have $P'^{-1}=\frac1{N-1}J-I$, whose entries are all nonzero for $N\geq3$). Thus this irreducible component cannot be contained in the boundary, a contradiction.

**(c) All zeros of $G$ on $Y_j$ are simple.** Let $\Sigma$ consist of the nonsmooth points, boundary points, and zeros of $F'_j$ on $Y_j$, excluding $\infty$. By the preceding arguments, this is a finite set. The set $\Sigma$ depends only on $c'$. By Lemma K, at every $z\in\Sigma$ we have $\mathrm{adj}(A'_T)\ne0$, so for general $(r,q)$ the function $G$ is nowhere zero on $\Sigma$. Similarly, $G$ does not vanish identically on any irreducible component.

At $\infty$, take a local parameter $s$ along $Y_j$ such that $u=sP'^{-1}e_j+O(s^2)$. We also have $G=-\sum_kr_kq_ku_k+O(|u|^2)$. For general $(r,q)$, we have $\sum_kr_kq_k(P'^{-1})_{kj}\neq0$, so $\infty$ is a zero of order one of $G$.

The remaining zeros lie on the smooth affine curve $Y^\circ=Y_j\setminus(\Sigma\cup\{\infty\})$. Consider

$$
\mathcal G=\{(z,r,q)\in Y^\circ\times\mathbb C^N\times\mathbb C^N:\ r\,K(z)\,q=0\},\qquad K=\mathrm{adj}(A').
$$

The scheme $\mathcal G$ can fail to be smooth only where both $K(z)q=0$ and $rK(z)=0$ hold. Since $K(z)\neq0$, these two conditions have codimension at least 2 in the $(r,q)$-space. The bad locus therefore has dimension at most $1+2N-2<2N$ and cannot dominate the $(r,q)$-space. Applying the generic smoothness theorem to the remaining smooth locus (here we use characteristic 0), we conclude that for general $(r,q)$ all zeros of $G$ on $Y^\circ$ are simple.

**(d) The count.** The curve $Y_j$ is a generically reduced complete intersection, and the class of $G$ is $\sum_{i\le N}h_i$. Hence the total number of zeros of $G$ on $Y_j$, counted with multiplicity, is

$$
\prod_{j'\neq j}\sum_{i\ne j'}h_i\cdot\sum_{i}h_i\;\longrightarrow\;D_N+D_{N-1}
$$

This count follows because the last factor may contribute any $h_i$. If it contributes a class other than $h_j$, we obtain a derangement of $N$ indices. If it contributes $h_j$, the remaining $N-1$ indices form a derangement. Removing the single point $\infty$ leaves $D_N+D_{N-1}-1$ zeros, all finite and simple, with $F'_j\neq0$. $\blacksquare$

---

## 6. The Inductive Step by Scaling Down the Last Column

Take general $(c',r,q)$ and replace the off-diagonal part of the last column of $A$ by $\varepsilon q$. By (4), for $\varepsilon\ne0$ the system is equivalent to

$$
(x_n-r_j)F'_j(x')-\varepsilon\,r\,\mathrm{adj}(M'_j)\,q=0\ \ (j\le N),\qquad G_\varepsilon(x'):=-r\,\mathrm{adj}(A'-\varepsilon\operatorname{diag}q)\,q=0.
$$

We identify three types of simple zeros.

**Type I. $\infty$, giving 1 point.** The last row and column of $P$ are now given by $\varepsilon s$, where $s_k=r_kq_k$. Hence $\det P=-\varepsilon^2\,s^{T}\mathrm{adj}(P')\,s\neq0$, so this is a simple zero.

**Type II. $x'$ remains finite, giving $N(D_N+D_{N-1}-1)$ points.** Set $\varepsilon=0$. Choose any $j\le N$, set $x_n=r_j$, and take $x'$ to be a solution from Lemma S. All equations are then satisfied. The Jacobian determinant at this point is

$$
\pm F'_j(x')\cdot\prod_{j'\neq j}(r_j-r_{j'})\cdot\det\big(\nabla F'_{j'}\,(j'\ne j),\ \nabla G\big)\neq0 .
$$

By the implicit function theorem, each point continues to a simple zero for small $\varepsilon$. Different choices of $j$ give different values of $x_n$, so these points are distinct.

**Type III. $x'\sim1/\varepsilon$ and $x_n$ remains finite, giving $N-1$ points.** Set $u_i=1/x_i=\varepsilon w_i$ for $i\le N$ and $x_n=y$. In $r\,\mathrm{adj}(M'_j)q$, the coefficient of $\prod_{i\ne j}x_i$ is $r_jq_j=s_j$. After multihomogenization in the reciprocal chart and division by $\varepsilon$, the equations become

$$
-(y-r_j)(P'w)_j-s_j+O(\varepsilon)=0,\qquad \sum_ks_kw_k+O(\varepsilon)=0.
$$

Set $\varepsilon=0$, first solve for $w=-P'^{-1}\big(s_j/(y-r_j)\big)_j$, and substitute into the last equation to obtain

$$
h(y):=\sum_{k=1}^N\frac{g_k}{y-r_k}=0,\qquad g_k=s_k\,(P'^{-1}s)_k .
$$

For general $s$, all $g_k\neq0$ and $\sum_kg_k=s^TP'^{-1}s\ne0$. Thus the numerator of $h$ has degree exactly $N-1$, and none of its roots equals any $r_k$. Fix $g$ and vary $r$. Since $\partial h/\partial r_k=g_k/(y-r_k)^2\neq0$, generic smoothness implies that for general $r$ these $N-1$ roots are distinct. (The pair $(s,r)$ may be chosen arbitrarily by setting $q_k=s_k/r_k$.) At a simple root, the Jacobian with respect to $(w,y)$ is invertible, so each root gives a simple zero for small $\varepsilon\ne0$. It remains to rule out $w_i=0$. Fix general $s$ and write $v_k=s_k/(y-r_k)$. Away from the poles one recovers $r_k=y-s_k/v_k$. At a root with $w_i=0$, we would have $s^TP'^{-1}v=e_i^TP'^{-1}v=0$. The two conditions are independent. Including $y$ gives dimension at most $N-1$, so general $r$ avoids this locus. Each coordinate therefore grows on the scale $1/\varepsilon$.

**There are no coincidences among the three types.** In Type I, $x_n=\infty$. In Type II, $x'$ remains finite. In Type III, $x'\to\infty$ while $x_n$ remains finite. The total count is

$$
1+(N-1)+N\,(D_N+D_{N-1}-1)=N\,(D_N+D_{N-1})=D_{N+1}=D_n .
$$

The last equality is precisely the classical recurrence for derangement numbers. **The solutions of the algebraic equations themselves realize this recurrence.**

We have thus found an example with $D_n$ distinct simple zeros. By Section 4, $\mathbf P(n)$ holds. This completes the induction. $\blacksquare$

---

## 7. Conclusion and Uniqueness of $B$

By Proposition 1 and $\mathbf P(n)$, for general $c$ there are exactly $D_n-1$ distinct finite solutions $x$, each with an invertible Jacobian matrix. Hence every $\nabla F_j(x)\neq0$. But $\partial F_j/\partial x_i$ is a principal minor of $M_j$ for $i\ne j$, so $\mathrm{adj}M_j\neq0$ and $\ker M_j$ is exactly one-dimensional. Each column of $B$ is therefore unique up to a scalar multiple. This proves the theorem. $\blacksquare$

**Checks in special cases.** For $n=2$, we have $D_2-1=0$. When both off-diagonal entries are nonzero, no partner exists in order two. For $n=3$, we have $D_3-1=1$, and the condition is precisely $2p_{12}p_{13}p_{23}\ne0$. See also the [classification in order three](../global/order-three.md).

---

## 8. Related Known Results

- **Nash equilibria.** In an $n$-player game with two choices per player, the indifference condition for player $j$ does not involve that player's own strategy, and the system of equations has the same form as ours. [McKelvey and McLennan](https://doi.org/10.1006/jeth.1996.2214) proved that there are at most $D_n$ regular totally mixed equilibria (*J. Econ. Theory* **72** (1997), 411–425). Our count is one smaller because the coefficients satisfy (2). The highest-degree term vanishes identically, forcing one solution to infinity.
- **Prescribed eigenvalues.** [Friedland (1972)](https://doi.org/10.1007/BF02762620) discusses existence and finiteness for prescribed off-diagonal entries and spectrum. See also his [paper on the inverse eigenvalue problem (1977)](https://www.sciencedirect.com/science/article/pii/0024379577900398). The count $n!$ used here follows directly. When the coefficients of the characteristic polynomials are equated, the highest-degree homogeneous parts of the equations are the elementary symmetric polynomials, whose only common zero is the origin. Hence there are no solutions at infinity. Bézout's theorem gives $1\cdot2\cdots n$ solutions counted with multiplicity. When all off-diagonal entries vanish and the eigenvalues are distinct, the solutions corresponding to the various permutations are all simple. Thus general complex data give $n!$ distinct solutions.
- The ratio of the two counts satisfies $D_n/n!\to1/e$.
