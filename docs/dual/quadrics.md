# A degree test for symmetric determinants without base points

[Overview](index.md) · [Extremal matrix](extremum.md) · [中文对照](../../docs-zh/dual/quadrics.md)

Let $V,S$ be complex vector spaces of dimensions $r\ge1,m$ respectively. Let $M:S\to\operatorname{Sym}^2 V^*$ be linear. Pairing a vector with the symmetric matrix $M(s)$ gives a system of quadrics on $V$ and its polarization

$$
             q(v)(s)=v^T M(s)v,\qquad B(v,w)(s)=v^T M(s)w .
$$

Assume throughout that $q(v)\ne0$ for every $v\ne0$. Then $Q:[v]\mapsto[q(v)]$ is a morphism $\mathbf P V\to\mathbf P S^*$. It is finite onto its image since the pullback of the hyperplane bundle is ample, of degree two on every line.

**Theorem.** If $Q$ is generically one-to-one onto its image, then $\det M$ is nonzero and irreducible, and the hypersurface it defines is normal with canonical singularities. Proposition 3 gives the converse under the same base-point assumption.

## 1. The first rank stratum

Write $\mathcal B$ for the projective pairs $([v],[w])$ satisfying $B(v,w)=0$, and $D$ for pairs of distinct points with equal image under $Q$. They are empty together. Otherwise

$$
                       \dim D=1+\dim\mathcal B .
$$

Indeed $v,w$ in a polar pair are independent by the base-point condition. Choose representatives on projective charts and vary $t\in\mathbf C^*$. This gives the pairs

$$
                       ([v+tw],[v-tw]) .
$$

They lie in $D$. Conversely lift a pair in $D$ to $x,y$ with $q(x)=q(y)$. Their sum and difference give a polar pair, recovering the displayed parametrization after rescaling. Only a common scalar and a relative sign are free in the lifts. Thus these finitely many chart maps cover $D$ and have finite fibers.

By finiteness, $\dim D\le r-2$ for generic degree one, while $\dim D=r-1$ for larger degree in characteristic zero. Let $T_a$ denote the locus of $[v]$ where $B(v,-)$ has nullity $a$. Consider the incidence

$$
              I=\{(s,[v])\in S\times\mathbf P V:M(s)v=0\}.
$$

For $a>0$ the fibers of $\mathcal B$ over $T_a$ have dimension $a-1$. The fibers of $I$ have dimension $m-r+a$ by transposition. Thus $T_0$ is dense in either case, since $\dim\mathcal B\le r-2$. In degree one the part of $I$ over all positive nullities has dimension at most $m-2$. In higher degree that part has dimension exactly $m-1$. A negative upper bound means emptiness.

Now suppose the generic degree is one. Over $T_0$ the incidence is a vector bundle of total dimension $m-1$. Every component has at least this dimension by the $r$ defining equations. Hence $I$ is irreducible. Its image in $S$ is the determinant locus, a proper subset containing the origin. This hypersurface has dimension $m-1$, so its general matrix has corank one. There the adjugate formula gives a nonzero derivative proportional to $q(v)$ at a kernel generator $v$. Thus the determinant is irreducible and reduced. Its singular locus consists of matrices of corank at least two.

A nonempty stratum of corank $k\ge2$ has codimension at least $k+1$ in $S$. Its preimage lies in a proper closed subset of $I$ and has fibers of dimension $k-1$.

## 2. How much each further coefficient costs

For $s(t)$ modulo $t^l$, let $k_j$ count Smith exponents of $M(s(t))$ at least $j$, taking zero elementary divisors to have exponent $l$. Here $1\le j\le l$. A jet on the hypersurface has $\sum_j k_j\ge l$. At a singular center the constant term costs at least $k_1+1$ conditions by §1.

Fix the prefix through degree $j-1$, with $1\le j<l$. Diagonalize its symmetric matrix by congruence over $\mathbf C[[t]]$. A diagonal pivot of least order exists after replacing a basis vector by a sum of two if needed, since two is a unit. It divides its whole row, so split it off and repeat. Let $P$ consist of the constant columns of the basis change corresponding to the last $k_j$ diagonal terms, all divisible by $t^j$. Its columns are independent. Adding $s_j=z$, eliminating the earlier pivots, dividing the last block by $t^j$ and reducing modulo $t$ gives

$$
                         C+P^TM(z)P .
$$

Indeed each off-block correction has order at least $2j-(j-1)=j+1$. The residual nullity is $h=k_{j+1}$. Tangents to the fixed-nullity stratum annihilate the restriction of $P^TM(\delta z)P$ to this kernel by differentiating a Schur complement. These restrictions span at least $h$ dimensions. Otherwise fewer than $h$ quadrics would have no common projective zero on a space of dimension $h$, contradicting the projective dimension bound. Thus the new coefficient costs at least $h$ conditions for each prefix.

Singular-centered jets therefore have ambient codimension at least $1+\sum_j k_j\ge l+1$. The [jet criterion](foundations.md) proves normality and canonical singularities.

For clarity, the dimension count uses a finite constructible stratification. The complex nullity of multiplication by the matrix modulo $t^j$ is $\sum_{a=1}^j k_a$. These ranks are given by minors, so fixing the successive differences fixes constructible sets. Apply the dimension bound for fibers to the truncation maps on these sets. No algebraic choice of pivot basis over the whole stratum is required.

## 3. Converse

**Proposition.** If $\det M$ defines an integral normal canonical hypersurface and $q$ has no base point, then $Q$ has generic degree one.

Suppose instead that the degree exceeds one. By §1 the incidence $I$ has dimension $m-1$ with two distinct components of this dimension. One is the closure of the bundle over $T_0$. Another lies over the closed complement, whose preimage has dimension $m-1$.

