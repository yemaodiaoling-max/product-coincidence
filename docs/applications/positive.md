# The positive completion spectrum and the digraph of row minima

[Contents](../README.md) · D014 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/positive.md)

Given $n\ge2$, suppose $c_{ij}>0$ for $i\ne j$ and $c_{ii}=0$. Set

$$
A=C+\operatorname{diag}x,\qquad
\Sigma_\lambda^+(C)=
\{x>0:\ \exists B>0,\ AB=\lambda(A\circ B)\}.
$$

Throughout this chapter, $>0$ means that every entry is strictly positive, not that the matrix is positive definite. We count solutions only for $\lambda>0$. The columns of the partner matrix $B$ can be scaled independently. None of the threshold or counting theorems below requires the data to be algebraically general.

## 1 A problem that can be checked directly

Alice and Bob each have $n$ possible starting points, numbered $1,\ldots,n$ in both cases, and the destinations carry the same labels. Starting from $i$, Alice uses the row probabilities $P_{ik}$ to choose a destination $k$. Independently, starting from $j$, Bob uses the row probabilities $Q_{jk}$ to choose a destination $k$. We require that for every pair of starting points, including $i=j$,

$$
\Pr(\text{same endpoint}\mid i,j)
=\lambda\,\Pr(\text{player A chooses }j\text{ and player B chooses }i\mid i,j).
$$

For Alice, only the relative weights of moves away from the starting point are prescribed. The weight of staying put can be adjusted at each starting point. Bob's entire table of rules is to be determined. How many strictly positive schemes are there?

Let $P$ be the row normalization of $A$ and $Q$ the row normalization of $B^T$. The preceding equation is precisely $PQ^T=\lambda P\circ Q^T$. Each row contains at least one known positive weight, so every feasible $P$ uniquely determines $x$. Section 2 proves that $Q$ is also unique. Thus the number of schemes sought is exactly $|\Sigma_\lambda^+(C)|$.

**An exact result for four locations** Take $\lambda=20$. In both tables, the three known numbers in each row are $1,2,2$.

$$
C_1=\begin{pmatrix}0&1&2&2\\2&0&1&2\\2&2&0&1\\1&2&2&0\end{pmatrix},
\qquad C_2=\begin{pmatrix}0&1&2&2\\1&0&2&2\\2&2&0&1\\2&2&1&0\end{pmatrix}.
$$

The first table admits exactly **2** schemes and the second exactly **4**. The row minima form one four-cycle in the first table and two two-cycles in the second. This is a direct application of the general theorem in Section 4 at the boundary value of its estimate.

## 2 Column spectra, partners, and uniqueness

Fix a positive matrix $A$. Write

$$
T_j(A)=\operatorname{diag}(Ae_j)^{-1}A,\qquad r_j(A)=\rho(T_j(A)).
$$

A positive partner column in position $j$ satisfies $T_j(A)b_j=\lambda b_j$. The Perron–Frobenius theorem gives

$$
x\in\Sigma_\lambda^+(C)
\iff r_1(A)=\cdots=r_n(A)=\lambda.
$$

The positive vector in each column is unique up to scaling. Normalizing each column to have sum one gives $\Phi_\lambda(A)$. With the rows normalized to have sum one, we obtain $\Psi_\lambda(P)=Q$. Interchanging Alice and Bob and transposing the product gives $QP^T=\lambda Q\circ P^T$. The same uniqueness of positive vectors implies $\Psi_\lambda(Q)=P$. No additional assumption that minors on either side are nonzero is needed here.

By contrast, checking only $\det(A-\lambda\operatorname{diag}(Ae_j))=0$ would also count eigenvectors that change sign. Within the original completion spectrum, the positive spectrum specifies the position of the eigenvalue in the spectrum.

**Lower bound** Divide all the equations by $a_{ij}b_{ij}$ and sum over $i,j$. Since each factor occurs equally often in the numerators and denominators,

