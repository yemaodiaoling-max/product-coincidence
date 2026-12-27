# Linear operators determined by the solution relation

[Contents](../README.md) · D050 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/operators.md)

This article presents an optional algebraic extension. Let $V=M_n(\mathbb F)$, where $\mathbb F=\mathbb R$ or $\mathbb C$, and $n\ge2$. The given data consist of the relation
$$
\Gamma_0=\{(A,B):AB=A\circ B\}.
$$
Collect all scalar-valued bilinear forms that vanish identically on this set. Via the trace pairing, each such form can be viewed as a linear operator on matrices. Denote the space of these operators by $\mathcal S$.

**Conclusions.**

- The span of compositions of exactly three operators can send any given nonzero matrix to any prescribed matrix.
- To prescribe the images of all inputs simultaneously by a single linear combination, three steps suffice in order two, whereas exactly four steps are necessary from order three onward.
- In this example, neither of these minimum step counts changes if shorter compositions and the identity operator are also allowed.

These step counts refer to **composing operators and then taking linear combinations**. We do not claim that a single composition can realize an arbitrary map. Nor do these counts concern the lengths of chains of successive coincidences.

## 1 Recovering Operators from the Solution Relation

We begin with the space of bilinear forms that requires no additional identification
$$
\mathcal B=\{b:V\times V\to\mathbb F\text{ bilinear},\ b|_{\Gamma_0}=0\}.
$$

**Proposition.** $\mathcal B$ is precisely the span of the $n^2$ coordinate functions of $\Delta(A,B)=AB-A\circ B$, and these functions are linearly independent.

**Proof.** Write row $i$ of $A$ as $x_i^T$ and column $j$ of $B$ as $y_j$. Every bilinear form has a unique representation $\sum_{ij} x_i^T C_{ij} y_j$. Retain only row $i$ and column $j$. The coincidence relation then reduces to the single scalar condition
$$
x_i^T H_{ij}y_j=0,\qquad H_{ij}=I-e_j e_i^T.
$$
Thus, for every $y$, we have $C_{ij}y\in\langle H_{ij}y\rangle$. In particular, $\ker H_{ij}\subseteq\ker C_{ij}$, so we can define a map on $\operatorname{im}H_{ij}$ by $H_{ij}y\mapsto C_{ij}y$. This linear map preserves every line through the origin and is therefore a scalar multiple of the identity. Hence $C_{ij}=c_{ij}H_{ij}$. Distinct pairs $(i,j)$ correspond to distinct blocks, and for $n\ge2$ we have $H_{ij}\ne0$. The coefficients are therefore unique. $\square$

**A further identification.** A bilinear form naturally induces a linear map $V\to V^*$. To discuss composition, we must also identify $V^*$ with $V$. We use the nondegenerate bilinear pairing
$$
(A,B)\longmapsto\operatorname{tr}(AB).
$$
Even over the complex field, we use no conjugation here. For each $C=(c_{ij})$, define $T_C$ by
$$
\operatorname{tr}(A\,T_C B)=\sum_{ij}c_{ij}\Delta(A,B)_{ij}.
$$
Expanding entry by entry gives
$$
\boxed{T_C B=BC^T-(B\circ C)^T,\qquad
\mathcal S=\{T_C:C\in M_n\}.} \tag{1}
$$

If the inputs are already ordinary matrices, the trace pairing is given directly. If instead we start with an abstract vector space, a relation on ordered pairs, and a distinguished $I$, then for $n\ge3$ the [reconstruction in 22](../algebra/reconstruction.md) recovers the matrix units under the standard model assumption, with simultaneous relabeling as the only ambiguity. This also determines the pairing. The calculations below for order two presuppose standard matrix coordinates and do not apply the higher-order reconstruction result of Article 22 to order two. If one chooses an arbitrary alternative identification with the dual, the composition rules must be recomputed.

## 2 Three Earlier Lines of Investigation Yield the Same Operator Space

1. **Fixing one argument.** Write $W^{\perp_{\rm tr}}=\{A:\operatorname{tr}(AB)=0\ (\forall B\in W)\}$. The left partner space is precisely $(\mathcal S B)^{\perp_{\rm tr}}$, where $\mathcal S B=\{TB:T\in\mathcal S\}$.
2. **Two-sided linear completion.** Let $\mathcal S W=\operatorname{span}\{TB:T\in\mathcal S,B\in W\}$. Then $U\times W\subseteq\Gamma_0$ if and only if $U\subseteq(\mathcal S W)^{\perp_{\rm tr}}$. Thus the extremal theorem of [42](linear-sections.md) is equivalent to
$$
\boxed{\min_{W\ne0,\ \mathcal S W\ne V}
(\dim\mathcal S W-\dim W)=n-2.}
$$
Given $W$, simply take $U=(\mathcal S W)^{\perp_{\rm tr}}$ to obtain both implications. Equality is attained by $W=\langle E_{11}\rangle$. This gives the exact minimum increase in dimension under a single application.
3. **Local linearization.** At $(A,B)\in\Gamma_0$, the candidate first-order directions $(X,Y)$ of [43](linearization.md) are precisely those satisfying
$$
\operatorname{tr}(X\,TB)+\operatorname{tr}(A\,TY)=0\qquad(\forall T\in\mathcal S).
$$
For the entire line to consist of solutions, we must additionally require $\operatorname{tr}(X\,TY)=0$ for every $T$. Thus the same family of operators determines partners, first-order directions, lines, and two-sided linear spaces.

