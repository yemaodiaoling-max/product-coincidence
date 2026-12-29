# Sharp corank and a gap on the full torus

[Overview](index.md) · [Quadratic maps](quadrics.md) · [中文对照](../../docs-zh/dual/extremum.md)

Let $H$ be a complex $n$-square matrix with every entry nonzero. Write $J=\mathbf1\mathbf1^T$ and use $\circ$ for entrywise multiplication. Define

$$
 L_H(A)=A^TH-A\circ H,\qquad s(H)=\dim\ker L_H,\qquad H_0=J+I .
$$

**Theorem.** For $n\ge6$, the exact maximum is

$$
             s(H_0)=s_*=\frac{n(n-3)}2 .
$$

For $n\ge7$, every $H$ outside the independent row and column scalings of $H_0$ satisfies

$$
             s(H)\le s_*-(n-6).
$$

The gap is a lower bound on the deficit, with no assertion of optimality. All scalings here are invertible. For diagonal $D,E$ one has $L_{DHE}(D^{-1}A)=L_H(A)E$. The proof separates two cases according to whether a minor of size two with disjoint row and column sets is nonzero.

## 1. Removing indices

For a proper subset $K$ of $k\ge3$ labels, let $s_K$ be the dimension of the space of solutions supported on $K\times K$. Relabel both axes together so that $K$ comes last. The equations are

$$
             \sum_j H_{jl} A_{ji}=H_{il}A_{il} .                 \tag{1}
$$

Record $A_{11}$ and the entries $A_{ji}$ with $i\le n-k$ and $i<j<n$. Process these columns in order. Taking $l=i$ determines $A_{ni}$ since the diagonal term cancels. For $i>1$, taking $l=1$ gives $A_{ii}$ from the previously determined $A_{i1}$. Taking $l>i$ then gives the rest of row $i$. Thus

$$
             s(H)\le 1+\binom{n-1}{2}-\binom{k-1}{2}+s_K .       \tag{2}
$$

Supported solutions satisfy $A_{K,K}^T H_{K,K^c}=0$ by (1). There is no nonzero rank-one solution. Indeed $A=uv^T$ would give

$$
                 v_i(u^T H)_j=u_i H_{ij}v_j .
$$

If $u_i\ne0$ then $v_i\ne0$, and $u^TH$ has the support of $v$. Hence $u,v$ have the same support. Summing over $i$ gives $v_j=\sum_i v_i$ throughout that support. It must be a singleton, contradicting full support of the corresponding row of $H$.

## 2. A nonzero disjoint minor

Fix the column pair $T$ of such a minor. For every $K$ disjoint from $T$ with $k\ge3$ and $W=H_{K,T}$ of rank two, we claim

$$
                        s_K\le\binom{k-2}{2}.                      \tag{3}
$$

For $k=3$, each supported solution has rank at most one and hence vanishes. For $k\ge4$, let $U$ be a basis matrix of $\ker W^T$. Every supported solution has $A_{K,K}=UV^T$ for a unique matrix $V$. Write the rows of $U,V,W$ as $u_i^T,v_i^T,w_i^T$ respectively. Then (1) gives

$$
          v_i^Tz_j=H_{ij}u_i^Tv_j,\qquad
          z_j=\sum_{a\in K}H_{aj}u_a,\qquad i,j\in K .           \tag{4}
$$

Call $i$ removable if deleting its row preserves rank two of $W$. Then $u_i\ne0$, since a relation among the rows can use row $i$ with coefficient one. At most one index is nonremovable. Indeed if there is one, all other rows lie on a common line and any of them can be removed since none is zero.

Suppose every evaluation $A\mapsto v_i$ at a removable index surjects onto $\mathbf C^{k-2}$. For each such $i$, taking equal indices in (4) gives $z_i=H_{ii}u_i$. Thus $H_{K,i}-H_{ii}e_i$ lies in the image of $W$ and vanishes at coordinate $i$. For some $\eta_i\ne0$ we have

