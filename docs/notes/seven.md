# Four exceptional circulants of order seven in characteristic eleven

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/seven.md)

The circulant with first row

$$
(0,1,1,3,-3,-1,-1)
$$

has two independent left-kernel directions at frequency zero. The identity matrix has only one at the same frequency. Thus a computation of the dimension of a homogeneous module cannot simply be interpreted as a count of exceptional points.

A different certificate avoids this difficulty. In Fourier coordinates, put

$$
T=X_1+X_{-1}-2X_0.
$$

At frequency zero, it suffices to verify that a power of $T$ annihilates every generator of the positive-sign left-kernel module. Symmetry then forces the original circulant to be a scalar plus an antisymmetric matrix. The remaining classification is elementary.

## 1. Statement and mode equations

Let $k=\overline{\mathbf F}_{11}$, with indices in $\mathbf Z/7$. Let

$$
A_{ij}=a_{j-i},\qquad A\ne0,\qquad AA^t=A\circ A^t.
$$

Consider the differential at $(A,A)$ of

$$
g(B,C)=BC^t-B\circ C^t,
$$

where $B,C$ are independent arbitrary matrices of order seven.

**Theorem.** Using the four finite checks in §4, the projective circulant solutions at which this differential has rank less than $49$ are the following four points.

- the scalar point $[I_7]$, of rank $42$;
- the three projective points obtained from $(0,1,1,3,-3,-1,-1)$ by multiplication of the indices by units modulo seven, each of rank $47$.

The finite checks use only arithmetic modulo eleven. Their verification requires neither a maximal-minor ideal nor a previously computed Hilbert function.

Write

$$
P_d(a)=\sum_s a_sa_{s-d}-a_da_{-d}.
$$

The self-pairing equations are $P_d=0$ for $d=0,1,2,3$, since $P_d=P_{-d}$.

Choose a primitive seventh root $\omega\in k$. Under simultaneous translation of the two matrix indices, a left-kernel matrix decomposes into modes

$$
Z_{i,i+d}=\omega^{bi}w_d.
$$

Define

$$
(L_aw)_s=\sum_d w_da_{s-d}-w_sa_{-s},
\qquad
(R_bw)_d=\omega^{bd}w_{-d}.
$$

The coefficient of the variation of $B_{ik}$ in the pairing of $Z$ with the differential is

$$
\sum_j Z_{ij}A_{jk}-Z_{ik}A_{ki}.
$$

The corresponding condition for $C$ is obtained by transposing $Z$. Consequently the two left-kernel conditions in mode $b$ are exactly

$$
L_aw=0,\qquad L_aR_bw=0.
$$

Their common kernel is invariant under $R_b$, and $R_b^2=1$. Since the characteristic is neither two nor seven, both the translation decomposition and the subsequent reflection decomposition are direct sums.

Introduce Fourier coordinates

$$
X_j=\sum_s a_s\omega^{-js},
\qquad
v_j=\sum_s w_s\omega^{-js}.
$$

Fourier transformation gives

$$
\begin{aligned}
Q_d(X)&=\sum_jX_jX_{j-d}-7X_dX_{-d}=0,
&&0\le d\le3,\\
D_i(X,v)&=7X_iv_i-\sum_jX_{j-i}v_j=0,
&&0\le i<7,\\
v_{b-j}&=\epsilon v_j,
&&\epsilon\in\{1,-1\}.
\end{aligned}
\tag{1}
$$

Indeed, the Fourier transform of $P_d$ is

$$
X_jX_{-j}-\frac17\sum_iX_iX_{i-j},
$$

and the transform of $R_bw$ has coordinate $v_{b-j}$ at $j$.

Multiplication of all indices by a unit modulo seven preserves the equations and permutes the nonzero frequencies transitively. We therefore need only $b=0,1$.

## 2. A single module construction for all four modes

Let $S=k[X_0,\ldots,X_6]$. Express the reflection eigenspaces using independent coordinates $u_1,\ldots,u_r$ as follows.

| $(b,\epsilon)$ | $(v_0,\ldots,v_6)$ |
|---|---|
| $(0,+)$ | $(u_1,u_2,u_3,u_4,u_4,u_3,u_2)$ |
| $(0,-)$ | $(0,u_1,u_2,u_3,-u_3,-u_2,-u_1)$ |
| $(1,+)$ | $(u_1,u_1,u_2,u_3,u_4,u_3,u_2)$ |
| $(1,-)$ | $(u_1,-u_1,u_2,u_3,0,-u_3,-u_2)$ |

For each mode form the graded module

$$
M_{b,\epsilon}=
\frac{\bigoplus_{\alpha=1}^r Su_\alpha}
{\left\langle D_i(X,v),\ Q_d(X)u_\alpha\right\rangle},
\tag{2}
$$

where the grading counts only the degree in $X$. Equivalently, this is the component of degree one in $u$ of the corresponding bihomogeneous quotient.

