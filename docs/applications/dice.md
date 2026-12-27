# Partners for independent random variables

[Contents](../README.md) · D016 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/dice.md)

For the distribution of the common value of independent random variables conditional on their being equal, see [Hill's conflation](https://arxiv.org/abs/0808.1808). The additional constraint imposed here is that this distribution coincide exactly with that of the modular sum. Compare also the single-function equation of [Benoist](https://arxiv.org/abs/2205.08749), in which the convolution is evaluated at $2x$ and the square at $x$.

## 1 The Problem and Its Answer

A die has $n$ labels $0,1,\ldots,n-1$, with face probabilities $p_i>0$. The face probabilities of a second die are $q_i>0$. The dice are independent, and the pairs of rolls in successive rounds are independent and identically distributed. Consider two sampling rules.

- Roll both dice once and record the sum of their values modulo $n$.
- Roll both dice repeatedly until their values agree and record the common value.

**Conclusion** For every first die, there is exactly one partner die for which the two output distributions coincide. Uniqueness here means uniqueness of the probability table. Interchanging the dice preserves the required property. If the first die is nonuniform, the expected number of rounds under the second rule is strictly greater than $n$, and neither rule can yield a uniform distribution.

The problem uses addition modulo $n$. If the faces are labeled $1,\ldots,n$, identify $n$ with $0$. Under ordinary integer addition without modular reduction, even the supports of the two outputs generally differ.

## 2 Existence, Uniqueness, and Computation

Let $X,Y$ be the two values obtained in one round, and let $\alpha=\Pr(X=Y)=\sum_i p_iq_i$. The output distributions of the two rules are, respectively,

$$
r_k=\sum_j p_{k-j}q_j,\qquad
s_k=\frac{p_kq_k}{\alpha}.
$$

Let $C_p=(p_{k-j})_{k,j}$. The condition for equality is

$$
C_p q=\lambda\,\operatorname{diag}(p)q,\qquad
\lambda=1/\alpha.
$$

Accordingly, define

$$
T(p)_{kj}=\frac{p_{k-j}}{p_k},\qquad
q=\frac{v}{\sum_jv_j},\qquad
T(p)v=\rho(T(p))v,\quad v>0 .
$$

$T(p)$ is strictly positive. Perron's theorem guarantees a unique normalized positive eigenvector. Conversely, multiplying the eigenvalue equation by $\operatorname{diag}(p)$ and summing all the component equations gives $\rho(T)=1/\alpha$. This step ensures that the normalization obtained from the eigenvalue agrees with the actual match probability.

Thus $p\mapsto q$ is a real analytic involution on the interior of the probability simplex. The positive eigenvalue $\lambda$ is precisely the expected number of rounds under the second sampling rule. There is no need to compute the characteristic polynomial. Starting from any positive distribution, one may iterate $v\leftarrow T(p)v/\|T(p)v\|_1$.

**Correspondence with the matrix equation** Taking $A=C_p,B=C_q$ gives $AB=C_{p*q}$ and $A\circ B=C_{p\cdot q}$. All the column problems are translates of the same vector problem. The normalized column partner is precisely $C_q$. Since cyclic convolution is commutative, interchanging the partners already defines an involution here. Taking an additional transpose as in the original manuscript would change the index to $-j$.

## 3 Match Probability, Efficiency, and Uniformity

$C_p$ is a strictly positive doubly stochastic matrix. Applying the weighted arithmetic–geometric mean inequality to each row and then multiplying over all rows gives

$$
\prod_i(\lambda p_iq_i)=\prod_i(C_pq)_i
\ \ge\ \prod_j q_j^{\sum_i(C_p)_{ij}}=\prod_jq_j .
$$

The same holds with $p,q$ interchanged. Therefore

$$
\boxed{
\alpha\le\min\left\{
\left(\prod_i p_i\right)^{1/n},
\left(\prod_i q_i\right)^{1/n}
\right\}\le\frac1n .}
$$

If either die is nonuniform, then $\alpha<1/n$. If $p=q$, then $\alpha=\sum_i p_i^2\ge1/n$, so two identically distributed dice must both be uniform. Two nonuniform partners also satisfy
$\sum_i(p_i-1/n)(q_i-1/n)<0$. This is the precise meaning of negative correlation overall. It does not require the two dice to rank every pair of labels in exactly opposite orders of probability.

**A common uniform output is impossible for nonuniform partners** Suppose that $p*q$ is uniform. At every nonzero frequency, $\widehat p(k)\widehat q(k)=0$. Hence $\widehat p(k)\overline{\widehat q(k)}=0$. By Parseval's identity,

$$
\sum_i p_iq_i=\frac1n\sum_k\widehat p(k)\overline{\widehat q(k)}=\frac1n.
$$

The preceding bound forces both $p,q$ to be uniform. Thus, with a biased die, one cannot make both rules yield uniform samples.

**Savings from direct sampling** If only the output distribution of the second rule is required and the partner die is known and can be constructed, switching to the first rule requires only one round. Under the original rule, the number of rounds until a match has a geometric distribution with success probability $\alpha$. The saving is in the number of sampling rounds. This procedure neither generates the actual waiting time nor realizes any particular match.

## 4 A Six-Sided Example

Suppose that the first die has relative weights $(2,1,1,1,1,1)$. Try $(s,1,1,1,1,1)$ for the second die. Since scaling each input separately multiplies both sides by the same factor, the weights can be substituted directly. The convolution has value $2s+5$ at label $0$ and value $s+6$ at every other label. Hence

$$
\frac{2s+5}{2s}=s+6,\qquad
s=\frac{\sqrt{35}-5}{2},\qquad
\lambda=\frac{7+\sqrt{35}}{2}.
$$

This gives a positive solution, which is exhaustive by uniqueness. There is no need to assume that all solutions have this symmetry. The probabilities of the two dice and their common output distribution are

| Label | First die | Partner | Output under both rules |
|---|---:|---:|---:|
| 0 | $2/7$ | $s/(s+5)$ | $2s/(2s+5)$ |
| Each other label | $1/7$ | $1/(s+5)$ | $1/(2s+5)$ |

A match takes approximately $6.45804$ rounds on average. Given the first die, the second can be computed from the column spectral problem, and both the output distribution and the waiting time have explicit interpretations.

## 5 The Inverse Problem with One Unspecified Face

Assume $n\ge2$. Suppose that the relative weights $a_1,\ldots,a_{n-1}>0$ of all faces of the first die except the face labeled zero are known, and that the weight of the zero face is $e^t$. After each adjustment, renormalize and use the unique partner. Given an expected number of rounds $L$, how many weights of the zero face are feasible?

**Theorem** There is a unique optimal weight. Let $L_*$ denote the minimum expected number of rounds. There is no solution below $L_*$, exactly one solution at the minimum, and exactly two solutions above it.

**Proof** Let $a_0=e^t$, $T_{ij}=a_{i-j}/a_i$, and $f(t)=\log\rho(T(t))$. The logarithmic slopes of the matrix entries are
$v_{ij}=\mathbf1_{i=j}-\mathbf1_{i=0}$. By the derivative formula in [14, Section 3](positive.md), $f''\ge0$, with equality requiring all diagonal slopes to be equal. But $v_{00}=0$ and $v_{11}=1$, so $f''>0$. As $t\to+\infty$, the entry $T_{11}=e^t/a_1$ tends to infinity. As $t\to-\infty$, the product $T_{01}T_{10}=a_{-1}/e^t$ tends to infinity. Now use $\rho(T)\ge\max\{T_{11},\sqrt{T_{01}T_{10}}\}$ and strict convexity. $\square$

For example, suppose that the other five faces of a six-sided die have equal weights and that a match is required to take $7$ rounds on average. Denote the relative weights of the zero faces of the two dice by $r,s$. Then

$$
r+s+4=7,\qquad 1+\frac5{rs}=7,
\qquad
\{r,s\}=\left\{\frac{3+\sqrt{17/3}}2,\frac{3-\sqrt{17/3}}2\right\}.
$$

The two choices for the first die are precisely partners of each other.

## 6 Allowing Some Faces Never to Appear

More generally, on a finite group, replace the sum of the values by the product $XY$ while retaining the match event $X=Y$. Require $\alpha>0$. If the two supports are $S,T$, then

$$
ST=S\cap T.
$$

In a finite group, $|ST|\ge\max(|S|,|T|)$, so $S=T=ST$, which must be a subgroup $H$. Conversely, if the support of the first die is a subgroup, the positive-matrix construction within $H$ gives a unique partner, which one then extends by zero outside that group. If the support is not a subgroup, there is no partner at all.

Thus, in the example modulo six, the admissible supports are precisely $\{0\},\{0,3\},\{0,2,4\},\mathbb Z_6$. The upper bound on the match probability becomes $1/|H|$. On a nonabelian group, one must distinguish left and right convolution and reverse the order of multiplication when recovering the first die. On an abelian group one can apply the same partner map again.

## 7 Identifiability from the Output Alone

If the entire probability table of the first die is known in advance, the second die is unique. If the common output distribution is observed instead, uniqueness generally fails. For example, the five-sided output $(1/10,9/40,9/40,9/40,9/40)$ admits exactly two unordered solutions, both with expected waiting time $10$. For the proof and the classification of nearly uniform outputs in arbitrary order, see [17](inverse.md).