$$
\frac{\lambda}{n}
=\frac1{n^3}\sum_{i,j,k}\frac{a_{ik}b_{kj}}{a_{ij}b_{ij}}
\ge
\left(\prod_{i,j,k}\frac{a_{ik}b_{kj}}{a_{ij}b_{ij}}\right)^{1/n^3}=1 .
$$

Equality requires every ratio to be one. Taking $k=i$ and $k=j$ in turn shows that each row of $A$ is constant and each column of $B$ is constant. Thus $\lambda=n$ if and only if both probability tables are uniform.

## 3 The exact existence threshold for arbitrary positive data

Write $z_i=\log x_i$ and set

$$
f_j(z)=\log r_j(C+\operatorname{diag}(e^z)),\quad
L(z)=\max_j f_j(z),\quad
\lambda_*(C)=\exp\min_{z\in\mathbb R^n}L(z).
$$

**Theorem A** The minimizer is unique, and all columns attain exactly the same value there. The number of positive completions satisfies

$$
\begin{array}{c|c}
0<\lambda<\lambda_* & 0\\
\lambda=\lambda_* & 1\\
\lambda>\lambda_* & \text{at least }2
\end{array}
$$

There are exactly two positive completions when $\lambda$ is sufficiently close to $\lambda_*$ from the right. We have $\lambda_*\ge n$, with equality if and only if the off-diagonal entries in each row of $C$ are equal.

### 3.1 Strict convexity and the minimizer

Fix $j$ and write $T_{ik}(\tau)=T_{ik}(0)e^{\tau v_{ik}}$ along the line $z+\tau h$. Then

$$
v_{ik}=\mathbf1_{i=k}h_i-\mathbf1_{i=j}h_j.
$$

Choose an analytic positive right eigenvector with components $e^{u_i}$, write $f=\log\rho(T)$, and define the positive stochastic matrix
$K_{ik}=T_{ik}e^{u_k-u_i-f}$. Let $\pi$ be its stationary distribution. Differentiating the equations stating that each row sums to one twice and using $\pi^TK=\pi^T$ to eliminate $u''$ gives

