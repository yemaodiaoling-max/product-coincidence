# Real root counts and Galois group certificates for order-five completions

[Contents](../README.md) · D013 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/five-certificate.md)

The following two sets of off-diagonal data admit independent verification. We supply the logical links between the existence of complex roots, the real root counts, modular elimination, and the passage to generic parameters. Generic parameters here mean twenty algebraically independent off-diagonal entries.

**Conclusion** Both samples have $43$ distinct simple affine roots, with $11,17$ real roots, respectively. For the first sample, the Galois group over the rationals of the elimination polynomial in the fifth coordinate is $S_{43}$. For generic parameters, both the arithmetic and geometric groups are $S_{43}$.

$$
C_0=\begin{pmatrix}0&-5&-1&-3&3\\1&0&-4&3&5\\3&5&0&-5&4\\2&5&1&0&5\\4&2&2&-3&0\end{pmatrix},
\qquad
C_1=\begin{pmatrix}0&1&-3&2&-5\\-4&0&4&-4&1\\5&-5&0&4&-2\\-5&-4&2&0&2\\-4&-2&-4&4&0\end{pmatrix}.
$$

The files for reproducing the computations are [five_real.py](../../checks/five_real.py) and [five_centers.json](../../data/five_centers.json). The program does not require the original numerical root solver. The centers are specified by pairs of integers giving the real and imaginary parts, with common denominator $10^{65}$. Run the following command using Python 3, NumPy, SymPy, and mpmath, with assertions enabled.

~~~powershell
python -m checks.five_real
~~~

## 1 Certifying the Roots

Write $F=(F_1,\ldots,F_5)$, where $F_j=\det(A-\operatorname{diag}(Ae_j))$ and $A=C+\operatorname{diag}x$. The program computes the integer coefficients directly by permutation expansion. Each equation is multiaffine and has degree at most $4$.

Equip complex vectors with the maximum modulus norm and matrices with the induced infinity norm. Around each center $z$, take the closed polydisc of radius $r=10^{-27}$. Let $B$ be an approximate inverse matrix with Gaussian rational entries. High-precision arithmetic is used to produce the candidate $B$, but verification uses only integer arithmetic. The program bounds the complex modulus from above by $|\Re u|+|\Im u|$.

If $F_i=\sum_S a_{iS}x^S$ and we choose an integer $R>\|z\|_\infty+r$, a Lipschitz constant for the derivative on the polydisc is

$$
L=\max_i\sum_{|S|\ge2}|a_{iS}|\,|S|(|S|-1)R^{|S|-2}.
$$

For each of the $86$ centers, the program certifies

$$
\|BF(z)\|<r/4,\qquad
\|I-BF'(z)\|<1/4,\qquad
r\|B\|L<1/4 .
$$

Thus the map $x\mapsto x-BF(x)$ has Lipschitz constant less than $1/2$ on the closed polydisc and maps it into itself. The candidate inverse $B$ must be invertible, and $F'$ is invertible throughout the polydisc. Each polydisc contains exactly one root, which is simple. A polydisc whose center has all coordinates real is invariant under conjugation, so its unique root is real. Every nonreal center has at least one coordinate whose imaginary part has absolute value greater than $r$, so the entire polydisc contains no real point. The projections of the polydiscs onto the fifth coordinate are pairwise disjoint and all avoid $0$.

| Sample | Real polydiscs | Nonreal polydiscs | Nonreal conjugate pairs |
|---|---:|---:|---:|
| $C_0$ | 11 | 32 | 16 |
| $C_1$ | 17 | 26 | 13 |

So far, we have proved only the existence of these roots. The number of solutions for generic parameters cannot be used directly to exclude positive-dimensional irreducible components in a special fiber.

## 2 The Multihomogeneous Matrix and Exhaustion of the Roots

On $X=(\mathbb P^1)^5$, use coordinates $[u_i:x_i]$ and homogenize each equation to degree one in each coordinate pair with $i\ne j$. Take $d=(1,2,3,4,4)$. There are $600$ monomials of multidegree $d$, ordered with the fifth-coordinate exponent varying fastest. Multiplying each $F_j$ by every monomial that brings its multidegree to $d$ gives an integer matrix $M$ of size $704\times600$.

Every projective root gives a nonzero column $v$ of monomial evaluations satisfying $Mv=0$. The map from roots to $[v]$ is injective because $d_i\ge1$. Fixing a nonvanishing monomial in the other factors allows each coordinate to be recovered. Let $H$ select the rows with fifth exponent $1,\ldots,4$, and let $L_0$ select the corresponding preceding rows, with fifth exponent $0,\ldots,3$. They satisfy

