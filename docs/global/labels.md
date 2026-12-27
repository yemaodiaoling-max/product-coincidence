# Components with prescribed support via a rank-one update

[Contents](../README.md) · D104 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/labels.md)

The opening screen of the [interactive experiment on components](../../demos/components.html) presents the following construction. It requires only rational numbers, with no limits or genericity assumptions.

Let $n\ge3$. Write $b_j$ for column $j$ of $B$ and $\mathbf1$ for the all-ones column vector. Given a prescribed proper subset $S\subsetneq[n]$, we seek to choose $A$ so that
$$
 AB=A\circ B
 \iff
 \begin{cases}
 b_j\in\mathbb C(2e_j-\mathbf1),&j\in S,\\
 b_j=0,&j\notin S .
 \end{cases}
$$
This simultaneously specifies which columns may be nonzero, the direction of each such column, and the fact that the remaining columns cannot become nonzero.

## 1 All we need is a row of numbers summing to one

Choose the entries so that $\sum_j r_j=1$, with each $r_j$ avoiding $0,2$ and equal to 1 precisely when $j\in S$. Put $s=|S|$. The following choices work.

| Case | Entries indexed by $S$ | Remaining $n-s$ entries |
|---|---|---|
| $s=0$ or $s\ge2$ | 1 | All equal to $(1-s)/(n-s)$ |
| $s=1$ | 1 | $n-2$ entries equal to 3, with the last equal to $-3(n-2)$ |

The single-column case is exceptional only because the remaining entries must sum to zero. Put
$$
A=2I+\mathbf1 r^T.
$$
Each row is obtained by copying $r^T$ and then adding 2 to the diagonal entry. The determinant is $3\cdot2^{n-1}$. For example, in order four with $S=\{1,2,4\}$, we have
$$
r^T=(1,1,-2,1),\qquad
A=\begin{pmatrix}3&1&-2&1\\1&3&-2&1\\1&1&0&1\\1&1&-2&3\end{pmatrix},
\qquad B=\begin{pmatrix}
1&-1&0&-1\\-1&1&0&-1\\-1&-1&0&-1\\-1&-1&0&1
\end{pmatrix}.
$$
The diagonal example in the interactive experiment also has its third column switched off. That column can still be switched back on. The pair of matrices above preserves the position of the zero column while making it impossible to switch that column back on without changing $A$.

## 2 Why each column switch works as prescribed

Consider only column $j$. Suppress the subscript by writing $b=b_j$, and use $b(i)$ to denote its entry in position $i$. Put $w=r^Tb$. Since $Ab=2b+\mathbf1w$, the $n$ scalar equations become
$$
r_j b(j)=w,\qquad (2-r_j)b(i)=-w\quad(i\ne j).
$$
If $w=0$, the entire column vanishes. Substituting the entries given by these equations back into the definition of $w$ gives
$$
w=w-\frac{1-r_j}{2-r_j}w.
$$
Thus a nonzero column requires $r_j=1$, in which case the solutions are precisely $b=w(2e_j-\mathbf1)$. Equivalently,
$$
K_j=A-\operatorname{diag}(Ae_j),\quad
\det K_j=-r_j(2-r_j)^{n-2}(1-r_j).
$$
The latter formula follows by applying the rank-one determinant formula to $\operatorname{diag}(2-r_j,\ldots,-r_j,\ldots,2-r_j)+\mathbf1r^T$.

## 3 How one point establishes the existence of an entire component

Set $w=1$ for every permitted column. For fixed $B$, row $i$ of the left-hand matrix, denoted by $a_i$, is subject to the following $s$ constraints
$$
a_i(b_j-B_{ij}e_j)=0\quad(j\in S).
$$
The coefficient vectors are $(2-B_{ij})e_j-\mathbf1$. Suppose there is a linear relation among them. Examining any coordinate outside $S$ first shows that the coefficients sum to zero. Examining each $j\in S$ in turn then shows that all coefficients must vanish, since $2-B_{ij}$ takes only the values 1 and 3. The empty set also satisfies this independence condition.

From now on, closures are taken in the sense of complex algebraic geometry. Allow the columns of $B$ indexed by $S$ to vary freely, subject to their remaining nonzero and the constraints above remaining independent for every row. Keep the other columns zero. This gives a nonempty open subset of $\mathbb A^{ns}$. Adjoining the corresponding matrices $A$ gives a vector bundle of rank $n(n-s)$ over this open subset. Locally, one need only choose nonvanishing minors and solve for $s$ entries in each row. The total space is smooth and irreducible, of dimension
$$
ns+n(n-s)=n^2.
$$
One step remains. Could this total space be merely part of a larger component of the full solution set?

At the point just constructed, for every $j\notin S$ the determinant $\det K_j$ is nonzero. Retaining these inequalities together with the nonvanishing of the active columns and the independence of the constraints on each row gives a nonempty relatively open subset of the full solution set. On this subset, every column outside the label is forced to vanish, so the subset is precisely a nonempty open subset of the vector bundle above. Its closure is therefore a global irreducible component, denoted by $X_S$. This also gives a smooth point lying on this component alone. To prove that the entire stratum obtained by requiring only the nonvanishing of the active columns, without requiring independence of the constraints on each row, also lies in this component, we still need the upper bound in [Proper labels](../core/classification.md).

