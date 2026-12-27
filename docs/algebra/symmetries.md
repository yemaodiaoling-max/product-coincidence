# All linear symmetries of the coincidence relation

[Contents](../README.md) · D023 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/symmetries.md)

This continues [the elementary reconstruction in 22](reconstruction.md). Here we do not specify an identity element or require the same change of coordinates for both inputs. We also allow the proportionality parameter to be unknown.

## Theorem

Write $\Delta_\lambda(A,B)=AB-\lambda(A\circ B)$. Over an arbitrary field $K$, take $n\ge3$ and $\lambda,\mu\in K^\times$, and let $F,G$ be invertible linear transformations of $M_n(K)$. Suppose that for all $A,B$ we have

$$
\Delta_\lambda(A,B)=0\quad\Longrightarrow\quad
\Delta_\mu(F(A),G(B))=0,
$$

Then $\mu=\lambda$, and there exist a common permutation matrix $P$ and invertible diagonal matrices $D,E$ such that

$$
\boxed{F(A)=D P A P^T,\qquad G(B)=P B P^T E.}
$$

Conversely, these transformations preserve the coincidence relation in both directions, since the transformed discrepancy is $D P\Delta_\lambda(A,B)P^T E$. Only the transformations need be invertible. The inputs $A,B$ may be arbitrarily singular or sparse. If interchanging the two input slots is allowed, composing first with $(A,B)\mapsto(B^T,A^T)$ reduces that case to the theorem. We consider transformations acting separately on the two inputs and do not cover arbitrary linear transformations that mix the two slots.

If $F=G$, then necessarily $D=E=cI$. If the identity is also fixed, then $c=1$. When $\lambda=0$, the ordinary zero-product relation admits the transformations $(A,B)\mapsto(AQ,Q^{-1}B)$ for arbitrary $Q\in GL_n$ and requires separate treatment. For the exception in order two, see [22](reconstruction.md).

## 1 Recovering the space of scalar-valued bilinear forms from the zero relation

Let $x_i$ be the transpose of the row of $A$ indexed by $i$, and let $y_j$ be the column of $B$ indexed by $j$. Then

$$
d^\lambda_{ij}=(\Delta_\lambda)_{ij}=x_i^T T^\lambda_{ij}y_j,\qquad
T^\lambda_{ij}=I-\lambda e_j e_i^T .
$$

Here $e_i$ denotes a standard basis vector written as a column. Let $\mathcal S_\lambda$ be the space of all scalar-valued bilinear forms that vanish on $\Delta_\lambda=0$. Then

$$
\mathcal S_\lambda=\bigoplus_{ij} K d^\lambda_{ij}.
$$

For the proof, it suffices to restrict $A,B$ to a single row and a single column, respectively. Only one equation remains. If a bilinear form $f$ vanishes whenever $x^TTy=0$, write $f=x^TSy$. Then for every $y$ we have $Sy\in K Ty$. In particular, $\ker T\subseteq\ker S$. The linear transformation defined on the image by $Ty\mapsto Sy$ preserves every line and sends each vector to a multiple of itself, so it is a scalar multiple of the identity. Summing over the row–column blocks proves the assertion. The sum is direct because the blocks involve distinct pairs of variable groups.

It follows that the pullback under $(F,G)$ of $\mathcal S_\mu$ is contained in $\mathcal S_\lambda$. Both spaces have dimension $n^2$, and pullback is invertible, so the containment is an equality. Pullback preserves the rank of each scalar-valued bilinear form, namely the rank of its $n^2\times n^2$ coefficient matrix.

## 2 Recovering rows and columns from forms of rank at most $n$

For a coefficient array $C=(c_{ij})$, the matrix of $\sum c_{ij}d^\lambda_{ij}$, partitioned into blocks according to the rows of the first input and the columns of the second, is

$$
H_\lambda(C)=[c_{ij}T^\lambda_{ij}]_{i,j}.
$$

**Lemma.** $\operatorname{rank} H_\lambda(C)\le n$ if and only if the support of $C$ is contained in a single row or a single column. This includes the zero array.

Sufficiency is clear. If $C$ is diagonal, two nonzero blocks already give rank at least $2(n-1)>n$. Otherwise, choose $i\ne j$ with $c_{ij}\ne0$. The pivot block is invertible, since $(T^\lambda_{ij})^{-1}=I+\lambda e_je_i^T$. If the total rank is at most $n$, every remaining block of the Schur complement vanishes. Suppressing superscripts, we obtain

