# Real solutions and the Galois group of diagonal completion in order four

[Contents](../README.md) · D008 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/completion/order-four.md)

Given the twelve off-diagonal entries of a matrix $A$ of order four, fill in its four diagonal entries so that $AB=A\circ B$ admits a solution in which every column of the second matrix is nonzero. Write

$$
F_j(x)=\det(A-\operatorname{diag}(Ae_j)).
$$

**Theorem 3**

1. In the regular case, where all eight finite complex solutions are simple and there are no additional boundary solutions, the possible numbers of real completions are precisely $0,2,4,6,8$. Each value is attained on a nonempty real open set, and one may further require that both matrices $A,B$ be invertible and have no zero entries for every solution.
2. Regard the twelve off-diagonal entries $c$ as algebraically independent parameters. The minimal polynomial of the fourth diagonal entry has degree eight over both $\mathbb Q(c)$ and $\mathbb C(c)$, and in each case the Galois group of its splitting field is $S_8$. The same conclusions hold for the other coordinates by symmetry of the indices. Consequently, the general order-four completion problem cannot be solved by radicals, even if only one particular completion is sought.

The proof for order four can proceed directly from the rational samples below. The required upper bound on the number of solutions comes from the intersection number on $(\mathbb P^1)^4$, namely $D_4=9$, with one contribution from the fixed simple point at which all coordinates are infinite. No result for higher orders is needed.

## 1 Five Small-Integer Samples

Each cell lists the three off-diagonal entries of the corresponding row from left to right, skipping the diagonal position.

| Number of real completions | First row | Second row | Third row | Fourth row |
|---:|---|---|---|---|
| 0 | $-5,-5,-3$ | $6,-6,-5$ | $1,-2,-2$ | $3,-6,4$ |
| 2 | $-5,1,-5$ | $3,-2,-1$ | $5,6,1$ | $4,4,-1$ |
| 4 | $3,-5,5$ | $2,4,-2$ | $1,6,1$ | $2,-4,-6$ |
| 6 | $5,4,-5$ | $4,5,6$ | $5,3,-6$ | $5,-1,2$ |
| 8 | $5,-4,-1$ | $-1,-6,-5$ | $-4,-5,4$ | $-4,5,3$ |

For each row of the table, use [derangements.py](../../checks/derangements.py) to compute a Gröbner basis over $\mathbb Q$ with respect to the lexicographic order $x_1>x_2>x_3>x_4$. All five computations yield a basis of the following form, with $T=x_4$.

$$
x_1-f_1(T),\quad x_2-f_2(T),\quad x_3-f_3(T),\quad p(T).
$$

$p$ is a squarefree polynomial of degree eight. Thus the real completions are in bijection with the real roots of $p$. The program isolates the real roots in rational intervals and checks that the Jacobian determinant is coprime to $p$. For each of the fourteen nonempty proper subsets $U\subsetneq[4]$, setting the coordinates outside $U$ to infinity gives the equations

$$
\det M_j[U\cup\{j\}]=0,\qquad 1\le j\le4.
$$

In every case the Gröbner basis is $\{1\}$. At the point with all coordinates infinite, $\det P\ne0$, so each sample has exactly nine simple projective points. Simplicity and compactness ensure that small perturbations introduce no new solutions. Simple real roots remain real under real perturbations, and simple nonreal roots remain nonreal under small perturbations. Thus all five numbers in the table are attained on open sets. No other number is possible because nonreal roots occur in pairs.

Invertibility and the absence of zero entries can also be verified directly for each sample. Working in $\mathbb Q[T]/(p)$, for each $j$ choose a column of $\operatorname{adj}(M_j)$ as $\beta_j$ so that all its components are coprime to $p$. Such a choice is possible for all five samples. The program then verifies that each $x_i$ and both $\det A,\det B$ are coprime to $p$. Thus all forty solutions across the five samples satisfy the stronger conditions. By openness, so do the nearby solutions.

## 2 A Transposition from Six Real Roots

Take the row of the table with six real solutions. After clearing denominators and taking the primitive part over the integers, the elimination polynomial is

$$
\begin{aligned}
g(T)={}&52308106200000T^8-2675913911216750T^7\\
 &+50313275274850000T^6-448961854416575345T^5\\
 &+2180294030460519345T^4-7455061027078888469T^3\\
 &+20128472256061727905T^2-30411545849342005342T\\
 &+12903384411613193736.
\end{aligned}
$$

Reduction modulo either of the two primes preserves the degree and yields a squarefree polynomial. The degrees of the irreducible factors are

