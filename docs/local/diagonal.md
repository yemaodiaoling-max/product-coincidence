# Local algebra at diagonal points and intersections of branches

[Contents](../README.md) · D046 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/local/diagonal.md)

Consider the original equation $\Delta(A,B)=AB-A\circ B=0$ and denote its complex solution set by $\Gamma_0$. Let

$$
p=(I,D),\qquad D=\operatorname{diag}b^0,\qquad
T=\{i:b_i^0\ne0\},\quad Z=[n]\setminus T,\quad z=|Z|.
$$

[41](velocities.md) counted the local branches through this point. Two questions remain. Which irreducible components of the entire solution set correspond to these branches? When two or more branches intersect, how are functions on their intersection multiplied?

## 1 Results and an example of order four

For $n\ge4$, each local branch has a label $T\subseteq S\subseteq[n]$. The label $S$ records **the indices of the nonzero columns of $B$ in a general solution on this branch**. At the intersection point itself, some columns may degenerate to zero. Denote the branch by $W_S$.

1. If $S\ne[n]$, then $W_S$ is precisely the part of the previously identified zero-column component $\mathcal X_S$ near $p$. If $S=[n]$, the branch is the one that covers general off-diagonal data.
2. Each branch has dimension $n^2$. The intersection of two branches satisfies
   $$
   \boxed{\dim_p(W_S\cap W_{S'})=n^2-|S\triangle S'|.}
   $$
   Here the symmetric difference counts the column indices selected by exactly one of the two labels. Branches whose labels differ by exactly one column meet in codimension one. The resulting adjacency graph is a cube of dimension $z$.
3. Functions on the entire local solution set can be recovered from functions on the individual branches. For formal power series, it suffices to check that the functions on each pair of adjacent branches agree on their intersection. Section 5 gives the full ring structure.
4. The number of local branches through this point is $2^z$. The local multiplicity is a different quantity, given by
   $$
   \boxed{e_p(\Gamma_0)=2^{n-z}3^z.}
   $$
   Multiplicity measures the algebraic complexity of a solution set at a point. A smooth point has multiplicity one, whereas even a single irreducible singular branch may have higher multiplicity.

For example, in order four, take $D=\operatorname{diag}(1,1,0,0)$. The third and fourth columns of $B$ each admit a choice.

| Label $S$ | Additional columns allowed to be nonzero in a general solution | Dimension of the branch | Local multiplicity of the branch |
|---|---|---:|---:|
| $\{1,2\}$ | None | 16 | 4 |
| $\{1,2,3\}$ | Third column | 16 | 8 |
| $\{1,2,4\}$ | Fourth column | 16 | 8 |
| $\{1,2,3,4\}$ | Third and fourth columns | 16 | 16 |

The four branches form a square. Adjacent branches intersect in dimension 15, diagonally opposite branches intersect in dimension 14, and the common intersection of all four branches also has dimension 14. The total multiplicity at the point is $4+8+8+16=36$.

## 2 Two choices for a single column

Near $p$, write, as in [41, Section 8](velocities.md),

$$
A=\operatorname{diag}(1+\alpha_i)(I+X),\qquad
B=(I+Y(X))\operatorname{diag}(b^0+\beta).
$$

Both $X,Y$ have zero diagonal. Solving the off-diagonal equations for each column of $B$ first gives $Y$ as a known analytic function satisfying $Y(X)=-X+O(\|X\|^2)$. Define

$$
f_i(X)=-(XY(X))_{ii}=q_i(X)+O(\|X\|^3),\qquad
q_i(X)=\sum_{j\ne i}x_{ij}x_{ji}.
$$

Here we have chosen the sign opposite to that of $F_i$ in Article 41. The remaining equations are precisely

$$
f_i=0\quad(i\in T),\qquad
\beta_j f_j=0\quad(j\in Z). \tag{1}
$$

For $S\supseteq T$, set

$$
J_S=(f_i:i\in S)+(\beta_j:j\notin S),\qquad W_S=V(J_S).
$$

For a column whose index belongs to the label, we impose $f_i=0$, thereby allowing the column to be nonzero. Columns whose indices lie outside the label are set to zero outright. For $n\ge4$, Article 41 has already shown that each $W_S$ has only one local analytic branch. The same holds for proper subsets in order three, whereas the full label in order three must be further decomposed into eight branches. The algebraic calculations below will also establish independently the irreducibility of the branches corresponding to these proper subsets and of all the branches in higher orders.

## 3 Why the local and global labels agree

First suppose that $n\ge3,\ S\subsetneq[n]$. Write $H_{ij}=I-e_je_i^T$. For $B$, denote column $j$ by $b_j^{\rm col}$. The original equation requires row $i$ of $A$, denoted by $a_i^T$, to satisfy

$$
a_i^T H_{ij} b_j^{\rm col}=0\qquad(j\in S).
$$

Let $\mathcal X_S$ be the closure of the following family of solution pairs. The columns of $B$ outside $S$ are zero, those indexed by $S$ are nonzero, and for each $i$ the $|S|$ constraint vectors $H_{ij} b_j^{\rm col}$ are linearly independent. First choose these columns and then choose each $a_i$. The base is an open subset of an affine space of dimension $n|S|$, and the fibers are linear spaces of dimension $n(n-|S|)$. Whenever nonempty, this family is irreducible of dimension $n^2$.

**Verification that the family meets the general locus of $W_S$.** Choose a zero-diagonal matrix $R$ whose off-diagonal entries are all nonzero and which satisfies $q_i(R)=0\ (i\in S)$. In order four and higher, one can assign alternating weights around each four-cycle and then take a general linear combination so that every edge weight $r_{ij}r_{ji}$ is nonzero and the sum of the incident edge weights at each vertex is zero. In order three, we may arrange that $S$ is contained in $\{1,2\}$ and assign the weights $1,-1,-1$ to the edges $12,13,23$, respectively. The empty set is also allowed.

The differential of the map $R\mapsto(q_i(R))_{i\in S}$ at this point is surjective. Varying either of the two entries associated with an edge produces a nonzero multiple of $(e_i+e_j)|_S$. These columns span the target space because the complete graph contains a triangle and the rows of its unsigned incidence matrix are linearly independent. Extending $f_i(tR')/t^2$ analytically to $t=0$ and applying the implicit function theorem gives $X(t)=tR+O(t^2)$ such that $f_i(X(t))=0$ holds for $i\in S$.

For each column indexed by $S$, choose a nonzero diagonal entry close to its value at the base point and factor out these independent column scalings. It suffices to examine the columns of $I+Y(X(t))=I-tR+O(t^2)$.

- If $i\notin S$, the constraint vectors tend to distinct vectors $e_j$.
- If $i\in S$, the vectors for the remaining indices $j\ne i$ tend to $e_j$. After division by $t$, the vector indexed by $i$ tends to $-R_{\bullet i}$, which is nonzero in every position $k\notin S$ and is therefore independent of the preceding vectors.

Thus $W_S$ contains a nonempty relatively open subset of the full-rank family described above. By local irreducibility, $\mathcal X_S$ contains the entire germ of $W_S$ and, in particular, contains $p$. The solution set has local dimension $n^2$ at $p$, so this irreducible closed family of dimension $n^2$ is already a global irreducible component.

**No additional branches arise near $p$.** In the global closure $\mathcal X_S$, the columns outside $S$ vanish identically, and for every column indexed by $S$ we must also have $\det M_i(A)=0$, where $M_i(A)=A-\operatorname{diag}(Ae_i)$. Near $p$, the principal submatrix obtained by deleting the corresponding row and column is invertible. Row scaling and elimination show that $\det M_i(A)$ equals $f_i$ times a nowhere-vanishing analytic function. Hence $(\mathcal X_S,p)=(W_S,p)$.

**The full label.** For $n\ge4$, [41, Section 7](velocities.md) shows that $W_{[n]}$ projects onto a set containing a nonempty Euclidean open subset of the off-diagonal data space for $A$. The global component containing this branch therefore dominates that space. The proof was originally given at $(I,I)$. On passing to $(I,D)$, the set of $X$ satisfying all the equations $f_i=0$ remains exactly the same, and one need only choose nonzero column scalings close to the corresponding entries of $D$. Together with the uniqueness result of [36](../completion/monodromy.md), this identifies the branch with the germ of $\mathcal P_n$. The reverse inclusion again follows from all the equations $\det M_i(A)=0$. The only use of the results of Article 36 in the present article is to identify the full label with the unique principal component of Article 36. The full label in order three is classified directly by [37](../global/order-three.md) and Article 41.

**A global restriction.** In order four and higher, the global irreducible components through $(I,0)$ consist of the $2^n-1$ components $\mathcal X_S$ and one principal component. All the components through $(0,I)$ are obtained by applying the flip. The two lists have only the principal component in common. If $A$ is any invertible diagonal matrix, then $B$ must be diagonal, and independent scaling of the rows of $A$ brings us back to $(I,D)$. These scalings preserve the column labels. The flip transports each column label to the dual row label. Thus any as yet undiscovered component cannot contain a solution in which either matrix is invertible and diagonal. This does not rule out additional components that avoid all such points.

## 4 A local algebra for all labels

For now, assume that $n\ge3$. Regard the coordinates as formal power series centered at the base point and write

$$
R=\mathbb C[[\alpha,\beta,(x_{ij})_{i\ne j}]],\qquad
\mathcal A=R/(f_i\ (i\in T),\ \beta_j f_j\ (j\in Z)).
$$

The ring $\mathcal A$ is the completed local ring of the original solution set at $p$. Multiplication amounts to multiplying functions and then using the equations to eliminate terms that vanish. Formal power series encode variations of every finite order simultaneously. We will also determine the ideal of the equations precisely, so as not to lose multiplicity information by considering only the zero set.

### 4.1 Grouping terms by lowest degree

Let $E=\binom n2$. For each undirected edge $e=\{i,j\}$, take $i<j$ and set $p_e=x_{ij}x_{ji}$. Consider polynomials first. Every monomial can be written uniquely as

$$
m\prod_e p_e^{a_e},
$$

where $m$ uses at most one direction from each pair $x_{ij},x_{ji}$. It suffices to factor out the smaller of the two exponents as a power of $p_e$.

The forms $q_1,\ldots,q_n$ are linearly independent linear combinations of the $p_e$. Complete them to a system of $E$ linear coordinates $(q_1,\ldots,q_n,w_1,\ldots,w_{E-n})$. Thus the polynomial ring is free over the coefficient ring $\mathbb C[\alpha,\beta,q,w]$ with basis consisting of the monomials $m$.

After replacing $q_i$ by $f_i$, formal power series still admit a unique expansion of this form,

$$
\boxed{h=\sum_m m\,h_m(\alpha,\beta,f,w).} \tag{2}
$$

More precisely, assign weight one to $\alpha,\beta$, weight two to $f,w$, and the original degree to $m$. There are only finitely many terms of each total weight. Take the homogeneous part of lowest degree of $h$ and first expand it in terms of $q,w$. Replace $q$ by $f=q+O(3)$ and subtract the result. The lowest degree of the remainder strictly increases. Repeating this procedure degree by degree gives (2). Any nonzero relation would, in its lowest weight, contradict the linear independence of the polynomial basis. The expansion is therefore unique.

This expansion is topologically free for the weighted filtration. Infinitely many basis monomials may occur, with only finitely many contributions below each weight bound. Multiplication of the monomials $m$ is still determined by the original variables. In particular, when opposite directions are multiplied, one must use $x_{ij}x_{ji}=p_e$, express $p_e$ in terms of $q,w$, and then use (2) to rewrite the result in terms of $f,w$ degree by degree. The monomials $m$ must not be regarded as new, mutually independent variables.

### 4.2 The equations and the initial ideal

In (2), the variables $f_i$ and $\beta_j$ act only on the coefficients. A series belongs to an ideal generated by finitely many monomials in these variables if and only if every term of every coefficient is divisible by at least one of the generating monomials. For the converse, simply group the divisible terms according to the first generator that divides them. Thus

$$
(f_i\ (i\in T),\ \beta_j f_j\ (j\in Z))=\bigcap_{S\supseteq T}J_S. \tag{3}
$$

For example, suppose that a coefficient monomial contains neither an $f_i$ with index in $T$ nor any factor $\beta_j f_j$. Adjoin to $T$ the indices of all the $\beta_j$ occurring in the monomial to obtain $S$. The monomial then does not belong to $J_S$. The other inclusion follows directly from divisibility.

Let $\mathfrak m$ be the maximal ideal of $\mathcal A$ and set $\operatorname{gr}_{\mathfrak m}\mathcal A=\bigoplus_{d\ge0}\mathfrak m^d/\mathfrak m^{d+1}$. This is the ring obtained by grouping terms by lowest degree while retaining multiplication. By the uniqueness of (2) in the lowest degree,

$$
\boxed{
\operatorname{gr}_{\mathfrak m}\mathcal A
=\mathbb C[\alpha,\beta,x_{ij}\ (i\ne j)]/
(q_i\ (i\in T),\ \beta_j q_j\ (j\in Z)).
} \tag{4}
$$

This step requires a substantive justification. Simply truncating each generator to its lowest-degree part may miss additional initial equations arising from cancellation. The expansion above proves that none are missed here. Alternatively, one may apply [Valabrega and Valla, Form rings and regular sequences, Corollary 2.7](https://doi.org/10.1017/S0027763000018225), since the initial forms involve disjoint sets of variables in the coefficient ring and remain a regular sequence after the free extension.

### 4.3 Reducedness and the unibranch property

For any $S$, replacing (1) by $J_S$ alone gives, by the same expansion, the initial ideal $(q_i:i\in S,\ \beta_j:j\notin S)$. If $n\ge4$, or if $n=3$ and $S$ is a proper subset, the resulting quotient is an integral domain. We prove this as follows.

First quotient the coefficient ring of the edge weights by $q_i\ (i\in S)$ and the corresponding $\beta_j$. The resulting ring is a polynomial ring. All the $p_e$ are nonzero in this ring because Section 3 constructed edge weights for which they are simultaneously nonzero. The original graded quotient remains free over the resulting coefficient ring with basis $m$. Thus multiplication by $\prod_e p_e$ is injective, and the ring embeds into its localization obtained by inverting this product. In the localization, we need retain only $x_{ij}^{\pm1}$ from each pair of variables, since the other variable is given by $x_{ji}=p_e/x_{ij}$. This localization is obtained from the remaining coefficient ring by inverting the edge weights and then adjoining Laurent variables. It is therefore an integral domain. The original graded quotient is consequently an integral domain as well.

If $n=3$ and $S=[3]$, the three initial equations are equivalent to all the equations $p_e=0$. They are three squarefree monomials in disjoint sets of variables and define a reduced ring. By the same monomial argument as in (3), the ring in (4) is the quotient by the intersection of these label ideals and is also reduced.

If the graded ring is an integral domain, the product of the lowest-degree parts of two nonzero series cannot vanish, so the original completed local ring is also an integral domain. Reducedness follows similarly by considering powers of a nonzero element. Thus all the label ideals in the completed local ring are radical, and each is prime except for the full label in order three. This also gives an independent verification of the unibranch results of [41, Sections 6 and 8](velocities.md). The analytic local ring embeds into its completion, so the analytic germ is irreducible whenever the completed local ring is an integral domain.

### 4.4 Hilbert series and multiplicities

Let $H(t)$ be the series whose coefficient of degree $d$ is $\dim_\mathbb C(\mathfrak m^d/\mathfrak m^{d+1})$. The $n-z$ quadrics and $z$ cubics among the initial forms are successive nonzerodivisors, again because they involve disjoint sets of coefficient variables. Quotienting by a homogeneous nonzerodivisor of degree $d$ multiplies the series by $1-t^d$. The total number of variables is $2n+n(n-1)=n^2+n$, so

$$
H(t)=\frac{(1-t^2)^{n-z}(1-t^3)^z}{(1-t)^{n^2+n}}
=\boxed{\frac{(1+t)^{n-z}(1+t+t^2)^z}{(1-t)^{n^2}}}.
$$

The exponent in the denominator gives the local dimension, and the value of the numerator at $t=1$ is the Hilbert–Samuel multiplicity. The latter can also be read off from the leading term $e_p d^{n^2}/(n^2)!$ of $\dim_\mathbb C\mathcal A/\mathfrak m^{d+1}$. For a single label $W_S$, the numerator becomes $(1+t)^{|S|}$. Hence

$$
e_p(W_S)=2^{|S|},\qquad
e_p(\Gamma_0)=\sum_{S\supseteq T}2^{|S|}=2^{n-z}3^z.
$$

Here the full label $W_{[3]}$ in order three is counted as the union of eight branches and has multiplicity eight.

## 5 Intersections and gluing of functions

### 5.1 Intersections

Given a nonempty family of labels $\mathscr S$, set $U=\bigcup_{S\in\mathscr S}S,\ L=\bigcap_{S\in\mathscr S}S$. By definition, the ideal of the intersection is the sum of the branch ideals, so

$$
\sum_{S\in\mathscr S}J_S=(f_i:i\in U)+(\beta_j:j\notin L).
$$

The $|U|$ quadratic initial equations and $n-|L|$ linear equations again correspond to distinct coefficient variables. Therefore

$$
\boxed{
\dim_p\bigcap_{S\in\mathscr S}W_S=n^2-|U\setminus L|,
\qquad e_p\left(\bigcap_{S\in\mathscr S}W_S\right)=2^{|U|}.
}
$$

The graded ring of the intersection is the same as in Section 4.3, with only the free diagonal variables changed, and is therefore also reduced. In order four and higher, the intersection is locally irreducible. For two branches, $U\setminus L=S\triangle S'$. This gives the square in Section 1 and its higher-dimensional analogues.

### 5.2 It suffices to compare adjacent labels

Regard a formal function on each $W_S$ as an element of $R/J_S$. For adjacent labels $S,S'$, restrict the two functions to $R/(J_S+J_{S'})$ and compare them for equality. We then have an isomorphism of rings

$$
\boxed{
\mathcal A\simeq
\left\{
(h_S)_S\in\prod_{S\supseteq T}R/J_S:
h_S=h_{S'}\ \bmod(J_S+J_{S'})
\ \text{when } |S\triangle S'|=1
\right\}.
}
$$

Multiplication on the right is performed branch by branch. This result has two parts. The restrictions to the individual branches uniquely determine the original function, and checking only adjacent branches suffices to guarantee the existence of a function on the entire local solution set.

**Proof.** The restriction map is injective by (3). Now consider a fixed basis monomial $m$ in (2) multiplied by a fixed coefficient monomial. This term may vanish for some labels. Provided that it survives for at least one label, all the labels for which it survives can be listed according to the following rules.

- If the term contains a factor $\beta_j$, the label must contain $j$.
- If the term contains a factor $f_i$, the label must exclude $i$.
- The remaining indices may be chosen freely, subject only to the requirement that the label contain $T$.

Thus the labels on which the term survives form a subcube connected by its edges. For any two adjacent labels on which the term survives, it also survives on their intersection, so its coefficients must agree. Assign this unique coefficient to the term and proceed in the same way for every term, assigning zero to terms that survive on no branch. Summing in order of total weight gives a formal function whose restrictions have precisely the prescribed terms. $\square$

This proof relies on the specific coefficient expansion for the equations. The same gluing rule does not automatically apply to an arbitrary collection of intersecting closed sets. The result is stated in the completed local ring and does not require the resulting infinite series to converge.

### 5.3 How normalization and the conductor record the incidence of branches

Throughout this section, assume that $n\ge4$ and consider only rings at $p$ **after completion**. Set $\mathcal A_S=R/J_S$. Separating the branches completely and allowing functions to be specified independently on each branch gives the direct product ring. To recover the original ring from this product, one must restore the equality conditions on adjacent intersections. There is a further piece of information that can be read directly from the ring operations, namely which functions can still be glued after multiplication by an arbitrary collection of functions on the individual branches.

**Theorem.** In the total ring of fractions, the normalization of $\mathcal A$ and its conductor are given respectively by
$$
\overline{\mathcal A}=\prod_{S\supseteq T}\mathcal A_S,\qquad
\mathfrak c=\{h\in\overline{\mathcal A}:h\overline{\mathcal A}\subseteq\mathcal A\}
=\prod_{S\supseteq T} (d_S)\subseteq \prod_{S\supseteq T}\mathcal A_S,
$$
where the right-hand side is the direct product of the ideals. In each $\mathcal A_S$, we have
$$
\boxed{d_S=\prod_{i\in S\setminus T}\beta_i\ \prod_{j\notin S}f_j .}
$$
An empty product is one. When there is only one branch, the original ring is already normal and the conductor is the entire ring.

**Step 1. The completed local ring of each branch is normal.** In Section 4.3, the off-diagonal part of $\operatorname{gr}\mathcal A_S$ is precisely the coordinate ring of the zero fiber of the torus moment map described in Section 7. This fiber is irreducible and is therefore normal by [Bulois, Theorem 2.2(iv)](https://arxiv.org/pdf/1706.05456#page=7). Adjoining the free diagonal variables again gives a normal integral domain.

We give the argument passing from the graded ring to the completed ring to avoid identifying the two directly. Write $A=\mathcal A_S,\ G=\operatorname{gr}A$. Since $G$ is an integral domain, the lowest degrees of nonzero elements add under multiplication. Thus both the lowest degree and the initial form extend to the field of fractions by taking quotients. If $u\in\operatorname{Frac}(A)$ is integral over $A$, then $A[u]$ is a finite $A$-module. Choose a common nonzero denominator $d\in A$ such that $du^m\in A$ for every $m\ge0$. For nonzero $u$, taking initial forms gives
$$
\operatorname{in}(d)\operatorname{in}(u)^m\in G\qquad(m\ge0).
$$
Consequently, $G[\operatorname{in}(u)]$ is contained as a $G$-module in $\operatorname{in}(d)^{-1}G$. Since $G$ is Noetherian, this submodule is finitely generated. Thus $\operatorname{in}(u)$ is integral over $G$ and hence belongs to $G$. Choose $a\in A$ lifting this homogeneous initial form. Then $u-a$ is still integral and, if nonzero, has strictly higher lowest degree. Repeating the procedure, we obtain a sum of lifts that converges by completeness to an element of $A$. Multiplying by a fixed denominator of $u$ verifies that the sum is exactly $u$. Hence $A$ is normal.

**Step 2. Separating all the branches.** By (3), $\mathcal A$ is reduced, and its minimal prime ideals are precisely the ideals corresponding to the individual branches. The total ring of fractions of a reduced Noetherian ring is the direct product of the fields of fractions of its irreducible components. Here we can also exhibit the characteristic idempotent of each branch directly. Interpret $d_S$ as an element of the original ring using the same expression. It vanishes on every other branch and is nonzero on its own branch, the latter assertion following from expansion (2). Thus $\sum_S d_S$ is nonzero on every branch and is a nonzerodivisor. The fraction
$$
\epsilon_S=\frac{d_S}{\sum_{S'}d_{S'}}
$$
takes the value one on the branch indexed by $S$ and zero on all other branches. Each $\epsilon_S$ satisfies $\epsilon_S^2=\epsilon_S$ and is therefore integral over the original ring. The original ring maps surjectively onto each $\mathcal A_S$, so adjoining these idempotents gives the entire direct product. Conversely, the restriction of any integral element to each branch belongs to the corresponding $\mathcal A_S$ by normality of that branch. This proves the normalization formula.

**Step 3. Computing the conductor.** A collection of functions $h$ on the individual branches belongs to the conductor if and only if each $h\epsilon_S$ can be glued. Necessity follows from the definition. For sufficiency, it is enough to observe that the original ring maps surjectively onto each branch ring, so the components of an arbitrary multiplier can be lifted separately and the resulting products summed. By Section 5.2, the condition that $h\epsilon_S$ can be glued is equivalent to the vanishing of $h_S$ on every adjacent intersection. If we remove $i\in S\setminus T$ from $S$, the ideal of the intersection on this branch is $(\beta_i)$. If we enlarge $S$ by adjoining $j\notin S$, the ideal of the intersection is $(f_j)$. Thus
$$
\mathfrak c_S=\bigcap_{i\in S\setminus T}(\beta_i)\ \cap\
\bigcap_{j\notin S}(f_j)=(d_S).
$$
The last equality follows from termwise divisibility in (2), since the factors involve distinct coefficient variables. $\square$

**Recovering adjacency.** Each factor defines an irreducible intersection, as shown in Section 5.1. No two distinct factors give intersections one of which contains the other. Thus on the branch indexed by $S$, the zero set of the conductor is precisely the union of all adjacent intersections, and its irreducible components correspond bijectively to the neighbors of this branch. Identifying the corresponding intersections on the two branches in the original ring recovers the edges of the cube. Alternatively, one may directly take pairwise sums of the minimal prime ideals corresponding to the branches. The adjacent pairs are precisely those for which the quotient ring has dimension $n^2-1$. Knowledge of the separate rings or of their conductor ideals alone is insufficient to reconstruct the original ring by Section 5.2. One must also retain the identifications of the common loci.

## 6 Low orders and the block decomposition

**Order three.** Among the $2^z$ labels, $W_{[3]}$ consists of eight smooth analytic branches, so the actual number of local analytic branches is $2^z+7$. Two of these eight branches belong to the same global principal component, while the other six correspond to the six triangular orderings. Thus the number of global irreducible components through $p$ is $2^z+6$. This assignment remains valid when some diagonal entries of $D$ vanish, since the equations for $X$ under the full label are unchanged and the column scalings may be chosen to be arbitrary nonzero values close to their values at the base point.

If each label is treated as a whole, the corresponding expansion, intersection, and gluing formulas in Section 4 and Sections 5.1 and 5.2 remain valid. The normalization and conductor formulas in Section 5.3 are used only in order four and higher. The full label in order three itself contains eight branches and cannot be treated as a single normal branch. For calculations branch by branch, it suffices to use the three pairs of new variables $\widehat u_i,\widehat v_i$ from Article 41. Whenever at least one of the branches being intersected is a smooth branch of the full label, all three equations $f_i=0$ are already satisfied. Suppose that the selected smooth branches make the same choice of variable to set to zero in $k$ pairs, and let $L$ be the intersection of the remaining proper-subset labels, with $L=[3]$ if there are no proper subsets. Then the common intersection is smooth of dimension $3+k+|L|$. The three summands come respectively from the diagonal parameters of $A$, the off-diagonal parameters retained in common, and the diagonal parameters of $B$. If all the labels are proper subsets but their union is $[3]$, the common intersection still decomposes into eight branches, and one should first use the result of Section 5.1 for the intersection as a whole.

**Order two.** Set $x=x_{12},y=x_{21}$. The equations are equivalent to $b_1xy=b_2xy=0$, and the two $q_i$ are no longer independent. If $D\ne0$, only $xy=0$ remains locally. Both branches have dimension five, and their intersection has dimension four. If $D=0$, there is an additional branch $b_1=b_2=0$ of dimension four. It meets each of the two five-dimensional families in dimension three, and the common intersection of all three branches has dimension two. The series in the two cases are

$$
H(t)=
\begin{cases}
(1+t)/(1-t)^5,&D\ne0,\\
(1+t+t^2-t^3)/(1-t)^5,&D=0.
\end{cases}
$$

The second line follows by inclusion–exclusion on the multiples of the two cubic monomials $b_1xy,b_2xy$. The multiplicity is two in both cases, since the lower-dimensional branch does not affect the leading term.

**Order one.** The original equation holds identically. The local ring is a power series ring in two variables, the series is $(1-t)^{-2}$, and the multiplicity is one.

**Connection with structural matrices.** In the matrix space allowed by a preorder on the indices, decompose the indices into blocks according to mutual reachability. Between any two distinct blocks, at most one direction is allowed. Consequently, multiplication within a diagonal block involves only that block itself. Near the base point $(I,D)$, the differential of the residual in the allowed strictly off-block positions with respect to the corresponding entries of $B$ is the identity map. The implicit function theorem allows us to eliminate these entries of $B$ while retaining the corresponding entries of $A$ as free parameters. Let $c$ be the total number of allowed off-block positions and $H_a(t)$ the local series of each diagonal block. The series and multiplicity after restriction to this structural matrix space are then

$$
H_{\rm restricted}(t)=(1-t)^{-c}\prod_a H_a(t),\qquad
e_{\rm restricted}=\prod_a e_a .
$$

Here some entries are allowed to be zero. If one additionally requires the reachability relation of the solution to coincide exactly with the prescribed preorder, one must first check whether this condition can be realized at a general point of the corresponding component.

## 7 The scope of existing theory and the present problem

Associate to each edge a weight $\chi_e=e_i+e_j$ of the torus $(\mathbb C^\times)^n$. Let $x_{ij}$ be the coordinate of that weight and $x_{ji}$ the dual coordinate. The moment map of the cotangent representation is
$$
\mu(x)=\sum_{i<j}(e_i+e_j)x_{ij}x_{ji}=(q_1,\ldots,q_n)^T.
$$
Retaining the equations indexed by $S$ amounts precisely to restricting the action to the corresponding coordinate subtorus. Michael Bulois's [Theorem 2.2](https://arxiv.org/pdf/1706.05456#page=7) already establishes that zero fibers of this type are reduced complete intersections and gives their dimensions and a criterion for their irreducible components. If deleting any single weight leaves the rank unchanged, the zero fiber is irreducible and normal. Thus these properties of the quadratic cone are already covered by a more general theory.

Obtaining the associated graded ring from a regular sequence of lowest-degree forms is also a standard tool of commutative algebra, as in [Valabrega and Valla](https://doi.org/10.1017/S0027763000018225). The additional work here consists in deriving the actual local equations allowing zero columns from the original equation, matching each label with a global irreducible component, computing intersections, series, and multiplicities, and giving a direct procedure for gluing functions on the individual branches. The monomial calculations underlying the latter results also apply to other models with similar local equations. We make no claim of priority on this basis.

Only the **quadratic initial equations** are identified here with the zero fiber of a moment map. We do not identify the analytic germ of the original equations with this cone. The counterexample concerning velocities in order four in Article 41 has already demonstrated the importance of retaining higher-order terms.

## Appendix The exact codimension of the singular locus near the identity point

Fix $p=(I,I)$ and $n\ge4$, and work over the complex numbers. After removing the two freely varying diagonals, denote the germ of the solution set by $\mathcal V$. It is defined by the $n$ equations $f_i(X)=0$. Let $Q=\{X:q_i(X)=0\ \forall i\}$ be its tangent cone. Both have dimension $d=n(n-2)$. Taking the product with the space of the $2n$ diagonal variables does not change the codimensions below.

**Theorem.** Write $\operatorname{Sing}$ for the singular locus. Then

$$
\boxed{\operatorname{codim}_{\mathcal V,0}\operatorname{Sing}\mathcal V=2n-3,\qquad
\operatorname{codim}_Q\operatorname{Sing} Q=
\begin{cases}3,&n=4,\\2n-3,&n\ge5.\end{cases}}
$$

For $n\ge5$, the germ of $\operatorname{Sing}\mathcal V$ at the origin has exactly $n$ **local analytic branches of maximal dimension**. Each branch corresponds to an index $i$ and requires both row and column $i$ of $X$ to vanish, while the remaining block of order $(n-1)$ gives an arbitrary normalized solution near the identity. The same row and column of $Y$ vanish automatically. We do not rule out lower-dimensional branches of the singular locus.

In particular, in order four, both the normalized solution set and its tangent cone have dimension eight. The tangent cone has a five-dimensional singular locus, whereas the singular locus of the original solution set has dimension only three. Discarding the terms of degree three and higher changes the singular locus itself.

### A Stratifying the quadratic cone by support

Write $E=\binom n2$. Take $R=(r_{ij})\in Q$ and draw an edge for each pair of indices for which at least one of $r_{ij},r_{ji}$ is nonzero. This gives the support graph $H$, with $E-s$ edges. Let $D_H$ be the matrix whose columns are the vectors $e_i+e_j$ for the edges present, and set

$$
b=n-\operatorname{rank}D_H .
$$

The number $b$ is precisely the number of bipartite connected components, with each isolated vertex counted as one component. Indeed, the left kernel requires the values at the endpoints of each edge to be negatives of one another. Each bipartite component admits one free value, whereas all values on a component containing an odd cycle must be zero. The formula for the columns of $dq_R$ gives $\operatorname{rank}dq_R=n-b$. Section 4 of this article established that $Q$ is a reduced complete intersection, so the singular strata are precisely those with $b\ge1$.

Fix $H$. For each edge present, choose either nonzero direction as $u_e$ and take $p_e=r_{ij}r_{ji}$ as the other coordinate. The entry in the reverse direction is $p_e/u_e$. In this coordinate chart, the stratum is precisely $(\mathbb C^\times)^{E-s}\times\ker D_H$. All choices of directions give a finite cover. Therefore

$$
\dim Q_H=2(E-s)-(n-b),\qquad
\operatorname{codim}_Q Q_H=2s-b . \tag{A1}
$$

Let $\ell$ be the minimum number of edges that must be deleted from the complete graph to lower the rank of its incidence matrix. Disconnecting the graph requires deleting at least $n-1$ edges, since any nontrivial partition requires cutting $k(n-k)$ edges. If the graph remains connected but its rank drops, it must be bipartite and can retain at most $\lfloor n^2/4\rfloor$ edges. These two bounds are attained respectively by isolating one vertex and by retaining a complete bipartite graph with parts as nearly equal in size as possible. Hence

$$
\ell=\min\{n-1,E-\lfloor n^2/4\rfloor\}
=\begin{cases}2,&n=4,\\ n-1,&n\ge5.\end{cases}
$$

If a stratum has rank deficiency $b\ge1$, we can add back edges that increase the rank, one at a time, until the deficiency is one. The full rank of the complete graph guarantees that such an edge is always available. Thus $s-b+1\ge\ell$, whence

$$
2s-b\ge2\ell+b-2\ge 2\ell-1 .
$$

If deleting exactly $\ell$ edges lowers the rank, the deficiency can only be one. The codimension of $\operatorname{Sing}Q$ is therefore exactly $2\ell-1$. The graphs attaining equality are as follows.

| Order | Support graphs of singular strata of maximal dimension |
|---|---|
| 4 | $K_{2,2}$ |
| 5 | An isolated vertex together with $K_4$, or $K_{2,3}$ |
| $\ge6$ | An isolated vertex together with $K_{n-1}$ |

### B From the cone back to the original equations

By Section 4 and [41, equation (2)](velocities.md), $\mathcal V$ is a reduced complete intersection, and

$$
f(X)=q(X)-T(X)+O(\|X\|^4),\qquad
T_i(X)=(X^3)_{ii}-\sum_{j\ne i}x_{ij}x_{ji}^2 .
$$

Here $T(X)$ denotes the cubic term, in distinction to the index set denoted by the same letter in the main text. Take a sequence of singular points $X_\nu=t_\nu R_\nu$ tending to the origin, with $t_\nu\ne0,\ t_\nu\to0,\ R_\nu\to R$. Using $f(X_\nu)=0$ and $\operatorname{rank}df_{X_\nu}<n$, divide by $t_\nu^2$ and $t_\nu$, respectively, and pass to the limit to obtain $q(R)=0$ and $\operatorname{rank}dq_R<n$. Thus

$$
C_0(\operatorname{Sing}\mathcal V)\subseteq\operatorname{Sing}Q.
$$

An analytic set and its tangent cone have the same dimension. Hence for $n\ge5$ we already have the lower bound $2n-3$ on the codimension of the singular locus.

For every $n\ge4$, there are examples attaining this codimension. Choose an index $i$, set row and column $i$ of $X$ identically equal to zero, and take an arbitrary normalized solution of order $(n-1)$ for the remaining principal block. By uniqueness of the solution $Y(X)$, the matrix $Y$ has the corresponding block decomposition. The differential of $f_i=-(XY)_{ii}$ then vanishes, so the Jacobian necessarily drops rank. This family has dimension $(n-1)(n-3)=d-(2n-3)$, with the dimension of the order-three block also given by Article 41. This proves the codimension assertion for $n\ge5$. In order four, we must still rule out an excessively large contribution from the $K_{2,2}$ stratum.

### C Singular directions of the original equations must satisfy a cubic criticality condition

Suppose that $R$ is a limiting direction of the sequence of singular points above and that $H$ is a connected bipartite graph. Choose signs $\sigma_i=\pm1$ for the two colors. The left kernel of $dq_R$ is then spanned by $\sigma$ alone. Choose a nonzero vector $\sigma_\nu$ in the left kernel of $df_{X_\nu}$, normalize these vectors, and pass to a subsequence so that $\sigma_\nu\to\sigma$. The cubic expansion gives

$$
\sigma_\nu^T\big(dq_{R_\nu}-t_\nu dT_{R_\nu}+O(|t_\nu|^2)\big)=0 . \tag{A2}
$$

For any tangent vector $W$ to $Q_H$, one can choose $W_\nu\to W$ such that $dq_{R_\nu}W_\nu=0$. To see this, vary only the entries associated with edges of $H$ and set all other coordinate increments to zero. Using the coordinates $u_e,p_e$ from Section A, express the increments of $W$ at $R$ as $(\delta u,\delta p)$, where $D_H\delta p=0$. The corresponding $u_e$ remain nonzero for sufficiently large $\nu$. Thus at $R_\nu$ we may use the same increments and obtain the increments of the reverse coordinates by differentiating $p_e/u_e$. Even if $R_\nu$ has additional nonzero entries outside the graph, their increments are zero and do not affect the conclusion.

Applying (A2) to $W_\nu$, dividing by $t_\nu$, and passing to the limit gives

$$
\boxed{d(\sigma^T T)|_{Q_H,R}=0.} \tag{A3}
$$

Here the derivative is taken in all tangent directions to the support stratum. Merely requiring $\sigma^TT(R)=0$ is not sufficient. The curve velocity problem in Article 41 requires only that the points of the arc lie in the solution set. Here the points must remain singular throughout the arc, which gives the additional criticality condition.

For each edge present, denote the matrix entry directed from the positive color class to the negative color class by $x_e$ and the reverse entry by $y_e$. A bipartite graph has no closed walk of length three, so on this stratum

$$
\sigma^TT=\sum_e p_e(x_e-y_e).
$$

For each edge, choose a nonzero direction $u_e$. Set $\tau_e=1$ when $u_e=x_e$ and $\tau_e=-1$ when $u_e=y_e$. Then
$$
\sigma^TT=\sum_e\tau_e p_e(u_e-p_e/u_e). \tag{A4}
$$

### D The order-four $K_{2,2}$ case, stratum by stratum

In order four, $E=6,\ d=8$. If zero or one edge is deleted, the graph remains connected and contains a triangle. The same holds if two adjacent edges are deleted. Only the deletion of two nonadjacent edges gives $K_{2,2}$. If three edges are deleted, the three remaining edges form either a tree or a triangle together with an isolated vertex. In both cases $b=1$, giving codimension five by (A1). If two, one, or zero edges remain, we have $b=2,3,4$, respectively, and the codimensions are six, seven, and eight. Thus it remains only to bound the contribution of $K_{2,2}$ to the tangent cone of the actual singular locus by dimension three.

Relabel the indices so that the color classes are $\{1,2\}$ and $\{3,4\}$, and order the edges as $13,14,23,24$. The balance equations are
$$
p_{13}+p_{14}=p_{23}+p_{24}=p_{13}+p_{23}=p_{14}+p_{24}=0.
$$
It follows that
$$
(p_{13},p_{14},p_{23},p_{24})=\lambda(1,-1,-1,1)=\lambda\,\varepsilon .
$$
Once the directions have been chosen, $u_{13},u_{14},u_{23},u_{24}\ne0$ and $\lambda$ give five free coordinates. Equation (A4) becomes
$$
G=\lambda\sum_e\tau_e\varepsilon_e u_e-\lambda^2\sum_e\tau_e/u_e.
$$

- If $\lambda\ne0$, the equations $\partial G/\partial u_e=0$ require $u_e^2=-\lambda\varepsilon_e$ for every edge. For fixed $\lambda$, only finitely many possibilities remain, so the dimension is at most one even if we disregard the derivative in the $\lambda$ direction.
- If $\lambda=0$, exactly one direction on each edge is nonzero, and we take $u_e$ to be that direction. We must still require $\partial G/\partial\lambda$ to vanish because $\lambda$ is a valid local coordinate on the entire support stratum, and varying it can make the reverse coordinates nonzero. Thus we must also have $\sum_e\tau_e\varepsilon_e u_e=0$. This is a nontrivial linear constraint on four nonzero coordinates, so the dimension is at most three.

There are only finitely many choices of directions and relabelings of the indices. The set of all possible singular directions of the original equations has dimension at most three, and the isolated-index construction in Section B attains dimension three. Thus the codimension of the actual singular locus in order four is exactly $8-3=5$.

### E Singular branches of maximal dimension in order five and higher

First consider $K_{2,3}$, which also attains the maximal dimension on the cone in order five. When the two color classes have sizes two and three, the six edge values can be written as
$$
\begin{pmatrix}a&b&-a-b\\-a&-b&a+b\end{pmatrix}.
$$
In each coordinate chart determined by a choice of directions, $Q_H$ is the product of the space of six nonzero coordinates $u_e$ and the space of two free parameters $a,b$, and has dimension eight. Choose a position whose edge value is $a$. The derivative of (A4) with respect to the corresponding $u_e$ is $\tau_e a(1+a/u_e^2)$, which does not vanish identically on this chart. By (A3), the singular directions of the original equations have dimension at most seven in this chart. Thus $K_{2,3}$ no longer contributes to the maximal dimension in order five. In order six and higher, the combinatorial bound in Section A directly rules out all candidates of the same dimension other than those of isolated-vertex type.

Now take $n\ge5$ and let $W$ be a local branch of the singular locus attaining the maximal dimension $(n-1)(n-3)$. Its tangent cone has the same dimension. By the bounds for the strata above, there must be a direction $R$ whose graph consists of a single isolated index $i$ together with the complete graph on the remaining indices. We next rule out the possibility that another branch is merely tangent to such a family of block solutions to first order.

Near $(t,R')=(0,R)$, consider the analytic equations
$$
\Phi(t,R')=f(tR')/t^2,\qquad \Phi(0,R')=q(R').
$$
Denote by $\xi$ the $2(n-1)$ directed positions in $R'$ incident with $i$. The complete graph of the remaining principal block contains an odd cycle, so the differential of the corresponding $n-1$ equations with respect to the principal-block variables has full rank. Solve for $n-1$ entries in the principal block and denote the remaining principal-block parameters by $w$. Only equation $i$ remains,
$$
g(t,w,\xi)=0,\qquad g(0,w,\xi)=\sum_{j\ne i}r'_{ij}r'_{ji}.
$$
When $\xi=0$, the block decomposition gives $g=0$ and also $d_\xi g=0$. Indeed, the original equation indexed by $i$ is a sum of products of entries of $X,Y$ in positions incident with $i$, and both sets of entries vanish simultaneously when $\xi=0$. For $t\ne0$ this gives the vanishing of the differential, while for $t=0$ it follows directly from the quadratic form.

At the base point, the Hessian of $g$ with respect to $\xi$ is the direct sum of $n-1$ copies of $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and is therefore invertible. By the implicit function theorem, the only solution of $d_\xi g=0$ in this neighborhood is $\xi=0$. For fixed sufficiently small nonzero $t$, every singular point must satisfy $d_\xi g=0$ and hence has precisely this isolated index.

Since $R\in C_0W$, there are nonzero points of $W$ arbitrarily close to $(0,R)$ in the rescaled chart above. Choose a sufficiently small irreducible representative of the germ. For one such sufficiently small nonzero value of $t$, rescaling is a local isomorphism. This gives a nonempty relatively open subset of $W$ on which all coordinates incident with $i$ vanish. By the identity principle for irreducible analytic germs, the entire germ $W$ lies in this block family. Conversely, the block family is the germ of the normalized solution set of order $(n-1)$. Since $n-1\ge4$, it is irreducible by Article 41, and its dimension attains the upper bound. The two germs are therefore equal. Every choice of isolated index is realized, and the resulting branches can be distinguished by general points at which all off-diagonal entries of the remaining block are nonzero. This proves the theorem.

### F Distinction from the literature on moment maps

[Bulois, Proposition 1.6 and Corollary 1.7](https://arxiv.org/pdf/1706.05456#page=5) give a smoothness criterion for points of the zero fiber of a moment map. Here the stabilizer Lie algebra is precisely the vector space of vectors satisfying $\sigma_i+\sigma_j=0$ on every support edge, so the rank-deficiency criterion in Section A is a specialization of their criterion. One can also use [Theorem 2.2 of the same paper](https://arxiv.org/pdf/1706.05456#page=7) to compute dimensions directly for the weight system remaining after edge deletion.

Herbig, Schwarz, and Seaton's [Isomorphisms of Symplectic Torus Quotients, Proposition 4.8 and Corollary 4.9](https://arxiv.org/pdf/2306.17349#page=8) studies the zero fiber of the moment map for a quasi-torus action. The bound in Proposition 4.8 concerns the intersection of the singular locus with the null cone, whereas Corollary 4.9 gives equivalent conditions for the singular locus of the entire zero fiber to have codimension at least four. To apply their faithful-representation hypothesis, one must first quotient out the finite kernel $\{\pm\mathbf1\}$ of the torus representation in the present problem. In order four and higher, the weights still span after any one weight is deleted. Thus if deleting $s$ weights produces a rank deficiency $b>0$, then $s\ge b+1$. This also gives the required 1-modular condition.

These works show that there is an existing theory of the singularities of the quadratic cone. The numerical calculations for this cone in the present article follow directly from the weight system and the combinatorics of the graph. The cubic criticality condition for the original solution set, the change in codimension from three to five in order four, and the identification of the singular branches of maximal dimension in order five and higher additionally use the higher-order expansion and the exact block decomposition of the present equation. These are local results. They do not determine the singular branches of the entire solution set away from invertible diagonal points, nor do we make any claim of priority on this basis.