$$
c_{kl}T_{kl}
=\frac{c_{kj}c_{il}}{c_{ij}} T_{kj}T_{ij}^{-1}T_{il},
\qquad k\ne i,\ l\ne j.
$$

The matrix product on the right has rank at least $n-2>0$. Expanding gives

$$
T_{kj}T_{ij}^{-1}T_{il}
=I-\lambda e_j e_k^T-\lambda e_l e_i^T+\beta e_j e_i^T
$$

where the value of $\beta$ is immaterial. When $k\ne l$, the $(l,k)$ entry of this product is zero, whereas the corresponding entry of $T_{kl}$ is $-\lambda$. When $k=l$, the $(j,k)$ entry of the product is $-\lambda$, whereas $T_{kk}$ is diagonal. Thus the two matrices are not proportional, so necessarily $c_{kl}=0$ and $c_{kj}c_{il}=0$. This says precisely that the entire support lies in row $i$ or in column $j$. This proves the lemma.

The maximal linear subspaces consisting entirely of forms of rank at most $n$ are precisely these $2n$ row and column spaces. Indeed, given two positions in distinct rows and distinct columns, the subspace cannot contain two arrays with nonzero entries at the respective positions. Otherwise, one of the arrays or their sum would violate the lemma. Thus any two positions in the union of the supports share a row or a column, so the entire union lies in a single row or column. This argument also works over finite fields.

We can also distinguish rows from columns intrinsically. For a full row space, the common left radical of all its bilinear forms has dimension $n^2-n$, since the corresponding row of the left input must vanish. For a full column space, at least $n-1$ rows of the left input must vanish, and the remaining row lies in the left kernel of the diagonal block. Thus the common left radical has dimension at most one. Thus pullback permutes the row spaces and the column spaces separately. Taking intersections gives

$$
d^\mu_{ij}(F(A),G(B))=c_{ij}d^\lambda_{\pi(i),\tau(j)}(A,B),\qquad c_{ij}\ne0.
$$

At the same time, the common left radicals of the row spaces and the common right radicals of the column spaces show that the row of $F(A)$ indexed by $i$ depends only on the row of $A$ indexed by $\pi(i)$, and the column of $G(B)$ indexed by $j$ depends only on the column of $B$ indexed by $\tau(j)$.

## 3 The two relabelings must agree

First relabel the original rows and columns simultaneously so that $\pi$ becomes the identity, leaving the column permutation $\sigma=\pi^{-1}\tau$. Denote the transpose of the corresponding row transformation by $U_i$ and the inverse of the column transformation by $W_j$. The identity in the preceding section becomes

$$
U_i T^\mu_{ij}=c_{ij} T^\lambda_{i,\sigma(j)} W_j. \tag{1}
$$

**Step 1.** For each $\ell$ and every $i\ne\ell$ we have $U_i e_\ell\in K e_\ell$, and every $W_j$ is diagonal.

Fix distinct indices $i,k$ and an index $\ell\notin\{i,k\}$. Write $u=U_i e_\ell,\ w=U_k e_\ell$. Set $s=\sigma(j)$ and $v_s=W_j e_\ell$. Then

$$
T^\lambda_{is}v_s=c_{ij}^{-1}u,\qquad T^\lambda_{ks}v_s=c_{kj}^{-1}w.
$$

Subtracting the two equations gives a vector in $K e_s$. If $u,w$ were linearly independent, the difference would be nonzero in every case, so $\operatorname{span}(u,w)$ would contain all the $e_s$, contradicting $n\ge3$. Hence $u,w$ are collinear.

If $u$ is not parallel to $e_s$, the two left-hand sides are equal, so $(v_s)_i=(v_s)_k$. Taking $s\notin\{i,k\}$ gives $u_i=u_k$, except that the case in which $u$ is parallel to this $e_s$ requires separate consideration. In that case both components are already zero. If their common value were nonzero, $u$ would not be parallel to $e_i$, and taking $s=i$ would give $u_i=(1-\lambda)u_k$, contradicting $\lambda\ne0$. Thus $u_i=u_k=0$.

Repeating this argument for every $k\notin\{i,\ell\}$ gives $U_i e_\ell\in K e_\ell$. Given $j,\ell$, choose $i$ distinct from both $\ell,\sigma(j)$. Then $T^\lambda_{i,\sigma(j)}$ is invertible and fixes $e_\ell$, so (1) gives $W_j e_\ell\in K e_\ell$.

**Step 2.** Set $u_{i\ell}=(U_i)_{\ell\ell}$ and $w_{j\ell}=(W_j)_{\ell\ell}$. For $\ell\ne i$, we have

