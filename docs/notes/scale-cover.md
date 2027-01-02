# Six possible borders along a chord of order four

[Preprint](../../paper/lifts.md) · [Research map](index.md) · [Scale criterion](lifting.md) · [Transversality check](../../checks/lifts/verify_dense_chord.py) · [Cubic checks](../../checks/lifts/verify_scale_cover.py) · [中文对照](../../docs-zh/notes/scale-cover.md)

**All orders.** For every $n\ge4$ one irreducible family dominates the first endpoint. A general member has minimum field degree $2n-2$ and full symmetric scale monodromy. See [§§4–10 and 12](../../paper/lifts.md) and the [checks](../../paper/check_lifts.py). This note retains the original order-four argument.

**Order-four case.** Some active chords of order four have invertible differences in both matrices and rank-one defect supported on every entry away from the endpoints. Each finite complex point admits an active border of width one. But the generic border scale has degree six over $\mathbb C(z)$. This counts choices of scale, with the two independent scalings of the added row and column ignored. It gives no general lower bound for parametrizing the principal component.

## 1. Constructing the endpoints

Start with an invertible exact pair $(A,B)$ and a second pair $(D_s(A+\epsilon U),(B+\epsilon V)D_t)$, where $D$ denotes diagonalization. Put $G=F(U,B),J=F(A,V)$. Solve

$$
G+J+\epsilon F(U,V)=0,\qquad D_sG+JD_t=uv^T.
$$

Then both endpoints are exact and the defect of their difference is $-\epsilon uv^T$. At $\epsilon=0$ one needs $G_{ij}=-J_{ij}=u_i v_j/(s_i-t_j)$. Let row $i$ of $L$ be the transposed right kernel of $B-D_{B_{i*}}$, and column $j$ of $K$ the transposed left kernel of $A-D_{A_{*j}}$. Assume these kernels are lines. Set $Z_{ij}=1/(s_i-t_j)$. Row and column compatibility reduces to

$$
(L\circ Z)v=0,\qquad u^T(K\circ Z)=0 .
$$

Normalize $u_1=v_1=1$ and restrict each new row or column variation to a complement of its kernel. For fixed remaining scales the two matrix equations now have 32 unknowns, including $s_1,s_2$. If both weighted matrices have corank one and their determinants have independent derivatives in those scales, the Jacobian is invertible. Indeed a null variation first differentiates the displayed kernel equations. Multiplying by opposite kernel vectors forces both determinant derivatives to vanish, hence both scale variations vanish. Normalization and the complements then kill every other variation.

Use the [first chart example](chord-chart.md) modulo 17 at $w=6$, and take

$$
s=(4,1,14,13),\quad t=(15,2,10,12),\quad
u=(1,10,16,5)^T,\quad v=(1,14,5,1)^T .
$$

The two determinants vanish, all cofactors are nonzero and the scale Jacobian is $\left(\begin{smallmatrix}8&12\\3&14\end{smallmatrix}\right)$ with determinant 8 modulo 17. Together with $w^2=171/400$ the Jacobian is still invertible. Repeated linear correction modulo successive powers of 17 gives a 17-adic witness. Embed the finitely generated characteristic-zero field of its entries in the complex numbers. Simultaneously add 1 to both scale vectors before deforming, preserving all differences. The implicit function theorem gives nearby chords. At the limit the two endpoint differences are $D_sA,BD_t$, both invertible. Every variation row and column is independent of its old direction because the corresponding row of $G$ or column of $J$ is nonzero. Thus the new chords are active for every finite parameter.

## 2. Two limiting cubic equations

On the chord $(X(z),Y(z))$ put $h=\epsilon z(z-1)$. The required cross blocks are $xu,yv^T$ with $xy=h$. The scale equation is

$$
H=v^T\operatorname{adj}(Y-yD_v)\operatorname{adj}(X-xD_u)u,\qquad
T(z,x)=x^3H(z,x,h/x)=0.
$$

Set $a=v^T\operatorname{adj}(Y)\mathbf1$, $b=\mathbf1^T\operatorname{adj}(X)u$ and let $k$ be the coefficient of $x^3$ in $T$. The leading and constant coefficients are nonzero constant multiples of $a$ and $h^3b$. The degree bounds in $z$ for the three tests are $3,3,6$. At the limit $X=(I+zD_s)A,Y=B(I+zD_t)$. Reducing gives

$$
a_0=-6z^3-2z^2-8z+4,\quad b_0=-3z^3-4z^2+3z-1,\quad k_0=-z^4+2z^3-5z^2+5z+7 .
$$

These are pairwise coprime even after homogenization to the indicated bounds. This persists for small perturbations. At every nonendpoint at least two terms survive, giving a nonzero finite root. The endpoints can be bordered separately. A finite simple root $z_0$ of $k_0$ away from both endpoints lifts because the reduced polynomial is squarefree there.

At zero deformation write $H_x=H(z,q,0),H_y=H(z,0,q)$. The two specializations modulo 17 are

$$
\begin{array}{c|cc}
 &z=0&z=1\\\hline
H_x&-4q^3-8q^2-8q+7&-5q^3-7q^2+2q+8\\
H_y&2q^3+4q^2+5q+7&-7q^3+7q^2-3q+8
\end{array}
$$

Neither cubic in the first column has a root in the residue field. Both in the second have a rational simple root. Hence each cubic is irreducible over $\mathbb F_{17}(z)$ and stays so over algebraically closed constants. Otherwise Frobenius would permute three linear factors transitively, yet the rational simple root fixes one. There is no degree drop at either specialization. A geometric factorization after lifting would reduce to one here by taking primitive polynomial factors over a finite valued extension. The total degree in $q$ does not drop. Thus both limiting cubics remain irreducible over $\mathbb C(z)$.

## 3. Why the two triples join

Suppose reducible fibers occur along a sequence of nonzero deformations tending to zero. Take two factors of positive degree in $x$, clear denominators and pass to projective coefficient limits. Degrees in $z$ are bounded. Their product tends projectively to $x^3H_x$ with no loss of degree. At generic fixed parameter three roots tend to the nonzero roots of the first cubic. In the other chart $y=h/x$, three further roots tend to the nonzero roots of the second. Applying the same limit to the reciprocal factors shows that each triple belongs to one factor. They must split three and three.

Near $(z_0,0,0)$ solve $H=0$ for $z$ since its derivative there is nonzero. With $y'=y/(z(z-1))$ the remaining equation becomes $xy'=\epsilon$. Inside a small bidisc this is a connected annulus. One end approaches the first triple with small fixed nonzero $x$, the other approaches the second with small fixed nonzero $y'$. Choose these values to avoid vertical factors of the limits. This is possible since $a_0b_0$ is nonzero there, so neither limiting branch has constant base coordinate. The two ends would belong exclusively to distinct factors. Two holomorphic factors with identically zero product on a connected annulus cannot do this.

This gives the claimed degree for sufficiently small nonzero deformations. Finite-field calculations check the starting data only. The passage through deformation is the main point to audit.