Every nonempty corank-$k$ stratum with $k\ge2$ still has ambient codimension at least $k+1$. In fact, over these centers the determinant vanishes automatically modulo $t^k$ along every jet, by expansion in the last $k$ rows after a constant basis change. These singular-centered jets must have dimension strictly below $(m-1)k$ by the jet criterion. This forces the stated codimension. Hence the preimage of all these strata has dimension at most $m-2$ by the fiber dimensions. Both components must meet the open set of corank one. There the projection is an isomorphism onto an irreducible open of the hypersurface since its kernel line is regular on each minor chart. This is impossible. $\square$

## 4. Application at the extremum

Let $J$ be the all-ones matrix and $L_H(X)=X^TH-X\circ H$, with $\circ$ denoting entrywise multiplication. At $H=J+I$ in size $n\ge4$, both kernels for the entrywise pairing are the [extremal space](extremum.md)

$$
 V_n=\{X=X^T:\operatorname{diag}X=0,\ X\mathbf1=0\},
 \qquad \dim V_n=n(n-3)/2 .
$$

On symmetric directions $Z$, the compression $\langle Z,XY-X\circ Y\rangle$ on $V_n$ is symmetric in $X,Y$. Its quadratic map is

$$
                q(X)=X^2-X\circ X,\qquad ((I+J)\circ q(X))\mathbf1=0 .
$$

The last identity follows from $X^2\mathbf1=0$ and $(X^2)_{ii}=\sum_j X_{ij}^2$. Hence either the leading principal block of size $n-1$ or all off-diagonal entries determine the output. There are nonzero polar pairs from six labels onward. With $a=e_1-e_2$, $b=e_3-e_4$, $c=e_1+e_2-e_3-e_4$ and $d=e_5-e_6$, take

$$
         X=ab^T+ba^T,\qquad Y=cd^T+dc^T,\qquad XY=X\circ Y=0.
$$

Even so, the next certificates prove generic injectivity and absence of base points for $n=6,7$. Thus the symmetric section, the full initial determinant, and the germ of $\det L_H$ there are normal canonical by [deformation](foundations.md). The same holds in larger sizes if both kernels are exactly this space on one such block, extended by zeros. No conclusion for an unrestricted block of size eight or larger follows.

## 5. Exact certificates at six and seven labels

Write $R$ for the coordinate ring of $V_n$. Let $I_0=(q_i)$ be the ideal of output coordinates. For an integral point $x$ choose $j$ with $q_j(x)$ nonzero modulo the test prime. The second ideal $I_x$ is generated by $q_j(x)q_i-q_i(x)q_j$. The entries below are dimensions of the degree-$d$ quotient spaces in the indicated finite field.

| $n$ | Prime | $d$ | $\dim R_d$ | $\dim (R/I_0)_d$ | $\dim (R/I_x)_d$ |
|---:|---:|---:|---:|---:|---:|
| 6 | 7 | 4 | 495 | 0 | 1 |
| 7 | 127 | 6 | 27132 | 0 | 1 |

The integral coordinates are the edges among the first $n-1$ vertices with total sum zero. Zero row sums determine the other edges. The [basis](../../checks/dual/self_pair.py) uses edge differences relative to the first lexicographic edge in lexicographic order. For the [six-label check](../../checks/dual/qmap.py), take $x=(1,3,4,2,5,2,1,3,0)$ in this basis. The program multiplies each generator from the leading principal block by every quadratic monomial.

For the [seven-label check](../../checks/dual/qmap7.py), index vertices modulo seven. Here $\omega=2$ has order seven modulo $127$. In character $a$ take

$$
 X_{i,i+d}=\omega^{ai} c_d,\qquad d=1,2,3,\qquad
 \sum_{d=1}^3(1+\omega^{-ad})c_d=0.
$$

Extend by symmetry and a zero diagonal. Each character has two free coefficients by the displayed row sum. Fourier inversion gives an invertible basis change over the finite field. Weight-$b$ terms of $q_{0,d}$ acquire the factor $\omega^{bi}$ in $q_{i,i+d}$, so separating weights recovers precisely the span of the off-diagonal equations. The point $x$ has only weight zero, with $(c_1,c_2,c_3)=(1,3,-4)$, and hence lifts integrally. The two ideals both split by weight.

For either ideal $I$, multiplication by all cubic monomials first gives $(R/I)_5$ in each weight. The dimensions by weight are $(3,3,3,3,3,3,3)$ for the base ideal and $(14,4,4,4,4,4,4)$ for the fiber. To get degree six form $R_1\otimes (R/I)_5$ and identify the lifts $x_i\otimes (u/x_i)$ of each monomial $u$ for all dividing variables $x_i$. These differences generate the kernel of multiplication before quotienting, and $I_6=R_1 I_5$. Summing the resulting dimensions gives the last row.

The programs pack residues into integer lanes. In the first check a pivot step is bounded by $6+6^2<2^8$ per lane. In the second the bounds are $126+126^2<2^{16}$ for pivots and $1224\cdot126^2<2^{32}$ for back substitution. Each prime is one less than a power of two, so folding the high bits down reduces the residues without inter-lane carries.

The nonzero minors in integral coordinates remain nonzero in characteristic zero. Thus the first quotient vanishes in the indicated degree, ruling out base points. The second has dimension exactly one over $\mathbb C$ since evaluation at $x$ is nonzero. Scale a linear form $u$ to satisfy $u(x)=1$. Every degree-$d$ monomial equals its value at $x$ times $u^d$ in the quotient. The same holds in higher degrees by multiplication, using the relation for each $x_i u^{d-1}$. The projective fiber has length one. For a finite map, fiber length is upper semicontinuous, so the generic degree is one.