$$
u_{i\ell}=c_{ij}w_{j\ell}.
$$

For any two rows $i,k$, choose a third index $\ell$. It follows that $c_{ij}/c_{kj}$ is independent of $j$. Hence $c_{ij}=a_i b_j$. Dividing $U_i$ by $a_i$ and multiplying $W_j$ by $b_j$ normalizes all the coefficients $c_{ij}$ in (1) to one. Now all the $W_j$ are the same invertible diagonal matrix $D_0=\operatorname{diag}(d)$, and for $\ell\ne i$ we have $U_i e_\ell=d_\ell e_\ell$.

**Step 3.** Take two columns $j\ne l$ and choose $i\notin\{j,l\}$. Applying the two corresponding normalized equations (1) to $e_i$ and subtracting gives

$$
\mu(d_j e_j-d_l e_l)=
\lambda d_i(e_{\sigma(j)}-e_{\sigma(l)}).
$$

The supports on the two sides agree, so $\sigma$ fixes every unordered two-element subset. For $n\ge3$ it must be the identity. Hence $d_j=d_l$ for all pairs of columns, and consequently $\mu=\lambda$. Now $D_0$ is a scalar matrix, and taking $j\ne i$ in (1) gives $U_i=D_0$ for every normalized row transformation. Restoring the scalar factors on both sides and the initial common permutation proves the theorem. $\square$

## 4 Allowing a different coefficient at each position

Replace $\lambda$ by an entrywise nonzero weight array $L$ with $L_{ii}=1$. Likewise, let $M$ be entrywise nonzero with $M_{ii}=1$. Then

$$
AB=L\circ A\circ B\quad\Longrightarrow\quad
F(A)G(B)=M\circ F(A)\circ G(B)
$$

holds for all inputs if and only if there exist invertible diagonal matrices $D,E,S$ and a permutation matrix $P$ such that

$$
F(A)=D P A P^T S,\qquad G(B)=S^{-1}P B P^T E,\qquad
M=S(P L P^T)S^{-1}.
$$

**Proof.** Sections 1 and 2 carry over unchanged. In the pivot argument, simply replace the two occurrences of $-\lambda$ by the negatives of the nonzero weights at the respective positions. In Step 1 of Section 3, once we know that $u,w$ are collinear, take $s=i$ directly. Row $i$ of $T^L_{ii}$ is zero, so $u_i=0$. Taking $s=k$ gives $w_k=0$ and hence $u_k=0$. Step 2 is unchanged. Set $\widetilde L=PLP^T$. Step 3 becomes

$$
M_{ij} d_j e_j-M_{il}d_l e_l=
d_i(\widetilde L_{i,\sigma(j)}e_{\sigma(j)}-\widetilde L_{i,\sigma(l)}e_{\sigma(l)}).
$$

Hence $\sigma$ is the identity and $M_{ij}=d_i\widetilde L_{ij}/d_j$. Taking any $j\ne i$ in the weighted version of (1) gives $U_i e_i=d_i e_i$. Thus after normalization we have $U_i=W_j=S=D_0$. The converse follows by direct substitution.

**An effective classification.** After a simultaneous relabeling, write $r_{ij}=M_{ij}/\widetilde L_{ij}$. The two relations are linearly equivalent if and only if

$$
r_{ij}r_{ji}=1,\qquad r_{ij}r_{jk}r_{ki}=1
$$

hold for all distinct indices. Necessity follows by cancellation of the ratios. For sufficiency, take $d_1=1,\ d_i=r_{i1}$. Then $r_{ij}=d_i/d_j$. Thus it suffices to examine the products of the weights around cycles of length two and three, without enumerating longer cycles.

## 5 Context in the literature and verification

Recovering the span of bilinear forms from their common zero set follows the approach used in zero-product determination problems. Compare [Zero product determined matrix algebras](https://www.sciencedirect.com/science/article/pii/S0024379507005289). Section 1 accomplishes only this step. Sections 2 and 3 must additionally recover the rows, columns, and parameter. For the original equality itself, compare [A Schur-fire Way to Make Matrix Products Coincide](https://scholarship.claremont.edu/jhm/vol16/iss1/4/). We do not regard the failure of a literature search to locate the same theorem as proof of priority.

The companion program checks/reconstruction.py tests the rank criterion individually on all 512 coefficient arrays of order three over the field with two elements and on all 19683 coefficient arrays of order three over the field with three elements for each of $\lambda=1,2$. These finite examples cannot replace the general proof.
