# Algebras on which ordinary and Hadamard multiplication agree

[Contents](../README.md) · D002 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/subalgebras.md)

Given a matrix size and a base field, we classify all coincidence subalgebras embedded in $M_n(F)$ and describe their inclusion relations, maximal members, and numbers.

Up to abstract isomorphism, the only possibilities are $F^r$. The interesting questions are which positions in a given realization of $F^r$ take equal values, which parameters can be made independent, and which new positions can be added. We keep the row and column labels fixed throughout. For the references [D1]–[D4], see the [literature comparison](../references.md). We give self-contained proofs below and indicate overlaps with the literature where they arise. We make no claim of priority.

## 1 An example illustrating the two levels of classification

Take
$$
P=\begin{pmatrix}1&0&1\\0&1&0\\0&0&0\end{pmatrix},
\qquad
R_1=\begin{pmatrix}1&0&1\\0&0&0\\0&0&0\end{pmatrix},
\qquad R_2=e_{22}.
$$
Here $e_{ij}$ denotes a matrix unit. We may either allow only matrices of the form $aP$ or allow
$$
aR_1+bR_2=\begin{pmatrix}a&0&a\\0&b&0\\0&0&0\end{pmatrix}.
$$
The two algebras have the same internal identity $P$. The former ties the parameters together, whereas the latter allows them to vary independently. The latter admits no proper enlargement, although its dimension is only 2. We shall show that in characteristic zero every example can be understood in this way.

## 2 The starting point over an arbitrary field

Let $n\ge1$. A linear subspace $\mathcal A\subset M_n(F)$ is called a coincidence subalgebra if, for all $A,B\in\mathcal A$,
$$
AB=A\circ B\in\mathcal A,\qquad (A\circ B)_{ij}=a_{ij}b_{ij}.
$$
We do not assume that it contains $I_n$, and we allow the zero algebra. If it contains $I_n$, then $A=I_n\circ A$ implies that all its matrices are diagonal.

### Theorem 1 Atoms and their inclusion relations

There is a unique unordered family $E_1,\ldots,E_r$ of nonzero 0–1 matrices satisfying
$$
\mathcal A=\bigoplus_{i=1}^r FE_i,\qquad E_iE_j=E_i\circ E_j=\delta_{ij}E_i.
$$
We call them the atoms of $\mathcal A$. The matrix $P=\sum_iE_i$ is the internal identity and also the indicator matrix of the support of the entire algebra. For the zero algebra, we set $P=0$ and take the family of atoms to be empty. Conversely, any family of nonzero 0–1 matrices satisfying the multiplication table above defines a coincidence subalgebra.

**Proof.** Partition the positions at which at least one element of the algebra takes a nonzero value into equivalence classes, declaring two positions equivalent if every element takes the same value at both. Choose a linear basis $A_1,\dots,A_r$. The class of a position is completely determined by the tuple of its values on these basis vectors.

For a nonzero value $\lambda$ of a given basis vector, use Lagrange interpolation on the finite set of values, including 0, to obtain a polynomial that takes the value 1 at $\lambda$ and 0 elsewhere on that set. Its constant term is zero, so the indicator matrix obtained by evaluating it entrywise still belongs to $\mathcal A$. For a nonzero tuple, first intersect the indicator matrices corresponding to its nonzero coordinates, then remove all positions at which any coordinate that should be zero is nonzero. Intersection is implemented by $X\circ Y$ and removal by $X-X\circ Y$. Thus the indicator matrix of every class belongs to the algebra, without any need to subtract two arbitrary indicator matrices directly.

These indicator matrices have pairwise disjoint supports and span every element of the algebra. Any basis satisfying the multiplication table above must give rise to the same equivalence classes. The converse follows immediately from bilinearity. $\square$

**Inclusion criterion.** We have $\mathcal A\subseteq\mathcal B$ if and only if every atom of $\mathcal A$ is a sum of atoms of $\mathcal B$. Indeed, in the atom basis of $\mathcal B$, the coefficients of a 0–1 element can only be 0 or 1. Distinct old atoms use disjoint collections of new atoms. A proper enlargement can arise in only two ways, by refining old atoms or by adding atoms outside the old support. Both changes may occur simultaneously.