$$
        H_{ji}/H_{ii}=\eta_i\det(w_j,w_i)\qquad(j\in K,\ j\ne i).
$$

This excludes even one nonremovable index, since two of the remaining, removable rows would be proportional. In particular the case of only three removable rows when $k=4$ is excluded.

For distinct indices, (4) gives $v_i^Tu_j=(H_{ij}/H_{jj})u_i^Tv_j$. The left side is a nonzero functional by surjectivity. Interchanging the indices yields $H_{ij}H_{ji}=H_{ii}H_{jj}$. Put $P_{ij}=\det(w_i,w_j)$. On any four labels we now have

$$
       -\eta_i\eta_jP_{ij}^2=1\quad(i\ne j),\qquad
       P_{12}P_{34}-P_{13}P_{24}+P_{14}P_{23}=0 .
$$

The first identities make the three products in the Plücker relation have equal nonzero squares, an impossibility in characteristic zero. Hence some removable index has evaluation rank at most $k-3$. If $v_i=0$, column $i$ vanishes and (1) forces its row to vanish as well. Induction gives

$$
         s_K\le k-3+s_{K\setminus\{i\}}\le k-3+\binom{k-3}{2}
              =\binom{k-2}{2}.
$$

Take $K=T^c$ in (2) and (3). The resulting bound is $s_*-(n-6)$. For $n=6$ this suffices for the upper bound but does not decide uniqueness.

## 3. All disjoint minors of size two vanish

For any two rows their ratio is constant on columns outside those labels. These ratios are transitive by choosing a column outside three given labels. Thus $H_{ij}=a_i b_j$ off the diagonal. Scale to $H=J+\operatorname{diag}(d_i)$ with $d_i\ne-1$. Writing $z_i$ for column sum $i$ of $A$, we get

$$
       A_{ii}=z_i,\qquad A_{ij}=z_i+d_j A_{ji}\quad (i\ne j),
       \qquad\sum_{k\ne i}A_{ki}=0 .                               \tag{5}
$$

For fixed $z$ the pair of opposite entries is determined unless $d_i d_j=1$. Each such edge requires $z_i+d_jz_j=0$ and leaves one variable, entering the two column sums with coefficients $1,d_j$. Bound the freedom in $z$ first, then the dimension of the homogeneous edge system at fixed $z$. The contributions add as upper bounds even if the inhomogeneous constraints couple the components.

* A clique of $m\ge3$ vertices with $d_i=1$ forces $z$ to vanish there. Its unsigned incidence matrix has rank $m$, since a left relation changes sign across every edge. The contribution is at most $\binom m2-m$. A clique of size two contributes at most one.
* A pair of distinct reciprocal values gives a complete bipartite graph of part sizes $a,b$, with $m=a+b$. There is at most one free coordinate in $z$. A spanning tree gives $m-1$ independent columns by eliminating leaves. The contribution is at most $1+(a-1)(b-1)$.
* An isolated vertex contributes at most one.

Each contribution is bounded by $f(m)=m\max(1,(m-3)/2)$, using $ab\le m^2/4$. The successive differences of $f$ are nondecreasing. With at least two components the sum is at most $f(n-1)+1=(n-1)(n-4)/2+1$ for $n\ge6$. A single complete bipartite component contributes at most $n^2/4-n+2$. Both expressions are at most $s_*-(n-6)$.

Only the full clique remains. Then $H=H_0$ after scaling. Formula (5) and the incidence rank give precisely

$$
 \ker L_{H_0}=V_n=\{A=A^T:\operatorname{diag}A=0,\ A\mathbf1=0\},
 \qquad \dim V_n=\binom n2-n=s_* .
$$

This calculation of $V_n$ holds already for $n\ge3$. It proves attainment in the stated range. $\square$

## 4. The first transverse coefficient