$$
x_5 L_0v=u_5 Hv.
$$

For the good primes in the table below, the program checks $\operatorname{rank} M=556$ and $\operatorname{rank}\left(\begin{smallmatrix}M\\H\end{smallmatrix}\right)=600$. These ranks give lower bounds for the respective ranks over the rationals. Thus $\dim_\mathbb Q\ker M\le44$, and $H$ is injective on the kernel. In particular, no projective root can have $x_5=0$.

Let the columns of $K$ form a basis of the kernel over the rationals, and choose a left inverse of $HK$, denoted by $J$. Every projective root $v=Kc$ gives

$$
Wc=(u_5/x_5)c,\qquad W=JL_0K.
$$

The $43$ certified affine roots and the point with all coordinates infinite give $44$ distinct eigenvalues, so $\dim\ker M=44$. This also proves that $W$ has simple spectrum. Any additional root could only give an existing eigenline. By injectivity of the monomial map, it would therefore have to be an existing point. Thus there are no other roots and no positive-dimensional irreducible components.

At the point with all coordinates infinite, the Jacobian matrix is $-P$, where $P_{ij}=c_{ij}c_{ji}$ and the diagonal entries are zero. Alternatively, the complete intersection has length $D_5=44$, and we have already found $44$ points, which directly shows that all roots are simple.

## 3 Modular Reduction and the Arithmetic Group

The kernel over the rationals is now known to have dimension exactly $44$. For each prime in the table, choose a minor of order $556$ that is nonzero modulo that prime. Using the same pivots over the local ring $\mathbb Z_{(p)}$ gives a kernel basis whose reduction is the basis used by the program. Since $HK$ has full column rank modulo $p$, a left inverse can also be chosen over this local ring. The $44$ eigenlines of the preceding section give a basis, so the identity $HKW=L_0K$ holds over the rationals. The program verifies this identity independently modulo each prime.

It follows that the characteristic polynomial of $W$ has exactly one zero root, corresponding to the point with all coordinates infinite. Removing this root gives

$$
\prod_{\xi\in\Sigma(c)}(T-1/\xi_5).
$$

Taking reciprocals does not change the splitting field. The table below gives the actual factorizations after modular reduction, all of which were checked for squarefreeness. Matrix elimination uses modular integer multiplication with bounded operands, and the characteristic polynomial is computed using arbitrary-precision integers.

| Sample | Prime | Factor degrees after removal of the zero root |
|---|---:|---|
| $C_0$ | 1000121 | 43 |
| $C_0$ | 1000213 | 1, 11, 31 |
| $C_0$ | 1000081 | 4, 39 |
| $C_1$ | 1000121 | 1, 1, 6, 16, 19 |

By [Dedekind's cycle type theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf), the group of $C_0$ is transitive. Since the degree $43$ is prime, the group is primitive. Raising the permutation in the second row to the power $11$ gives a single cycle of length $31$ fixing $12$ points. By [Jordan's theorem (see also Jones)](https://arxiv.org/abs/1209.5169), the group contains $A_{43}$. The third row gives an odd permutation, so the group is $S_{43}$.

## 4 Generic Parameters and the Geometric Group

At the sample, the projective intersection consists entirely of simple points. Projectivity and the Jacobian criterion give an open neighborhood in parameter space over which the family of solutions is finite étale. Removing the fixed section with all coordinates infinite and shrinking the open set further gives a cover consisting of $43$ affine points separated by the fifth coordinate. At this reduced sample, interpolate each other coordinate as a polynomial of degree less than $43$ in the fifth coordinate. Uniqueness makes the interpolation polynomials invariant under Galois conjugation, hence rational over the base field. Locally, lift the solutions formally at $C_0+h$, with coefficients in the splitting field of the sample. Each Galois automorphism of the sample acts coefficientwise on the lifted series, inducing the same permutation as on their constant terms. Thus the generic arithmetic group contains $S_{43}$ and must equal it. For details, see [D010, §4](four-certificate.md) in the same directory.

The discriminant of the generic monic elimination polynomial in the fifth coordinate is positive and negative on real open sets near $C_0,C_1$, respectively. Indeed, the numbers of nonreal conjugate pairs are even and odd, respectively, and simple real roots remain real under sufficiently small real perturbations. If this real rational function were the square of a complex rational function, its square root and the conjugate of that square root would agree up to sign. It would therefore be the square of a real rational function or the negative of such a square, which precludes opposite signs. The geometric group is a normal subgroup of $S_{43}$ and contains an odd permutation, so it too is $S_{43}$.

The conclusion concerns only the generic cover and the samples above. It does not establish that the entire normalized solution set is irreducible, nor does it determine all attainable real root counts in order five.