Different choices of $S$ give different generic column supports, so these components are distinct. The matrix $A$ in the construction is invertible, so a general point of each component has no zero row. Applying the involution $(A,B)\mapsto(B^T,A^T)$ gives another $2^n-1$ components. Moreover, $(I,I)$ lies on none of the components just listed. Thus, for $n\ge3$, we obtain directly
$$
\#\operatorname{Irr}\Gamma^{(n)}_0\ge (2^n-1)+1+(2^n-1).
$$

In order three, this gives a lower bound of 15, whereas the actual count is 21, as shown in [37](order-three.md). From order four onward, replacing the inequality by equality requires the separate exclusion argument in the [classification in all orders](../core/classification.md). The case $S=[n]$ cannot be accommodated under the condition $\sum r_j=1$, which limits the scope of the construction. For $n=2$, prescribing a single column forces the sole remaining entry to be zero, defeating the construction. In order two, the one-sided degeneration is apparent directly from $A_{12}B_{21}=A_{21}B_{12}=0$, and the present construction does not cover it.

## 4 A further application distinguishing active columns from permitted columns

Keep $A$ fixed and switch off some of the columns indexed by $S$, retaining only those indexed by $T\subseteq S$. The resulting point lies on all the components
$$
X_P,\qquad T\subseteq P\subseteq S
$$
in this interval. Necessity follows from the identical vanishing of the columns outside $P$ and of the determinants indexed by $P$. For sufficiency, simply fill the positions indexed by $P\setminus T$ with small nonzero multiples of $2e_j-\mathbf1$. The row constraints remain independent, and we can then pass to the limit. The closure of the vector bundle constructed in Section 3 is precisely $X_P$.

**We do not even need to know the global list in advance.** In a neighborhood of this point, the matrices $K_j$ indexed outside $S$ remain invertible. For $j\in S$, choose a minor of order $n-1$ that is nonzero at the point. Solve for $n-1$ components of $b_j$, leaving one scale parameter $z_j$ and one equation
$$
z_j\,f_j(A)=0,\qquad f_j(A)=\det K_j(A).
$$
Here we may divide the equation by a factor that is nowhere zero in the neighborhood. This is the Schur complement obtained by ordinary elimination. We may take $z_j$ to be the component in position $j$ itself, since this component of the kernel vector is nonzero and hence the other $n-1$ columns are independent.

The differentials of these $f_j$ are linearly independent at the constructed point. Restrict to the family of rank-one updates satisfying $\sum r_i=1$. The entries $r_j$ for $j\in S$ can vary independently, with just one position outside $S$ used to adjust the sum. By the determinant formula, at $r_j=1$ we have $df_j=dr_j$ upon restriction to this family. Thus the $f_j$ can simultaneously serve as part of a system of analytic coordinates on the space of matrices $A$.

The scale factors indexed by $T$ are nonzero, forcing the corresponding $f_j=0$. The remaining $q=|S|-|T|$ pairs are independent of one another. In the notation of complex analytic germs, the original equations at this point are equivalent to
$$
(\mathbb C^{\,n^2-q},0)\ \times
\prod_{j=1}^q\big(\{(z,f):zf=0\},0\big).
$$
There are exactly $2^q$ irreducible local branches. We have already constructed the same number of distinct global irreducible components through this point. Each global component accounts for at least one local branch, and distinct global components cannot share a local branch. Hence exactly $2^q$ global components pass through the point, in one-to-one correspondence with the interval above. This holds for $n\ge3$ and does not depend on the classification in all orders.

We can also exclude other global components directly. In a Zariski open neighborhood, simultaneously retain invertibility outside $S$ and nonvanishing on $T$, and require all the candidate directions obtained by the elimination above to preserve the independence of the constraints on each row. The latter condition holds for the full collection of directions chosen at the constructed point and hence for every subset. Every solution in this neighborhood lies in the vector bundle of Section 3 corresponding to its actual support $P$. Thus the neighborhood is already covered by the $2^q$ components listed above.

We can also exhibit these crosses directly by taking a slice. Fix the columns indexed by $T$ and keep the columns outside $S$ zero. For each $j\in S\setminus T$, replace $r_j$ by $1+x_j$ and take column $j$ to be $z_j(2e_j-\mathbf1)$. Choose one position outside $S$ and subtract $\sum x_j$ from its entry so that the entire row still sums to 1. Put $F(A,B)=AB-A\circ B$. Direct multiplication gives
$$
F(A,B)e_j=z_jx_j(3\mathbf1-2e_j)\quad(j\in S\setminus T).
$$
The difference vanishes identically in all other columns. This $2q$-dimensional affine slice cuts out exactly $q$ independent crosses. This is only an explicit slice. It is the elimination above that proves that the slice captures the entire local branch structure.

For example, in order four, take $S=1101,T=1000$. The components through the point are precisely $1000,1100,1001,1101$. Only the first column is actually active. If instead we take $A=I$ and a diagonal $B$ with only the first column active, we can complete the support to $1111$, and the number of components becomes 8.

## 5 Verification

[geometry_examples.py](../../checks/geometry_examples.py) enumerates all 498 proper subsets for $3\le n\le8$ and uses exact rational arithmetic to check the original equation, the determinant of $A$, the determinants of the individual $K_j$ and the dimensions of their permitted direction spaces, and the rank of the coefficient matrix for each row. The algebraic proof above covers arbitrary orders.