$$
f'=\sum_{i,k}\pi_iK_{ik}v_{ik},\qquad
f''=\sum_{i,k}\pi_iK_{ik}
(v_{ik}+u'_k-u'_i-f')^2.
$$

If $f''=0$, first take $i=k=j$ to obtain $f'=0$, then take $k=j$ to see that all $u'_i$ are equal. Hence every $v_{ik}=0$, forcing $h=0$. Thus the Hessian of each $f_j$ is positive definite. Its first partial derivatives satisfy

$$
\partial_i f_j=\pi_iK_{ii}>0\quad(i\ne j),\qquad
\partial_j f_j=-\pi_j(1-K_{jj})<0.
$$

The bounds $r_j\ge x_i/c_{ij}$ for $i\ne j$ and $r_j^2\ge c_{jk}/x_j$ for $k\ne j$, the latter obtained from a two-step product, imply that the sublevel sets of $L$ are compact. The maximum of finitely many strictly convex functions is strictly convex, so the minimizer $z^*$ is unique. If $f_i(z^*)<L(z^*)$, decreasing $z_i$ slightly would strictly decrease all the other functions, while $f_i$ would remain below the original maximum, a contradiction. Thus all columns are active. The lower bound and the equality condition follow from Section 2.

### 3.2 At least two solutions above the threshold

Fix $s>\log\lambda_*$. Let $K_s=\{z:L(z)\le s\}$. Minimize $\sum_i z_i$ over this compact set. If $f_i<s$ for some index, we could decrease $z_i$ slightly and remain in the set, a contradiction. We thus obtain a common solution $z^-$.

$K_s$ is closed under coordinatewise minima. Indeed, when $w_i=\min(u_i,v_i)=u_i$, the remaining coordinates satisfy $w_k\le u_k$, so $f_i(w)\le f_i(u)$. Thus $z^-$ is the coordinatewise least element of the entire set. Since $z^*$ is an interior point, $h=z^*-z^->0$.

Let $F=(f_1,\ldots,f_n)$ and $J=DF(z^-)$. Convexity gives $Jh\le F(z^*)-s\mathbf1<0$. Hence $-J\operatorname{diag}(h)$ is strictly row diagonally dominant and $z^-$ is a simple root.

The map $F:\mathbb R^n\to\mathbb R^n$ is proper because the preimage of a bounded set lies in a compact sublevel set. Its Brouwer degree is zero, since for $s'<\log\lambda_*$ the point $s'\mathbf1$ has no preimage. If $z^-$ were the unique preimage of $s\mathbf1$, the degree would be $\operatorname{sign}\det J=\pm1$, a contradiction. Thus there is at least one other distinct solution. If all solutions are simple, compactness and the vanishing of the degree also imply that the number of positive solutions is even.

### 3.3 Quadratic bifurcation at the threshold

At $z^*$, the first-order condition for minimizing the maximum gives $a\ge0$, $\sum a_i=1$, and $a^TJ_*=0$, where $J_*=DF(z^*)$. If $a_i=0$ for some index, consider column $i$. The remaining terms are nonnegative. At least one is positive because the weights sum to one and the off-diagonal derivatives are strictly positive. This contradicts stationarity. Hence $a>0$.

The matrix $J_*+\gamma I$ is strictly positive for sufficiently large $\gamma$, and its positive left eigenvector $a$ corresponds to the eigenvalue $\gamma$. Perron's theorem gives $\ker J_*=\langle h\rangle$ with $h>0$. In the equation $F(z)-s\mathbf1=0$, the derivative with respect to $s$ pairs with the left null vector to give $-1$. The augmented derivative has full rank, and the local solution set is a smooth curve. For a parameter $\tau$ with tangent vector $(h,0)$, we have

$$
s'(0)=0,\qquad
s''(0)=\sum_j a_j h^T\nabla^2 f_j(z^*)h>0.
$$

Thus there are locally exactly two branches to the right. Compactness and uniqueness of the solution at the threshold rule out additional solutions appearing from afar. This proves the theorem.

## 4 The exact number of positive solutions for large ratios

Suppose that in each row the minimum off-diagonal entry $m_i=c_{i,\nu(i)}$ is unique. Draw the directed edges $i\to\nu(i)$. Each weakly connected component contains exactly one directed cycle. Write $r$ for the number of cycles. Define

$$
R=\max_i\sum_{k\ne i} c_{ik},\qquad
g=\min\big(\{m_i\}_i\cup
\{c_{ij}-m_i:j\ne i,\ j\ne\nu(i)\}\big).
$$

**Theorem B** If $\lambda\ge4R/g$, then

$$
\boxed{|\Sigma_\lambda^+(C)|=2^r.}
$$

Each cycle can independently be selected or left unselected. Let $\sigma$ agree with $\nu$ on the selected cycles and fix all other indices. The corresponding completion satisfies

$$
x_i=\lambda c_{i,\sigma(i)}+O(\lambda^{-1}),
\qquad
\Phi_\lambda(A)_{\cdot j}\longrightarrow e_{\sigma^{-1}(j)} .
$$

Here $c_{ii}=0$, and $\Phi$ is normalized by column sums. Thus Bob's limiting rule is the inverse permutation. All solutions are simple.

### 4.1 Every positive solution determines a permutation

Let $t=1/\lambda$ and $s_i=t x_i$. For the partner's column $j$, denoted by $b$, the equations are equivalent to

$$
d_i^{(j)}b_i=\eta_i^{(j)}\sum_{k\ne i}c_{ik} b_k,\quad
(d_i^{(j)},\eta_i^{(j)})=
\begin{cases}
(c_{ij}-s_i,t)&i\ne j,\\
(s_j,t^2/(1-t))&i=j.
\end{cases}
$$

Hence $0<s_i<m_i$. Write $E=tR\le g/4$ and note that $\eta_i^{(j)}\le t$. For each column, choose a row $i$ containing a maximal component. Then $0<d_i^{(j)}\le E$. If $i=j$, then $s_i\le E$. If $i\ne j$, the only possibility is $j=\nu(i)$ with $m_i-s_i\le E$. The same row cannot satisfy both requirements, nor can it correspond to two distinct off-diagonal columns. The rows selected by the $n$ columns are distinct and therefore define a permutation $\sigma:i\mapsto j$. The nontrivial cycles of the permutation can only be entire directed cycles of the original graph.

### 4.2 Each choice gives exactly one solution

Let $a_i=c_{i,\sigma(i)}$. In the closed box $\|s-a\|_\infty\le g/4$, take $i=\sigma^{-1}(j)$ for each column and normalize $b_i=1$. In all remaining rows, the quantities $d_k^{(j)}$ are at least $3g/4$. The off-diagonal absolute row sums of the remaining linear system are at most $E$. Thus the system is strictly diagonally dominant, its inverse is nonnegative, and the infinity norm of the inverse is at most $2/g$. These assertions can be verified using a nonnegative Neumann series or an estimate based on a component of maximal absolute value. The solution satisfies

$$
0<b_k\le 2E/g\le1/2\quad(k\ne i).
$$

The remaining row $i$ gives the update formula

$$
\mathcal T_i(s)=a_i+\epsilon_i\eta_i^{(j)}
\sum_{k\ne i}c_{ik}b_k(s),\qquad
\epsilon_i=\begin{cases}1&i=j,\\-1&i\ne j.\end{cases}
$$

The estimates give $\|\mathcal T(s)-a\|_\infty\le2E^2/g\le g/8$. Taking the difference for two choices of $s$, we see that only the diagonal entries of the remaining linear system change. Hence

$$
\|b_{-i}(s)-b_{-i}(s')\|_\infty
\le (2/g)(2E/g)\|s-s'\|_\infty,
$$
$$
\|\mathcal T(s)-\mathcal T(s')\|_\infty
\le(2E/g)^2\|s-s'\|_\infty\le\tfrac14\|s-s'\|_\infty.
$$

Thus each box contains exactly one fixed point. The signs in the update ensure that $0<s_i<m_i$, giving a strictly positive solution. Conversely, by 4.1, every positive solution already lies in one of these boxes. Eliminating the remaining rows involves division only by nonzero determinants. The remaining scalar equations are $s_i-\mathcal T_i(s)=0$ multiplied by nonzero factors, and the derivative is invertible, so every root is simple. The error estimate $O(t^2)$ within the box gives the stated asymptotic formulas. This proves the theorem.

**Immediate consequence** For large ratios, general positive weight tables can realize every integer power of two in $2,4,\ldots,2^{\lfloor n/2\rfloor}$. Simply fix $r$ disjoint two-cycles and direct the remaining vertices toward one of the cycles. If $r\ge2$, there are only two solutions near the threshold but at least four for large ratios, so there must be other critical values in between. The two local branches must not be mistaken for a global assertion that there are only two solutions.

## 5 Permutation labels for generic complex solutions

For complex data, impose the additional condition that the numbers $0,c_{ij}$ with $j\ne i$ in each row be pairwise distinct. Let $g_0$ be the minimum distance between any two of these numbers in the same row, and let $R_0=\max_i\sum_{k\ne i}|c_{ik}|$. When $|\lambda|\ge4R_0/g_0$, the complex version of the preceding proof gives $n!$ simple affine solutions, respectively satisfying

$$
x_i/\lambda\longrightarrow c_{i,\sigma(i)}\quad(\sigma\in S_n).
$$

Specifically, choosing a component of maximal modulus in any nonzero column gives $|d_i^{(j)}|\le R_0/|\lambda|$. The candidate disks in each row are disjoint, so we again obtain a permutation. Conversely, apply the same diagonal dominance and contraction estimates on each closed complex polydisk, omitting the positivity and sign checks. Whenever $|\lambda|\ge2$, we have $|t^2/(1-t)|\le|t|$, and the bound here automatically meets this requirement. All permutations are admissible.

This labeling comes with explicit limits and corresponding kernel vectors and applies for large $|\lambda|$. Near $\lambda=1$, it does not justify assuming that the same global labeling persists along different paths of continuation.

## 6 The number of positive solutions can first increase and then decrease

**Counterexample** Fix the following rational matrix, whose third entry remains unchanged as $\lambda$ varies.

$$
C=\begin{pmatrix}
0&1&1-10^{-9}&2\\
1&0&2&2\\
12&2&0&1\\
2&2&1&0
\end{pmatrix}.
$$

The edges of the graph are $1\to3,\ 2\to1,\ 3\to4,\ 4\to3$, and there is only one cycle. We have $R=15,\ g=10^{-9}$, so Theorem B guarantees exactly two positive completions for every $\lambda\ge6\cdot10^{10}$. Yet at $\lambda=1000$ there are at least four distinct simple positive solutions. The following table lists approximate values of $s=x/\lambda$, not certified interval endpoints.

| $s_1$ | $s_2$ | $s_3$ | $s_4$ |
|---:|---:|---:|---:|
| $4.0113\cdot10^{-9}$ | $5.0241\cdot10^{-9}$ | $1.5058\cdot10^{-8}$ | $5.0241\cdot10^{-9}$ |
| $6.1098\cdot10^{-9}$ | $9.0512\cdot10^{-9}$ | 0.999991992 | 0.999993995 |
| 0.999991980 | 0.999997665 | 0.004007301 | $9.0554\cdot10^{-9}$ |
| 0.999984863 | 0.999996519 | 0.999983973 | 0.716218879 |

**Certification method** Take the coefficient matrices $M_j=\operatorname{diag}(d^{(j)})-\operatorname{diag}(\eta^{(j)})C$ obtained by row scaling in Section 4.1 and set $F=(\det M_j)_{j=1}^4$. [positive_count.py](../../checks/positive_count.py) gives four rational centers $v$ with denominator $10^{48}$ and a radius $\epsilon=10^{-25}$. The closed boxes are pairwise disjoint and contained in $(0,1)^4$. For $Y=F'(v)^{-1}$, rational arithmetic verifies that

$$
\|YF(v)\|_\infty<\epsilon/4,\qquad
\|Y\|_\infty L\epsilon<1/4,
\qquad
L=\max_j\sum_{\alpha}|[s^\alpha]F_j|\,|\alpha|(|\alpha|-1).
$$

Thus $s\mapsto s-YF(s)$ maps each box into itself and is a contraction there, so each box contains a unique simple zero. To verify positivity, consider each component $p$ of $\operatorname{adj}(M_j)e_j$. The computation gives $p(v)>\epsilon\sum_\alpha |[s^\alpha]p|\,|\alpha|$, so each component is strictly positive throughout the box. At the root, these columns give the required partner. We have neither assumed that the total number of solutions is exactly four nor used floating-point arithmetic to determine signs.

The four simple roots admit local continuation as the ratio varies, so the threshold is strictly less than $1000$. Together with Theorem A, this shows that for the same fixed $C$, successive intervals exhibit two solutions, at least four solutions, and two solutions. The limiting cycle count cannot control the maximum number of solutions over the entire parameter range.

## 7 Sources and limitations of the results

Log-convexity of the spectral radius of positive matrices belongs to the classical theory. See [Altenberg's account of Kingman's theorem and the conditions for strictness](https://arxiv.org/abs/1208.1036). We have computed directly the directional derivatives and strictness properties needed here. The threshold, local branches, and cycle count arise from the special form of this problem, in which all columns share the same diagonal entries. The large-ratio bound is sufficient and is not claimed to be optimal. There are no strictly positive solutions at the original value $\lambda=1$ of the coincidence spectrum. This chapter solves its parameterized version.
