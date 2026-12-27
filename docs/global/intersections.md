# Intersections of components and the defining ideal

[Contents](../README.md) · D076 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/global/intersections.md)

Let $n\ge4$ and take $\mathbb C$ as the ground field. We use the results of the [classification in all orders](../core/classification.md) with all weights equal to one.

$$
\Delta(A,B)=AB-A\circ B,\qquad
K_j(A)=A-\operatorname{diag}(Ae_j),\qquad
N_i(B)=B-\operatorname{diag}(B_{i,*}).
$$

Let $X_S$ denote the closure of the set of solutions for which the set of nonzero columns of $B$ is exactly $S$, and let $Y_T$ denote the closure of the set of solutions for which the set of nonzero rows of $A$ is exactly $T$. Only proper subsets are used in either family. Write $P$ for the main component. Here $Y_T$ is the component denoted by $X_T^\vee$ in [Component membership](membership.md). We use set subscripts to distinguish these components from the determinantal varieties indexed by order.

## 1 Results from the global theorem needed here

The following three observations connect the global classification of irreducible components with the computation of their intersections.

1. At a general point of $X_S$, the matrix $A$ is invertible, and $K_j$ has a one-dimensional kernel for $j\in S$. The former assertion follows from $(I,0)\in X_S$, and the latter from the kernel dimension at the same point and the identical vanishing of the determinant on $X_S$. For $j\notin S$, the matrix is generically invertible. Otherwise, one could add a nonzero column at a general point and gain at least one dimension, contradicting the dimension of the full solution set. The same argument applies after interchanging and transposing the two matrices.
2. For $B$ with its $|S|$ active columns fixed, the constraints on each row of $A$ are generically independent, as shown in [Proper labels](../core/classification.md). On $P$, all kernels on both sides are generically one-dimensional, as can be checked at $(I,I)$.
3. On $P$, the ideal of the equations defines a reduced scheme near the pair of identity matrices, as shown in [41](../local/velocities.md) and [46](../local/diagonal.md). On the remaining components, observations 1 and 2 show that the differential has full rank at a general point. Thus every component is generically reduced. Both the full ideal and the ideals obtained by prescribing in advance which columns of $B$ may be nonzero are defined by the expected number of equations and have pure dimension $n^2$. They are therefore complete intersections. For a column restriction, the height theorem gives the same dimension lower bound as for the ambient solution set. Each component is therefore an ambient component. At its generic point the ambient local ring is already a field and the extra equations vanish there. Since complete intersections have no embedded associated primes, all these ideals define reduced schemes.

All intersections below are taken with their reduced structure. We do not use the radicality of these ideals to infer that the sum of two prime ideals must also be radical.

## 2 First impose zeros on both sides simultaneously

Fix $K,T\subseteq[n]$. Let $\rho_K$ set the columns of $B$ outside $K$ to zero, and let $\pi_T$ set the rows of $A$ outside $T$ to zero. Put
$$
p=n-|T|,\qquad q=n-|K|.
$$
Every irreducible component is invariant under independent rescaling of the rows and columns and remains so when some scale factors are allowed to vanish. Thus, for any irreducible component $Z$, the image $\pi_T\rho_K(Z)$ is precisely the closed subset of $Z$ on which the corresponding rows and columns vanish, and is itself irreducible.

If $p,q>0$, every $K_j$ has a zero row and every $N_i$ has a zero column. Both determinant conditions in [Component membership](membership.md) then hold automatically. Hence
$$
\begin{aligned}
R_{T,K}
&=\{(A,B)\in\Gamma_0:A_{T^c,*}=0,\ B_{*,K^c}=0\}\\
&=X_K\cap Y_T=\pi_T(X_K).
\end{aligned}
$$
This set is irreducible. At a general point, restoring the $p$ deleted rows involves exactly $pq$ parameters. Thus
$$
\boxed{\dim R_{T,K}=n^2-pq .} \tag{1}
$$

**If we also require membership in the main component**, the following uniform formula holds for all $p,q\ge0$
$$
\boxed{\dim\pi_T\rho_K(P)=n^2-\max\{p+q,pq\}.} \tag{2}
$$

We divide the proof into three cases.

- $p=0$ or $q=0$. At a general point of the main component, the retained data determine a unique direction for each missing vector, so the only parameters in the fiber are the $p+q$ scale factors.
- $p=1,\ q\ge1$. At a general point of the main component, after one row is deleted, the $n-1$ equations imposed on each column to be restored remain independent. The next paragraph proves this assertion. Thus the direction of each missing column is unique. Once these directions have been restored, the kernel for the originally missing row is also a single line. Hence the general fiber has dimension exactly $1+q$. To compute its dimension, it suffices to consider the locus where the scale factors are nonzero. The case $q=1$ follows by interchanging and transposing the two matrices.
- $p,q\ge2$. Every partial solution with the support restrictions above admits a completion by the missing nonzero directions, as shown by the top Chern class calculation in the paper on component membership. If any of the retained vectors are themselves zero, we include them among the vectors to be restored. Thus $\pi_T\rho_K(P)=R_{T,K}$, and (1) applies.

**Full rank persists after deletion of any prescribed row.** For $K_j$, it suffices to show that every coordinate of a general left kernel vector is nonzero. Taking $A=I$ verifies this for coordinate $j$. For $i\ne j$, take $A=I+sE_{ji}$, $B=I-sE_{ji}/(1-s)$, with $s\ne0,1$. Then in $K_j$, row $j$ is $s e_i^T$ and row $i$ is $e_i^T$, and the left kernel is spanned by $e_j^T-se_i^T$. Thus each requirement separately defines a nonempty open subset of the main component, and irreducibility ensures that all the requirements can be met simultaneously. Deleting a row leaves rank $n-1$ if and only if the coefficient of that row in the unique row relation is nonzero.

