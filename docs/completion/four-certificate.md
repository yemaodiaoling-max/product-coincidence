# An independent certificate for order-four completion

[Contents](../README.md) · D010 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/four-certificate.md)

Let the twelve off-diagonal entries $c$ of a $4\times4$ matrix $A$ be given, and denote its diagonal entries by $x=(x_1,x_2,x_3,x_4)$. Write $M_j=A-\operatorname{diag}(Ae_j)$ and $F_j=\det M_j$. Every column of $B$ is required to be nonzero, and the columns may be scaled independently.

**Order-Four Theorem** For general complex parameters there are exactly eight completions, all simple. For each solution, both $A,B$ are invertible and have no zero entries. For real parameters, each of the numbers $0,2,4,6,8$ of real completions occurs on a nonempty Euclidean open set. With $c$ as independent parameters, the minimal polynomial of each diagonal coordinate has degree eight over both $\mathbb Q(c)$ and $\mathbb C(c)$, with Galois group $S_8$ in each case.

The geometric count and computational certificates use Bézout's theorem in ordinary projective space, local elimination, and five reproducible integer certificates. The general derangement-number theorem for arbitrary order is not needed. The computations can also be cross-checked against the Gröbner bases in 08.

## 1 Four Double Points in Ordinary Projective Space

Set $p_{ij}=a_{ij}a_{ji}$, $p_{ii}=0$, and $P=(p_{ij})$. Expanding the determinant in the diagonal entries shows that $F_j$ has degree at most two, with quadratic part

$$
Q_j(x)=-\sum_{k\ne j}p_{jk}\prod_{\ell\notin\{j,k\}}x_\ell .
$$

Suppose that $p_{jk}\ne0$ for all $j\ne k$ and that $\det P\ne0$. Homogenize the four equations to total degree two to obtain $\widetilde F_j$, using coordinates $[X_1:X_2:X_3:X_4:W]$ on $\mathbb P^4$.

On $W=0$, if all $X_i$ are nonzero, then $Q_j=0$ is equivalent to

$$
P(1/X_1,\ldots,1/X_4)^T=0,
$$

which is impossible. If exactly three coordinates are nonzero, choose $j$ among their indices. The only surviving term in the sum is the one for which $k$ indexes the unique zero coordinate. If exactly two coordinates are nonzero, choose $j$ among the other two indices. Again, exactly one nonzero term survives. Thus the only points at infinity are the four coordinate points $E_i$.

**Local length** Fix $i$, take $X_i=1$, and write $Y=(X_j)_{j\ne i}$ and $w=W$. For $j\ne i$, expand in $x_i$ to obtain

$$
F_j=x_i F_j^{(-i)}+R_j,\qquad
\widetilde F_j= L_j(Y)+b_jw+\widetilde R_j(Y,w).
$$

Here $F_j^{(-i)}$ is the corresponding equation of the order-three system obtained by deleting index $i$. It is affine linear and can be written as $L_j+b_j$. The remainder is homogeneous of degree two. If the remaining indices are $a,b,c$, the determinant of the coefficient matrix of the three linear forms is $-2p_{ab}p_{ac}p_{bc}\ne0$. Thus the first three local equations define a smooth curve,

$$
Y=w y^{(i)}+O(w^2),
$$

where $y^{(i)}$ is the unique completion of the order-three system. Since $F_i$ is independent of $x_i$, the remaining equation restricts to this curve as

$$
\widetilde F_i(Y(w),w)=w^2F_i(y^{(i)})+O(w^3).
$$

If $F_i(y^{(i)})\ne0$, the completed local ring is $\mathbb C[[w]]/(w^2)$ and has length two. All four nonvanishing conditions hold for the integer samples in Section 2 and hence for general parameters.

All points at infinity are isolated. Every positive-dimensional projective irreducible component must meet the hyperplane at infinity, so there are no positive-dimensional irreducible components. The complete intersection of the four quadrics has length $16$, and the affine part has length exactly

$$
\boxed{2^4-4\cdot2=8.}
$$

This count includes multiplicities. To establish that the eight solutions are distinct and that the matrices have no zero entries and are invertible, we still need the transverse samples below.