Only seven spectral variables are used, even for the negative signs. No preliminary specialization or division into branches is necessary.

Every solution of (1) with $X,v\ne0$ induces an evaluation functional on each homogeneous component of (2):

$$
X^\beta u_\alpha\longmapsto X^\beta u_\alpha(v).
\tag{3}
$$

This functional is nonzero in every degree. Choose $X_i\ne0$ and $u_\alpha(v)\ne0$, and evaluate $X_i^d u_\alpha$.

The finite certificate is

$$
\boxed{
\begin{aligned}
T^7(M_{0,+})_0&=0,\\
(M_{0,-})_7&=0,\\
\dim_k(M_{1,+})_7&=1,\\
(M_{1,-})_7&=0.
\end{aligned}}
\tag{4}
$$

Here the first line is an annihilation test, **not** a dimension assertion about $(M_{0,+})_7$.

### 2.1. The negative signs

The second and fourth lines of (4), together with (3), exclude every nonzero candidate of negative sign.

### 2.2. The nonzero positive frequency

For $X=\mathbf1$ the matrix in the linear equations of (1) is $7I-J$, whose kernel consists precisely of the constant vectors. Thus the positive-sign module has the known evaluation

$$
X_i=1,\qquad u_\alpha=1.
$$

By the third line of (4), every degree-seven evaluation must be proportional to this one. Choose $X_i u_\alpha(v)\ne0$. Comparing the evaluations of

$$
X_i^7u_\alpha,\qquad X_i^6X_ju_\alpha
$$

gives $X_i=X_j$ for every $j$.

Hence every candidate of nonzero frequency is scalar in the original coordinates.

### 2.3. The zero positive frequency

By the first line of (4), evaluation at a candidate gives

$$
T(X)^7u_\alpha(v)=0
$$

for every $\alpha$. Since $v\ne0$, this implies $T(X)=0$.

At frequency zero, multiplication of the indices by any unit preserves the same reflection eigenspace. Applying the identical argument after each such permutation yields

$$
X_j+X_{-j}=2X_0
\qquad\text{for every }j.
\tag{5}
$$

The Fourier transform of the even part of $a$ is therefore constant. Fourier inversion gives

$$
\boxed{a=he_0+p,\qquad p_{-s}=-p_s.}
\tag{6}
$$

This is the only support information needed from the zero positive mode. In particular, no reducedness assumption on the module or its support has been made.

## 3. The remaining classification by hand

### 3.1. Three antisymmetric axes

Put $d_i=2^i\bmod7$ for $i\in\mathbf Z/3$, and write $p_i$ for the coordinate of $p$ at $d_i$.

For $a=he_0+p$, the mixed terms involving $h$ cancel from the self-pairing equations. Direct expansion gives

$$
\begin{aligned}
P_0/2&=\sum_i p_i^2,\\
P_{d_i}&=(p_i-p_{i-1})(p_i+p_{i-1}+2p_{i+1}).
\end{aligned}
\tag{7}
$$

Make the invertible change of coordinates

$$
p_i=\sum_j\lambda_j-4\lambda_i.
$$

Its matrix $J-4I$ has determinant $-16\ne0$. With

$$
y_i=\lambda_i\lambda_{i+1},
$$

equations (7) become

$$
\begin{aligned}
P_0/2
&=11\sum_i\lambda_i^2-10\sum_i y_i
=\sum_i y_i,\\
P_{d_i}&=16(y_i-y_{i+1})
=5(y_i-y_{i+1}).
\end{aligned}
\tag{8}
$$

The vanishing of the last three expressions makes all $y_i$ equal. The first then makes all of them zero.

Consequently at most one $\lambda_i$ is nonzero. Apart from $p=0$, the possibilities for $p$ are precisely the three lines represented in coordinates $1,2,4$ by the cyclic permutations of

$$
(1,1,-3)
$$

### 3.2. Exclusion of mixed scalar and antisymmetric points

Suppose $h\ne0$ and $p\ne0$. At frequency zero and positive sign, $w$ is even. Then

$$
L_aw=h(w-w_0e_0)+L_pw.
$$

The first summand is even and the second is odd. Their sum can vanish only if they vanish separately.

The first forces $w=w_0e_0$, while the second then gives

$$
0=L_pw=w_0p.
$$

Thus $w=0$, a contradiction.

Combined with §2, this excludes every mixed point. The remaining possibilities are the scalar point and the three pure antisymmetric points.

### 3.3. Exact ranks of the four representatives

These ranks can be verified independently of the finite certificate.

At $a=he_0$, $h\ne0$, one has

$$
L_aw=h(w-w_0e_0).
$$

Every frequency has exactly one common-kernel direction, generated by $e_0$. The full rank is therefore

$$
49-7=42.
$$

Now take

$$
a=(0,1,1,3,-3,-1,-1).
$$

Since $a$ is odd, $L_a$ interchanges parity.

For an even vector $w=(c,A,B,C,C,B,A)$, the coordinates $1,2,3$ of $L_aw$ are given by