Take $n\ge7$. The left kernel at $H_0$ for the entrywise pairing is also $V_n$, by transposition. The first compression is

$$
          C_Z(A,B)=\langle Z,AB-A\circ B\rangle,\qquad A,B\in V_n .
$$

At $Z=I$ this is $\operatorname{tr}(AB)$, nondegenerate by positivity on the real form. A Schur complement at the invertible block of $L_{H_0}$ therefore gives multiplicity $s_*$ for the determinant there. The corank bound alone would not suffice, as [complete cancellation](second-order.md) shows.

**Proposition.** The compression vanishes on the tangent space to the scaling orbit

$$
          T=\{Z: Z_{ij}=(u_i+v_j)(H_0)_{ij},\ u,v\in\mathbf C^n\}.
$$

For $Z\notin T$ we have $\operatorname{rank}C_Z\ge n-5$.

**Proof.** Vanishing on $T$ follows by differentiating the scaling identity. For distinct labels $i,j,r,s$ put $a=e_i-e_j$, $d=e_r-e_s$. Take $b,c$ with sum zero supported on the complement of these labels. For $A=ab^T+ba^T$ and $B=cd^T+dc^T$ one obtains

$$
                  C_Z(A,B)=(b^Tc)(a^TZd).
$$

A nonzero rectangle difference $a^TZd$ gives rank at least $n-5$ by the nondegenerate dot product on that complement's zero-sum subspace. If all differences vanish, row differences are constant outside their two labels. As in §3, now additively, $Z_{ij}=u_i+v_j$ off the diagonal. Subtract a vector of $T$, leaving a nonzero diagonal $\operatorname{diag}(z_i)$.

In edge coordinates on $V_n$ the diagonal form has weights $z_i+z_j$. Let $G$ consist of the $e$ edges of weight zero, with $p$ bipartite components including isolated vertices. Its unsigned incidence matrix has rank $n-p$ by the same sign argument. Projecting $V_n$ onto the other edges gives a subspace of codimension $p$, since those edge columns span the cokernel of the incidence matrix of $G$. Restriction to this subspace loses at most $2p$ in rank. Hence

$$
              \operatorname{rank} C_Z\ge\binom n2-e-2p .
$$

If $m\ge3$ coordinates vanish, they form a clique. Thus $p\le n-m$ and all $m(n-m)$ crossing edges have nonzero weight. The rank is at least $(m-2)(n-m)\ge n-3$. With at most two zeros all components are bipartite. A component on $j\ge2$ vertices contributes at most $j^2/4+2$ to $e+2p$. Its contribution per vertex is at most $\max(2,n/4+2/n)$ by convexity on $[2,n]$. A singleton contributes two. Substitution again gives rank at least $n-3$. $\square$

## 5. Kernel lengths

Over $R=\mathbf C[t]/(t^\ell)$ let $H(t)$ have unit entries, and put $b_\ell=\dim_{\mathbf C}\ker L_{H(t)}$ on $R^{n\times n}$. Each positive Smith exponent contributes at most $\ell$, so $b_\ell\le\ell s(H(0))$. If the center is extremal, scale to $H_0$. Suppose that after removing lower-order scalings one has $H(t)=H_0+t^a Z\bmod t^{a+1}$, where $1\le a<\ell$. Then

$$
             b_\ell\le\ell s_*-(\ell-a)\operatorname{rank} C_Z.
$$

Indeed the Schur complement starts with $t^a C_Z$, so at least $\operatorname{rank} C_Z$ exponents equal $a$. A coefficient in $T$ is removed by unit scalings at that order. Thus the first transverse term costs at least $(\ell-a)(n-5)$ dimensions. Equality $b_\ell=\ell s_*$ holds precisely for row and column scalings of $H_0$ by units of $R$. The [rational checks](../../checks/dual/corank.py) verify the compression rank and selected length-two calculations at orders seven and eight.