The compactification used here differs from $(\mathbb P^1)^4$ in 06. Ordinary projective space gives $16-8$, whereas separate homogenization gives $9-1$. The boundary point counts and local multiplicities of the two compactifications must not be mixed.

## 2 Two Independent Elimination Steps

The computations in this paper can be reproduced with [four_real.py](../../checks/four_real.py). The samples are the same as those in [the table in 08](order-four.md), with the input reentered in the new program as four full rows. Write $(x,y,z,t)=(x_1,x_2,x_3,x_4)$. Take

$$
F_2=ax-b,\qquad F_1=uy-v,\qquad a,b,u,v\in\mathbb Q[z,t].
$$

Set

$$
H=auF_3(b/a,v/u,z,t),\qquad
K=auF_4(b/a,v/u,z,t).
$$

For all five samples, the successive degrees in $z$ of the subresultant sequence are $3,2,1,0$. Denote the last two nontrivial terms by $l(t)z+m(t)$ and $R(t)$. Take the primitive part of

$$
\frac{R(t)}{\operatorname{Res}_z(a,b)\operatorname{Res}_z(u,v)}
$$

as the candidate $g(t)$. For each sample, the program verifies exact divisibility, degree eight, and squarefreeness. We do not assume here that dividing resultants in general automatically yields the correct elimination ideal.

For example, in the sample with six real solutions, $R$ is, up to a nonzero constant factor,

$$
(t-11)(t-3)(16t-285)(25t-84)\,g(t).
$$

The two resultants in the denominator account for the first four linear factors. Counting all roots after clearing denominators would overcount by four.

**Certificate** In $\mathcal R=\mathbb Q[t]/(g)$, verify that $l$ is a unit and set

$$
Z=-m/l,\quad X=b(Z,t)/a(Z,t),\quad Y=v(Z,t)/u(Z,t).
$$

Both denominators are verified to be units. Check each equation $F_j(X,Y,Z,t)=0$ and verify that the Jacobian determinant is a unit. This yields eight distinct simple solutions, separated by $t$. The upper bound from Section 1 shows that these exhaust the solutions. There is no need to assume in advance that the elimination process has lost no solutions.

Next normalize each column by $(\beta_j)_j=1$. The determinant of the principal submatrix obtained by deleting row and column $j$ is a unit in $\mathcal R$, so Cramer's rule determines each column. The program rechecks all sixteen scalar equations and verifies the nonvanishing of every entry and of the determinants of both matrices. For squarefree $g$, being a unit in the quotient ring is equivalent to being nonzero at every root.

## 3 Real Root Counts and Openness

Starting with $g,g'$, successively take the negatives of the Euclidean remainders. Denote the numbers of sign variations at the two ends of the real line by $V_-,V_+$. Sturm's theorem gives the number of real roots. The last column lists, in order, the four local leading coefficients from Section 1.

| $V_-$ | $V_+$ | Number of real solutions | $\det P$ | $F_i(y^{(i)})$ |
|---:|---:|---:|---:|---|
| 4 | 4 | 0 | 183204 | $885,31216/15,24039/25,678$ |
| 5 | 3 | 2 | 61225 | $-495365/64,9471/2,-720,-5/6$ |
| 6 | 2 | 4 | 94096 | $3865/24,552,992/3,-66826/9$ |
| 7 | 1 | 6 | −114975 | $-266381/160,-7932701/1600,2008,511821/100$ |
| 8 | 0 | 8 | 240400 | $51708/25,-14405/12,-34659/25,-1036027/96$ |

All roots are simple and separated by $t$, and nonreal roots occur in pairs. Thus $V_--V_+$ is precisely the number of real completions. Near each sample, the nonvanishing conditions of Section 1 persist, the eight local solution branches extend by the implicit function theorem, and the total affine length remains eight. Hence each row represents an open set in real parameter space.

