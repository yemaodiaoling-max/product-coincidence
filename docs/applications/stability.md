# A simultaneous perturbation bound for nine solutions

[Contents](../README.md) · D110 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/stability.md)

In [108](nine-solutions.md), the directions are selected first and never subsequently adjusted. Here we allow the directions to be retuned within the **same local subspaces** once the new channels are known. The two types of radii are not interchangeable.

**Result.** Consider the setting $\lambda=-1$ of Paper 108 with nine real solutions. Allow arbitrary independent real perturbations of all 16 channel matrices of order four, with the operator norm of the error on each link at most
$$
\boxed{\varepsilon=6\times10^{-6}.}
$$
After retuning the directions, there are exactly nine distinct valid solutions in complex directions, all real and all simple. Each lies in one of the prescribed pairwise disjoint neighborhoods. If complex perturbations are allowed, the nine simple complex solutions persist, but they need not be real. This is a conservative sufficient radius, with no claim that it is the critical value. The result is independent of the classification in all orders.

[Verification program](../../checks/stability.py) and [complete data](../../data/stability110.csv). With Python, NumPy, and SymPy, run python -m checks.stability from the repository root. The script takes checked108.json as candidate input and rechecks the certificates using rational arithmetic, without requiring confidence in the accuracy of the floating-point solutions. The last column of the CSV is rounded down to a multiple of $10^{-14}$. The other decimal values are for display. Different numerical libraries may select slightly different local bases.

## 1. Where to apply the SVD

In each allowed linear subspace, choose a nonzero vector $p_v$ and use a basis $B_v$ orthogonal to it to write the local direction as
$$
x_v(z)=p_v+B_v z_v .
$$
Receive vectors are written as columns and transposed in the pairing. Each of the four receivers has one coordinate, and each of the four transmitters has two, giving twelve coordinates in all. Differentiating the twelve cross-channel equations gives a square matrix
$$
J_{ij}\dot z=(B_i\dot z_i)^T H_{ij}p_{4+j}
 +p_i^T H_{ij}B_{4+j}\dot z_{4+j}.
$$
Apply the SVD to this $12\times12$ matrix. When evaluated at an exact solution with unit representatives and orthonormal tangent bases, $1/\sigma_{\min}$ gives the worst-case first-order amplification factor from the cross-channel residual to the correction in local coordinates. It measures local solvability and is distinct from the weakest-user power.

At the nine-solution setting, number the configurations in decreasing order of weakest-user direct-signal power. The program gives the following results at rational centers of nearly unit norm

| Configuration | Weakest-user power $g$ | Estimate of $\sigma_{\min}$ | Certified lower bound on the retuning radius, rounded down |
| --- | ---: | ---: | ---: |
| 1 | 0.028054 | 0.07299 | $5.89\times10^{-5}$ |
| 3 | 0.014245 | 0.03214 | $1.40\times10^{-5}$ |
| 4 | 0.006262 | 0.25330 | $1.73\times10^{-4}$ |
| 9 | 0.00005854 | 0.06013 | $6.03\times10^{-6}$ |

Configuration 1 has the highest direct-signal power score, while the linearization for configuration 4 is less prone to amplifying residuals. The latter has a larger certified lower bound, but the relative sizes of the lower bounds do not establish that its actual radius of instability is larger.

## 2. Rational certificates for numerical estimates

Correct the decimal candidates using the exact orthogonal projections onto the allowed spaces to obtain $p_v$. Then rationalize the numerical tangent bases and project them exactly onto the intersection of the allowed space with $p_v^\perp$. The program verifies
$$
0.99<\|p_v\|<1.01,\qquad
\|B_v\|\le1.01,\quad p_v^TB_v=0 .
$$
The entries of each basis Gram matrix differ from the corresponding entries of the identity by less than $10^{-10}$. Each basis has at most two columns, so it has full column rank and satisfies the stated bound. The nominal cross-channel residual is $F(0)$, with Euclidean norm less than $10^{-11}$. Take a rational approximation $K$ to the floating-point inverse and verify by rational arithmetic that
$$
\eta\ge\|I-KJ\|_F,\quad\eta<1,\qquad
\|J^{-1}\|_2\le\frac{\|K\|_F}{1-\eta}\le\beta .
$$
Specifically, integer square roots are used to bound square roots of rational numbers from above. All critical decisions are made by rational comparisons.