## 3 Exact Length versus Bounded Length

Write
$$
\mathcal S^m=\operatorname{span}\{T_1\cdots T_m:T_i\in\mathcal S\},
\qquad
\mathcal S^{\le m}=\sum_{a=0}^m\mathcal S^a,\quad \mathcal S^0=\mathbb F I_V.
$$
Here $I_V$ is the identity operator on the entire matrix space. Since $\mathcal S$ does not contain it, the distinction between these two notations is essential. We say that $\mathcal S^m$ is **transitive** if, for every $B\ne0$, we have $\mathcal S^mB=V$.

**Theorem.** Let $N=n^2$. The following table holds in $\operatorname{End}(V)=M_N$.

| Composition length $m$ | $\dim\mathcal S^m$ | Transitive |
|---|---:|---|
| $1$ | $n^2$ | No |
| $2$ | $n^3$ | No |
| $3$ | $n^4-\frac32n(n-1)(n-2)$ | Yes |
| $4$ | $n^4$ | Yes |

Moreover, $\mathcal S^{\le3}=\mathcal S^3$, and $\mathcal S^{\le2}$ is not transitive. Thus, for both exact and cumulative lengths, the minimum number of steps for transitivity is 3, and the minimum number of steps for spanning all operators is 3 when $n=2$ and 4 when $n\ge3$.

**Block decomposition.** Arrange $B$ by columns. Equation (1) gives
$$
T_{E_{ij}}=E_{ij}\otimes H_{ij}.
$$
This operator reads only column $j$ of $B$, namely $y_j$, and places $H_{ij}y_j$ in column $i$ of the output. In particular, for the identity operator to belong to $\mathcal S$, every diagonal block would have to be a scalar multiple of $H_{ii}=I-e_ie_i^T$, which is impossible.

For a fixed output block $i$ and input block $j$, the corresponding block of $\mathcal S^m$ is the linear span of the matrices
$$
H_{i a_1}H_{a_1a_2}\cdots H_{a_{m-1}j}.
$$
For each index path, multiplying the corresponding operators $T_{E_{ab}}$ places the path matrix in this block alone, with all other blocks zero. The blocks are therefore independent, and their dimensions can be added.

At length two, each block has $n$ generators
$$
H_{ia}H_{aj}=I-E_{ai}-E_{ja}+\mathbf1_{i=j}E_{aa}. \tag{2}
$$
They are linearly independent. If $i=j$, inspection of entry $(a,i)$ in a vanishing linear combination eliminates the coefficients for all $a\ne i$, leaving $H_{ii}^2\ne0$. If $i\ne j$, first proceed in the same way for $a\notin\{i,j\}$ and then inspect the two entries $(i,i),(j,j)$. Thus $\dim\mathcal S^2=n^3$.

Even with all lengths up to two allowed, one cannot obtain an arbitrary output from $E_{jj}$. For $i\ne j$, both the one-step and the two-step images in output block $i$ lie in $\langle e_j\rangle$, since $H_{ij}e_j=e_j$ and applying (2) to $e_j$ gives only $e_j$ or zero. At length zero, this block is zero. This proves the lower bound on the number of steps required for transitivity.

## 4 Exactly What Each Block Lacks at Length Three

With respect to the bilinear pairing $\langle Z,T\rangle=\sum_{a,b}z_{ab}T_{ab}$, let $\mathcal N_{ij}$ denote the annihilator of block $(i,j)$ at length three, that is, the set of all $Z$ that pair to zero with every path matrix in that block. Then
$$
\boxed{
\begin{aligned}
\mathcal N_{ii}
&=\{Z:Z^T=Z,\ z_{aa}=0\ (\forall a),\ Ze_i=0\},\\
\mathcal N_{ij}
&=\{p\mathbf1^T-\mathbf1p^T:p_i=p_j=0\},\quad i\ne j .
\end{aligned}} \tag{3}
$$