To establish algebraic genericity, one can express the condition “there exist eight simple points separated by the fourth coordinate and satisfying the preceding nonvanishing conditions” as the projection of a set defined by finitely many polynomial equations and inequations. By Chevalley's theorem, this is a constructible set. It contains a complex Euclidean open set and is therefore Zariski dense, so it contains a nonempty Zariski open set. This argument avoids a potential source of confusion. In the compactification used here, the projective family itself is not étale along the boundary.

## 4 An Independent Certificate for the Galois Group

Take the sample with six real solutions. The coefficients of $g$ in descending order are

~~~
52308106200000
-2675913911216750
50313275274850000
-448961854416575345
2180294030460519345
-7455061027078888469
20128472256061727905
-30411545849342005342
12903384411613193736
~~~

Take $\ell=23,41$. In both cases, reduction modulo $\ell$ preserves the degree and yields a squarefree polynomial. The program uses modular exponentiation and polynomial greatest common divisors to compute

$$
d_r=\deg\gcd(g,T^{\ell^r}-T),\qquad 1\le r\le8.
$$

| $\ell$ | $(d_1,\dots,d_8)$ | Factor degrees |
|---:|---|---|
| 23 | $(0,0,0,0,0,0,0,8)$ | $8$ |
| 41 | $(1,1,1,1,1,1,8,1)$ | $1+7$ |

$d_r$ is the sum of the degrees of all irreducible factors whose degrees divide $r$. The first row establishes irreducibility over the rationals. By [Dedekind's cycle type theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf), the second row gives a seven-cycle. If a monic polynomial with integer coefficients is required, let $a$ be the leading coefficient and use $a^7g(T/a)$ instead. Neither prime divides $a$, so the factorization types are unchanged.

Transitivity together with the existence of a seven-cycle implies that a point stabilizer acts transitively on the remaining seven points. Thus the group is doubly transitive. Complex conjugation is a single transposition. Its conjugates generate all transpositions, so the Galois group of the sample is $S_8$.

**Generic parameters** Set $c=c_0+h$, where $c_0$ is the sample with six real solutions and $h$ has twelve independent components. Taking the splitting field $L$ of the sample as the coefficient field, the invertible Jacobian at each solution gives a unique lift to $L[[h]]$. Pass to the field of fractions, into which $\mathbb Q(c)$ embeds by translation. The eight fourth coordinates of the sample are pairwise distinct, and the generic affine length is eight, so the eight series give all generic solutions. Multiplication by $x_4$ in the generic coordinate algebra has characteristic polynomial $p_c$, which is monic of degree eight over $\mathbb Q(c)$. Acting coefficientwise, $\operatorname{Gal}(L/\mathbb Q)$ fixes $c_0+h$ and, by uniqueness of the lifts, induces the full $S_8$ on the eight series. Thus the generic arithmetic group is $S_8$. Transitivity gives irreducibility.

**Geometric group** The discriminant $\Delta=\operatorname{disc}p_c$ is negative on the real open set with six real roots and positive on the one with eight real roots. Here we choose general points in the two open sets, avoiding possible poles of the rational functions. If $\Delta=f^2$ with $f\in\mathbb C(c)$, then $\bar f=\pm f$, so $\Delta$ would be the square of a real rational function or the negative of such a square, contradicting the opposite signs. Thus the geometric group contains an odd permutation. Extending the constants to $\overline{\mathbb Q}$ gives a normal subgroup of the arithmetic group, and extending them further to $\mathbb C$ leaves the group unchanged. Since the only normal subgroups of $S_8$ are $1,A_8,S_8$, the geometric group is also $S_8$. A simultaneous permutation of the indices gives the result for any diagonal coordinate. The degree-eight polynomial is irreducible and its group is not solvable, so in the general case no single completion can be expressed by radicals.

## 5 Reproducing the Computations

Run the following commands in the repository root using Python 3 and SymPy, with assertions enabled.

~~~powershell
python -m checks.four_real
python -m checks.derangements
~~~

The first program uses the permutation expansion of determinants, subresultants, Sturm sign variations, modular exponentiation and greatest common divisors, and Cramer's rule. The second uses Gröbner bases, real root isolation, modular factorization, and adjugate matrices. The two programs share SymPy's underlying arithmetic and the same samples, but use different approaches to elimination and certificate verification.