Write the cross-channel equations for the new channels as
$$
F_\Delta(z)=F_\Delta(0)+Jz+L_\Delta z+Q_\Delta(z).
$$
For $\varepsilon\le0.01$, we have
$$
\|F_\Delta(0)\|\le10^{-11}+4\varepsilon,\quad
\|L_\Delta\|\le3\varepsilon,\quad
\|Q_\Delta(z)\|\le1.1\|z\|^2 .
$$
The first bound follows from $\sqrt{12}(1.01)^2<4$, and the second from the fact that each endpoint has three incident edges and from $\sqrt6(1.01)^2<3$. For the third, separate the receive and transmit coordinates into two groups and use $\|H_{ij}\|\le2$ together with the fact that the product of the two group norms is at most half the squared total norm. On the ball of radius $R$, the quadratic term has Lipschitz constant at most $2.2R$, as follows by writing the difference as the sum of two linear terms and applying the Cauchy–Schwarz inequality.

Set $h=\min_i|p_i^Tp_{4+i}|$. At each point take
$$
R=\min(1/10,h/6,1/(6\beta)),\qquad
e=\min(1/100,R/(12\beta)).
$$
The program substitutes $\varepsilon=e$ and verifies each of the following inequalities
$$
\beta(10^{-11}+4e+3eR+1.1R^2)<R,\qquad
\beta(3e+2.2R)<1,\qquad h>3R+2e .
$$
The first two inequalities make $z\mapsto z-J^{-1}F_\Delta(z)$ a strict contraction of the closed ball into itself, yielding a unique simple solution and a convergent iteration for computing it. For real inputs, iteration starting at zero remains real. The third inequality guarantees nonzero direct responses, since the loss due to changes in direction is at most $(1.01)^2(2R+R^2)<3R$, and the channel error contributes at most a further $2e$.

## 3. Exhaustion by the nine local solutions

Measure the distance between two directions by the operator norm of the difference between the orthogonal projections onto the two lines. This equals the sine of the angle between them. At endpoint $v$, the deviation from the center is at most $1.01R/0.99<1.03R$. For the centers $p,q$ of any two distinct configurations, the program finds at least one endpoint at which
$$
1-\frac{|p_v^Tq_v|^2}{\|p_v\|^2\|q_v\|^2} > [1.03(R_p+R_q)]^2 .
$$
Hence the images of the balls in the direction space are pairwise disjoint. The minimum of the lower bounds on the radii at the nine-solution setting exceeds $6\times10^{-6}$.

It remains to exclude additional isolated points or positive-dimensional irreducible components. Allow the twelve cross-channel matrices to vary arbitrarily and independently, and consider the total incidence variety of directions and matrices. It is a vector bundle over the direction space $(\mathbb P^1)^4\times(\mathbb P^2)^4$, since each edge imposes one nontrivial linear condition on its own matrix. The total space is therefore smooth and irreducible. The fiber over general matrices consists of exactly nine simple solutions. This follows from transversality for general linear systems and the intersection number given by the zero-diagonal table count. It also follows from the existence in Paper 108 of a fiber with nine simple points, together with properness and generic étaleness.

If a tenth point existed at some perturbation, choose a neighborhood of it disjoint from small neighborhoods of all nine simple points. The inverse image of the general parameter locus is dense in the total space in the complex topology as well, so the tenth point can be approximated by points in general fibers. At the same time, by the implicit function theorem, each of the nine simple points contributes a solution nearby, contradicting the general count of nine. Hence there are no additional points.

The certificates for the remaining four settings track only the listed real solutions. The same separation checks were not performed for the nonreal solutions at those settings. Accordingly, the program makes no claim that the total number of real solutions at those settings remains constant throughout the specified perturbation balls.