$$
\begin{array}{c|c}
23&8\\
41&1+7
\end{array}
$$

Irreducibility modulo $23$ implies that $g$ is irreducible over $\mathbb Q$, so the group is transitive. By [Dedekind's cycle type theorem](https://kconrad.math.uconn.edu/blurbs/gradnumthy/galois-Q-factor-mod-p.pdf), the group contains a seven-cycle. It fixes one root and acts transitively on the other seven, so the group is doubly transitive. Since there are exactly six real roots, complex conjugation is a transposition. In a doubly transitive group, the conjugates of a single transposition comprise all transpositions. Hence

$$
\operatorname{Gal}(g/\mathbb Q)=S_8.
$$

## 3 From a Sample to Generic Parameters

We now explain why specialization suffices. Take the sample $c_0$ with six real solutions and set $c=c_0+h$, where $h$ has twelve independent components. The Jacobian matrices at all eight finite solutions are invertible. Comparing homogeneous terms of successive degrees in $h$ requires solving a linear system with the same invertible coefficient matrix at each step. Thus each solution lifts uniquely to

$$
x^{(a)}(h)\in L[[h]]^4,\qquad a=1,\ldots,8,
$$

where $L$ is the splitting field of $g$. The constant terms of the fourth coordinates are already pairwise distinct. The point with all coordinates infinite exists for every parameter value. At the sample, the projective zero locus is finite and all its points are simple. Projectivity and the Jacobian criterion give an open subset of parameter space over which the full system is finite étale of degree nine. Removing the fixed section leaves eight solutions. These eight formal solutions exhaust the generic fiber.

As the monic elimination polynomial for the fourth coordinate, we may take the characteristic polynomial of multiplication by $x_4$ in this eight-dimensional algebra, denoted by $p_c(T)\in\mathbb Q(c)[T]$. Its eight roots are distinct, so $x_4$ generates the algebra. Every Galois automorphism of $L$ acts coefficientwise on the formal power series and fixes $\mathbb Q(c)$. By uniqueness of the lifts, its permutation of the eight series roots is precisely its permutation of their eight constant terms. Thus the generic Galois group contains $S_8$ and must equal $S_8$.

## 4 Allowing Complex Constants Still Gives No Solution by Radicals

Let $\Delta(c)=\operatorname{disc}(p_c)$. The sign of the discriminant of a squarefree real polynomial is $(-1)^b$, where $b$ is the number of nonreal conjugate pairs. The two real open sets with six and eight real roots give negative and positive signs, respectively.

If $\Delta$ were a square in $\mathbb C(c)$, we could write it as $f^2$. Then $\bar f=\pm f$, so $\Delta$ would be either the square of a real rational function or the negative of such a square. It could not have opposite signs on two real open sets.

The geometric Galois group is a normal subgroup of the arithmetic group. More explicitly, first extend the constants from $\mathbb Q$ to $\overline{\mathbb Q}$. The corresponding subgroup is determined by the intersection of the splitting field with $\overline{\mathbb Q}(c)$ and is therefore normal. Extending the algebraically closed field $\overline{\mathbb Q}$ further to $\mathbb C$ does not change the group, since an irreducible variety over an algebraically closed field remains irreducible after an algebraically closed extension of the ground field. The fact that the discriminant is not a square shows that this normal subgroup is not contained in $A_8$. Hence it too is $S_8$. $\square$

This result clarifies the role of derangements here. They give the intersection number. As the parameters vary, the eight finite solutions can undergo arbitrary permutations. Thus no fixed set of eight combinatorial labels can provide a globally single-valued algebraic numbering of the solutions.

## 5 Reproducing the Computations

Run the following command from the repository root using Python 3 and SymPy, with assertions enabled.

~~~powershell
python -m checks.derangements
~~~

The program verifies all five order-four samples, both factorizations modulo primes, all sixteen order-four basis monomials for the [weighted identity](partial.md), and eleven partial completion samples. The weighted sums are computed using rational arithmetic alone. If $p$ is monic and squarefree of degree $d$, then

$$
\sum_{p(t)=0}f(t)=[T^{d-1}]\big(p'(T)f(T)\bmod p(T)\big).
$$

This follows by applying Lagrange interpolation to the remainder of $p'f$ and comparing leading coefficients. When the denominator is coprime to $p$, it suffices to take its modular inverse. The sample checks and the proof for generic parameters serve different purposes. The former suffice on their own to justify the order-four specialization step in this paper.
