# The golden-ratio exception in order four

[Contents](../README.md) · D025 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/algebra/golden-ratio.md)

Continuing [24](products.md), we first present a family that can be checked directly by hand and then prove that it is the only possible exception in order four. We work over the real or complex numbers throughout.

## 1 Infinitely Many Commuting Partners

Suppose $r^2+r=1$ and set $q=-1/r$, which is precisely the other root. Define

$$
A_r=\begin{pmatrix}
1&r^2&r&r\\
r^2&1&r&r\\
r&r&1&r^2\\
r&r&r^2&1
\end{pmatrix},\qquad
B_t=\begin{pmatrix}
1&q&t&1-t\\
q&1&1-t&t\\
t&1-t&1&q\\
1-t&t&q&1
\end{pmatrix}.
$$

**For every $t$, we have $A_r B_t=B_t A_r=A_r\circ B_t$.** Since both matrices are symmetric, it suffices to check the product in one order. Taking the first column as an example, write $M_j(A)=A-\operatorname{diag}(Ae_j)$. Direct elimination gives

$$
\ker M_1(A_r)=\{(p,qp,s,p-s)^T:p,s\in\mathbb F\}.
$$

Alternatively, one can verify the right-hand side by substitution and then confirm the dimension using a nonzero principal minor of order two. The remaining columns follow by interchanging the two indices within either pair and by interchanging the two pairs, which are $\{1,2\},\{3,4\}$. The direction space for each column of a partner has dimension two.

The eigenvalues of $A_r$ are $1+r^2+2r,1+r^2-2r,1-r^2,1-r^2$, all of which are nonzero. The eigenvalues of $B_t$ are $2+q,q,1-q\pm(2t-1)$. When $r=(\sqrt5-1)/2$ and $0<t<1$, both matrices are invertible and entrywise nonzero.

**An entry that directly exhibits the failure of closure under squaring.** Take $B=B_{1/2}$, $X=B_t$, and $h=t-1/2$. Then $X=B+hH$, where

$$
H=\begin{pmatrix}
0&0&1&-1\\0&0&-1&1\\1&-1&0&0\\-1&1&0&0
\end{pmatrix}.
$$

Direct multiplication gives $BH=(1-q)H$, so

$$
Z=XB^{-1}X=B+2hH+\frac{h^2}{1-q}H^2.
$$

The sum of the first two terms is still a partner, and the first column of $H^2$ is $(2,-2,0,0)^T$. Hence

$$
\boxed{(A_rZ-A_r\circ Z)_{11}=-\frac{2r^2}{1-q}(t-1/2)^2.}
$$

Whenever $t\ne1/2$, the new square lies outside the partner space. This example provides a contrast with the converse criterion in [Section 2 of Paper 24](products.md).

## 2 Why a Third Matrix Still Cannot Be Appended

Let $B$ be any invertible, entrywise nonzero partner of $A_r$, and suppose that

$$
BC=B\circ C,\qquad A_rBC=A_r\circ B\circ C .
$$

**In fact, we obtain the stronger conclusion $\operatorname{rank} C\le2$.**

Let $b_j,c_j$ denote the respective columns of $B,C$ with index $j$. Both the first column $b_1$ and $Bc_1=b_1\circ c_1$ belong to the kernel described in the preceding section. Since the first two entries of $b_1$ are nonzero and have a fixed ratio, the first two entries of $c_1$ are equal. Denote their common value by $p$. Subtracting $pb_1$ leaves the first two entries zero, so

$$
B(c_1-p e_1)\in \langle e_3-e_4\rangle.
$$

Let $w=B^{-1}(e_3-e_4)$. Then $c_1=p e_1+s w$. If $c_1\ne0$, then $s\ne0$ since otherwise equality of the first two entries would force the column to vanish. Comparison of the first entries gives $w_1=0$. Similarly, if $c_2\ne0$, then $w_2=0$. If both columns are nonzero, then $w_1=w_2=0$. Since the first two entries of each of these columns are equal, $c_1,c_2$ are both multiples of $w$. If either column is zero, the two columns are again linearly dependent. The same argument applies to the last two columns, so the total rank is at most two.

## 3 The Uniqueness Theorem

**Theorem.** Let $n\ge4$. Suppose that $A$ is invertible and entrywise nonzero and that there exists an entrywise nonzero matrix $B$ satisfying $AB=A\circ B$. If

$$
\operatorname{rank} M_j(A)\le2\qquad(\forall j),
$$

then $n=4$. After a simultaneous permutation of the row and column indices and independent rescaling of the rows of $A$, the matrix $A$ is precisely one of the matrices $A_r$ in Section 1. Conversely, both of these matrices satisfy all the requirements.

**Corollary.** Under the conditions on consecutive segments in [Section 4 of Paper 24](products.md), if $n\ge4$, then $m\le n-2$. Otherwise, $m=n-1$, and every column kernel of the first matrix has dimension at least $n-2$, so all the $M_j$ have rank at most two. By the theorem, only order four remains, and the first two sections rule out an invertible third matrix. Rescaling the rows of the first matrix and simultaneously relabeling the indices of all the matrices both preserve the conditions on consecutive segments, so the normalization causes no difficulty.

We now prove uniqueness. Readers interested only in using the example may stop here.

### 3.1 Elimination Using the First Column

Each $M_j$ has rank exactly two, since every principal minor of order two involving index $j$ equals $-a_{ij}a_{ji}\ne0$. In $A$, divide row $i$ by $a_{i1}$ ($i>1$) so that the first column becomes $(x,1,\ldots,1)^T$. This rescaling merely left-multiplies $M_j$ by an invertible diagonal matrix and leaves its kernel unchanged. Write $J=\{2,\ldots,n\}$ and $v_i=a_{1i}$ ($i\in J$).