$$
\begin{pmatrix}
1&2&2&-4\\
1&4&-2&-2\\
3&-2&0&2
\end{pmatrix}
\begin{pmatrix}c\\A\\B\\C\end{pmatrix}.
\tag{9}
$$

The first two rows are independent, and two independent kernel vectors in the original seven coordinates are

$$
(0,1,1,1,1,1,1),\qquad
(1,0,2,4,4,2,0).
$$

Thus the even kernel has dimension two.

For an odd vector $w=(0,A,B,C,-C,-B,-A)$, the same three output coordinates are given by

$$
\begin{pmatrix}
0&-4&2\\
-2&4&0\\
4&2&4
\end{pmatrix}
\begin{pmatrix}A\\B\\C\end{pmatrix}.
\tag{10}
$$

The determinant is $-72=5$ in characteristic eleven. Hence there is no odd kernel, and $\ker L_a$ consists entirely of even vectors.

For $b\ne0$, a common-kernel vector would require both $w$ and $R_bw$ to be even. Consequently

$$
(\omega^{bd}-\omega^{-bd})w_d=0.
$$

For every nonzero $d$ the coefficient is nonzero. Thus $w$ is supported at zero, which is impossible since $L_ae_0=a\ne0$.

The full left kernel therefore has dimension two, giving rank

$$
49-2=47.
$$

Index permutations preserve this rank at the other two representatives.

Notice the distinction at frequency zero. The scalar point contributes one positive-sign direction, whereas each antisymmetric point contributes two. These are fiber dimensions over four distinct projective spectral points.

## 4. A bounded exact verification

The following algorithm computes (4) directly from (1). It uses successive multiplication tables rather than maximal minors or a general-purpose Gröbner basis implementation.

### 4.1. Why the recurrence is exact

Write $V_d=M_d$ for one of the four modules and let $W=S_1$.

Start with $V_0=k^r$. Obtain $V_1$ by quotienting $W\otimes V_0$ by the seven linear relations $D_i$.

Suppose the multiplication maps

$$
\mu_j:V_{d-2}\longrightarrow V_{d-1}
$$

have been computed. For $d\ge2$, form $W\otimes V_{d-1}$ and for each basis vector $z$ of $V_{d-2}$ impose the relations

$$
X_i\otimes\mu_j(z)-X_j\otimes\mu_i(z),
\qquad i<j,
\tag{11}
$$

At $d=2$ also impose

$$
\sum_j X_j\otimes\mu_{j-d'}(u_\alpha)
-7X_{d'}\otimes\mu_{-d'}(u_\alpha),
\qquad 0\le d'\le3.
\tag{12}
$$

The resulting quotient is exactly $V_d$.

Indeed, before passing to the module quotient, the kernel of multiplication

$$
W\otimes S_{d-1}^r\longrightarrow S_d^r
$$

is generated by exchanges of the distinguished first variable with another variable. Two factorizations of a fixed module monomial are connected by such exchanges. Their images after quotienting the second factor are precisely (11).

All original relations of degree less than $d$ are already accounted for by the quotient in the second factor. The only additional defining relations are the quadratics at $d=2$, namely (12). There are no generators of higher degree.

This proves the recurrence by induction. The images of the coordinate vectors of $W\otimes V_{d-1}$ give the next multiplication tables.

### 4.2. Termination and arithmetic

Let $h_d=\dim V_d$. At degree $d\ge2$ the elimination has

$$
7h_{d-1}\quad\text{columns},\qquad
21h_{d-2}+4r[d=2]\quad\text{rows}.
$$

A uniform bound is

$$
h_d\le r\binom{d+6}{6},\qquad r\le4.
$$

The algorithm stops at degree seven. Within each elimination, a substitution strictly decreases the largest remaining column index. Reconstruction proceeds in increasing column order, so it cannot cycle either.

All defining coefficients belong to $\mathbf F_{11}$. Gaussian elimination over this field computes the same ranks after extension to $k$.

For the zero positive mode, four additional vectors are propagated through the multiplication tables by

$$
\mu_1+\mu_6-2\mu_0.
$$

After seven steps they are exactly the images of $T^7u_\alpha$. The other three modes require only the terminal dimension.

### 4.3. Standalone Python verifier

The signed integers in each frame specify the corresponding signed module generators. Zero denotes a zero coordinate. Negative Python indices in (12) implement reduction modulo seven.

[Run the four exact checks](../../checks/four_modes.py).

The first returned integer counts nonzero images among the four probes, not the dimension of a quotient. Its vanishing is exactly the first assertion of (4). The remaining integers are the three indicated dimensions.

The observed output in the stated order was

$$
\boxed{(0,0,1,0).}
$$

Unlike a search over rational points of a finite field, these tests certify statements about every geometric point over the algebraic closure.

The representative ranks can be checked by hand. Exhaustiveness uses finite linear algebra. Passing to characteristic zero or to larger orders needs separate arguments.