**Dimension.** Viewed as linear transformations, the $E_i$ have images whose direct sum is $\operatorname{im}P$. Directness follows by multiplying a sum on the left by $E_i$. Thus
$$
\dim\mathcal A=r\le \sum_i\operatorname{rank} E_i=\operatorname{rank}P\le n.
$$
If $r=n$, the full-rank idempotent satisfies $P=I_n$, and each atom occupies a single diagonal position. Hence $\mathcal A=D_n$. This is the **unique member of maximum dimension**. Members maximal under inclusion can have much smaller dimension. For example, in order 2, $F(e_{11}+e_{12})$ has dimension only 1, yet any proper extension would force it to be contained in $D_2$.

### How far is this from the single-matrix problem?

If $|F|-1\ge r$, a condition automatically satisfied over an infinite field, choose pairwise distinct nonzero $\lambda_i$ and let $X=\sum_i\lambda_iE_i$. The same interpolation argument using polynomials with zero constant term gives
$$
\mathcal A=\operatorname{span}\{X,X^2,\ldots\}.
$$
Conversely, if a matrix exhibits coincidence of all positive integer powers, its positive powers span a coincidence subalgebra because $X^iX^j=X^{i+j}=X^i\circ X^j$. By [D4, Theorem 1](https://arxiv.org/pdf/1509.00241), it suffices to check the powers of degrees $2,\dots,n+1$.

Thus, over an infinite field, the existence and construction of individual algebras are already implicit in earlier work. Over a finite field $F_q$, the exact condition for generation by a single element in the nonunital sense is $r\le q-1$, since polynomials in positive powers cannot separate two equal coordinates or activate a zero coordinate. In general, the minimum number of generators is the smallest nonnegative integer $d$ satisfying $q^d-1\ge r$. Necessity follows from the number of available nonzero value tuples, and sufficiency follows from the same interpolation construction as in Theorem 1.

## 3 Fixing the identity reduces the classification to set partitions

We say that a 0–1 internal identity $P$ **satisfies the integer idempotence condition** if $P^2=P$ still holds when its entries are treated as integers. In this section, we impose this assumption only on $P$. The base field itself may be arbitrary.

**Scope.** The condition holds automatically in characteristic 0 or in characteristic $p\ge n$. Each integer path count $c_{ij}=\sum_kP_{ik}P_{kj}$ lies between 0 and $n$. If $p>n$, congruence implies equality. If $p=n$, the only possible difficulty is that $P_{ij}=0$ while $c_{ij}=n$. But the summand corresponding to $k=j$ must be zero, a contradiction. When $p<n$, the matrix $J_{p+1}$ embedded by padding with zeros already shows that the condition cannot be guaranteed for all identities. The boundary case $p=n$ requires one simple check beyond the statement of [D4], Theorem 2.

Let $D=\{d:P_{dd}=1\}$ and $k=|D|$. For each $d\in D$, define
$$
R_d=P_{:d}P_{d:},\qquad (R_d)_{ij}=P_{id}P_{dj}.
$$
That is, multiply column $d$ by row $d$. Each $R_d$ consists of a rectangle of ones with zeros elsewhere.

### Lemma 2 Canonical decomposition of the identity

We have
$$
P=\sum_{d\in D}R_d,\qquad R_dR_e=R_d\circ R_e=\delta_{de}R_d.
$$
These rank-one summands are uniquely determined by the labeled matrix $P$.

**Proof.** Working over the rational numbers, the rank of an idempotent matrix equals its trace and is therefore $k$. If $P_{de}=1$ for distinct $d,e\in D$, there would be at least two paths of length two, through $d,e$, a contradiction. Thus $P_{DD}=I_k$. The columns $P_{:D}$ form a basis of the column space. Reading off the coefficients of each column from the rows indexed by $D$ gives $P=P_{:D}P_{D:}$. Both sides of this equality have integer entries, and there is no cancellation in the expansion of the right-hand side, so the summands have pairwise disjoint supports. Moreover, $P_{D:}P_{:D}=I_k$, which gives the multiplication table for ordinary matrix multiplication. These integer identities carry over to any field. When $k=0$, we have $P=0$. $\square$

This is a coordinate formulation of the anchored rectangles in [D2] and of Theorems 2 and 3 in [D4]. The advantage of using $P_{:d}P_{d:}$ is that no permutation or ordering need be chosen in advance.

### Theorem 3 Classification for a fixed internal identity

Fix such a matrix $P$. The coincidence subalgebras with internal identity $P$ are in bijection with the set partitions of $D$. For a partition $\pi$, the corresponding algebra is
$$
\boxed{\quad \mathcal A(P,\pi)=
\bigoplus_{C\in\pi} F\left(\sum_{d\in C}R_d\right).\quad}
$$
Its dimension is the number of blocks. We have $\mathcal A(P,\pi)\subseteq\mathcal A(P,\sigma)$ if and only if $\sigma$ refines $\pi$. The least member is $FP$, and the greatest is $\mathcal M(P)=\bigoplus_d FR_d$.

**Proof.** Every atom $E$ has support contained in that of $P$ and satisfies $E=PEP$. Substituting the factorization of $P$ gives a middle factor $P_{D:}EP_{:D}$. Restricting $E=PEP$ to $D\times D$ identifies this factor with $E_{DD}$. Hence
$$
E=P_{:D}\,E_{DD}\,P_{D:}.
$$
Since $P_{DD}=I_k$, the middle matrix is diagonal with entries in 0 and 1. Thus $E$ is precisely the sum of the $R_d$ selected by its diagonal entries. The sets of indices selected by the different atoms form a partition. The converse follows from Lemma 2 and Theorem 1. The inclusion criterion follows directly from which parameters are still required to be equal. $\square$

**Two immediate consequences.** For a fixed identity, the total number of algebras is the Bell number $B_k$, and the number of dimension $r$ is the Stirling number of the second kind $\left\{\begin{smallmatrix}k\\r\end{smallmatrix}\right\}$. Moreover, if $P$ has isolated indices, the greatest algebra for that fixed identity may still admit a proper enlargement. We address this distinction next.

## 4 Maximality under inclusion and uniqueness of maximal extensions

Throughout this section, assume $\operatorname{char} F=0$ or $p\ge n$, so that the identities of potential extensions also satisfy the integer idempotence condition. If row $i$ and column $i$ are both zero, we call $i$ an isolated vertex of $P$. Denote the set of isolated vertices by $Z$.

### Theorem 4 A criterion for maximality

The algebra $\mathcal A(P,\pi)$ is maximal under inclusion if and only if $\pi$ is the partition into singletons and $Z=\varnothing$. Equivalently, every atom has rank one and there are no isolated vertices.

**Proof.** A nonsingleton block can be split, and for an isolated vertex $i$ we can adjoin $e_{ii}$. Conversely, if all the rank-one rectangles are already present, no larger algebra can refine them, since ranks are additive for orthogonal idempotents. A proper extension must therefore contain an additional atom $H$. By the decomposition of the identity of the extension, $H$ has some diagonal entry $H_{dd}=1$. Moreover, $PH=HP=0$. These two equalities also hold over the integers, since the corresponding counts are partial sums of entries in the square of the identity of the extension, and every entry of that square is at most 1. It follows that $P_{:d}=0$ and $P_{d:}=0$, a contradiction. $\square$

**Dimension spectrum.** For $1\le r\le n$, take $R_1=e_{11}+\sum_{j=r+1}^n e_{1j}$ together with $e_{22},\dots,e_{rr}$. By Theorem 4, this gives a maximal example of every possible dimension.

### Corollary 5 When does an algebra have a unique maximal extension?

We allow the algebra itself as an extension. Uniqueness holds in precisely the following two cases.

- $Z=\varnothing$. The unique maximal extension is $\mathcal M(P)$.
- $|Z|=1$ and $P$ is diagonal. The unique maximal extension is $D_n$.

**Proof.** Every maximal extension must split the old atoms into rank-one atoms. Such a splitting is uniquely determined by multiplying column $d$ of each old atom by its row $d$, so every maximal extension contains $\mathcal M(P)$. If there are no isolated vertices, Theorem 4 completes the argument. If $P$ is diagonal and lacks just one diagonal entry, orthogonality in both orders forces any additional atom to be supported at that position alone.

Conversely, first take the maximal extension $\mathcal M(P)+\sum_{z\in Z}Fe_{zz}$. If there are two distinct isolated vertices $a,b$, replace their two corresponding summands by $F(e_{aa}+e_{ab})$ to obtain another maximal extension. If there is just one isolated vertex $z$ and $P$ is not diagonal, there must be a nonisolated vertex $s$ whose column or row is zero. Indeed, only hubs can have both a nonzero row and a nonzero column, as proved in the next section. If column $s$ is zero, replace $e_{zz}$ by $e_{zz}+e_{sz}$. If row $s$ is zero, replace it by $e_{zz}+e_{zs}$. In each case, the replacement is orthogonal to the old atoms in both orders, has disjoint support from them, has rank one, and covers the formerly isolated vertex. Theorem 4 gives maximality. $\square$

## 5 Labeled enumeration

The counts of maximal algebras and of all algebras in this section retain the hypothesis $\operatorname{char} F=0$ or $p\ge n$. The combinatorial count of integer-idempotent units is independent of the field.

Divide the nonhubs into sources, sinks, and isolated vertices. Here a source has a nonzero row and a zero column, while a sink has a nonzero column and a zero row. By $P=P_{:D}P_{D:}$, if a nonhub had both a nonzero row and a nonzero column, there would be a path of length two through it from one hub to another or back to the same hub. This would contradict $P_{D:}P_{:D}=I_k$, since the hubs themselves already account for all the path counts in that identity.

Each source chooses a nonempty subset $S_i$ of the hubs, and each sink chooses a nonempty subset $T_j$ of the hubs. The only additional constraint is $|S_i\cap T_j|\le1$. When the intersection is a singleton, put 1 in the position from the source to the sink. Otherwise put 0 there. Each hub has a loop. By the outer-product representation in Lemma 2, this construction is reversible and automatically satisfies integer idempotence.

Let $L(k,s,t)$ count the admissible choices for fixed labels with $k$ hubs, $s$ sources, and $t$ sinks. The exact formula is
$$
L(k,s,t)=\sum_{\varnothing\ne S_1,\ldots,S_s\subseteq[k]}
\left|\{T\subseteq[k]:T\ne\varnothing,\ \forall i,\ |T\cap S_i|\le1\}\right|^t .
$$
There is one choice of the empty tuple, and $0^0=1$. Let $M_{n,k}$ denote the number of maximal algebras of dimension $k$, let $U_{n,k}$ denote the number of 0–1 identities of rank $k$ that are idempotent over the integers, and let $A_{n,r}$ denote the number of coincidence subalgebras of dimension $r$. Choosing the hubs and sources in turn, adding the isolated vertices, and then partitioning the hubs gives
$$
\begin{aligned}
M_{n,k}&=\binom nk\sum_{s=0}^{n-k}\binom{n-k}sL(k,s,n-k-s),\\
U_{n,k}&=\sum_{z=0}^{n-k}\binom nz M_{n-z,k},\\
A_{n,r}&=\sum_{k=r}^{n} U_{n,k}\left\{\begin{matrix}k\\r\end{matrix}\right\}.
\end{aligned}
$$
We adopt the convention $M_{0,0}=1$. The first formula uses the fact that in the absence of isolated vertices each identity corresponds to a unique maximal algebra. In the second formula, $M_{n-z,k}$ merely counts the identities remaining after the isolated vertices are deleted. It does not assert uniqueness of the maximal extension. The totals include the zero algebra, and we do not take the quotient by simultaneous permutations of rows and columns.

| $n$ | Total identities (including 0) | Total algebras | Total maximal algebras |
|---:|---:|---:|---:|
| 1 | 2 | 2 | 1 |
| 2 | 8 | 9 | 5 |
| 3 | 50 | 75 | 31 |
| 4 | 452 | 988 | 293 |
| 5 | 5,682 | 19,173 | 3,851 |
| 6 | 96,608 | 530,703 | 68,405 |
| 7 | 2,185,738 | 20,535,896 | 1,614,579 |
| 8 | 65,108,492 | 1,096,295,703 | 50,038,469 |
| 9 | 2,541,153,698 | 80,182,431,523 | 2,026,411,675 |
| 10 | 130,010,179,448 | 8,029,724,867,798 | 107,285,181,125 |

For example, when $n=3$, the successive values of $U_{3,k}$ are $1,27,21,1$. Weighting by the Bell numbers gives $1+27+21\cdot2+1\cdot5=75$. In order 3, there are respectively 12, 18, and 1 maximal members of dimensions 1, 2, and 3. Two further convenient checks are $M_{n,1}=n2^{n-1}$ (choose the unique hub and let every remaining vertex independently be a source or a sink) and $A_{n,1}=\sum_k U_{n,k}-1$ (choose a nonzero internal identity).

For $1\le n\le8$, the counts in the first counting column agree term by term with the values listed in [OEIS A086922](https://oeis.org/A086922). The values for orders 9 and 10 were computed from the formulas given here. No independent tabulated values were found for comparison. See the [data by dimension](../../data/counts.csv) and the [computational notes](../reproducing.md) for details.

## 6 What exactly fails in small characteristic?

Theorem 1 and its inclusion criterion involve only finitely many 0–1 matrices and their multiplication tables. Thus, for fixed $n$, the labeled families of atom supports and their inclusion relations depend only on the characteristic of the field, not on its cardinality. The cardinality of the field does affect generation by a single element. Theorem 3 continues to apply to any individual identity that satisfies the integer idempotence condition. Theorem 4 additionally requires control over the identities of larger algebras.

**Example 1. A rank-two atom can also yield a maximal algebra.** In matrix order 3 over a field of characteristic 2, take $H=J_3-I_3$. Then $H^2=H$, its rank is 2, and its main diagonal is zero. If it splits into two nonzero orthogonal idempotent atoms with disjoint supports, each must have rank one. But a rank-one idempotent has trace 1 and cannot be supported on $H$. Any additional atom would have to be diagonal. Since $H$ has no zero column, there is no nonzero diagonal matrix $Q$ satisfying $HQ=0$. Hence $FH$ is maximal. This example directly contradicts the rank-one criterion.

**Example 2. Integer idempotence of the original identity need not suffice.** In characteristic 2, take
$$
P=\begin{pmatrix}1&1&1\\0&0&0\\0&0&0\end{pmatrix},\qquad
Q=\begin{pmatrix}0&0&0\\0&1&0\\0&1&0\end{pmatrix}.
$$
Both matrices are rank-one idempotents over the integers, and $P$ has no isolated vertices. The product $PQ=2e_{12}$ vanishes in the field, and $QP=P\circ Q=0$, so $FP$ still admits a proper extension. This shows that cancellation of path counts between different atoms must be checked.

**An exact maximality test remains available in every characteristic.** For each old atom $E$, check whether there is a 0–1 idempotent $H$ whose support lies strictly between the empty set and the support of the atom and which satisfies $HE=EH=H$. If so, $H,E-H$ give a valid refinement, and $HE=EH=H$ guarantees their orthogonality to the other old atoms. Next check whether there is a nonzero 0–1 idempotent $Q$ supported outside the support of $P$ and satisfying $PQ=QP=0$. This also guarantees its orthogonality to every old atom in both orders. Maximality is equivalent to the absence of candidates of either kind. Both necessity and sufficiency follow from the inclusion criterion in Theorem 1.

Direct enumeration gives 95 algebras in order 3 and characteristic 2, of which 39 are maximal. In order 3 and characteristic 3, the counts revert to 75 and 31. A possible next step is to study precisely the first exceptional layer $n=p+1$, counting separately the extensions arising from cancellation within atoms and those arising from cancellation between atoms. No general classification of this layer is given here.
