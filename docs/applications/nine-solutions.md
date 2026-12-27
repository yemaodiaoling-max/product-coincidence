# Four users, one parameter and five real solution counts

[Contents](../README.md) · D108 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/nine-solutions.md)

[Offline Interactive Experiment](../../demos/alignment.html) · [Exact Verification Program](../../checks/alignment.py) · [All 25 Real Configurations and Certificates](../../data/checked108.json)

The concrete example in this paper **does not depend on the classification in all orders**. The integer inputs, equations, computations, and group-theoretic argument can be checked separately. Paper 107 predicts nine solutions in complex directions under general local restrictions. Here we fix seven endpoints and vary the remaining one along a specified line. A generality theorem cannot certify these particular integer data.

## 1 Experimental Design

There are four users. The direct channels are $D_i=I_4$, and the cross channels are $H_{ij}=I_4-e_je_i^T$. At the receivers we take rows in two-dimensional subspaces, and at the transmitters we take columns in three-dimensional subspaces
$$
a_i=(p_i,q_i)U_i,\quad b_j=V_j y_j,\quad
[p_i:q_i]\in\mathbb P^1,\quad[y_j]\in\mathbb P^2.
$$
Set $u=(-1,0,1,-1),v=(-1,-2,-2,-1),w=(3,-3,-2,-2)$. At the first receiver take
$$
U_1=\binom{u}{sv+tw},\qquad \lambda=t/s\in\mathbb P^1.
$$
The three row vectors are linearly independent, so the value at infinity $[s:t]=[0:1]$ is simply another regular setting. All remaining matrices are fixed
$$
U_2=\begin{pmatrix}-1&2&-1&1\\-2&1&1&1\end{pmatrix},\
U_3=\begin{pmatrix}1&1&2&-1\\1&-2&1&-1\end{pmatrix},\
U_4=\begin{pmatrix}-2&0&2&1\\1&1&-2&0\end{pmatrix},
$$
$$
V_1=\begin{pmatrix}-2&-2&1\\2&1&-2\\-2&0&-1\\-2&1&2\end{pmatrix},\
V_2=\begin{pmatrix}-1&2&-1\\2&-2&2\\-2&1&-1\\-1&2&1\end{pmatrix},\
V_3=\begin{pmatrix}2&1&0\\2&0&1\\-1&-1&2\\-2&2&0\end{pmatrix},\
V_4=\begin{pmatrix}0&1&2\\2&-1&0\\-1&0&2\\0&2&-2\end{pmatrix}.
$$

Normalize the direction at each endpoint to unit norm and denote the direct-signal power of the weakest user by
$$
g=\min_i \frac{|a_i b_i|^2}{\|a_i\|_2^2\|b_i\|_2^2}.
$$
At each setting there are exactly nine distinct complex solutions, all satisfying the twelve cross-channel equations and $g>0$. The last two columns of the following table optimize only over the **real directions** at the given setting.

| $\lambda$ | Number of real solutions | Number of nonreal conjugate pairs | Optimal $g$ | Supremum $\sqrt{g}$ of error radii guaranteeing nonzero direct responses |
|---:|---:|---:|---:|---:|
| $0$ | 1 | 4 | 0.2230361263 | 0.472267 |
| $-1/3$ | 3 | 3 | 0.1102907344 | 0.332100 |
| $\infty$ | 5 | 2 | 0.0298229595 | 0.172693 |
| $-1/2$ | 7 | 1 | 0.0397564022 | 0.199390 |
| $-1$ | 9 | 0 | 0.0280544786 | 0.167495 |

These are five sample values. We neither claim a continuous increase from left to right nor exhaust all parameter intervals. By conjugate pairing, these are the only five possible numbers of real solutions among nine simple solutions. The intersection is transverse at every setting, so each count persists in a small real neighborhood of the parameter and even under small real perturbations of the remaining inputs. The data were selected by a search and are not used to estimate occurrence probabilities.

## 2 Ruling Out Spurious and Missing Solutions Step by Step

Given the $a_i$, let $L_j$ be the matrix of order three obtained by stacking the three rows $a_i H_{ij}V_j\ (i\ne j)$ in order. It suffices to solve
$$
F_j=\det L_j=0,\qquad 1\le j\le4.
$$
Each equation depends only on the other three receivers and has degree one in each. When the intersection is zero-dimensional, its projective intersection number is
$$
[z_1z_2z_3z_4]\prod_j\bigl(\sum_{i\ne j}z_i\bigr)=!4=9.
$$

Run the following command with Python and SymPy 1.14. The program has built-in inputs for all five settings and requires no network access. Do not use an optimization mode that disables assertions.

~~~powershell
python -m checks.alignment > replay108.json
~~~