In $M_1$, the difference between any two rows other than the first is a multiple of the first row, since those rows have the same first entry and the row space has dimension only two. We may therefore write

$$
a_{ik}=\delta_{ik}+(u_i+w_k)v_k,\qquad i,k\in J.
$$

Write $h_{ik}=u_i+w_k$. For $i\ne k$, we have $h_{ik}\ne0$.

### 3.2 Repeating the Elimination for the Other Columns

Fix $\ell\in J$ and write $p_\ell=x-v_\ell$. Solely for the rank calculation, divide each column of $M_\ell$ indexed by $k\in J$ by the corresponding $v_k$. Row 1 is $(p_\ell,1,\ldots,1)$. Row $\ell$ has first entry $1$, and its remaining entries are $h_{\ell k}$ except at position $\ell$, where the entry is zero.

For $i\ne\ell$ with $i\in J$, columns 1 and $\ell$ determine the coefficients in the row expansion

$$
\text{row}_i=h_{i\ell}\text{row}_1+(1-p_\ell h_{i\ell})\text{row}_\ell.
$$

Comparing the entries in columns $k$ and $i$, where $i,k,\ell$ are pairwise distinct elements of $J$, gives

$$
h_{\ell\ell}=p_\ell h_{i\ell}h_{\ell k}, \tag{1}
$$

$$
\frac{1-v_\ell h_{i\ell}}{v_i}
=h_{\ell\ell}-p_\ell h_{i\ell}h_{\ell i}. \tag{2}
$$

If $p_\ell=0$, then $h_{\ell\ell}=0$, and for every $i\in J\setminus\{\ell\}$ we have $v_\ell h_{i\ell}=1$. In this case, column $\ell$ of $A$ equals the first column, a contradiction. Hence $p_\ell,h_{\ell\ell}$ are both nonzero.

If $n\ge5$, then for fixed $\ell$ there are at least three other indices. For any two of these indices, we can choose a common $k$ in (1), showing that for all $i\ne\ell$ the values of $u_i$ are equal. Choosing a common $i$ shows that for all $k\ne\ell$ the values of $w_k$ are equal. Varying $\ell$, we find that the $h_{ik}$ all have the same value $h$. Equations (1) and (2) give $v_i=1/h$. The first row of $M_1$ is now $(0,1/h,\ldots,1/h)$, and all the other rows consist entirely of ones. Every kernel vector must therefore have first entry zero, contradicting the assumption that $B$ is entrywise nonzero.

### 3.3 Reduction to Three Numbers in Order Four

We now have $|J|=3$. Interchanging $i,k$ in (1) gives

$$
\frac{h_{i\ell}}{h_{\ell i}}=\frac{h_{k\ell}}{h_{\ell k}}.
$$

The right-hand side depends only on $\ell$. Denote it by $s_\ell$. For each pair of distinct indices, we have $s_i s_\ell=1$, so the three values are either all $1$ or all $-1$. If they were all $-1$, we would have $h_{ii}+h_{\ell\ell}=h_{i\ell}+h_{\ell i}=0$. Adding and subtracting the three pairwise identities would force all the diagonal entries to vanish, a contradiction. Thus $h$ is symmetric and can be written as $h_{ik}=z_i+z_k$, where $z_i=h_{ii}/2\ne0$.

Abbreviate $(z_\ell,z_i,z_k)$ to $(a,b,c)$ and denote the corresponding components of $v,p$ by $v_a,v_b,v_c$ and $p_a,p_b,p_c$, respectively. The formulas below show that indices with equal values have the same components of $v,p$. By (1) and (2),

$$
p_a=\frac{2a}{(a+b)(a+c)},\qquad v_a=x-p_a,\qquad
1-(a+b)v_a=p_a(a+b)v_b(c-b). \tag{3}
$$

If $b\ne c$, subtract from the last equation the equation obtained by interchanging $b,c$, cancel $c-b$, and then use $(a+b)p_b+(a+c)p_c=2$ to obtain

$$
[3a^2+a(b+c)-bc]x=2a. \tag{4}
$$

If all three values are distinct, subtracting from (4) the equation obtained by interchanging $a,b$ gives $[3(a+b)+2c]x=2$. Cyclically permuting the variables and subtracting again yields a contradiction. If all three values are equal, we recover the contradiction for constant $h$ in the preceding subsection. Thus exactly two values are equal, say $b=c\ne a$.

In this case, (3) gives $v_a=1/(a+b)$, while (4) with $b$ in the first position gives $x=1/(2b)$. Using $x=v_a+p_a$, we obtain

$$
\frac{1}{2b}=\frac{3a+b}{(a+b)^2},\qquad
a^2-4ab-b^2=0.
$$

Assign $a$ to index 2. Write $u=2b/(a+b)$ and $r=1-u$. Then $u^2-3u+1=0$, $u=r^2$, and $r^2+r=1$. Divide row 1 by $x$. Before the final normalization of the remaining rows, the matrix is

$$
\begin{pmatrix}
1&u&r&r\\
1&3-u&r/u&r/u\\
1&1&1+r&r\\
1&1&r&1+r
\end{pmatrix}.
$$

Using $1/(3-u)=u$ and $1/(1+r)=r$, we divide each row by its diagonal entry to obtain precisely the matrix $A_r$ of Section 1. This completes the proof.

## 4 Scope

The classification requires all the $M_j$ to have rank at most two simultaneously and the existence of at least one entrywise nonzero right partner. It is not a classification of all coincidence matrices of order four. The conclusion for consecutive segments does not cover the case in which only the full product from the first factor to the last is checked. The proof uses no numerical fitting. The accompanying script checks/products.py verifies the key identities by exact arithmetic.