Consequently, when vectors are missing on both sides and exactly one vector is missing on one of them, the points of $R_{T,K}$ that lie on the main component form an irreducible closed subset of codimension one. The possibility of completing each side separately does not guarantee a simultaneous completion. When at least two vectors are missing on each side, every point admits a simultaneous completion. The dimension of the space of direction parameters for a general completion is
$$
\max\{0,pq-p-q\}.
$$
Here general refers to a general point of the image of the main component under the projection. Even when this dimension is zero, there may be several solutions for the directions. The case $p=q=2$ is precisely the two-solution case discussed in [39](../completion/mixed.md), where the two sets of deleted indices are specifically required to coincide and the remaining data to be general.

## 3 The common intersection of any nonempty collection of components

Select some components $X_{S_a}$ and some components $Y_{T_b}$, and decide whether to include $P$. Put
$$
K=\bigcap_a S_a,\qquad T=\bigcap_b T_b,
$$
We take the empty intersection to be the full index set. As before, write $p=n-|T|,\ q=n-|K|$.

**The collection includes $P$.** The common intersection is precisely $\pi_T\rho_K(P)$. It is irreducible, and its dimension is given by (2). Indeed, all the relevant determinants vanish identically on $P$, so only the prescribed zero conditions remain to be imposed.

**The collection excludes $P$ and includes components from both sides.** The common intersection is precisely $R_{T,K}$. It is irreducible, and its dimension is given by (1).

**Only components on the $X$ side are selected.** Put $L=\bigcup_a S_a$ as well. The dimension of the common intersection is
$$
\boxed{n^2-|L\setminus K|.}
$$
If $L\ne[n]$, the common intersection is precisely $\rho_K(X_L)$ and is irreducible. Indeed, the columns outside $K$ must vanish, and all column kernels indexed by $L$ must be nonzero. We can therefore first restore the columns indexed by $L\setminus K$ and then set them to zero. The general fiber has exactly $|L\setminus K|$ scale parameters.

If $L=[n]$, there are exactly $n+1$ irreducible components, all of the same dimension, whose union is
$$
\boxed{\rho_K(P)\ \cup\ \bigcup_{i=1}^n R_{[n]\setminus\{i\},K}.}
$$
A point with a zero row belongs to one of the last $n$ components. If there is no zero row, all column kernels are nonzero, so the point can be completed to a point of $P$. The reverse inclusion follows from the determinant conditions for the individual columns. Every component has dimension $n^2-q$. On the first component, $A$ is generically invertible, whereas on each of the others exactly the prescribed row is generically missing. Thus no component is counted twice. If only components on the $Y$ side are selected, interchange and transpose the two matrices.

This determines the irreducible components and dimensions of all multiple intersections. Since every component contains the origin, recording only which intersections are nonempty yields nothing more than a simplex. It is the dimensions and the irreducible components of the intersections that retain the distinctions at issue here.

## 4 Expressing the classification as a prime decomposition of the ideal of the equations

In the complex polynomial ring $\mathcal R=\mathbb C[a_{ij},b_{ij}]$, let $I=(\Delta_{ij})$ and write $\mathfrak a_i$ for the ideal generated by the entries of $A$ in row $i$ and $\mathfrak b_j$ for the ideal generated by the entries of $B$ in column $j$. Put
$$
\begin{aligned}
P_S^B&=\left(I+\sum_{j\notin S}\mathfrak b_j\right):
             \left(\prod_{j\in S}\mathfrak b_j\right)^\infty,\\
P_T^A&=\left(I+\sum_{i\notin T}\mathfrak a_i\right):
             \left(\prod_{i\in T}\mathfrak a_i\right)^\infty,\\
P_*&=I:\left(\prod_i\mathfrak a_i\prod_j\mathfrak b_j\right)^\infty .
\end{aligned}
$$
The empty product is the unit ideal. For the saturation $J:L^\infty$, the condition $fL^k\subseteq J$ for some $k$ is necessary and sufficient for membership of a polynomial $f$. Here all the initial ideals to be saturated already define reduced schemes. Saturation retains precisely the components not contained entirely in $V(L)$, so the three formulas give the prime ideals of $X_S,Y_T,P$, respectively. In particular,
$$
\boxed{I=P_*\cap\bigcap_{S\subsetneq[n]}P_S^B
             \cap\bigcap_{T\subsetneq[n]}P_T^A.}
$$
This is an irredundant prime decomposition and can be used directly for elimination on any specified component. It does not provide a minimal generating set for each prime ideal.

## 5 The global Hilbert series and degrees

Give the variables in row $i$ weight $x_i$ and those in column $j$ weight $y_j$. The Koszul resolution of the complete intersection immediately gives
$$
H_{\mathcal R/I}(\mathbf x,\mathbf y)
=\frac{\prod_{i,j}(1-x_i y_j)}
{\prod_i(1-x_i)^n\prod_j(1-y_j)^n}.
$$
Setting all weights equal to $s$ gives
$$
H_{\mathcal R/I}(s)=\frac{(1+s)^{n^2}}{(1-s)^{n^2}}.
$$
By inclusion–exclusion over subsets as in [60](degrees.md),
$$
\deg X_S=\deg Y_S=(2^n-1)^{|S|},\qquad
\deg P=2(2^n-1)^n-2^{n^2}.
$$
Computing the series itself requires only the complete intersection property. What requires knowledge of the specific structure of the solution set is the irredundant prime decomposition by support obtained above, the degree of each component, and the formulas for intersections of arbitrarily many components.