1. On the main chart take $(p_i,q_i)=(1,x_i)$. For each nonempty set of coordinates at infinity, replace the corresponding pairs by $(0,1)$. This amounts to extracting the coefficient of the degree-one term in the corresponding variable from each homogeneous linear form in which that variable actually occurs. There are 15 boundary charts in all. Check each for the unit ideal or a nonzero constant.
2. Compute a Gröbner basis over $\mathbb Q$ and convert it to lexicographic order. Verify that it has the shape $x_4-r_4(x_1),x_3-r_3(x_1),x_2-r_2(x_1),P(x_1)$. At every setting, $P$ is an irreducible squarefree polynomial of degree nine. Obtain the numbers in the table by exact real-root counting.
3. In the field $\mathbb Q[x_1]/(P)$, the cross product of the first two rows of $L_j$ is nonzero and determines a unique direction for $y_j$. Substitute back to verify that all 12 cross-channel quantities are exactly zero and all four direct-channel quantities are nonzero. At each endpoint, choose a nonconstant coordinate ratio $r$ and verify that the matrix formed by expressing $1,r,\ldots,r^8$ in the power basis of the field has rank nine. Thus each endpoint individually distinguishes all nine solutions, at all five settings.
4. Use rational isolating intervals of width at most $10^{-100}$ for the real roots. First reduce the numerator and denominator of each power modulo $P$ separately, then evaluate them term by term using Horner's method with rational interval arithmetic. At each setting, the lower and upper bounds on the weakest-user powers of the candidates are strictly separated. In the JSON file, multiplying the two integers in enclosure_1e-15 by $10^{-15}$ gives the enclosing interval. The fields rx and tx contain normalized decimal approximations, with each entry of tx listed as a column vector.

## 3 A Practical Selection Problem

Suppose that the signals have unit power and are mutually uncorrelated, that the direction vectors are unit vectors, and that the white-noise power after combining is $\sigma^2>0$. First select directions that cancel interference exactly under the nominal channels, then hold them fixed. Allow an independent additive matrix error on each link, with operator norm at most $\varepsilon$. Within this model,
$$
\boxed{\min_{\|\Delta_{ij}\|\le\varepsilon}\min_i\mathrm{SINR}_i
=\frac{(\sqrt{g}-\varepsilon)_+^2}{\sigma^2+3\varepsilon^2}.}
$$
The proof takes only one sentence. For a unit row and column $a,b$, the scalar $a\Delta b$ ranges over precisely the closed disk of radius $\varepsilon$, since $\Delta=z a^* b^*$ realizes any $|z|\le\varepsilon$. It therefore suffices to reduce the direct-signal amplitude of the weakest user while simultaneously increasing each of its three residual interference amplitudes to the upper bound. For real errors and real configurations, the same argument uses an interval.

Thus it suffices to select real configurations at the five settings according to $g$. The weakest-user power at the setting with a unique real solution is **7.9501 times** that of the best of the nine real solutions at the other setting. For example, when $\varepsilon=0.2$, every real configuration at the nine-solution setting admits an allowable error that reduces the direct output of at least one user to zero, whereas the single-solution setting guarantees positive direct-signal power for every user under all allowable errors. We have not proved that real configurations outperform complex ones, nor have we optimized over all $\lambda$ or over all configurations with nonzero interference. The numerical data constitute a structured test case and do not use measured channels. For a related engineering objective, see [the study by Li, He, and Jiang on robust beamforming for MIMO interference channels](https://ietresearch.onlinelibrary.wiley.com/doi/full/10.1049/iet-com.2015.0321).

## 4 The Complex Monodromy Group for This Same Control Parameter Is $S_9$

**First establish the cover.** As $[s:t]$ varies, the two-dimensional subspaces at receiver 1 form the image of $\mathcal O\oplus\mathcal O(-1)$. Use its projective bundle to accommodate the first receiver, with the remaining three receivers represented by fixed projective lines. This prevents a change of homogeneous parameter representative from giving the mistaken impression that $x_1$ is a fixed coordinate across charts. The common zero locus of the four determinants is projective over the parameter line. At the five fibers, the Jacobian with respect to the fiber coordinates has full rank, and both the rank-two condition and the validity of the direct responses have been verified. By properness, removing finitely many bad values gives a finite étale cover of degree nine over an open subset $U$ defined over the rationals and containing all five points.

**The arithmetic argument.** Take $[s:t]=[2:-1]$ and write the basis using $sv+tw=2v-w$. The primitive integer coefficients of $P$, in descending order, are
~~~text
411323592549168, 860603724312174, -4293111814049,
-1209340188536528, -1050233940150396, -312366333719289,
-16014160419318, 2567875570491, -1313254277281, -244953680452
~~~
The polynomial is irreducible modulo 53. Modulo 5 it is squarefree and factors into a linear polynomial and an irreducible polynomial of degree eight. By the [Frobenius cycle-type criterion](https://arxiv.org/pdf/2108.07905#page=18), the Galois group of the rational fiber contains a 9-cycle and an 8-cycle. It is therefore transitive, and a point stabilizer acts transitively on the other eight points. The seven real points imply that complex conjugation acts as a transposition. Conjugating it within the doubly transitive group gives every transposition. Hence the group of this fiber is $S_9$, and the arithmetic monodromy group of the entire family is also $S_9$.

**The geometric argument.** Specialization at a rational point gives a section of the projection from the arithmetic fundamental group. Use geometric paths to identify the two geometric basepoints with a common basepoint. Take the same complex conjugation element at $-1/2$ and $-1$. Its lifts through the two sections act on the nine points as a transposition and the identity, respectively. Their images in the Galois group of the base field coincide, so their quotient belongs to the geometric fundamental group. See [Stacks 0BTX](https://stacks.math.columbia.edu/tag/0BTX). The geometric monodromy group is normal in the arithmetic group and contains a transposition, so it too is $S_9$. Comparison of finite étale covers over the complex numbers with finite topological covers now gives the assertion about complex loops. Proving only that the arithmetic group of a single degree-nine polynomial is $S_9$ would not suffice.

The nine simple real points can serve as starting points for numerical continuation. The fact that complex parameter loops permit arbitrary permutations does not mean that one can switch arbitrarily between solutions using the real control without passing through a collision, nor does it guarantee stable numerical tracking near bad values.