**Verification.** Let $\tau=\operatorname{tr}Z$. Expanding $H_{ia}H_{ab}H_{bj}$ shows that the condition is the following identity for all $a,b$
$$
0=\tau-z_{ai}-z_{ba}-z_{jb}
+\mathbf1_{b=i}z_{aa}+\mathbf1_{a=j}z_{bb}
+(\mathbf1_{i=j}-\mathbf1_{b=i}\mathbf1_{a=j})z_{ab}. \tag{4}
$$

If $i=j$, first take $a=b=i$ to obtain $z_{ii}=\tau$. For $h\ne i$, successively taking $(a,b)=(h,h),(h,i),(i,h)$ gives
$$
z_{hi}+z_{ih}=\tau,\qquad z_{hh}=z_{ih}=z_{hi}.
$$
Consequently, $\tau=z_{ii}+\sum_{h\ne i}z_{hh}=\tau+(n-1)\tau/2$, which forces $\tau=0$. Equation (4) now requires only symmetry on the remaining indices. Conversely, direct substitution verifies the identity.

If $i\ne j$, write $p_a=z_{ai},\ q_b=z_{jb},\ s=z_{ji}$. Successively taking $(a,b)=(i,i),(j,j),(i,j)$ gives
$$
z_{ii}=z_{jj}=\tau-s,\qquad s=\tau-z_{ii}-z_{jj}.
$$
Thus $s=\tau,\ z_{ii}=z_{jj}=0$. Next, taking $a=i,\ b=h\notin\{i,j\}$ gives $p_h+q_h=\tau$. Taking $a=b=h$ gives $z_{hh}=0$. All diagonal entries are now zero, so $\tau=s=0$, $p_i=p_j=0$, and $q=-p$. Substitution into (4) yields $z_{ba}=p_b-p_a$ for all $a,b$. The converse also follows directly. This proves (3).

**Dimension count.** Each diagonal block has codimension $\binom{n-1}{2}$, and each off-diagonal block has codimension $n-2$. The latter follows because $p\mapsto p\mathbf1^T-\mathbf1p^T$ is injective under the restriction $p_i=p_j=0$. There are $n$ diagonal blocks and $n(n-1)$ off-diagonal blocks, so the total deficit is
$$
n\binom{n-1}{2}+n(n-1)(n-2)=\frac32 n(n-1)(n-2).
$$

**Why transitivity already holds.** Neither type of space in (3) contains a rank-one matrix. In a nonzero symmetric matrix with zero diagonal, any nonzero off-diagonal entry gives a nonzero principal minor of order two. The same holds for a nonzero skew-symmetric matrix. If some $B\ne0$ satisfied $\mathcal S^3B\ne V$, there would be a nonzero row functional annihilating all outputs. Choose a nonzero block $x_i^T$ of this functional and a nonzero column $y_j$ of $B$. Since each path can be isolated, we must have $x_i y_j^T\in\mathcal N_{ij}$, a contradiction.

**Why cumulative lengths give the same result.** Every $Z$ in (3) annihilates the corresponding $H_{ij}$ and the matrices in (2). For a diagonal block, this follows because $Z$ has zero diagonal and vanishes in row and column $i$. For an off-diagonal block, use $p_i=p_j=0$ and $z_{ai}+z_{ja}=0$. In a diagonal block, $Z$ also annihilates the identity matrix of that block. Hence $\mathcal S^0,\mathcal S,\mathcal S^2$ are all contained in $\mathcal S^3$.

## 5 The Fourth Step Eliminates the Deficit

If $n=2$, the third power is already the full operator space. Now suppose $n\ge3$ and fix block $(i,j)$. Let $Z$ annihilate all four-step paths. Grouping them by their first factor gives
$$
Z_k=H_{ik}^T Z=(I-e_i e_k^T)Z\in\mathcal N_{kj}\qquad(\forall k).
$$
This amounts to replacing row $i$ of $Z$ by its difference with row $k$.

If $i\ne j$, take $k=i$. Then row $i$ of $Z_i$ is zero. By the difference representation in (3), a single zero row forces the entire difference matrix to vanish. Thus $Z$ can be nonzero only in row $i$. Now choose $k$ distinct from both $i,j$. Then $Z_k=Z$, and skew-symmetry gives $Z=0$.

If $i=j$, take $k=j$. By (3), the submatrix of $Z$ obtained by deleting row and column $j$ is symmetric, and column $j$ vanishes off the diagonal. For $k\ne j$, the row operation leaves this submatrix unchanged, yet it must also be skew-symmetric and hence zero. Thus $Z$ can be nonzero only in row $j$, and the skew-symmetry of $Z_k=Z$ again forces it to vanish.

