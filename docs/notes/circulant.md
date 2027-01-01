# Removing two variables from a cyclic determinant

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/circulant.md)

A constant vector is the identity for entrywise multiplication. A unit pulse is the identity for convolution. Keeping both directions visible makes a large coefficient extraction quadratic in one parameter and a characteristic polynomial calculation in the other.

## The coefficient

Let $p\ge5$ be prime, use indices in $\mathbf F_p$, and put $q=p-1$, $m=p-2$, $h=q/2$. For a vector $w$, define the operator

$$
D_x(w)y=w*y-w\circ y+x(\sum w_i)(\sum y_i)\mathbf1,\qquad
(w*y)_a=\sum_i w_i y_{a-i}.
$$

At $x=0$ this compares a circulant matrix with the diagonal formed from its first column, the same column test that occurs in product coincidence. Our target is the polynomial

$$
C_p(x)=\left[\prod_i w_i^q\right]\det(D_x(w))^q .
$$

The top coefficient is invariant under invertible changes of variables over the prime field. In the quotient by all $w_i^p$, shears and permutations fix the top monomial, and rescaling multiplies it by a nonzero scalar to power $q$, hence by one. These operations generate the linear group. Changes of input and output bases affect the determinant by a unit whose $q$-th power is also one.

## Two eliminations

Write $z=1+x$. Decompose both inputs as below, using primes for the second one. This is invertible since $b=\sum_i w_i$ and $\lambda=2b-w_0$.

$$
V=\{v:v_0=\sum_i v_i=0\},\qquad w=(b-\lambda)\mathbf1+be_0+v.
$$

For $v,u\in V$ put

$$
L(v,u)=\sum_i v_i u_i,\qquad K(v,u)=L(v,u)+\sum_i v_i u_{-i},
$$

$$
B_vu=v*u-v\circ u-K(v,u)\mathbf1+L(v,u)e_0\in V.
$$

Expanding in the output basis $\mathbf1,e_0,V$ gives the following matrix on $b',\lambda',u$. Its bottom block exhibits the scalar shift.

$$
\begin{pmatrix}zb&-\lambda&K(v,-)\\
\lambda-2b&b&-L(v,-)\\0&v&H\end{pmatrix},
\qquad H=\lambda I_m+B_v.
$$

Set $d=\det H$, $t=\operatorname{adj}(H)v$, $T=\lambda d$, $R=L(v,t)$ and $A=T+K(v,t)$. Taking the Schur complement gives

$$
zd\,b^2+(zR-2A)b+\lambda A.
$$

This polynomial identity extends to $d=0$. The coefficient of $b^q$ in $(ab^2+cb+e)^q$ is $(c^2-4ae)^h$, since the coefficient of $a^je^jc^{q-2j}$ on either side is $\binom{2j}j=(-4)^j\binom hj$ in the field. Thus the first elimination is exact even if the leading coefficient vanishes. For the second, work modulo $\lambda^p=0$ and set

$$
F_v(z)=[\lambda^q]\big((A-zR/2)^2-zAT\big)^h.
$$

One can obtain $t$ without minors. If $d=\sum_{k=0}^m c_k\lambda^{m-k}$ with $c_0=1$, compare coefficients of $Ht=dv$ to get

$$
t=\sum_{k=0}^{m-1}w_k'\lambda^{m-1-k},\qquad
w_0'=v,\quad w_k'=c_kv-B_vw_{k-1}'.
$$

## Counting what remains

The degree in $v$ is $mq$. Summing over all $V$ kills any monomial with a zero exponent or an exponent not divisible by $q$. The sole surviving monomial has every exponent $q$, with multiplier $(-1)^m$. Each projective point occurs $q$ times. Since $m$ is odd,

$$
C_p(z-1)=\sum_{[v]\in\mathbf P(V)(\mathbf F_p)}F_v(z).
$$

Index scaling preserves the products and the two distinguished directions. In the basis $a\mapsto a^i$ for $1\le i\le p-2$, scaling by a unit of order $r$ has one eigenspace of dimension $q/r-1$ and $r-1$ of dimension $q/r$. Its fixed lines are precisely lines in these spaces. Averaging their counts gives the number of representatives

$$
N_p=\frac1{q^2}\sum_{r\mid q}\varphi(r)
\left((r-1)(p^{q/r}-1)+p^{q/r-1}-1\right).
$$

Weight each representative by its orbit size. This counts terms after elimination. An individual term need not equal a partial count in the original enumeration.

| Prime | Representatives | Coefficients of $C_p$ in ascending order |
|---:|---:|---|
| 5 | 11 | 2, 1, 0, 2, 0 |
| 7 | 485 | 2, 3, 5, 5, 0, 2, 5 |
| 11 | 23,581,257 | count only |
| 13 | 12,445,595,323 | count only |

[Exact small cases](../../checks/cyclic_scalar.py) compare the new coefficients with residues from the earlier point counts. The last two rows do not certify any large-order coefficients or geometric induction step.