Hence the annihilator of every block is zero. To handle $n=2$ or to pass to higher powers, choose a fixed-point-free permutation $\pi$. Then $\sum_i T_{E_{i,\pi(i)}}$ is a block permutation operator whose nonzero blocks $H_{i,\pi(i)}$ are all invertible. Thus $\mathcal S$ contains an invertible element, so once a power is the full operator space, every higher power is also the full operator space. This proves the theorem.

**The practical difference between three and four steps.** For $n\ge3$, choose the same block $i$ for the output and input, and choose two distinct indices $a,b$ different from $i$. By (3), this block of every three-step result satisfies $T_{ab}+T_{ba}=0$. It is therefore impossible to send $e_b$ in this block to $e_a$ while simultaneously sending $e_a$ to zero. By contrast, prescribing the image of a single nonzero input is always possible. Four steps allow arbitrary prescriptions for the images of an entire basis.

## 6 Exact Recalculation and Scope

Only two representative blocks need to be computed, one with identical initial and terminal indices and one with distinct indices. The following table was obtained by multiplying the integer matrices along each path and then performing linear elimination over the rationals.

| $n$ | Dimension at one step | Dimension at two steps | Dimension at three steps | Dimension at four steps |
|---:|---:|---:|---:|---:|
| 2 | 4 | 8 | 16 | 16 |
| 3 | 9 | 27 | 72 | 81 |
| 4 | 16 | 64 | 220 | 256 |
| 5 | 25 | 125 | 535 | 625 |

The calculation can be reproduced using Python and SymPy.

~~~python
from itertools import product
from sympy import eye, Matrix

def block_rank(n, m, j):
    I = eye(n)
    H = [[I - I[:, b] * I[a, :] for b in range(n)] for a in range(n)]
    words = []
    for middle in product(range(n), repeat=m-1):
        path = (0, *middle, j)
        T = I
        for u, v in zip(path, path[1:]):
            T = T * H[u][v]
        words.append(list(T))
    return Matrix(words).rank()

for n in range(2, 6):
    print(n, [n*block_rank(n,m,0)+n*(n-1)*block_rank(n,m,1)
              for m in range(1, 5)])
~~~

For matrices of order one, $\Delta$ vanishes identically, so the space of vanishing bilinear forms is zero, as is every power of positive length. The nontrivial results above start at $n\ge2$. We do not extend them to arbitrary characteristic. The proof for diagonal blocks in (4) uses the invertibility of $2$ and $n-1$.

## 7 Relation to Existing Theory

- **Transitive operator spaces.** Transitivity is equivalent to the absence of rank-one matrices in the annihilator. This is the order-one case of [Azoff’s criterion](https://doi.org/10.1090/memo/0357). The source used here to check this attribution is the restatement by Davidson, Marcoux, and Radjavi in [Transitive spaces of operators, p. 2](https://arxiv.org/pdf/0706.2449#page=2). We verify the relevant implication directly by blocks. The substantive calculation here is the determination of the two exact annihilators in (3).
- **Spans of products of exact length.** In [A quantum version of Wielandt’s inequality, pp. 1–2](https://arxiv.org/pdf/0909.5347#page=2), Sanz, Pérez-García, Wolf, and Cirac distinguish between the property that the images of each nonzero input under products of fixed length span the entire space and the property that products of fixed length span the entire matrix space. Both notions of step count and the possibility that they differ have precedents. We impose no quantum-channel normalization on our family of operators, so the channel results of that paper do not apply directly.
- **The case including the identity operator.** In column-ordered coordinates over the complex field, $T_{E_{ij}}^*=T_{E_{ji}}$, so $\mathbb C I_V+\mathcal S$ is an operator system. Its $m$th power is precisely $\mathcal S^{\le m}$. In [Connectivity for quantum graphs, Definition 3.1](https://arxiv.org/pdf/1911.00446#page=4), Chávez-Domínguez and Swift define connectivity in terms of whether some power spans the entire matrix space. We prove that this system is connected and determine the minimum length.
- **Dimension expansion.** In [Dimension expanders](https://doi.org/10.1016/j.jalgebra.2005.12.033), Lubotzky and Zelmanov study the multiplicative expansion of small subspaces under a family of operators. Section 2 gives an exact lower bound on additive expansion in a particular model, subject to the condition that the image space is not yet the entire space.

The relevant literature covers matrix product coincidence, transitive operator spaces, primitivity indices of matrix spaces, fixed-length generation, and connectivity of unital operator systems. No determination of the three-step annihilators or exact dimension formulas for this same family of operators $E_{ij}\otimes(I-e_j e_i^T)$ has been identified. The candidate for an original contribution here is this specific calculation and its connection with $\Gamma_0$. The general transitivity criterion, the fixed-length generation problem, and connectivity of operator systems all have an existing literature, and no claim of priority is made for them.
