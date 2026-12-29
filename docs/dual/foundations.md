# Why the dual determinant detects cancellation

[Results](index.md) · [Priority notes](prior-art.md) · [中文对照](../../docs-zh/dual/foundations.md)

## 1. A return to the original equation

All vector spaces are over $\mathbb C$. Pair matrices entry by entry without conjugation. Write

$$
 F(A,B)=AB-A\circ B,\quad L_H(A)=A^TH-A\circ H,\quad D_n(H)=\det L_H.
$$

The transpose of the operator in this pairing is $L_H^*(B)=HB^T-H\circ B$. For a perturbation $Z$,

$$
 \langle L_Z(A),B\rangle=\langle Z,F(A,B)\rangle.
$$

If $L_H$ has corank $k$, choose bases of the two kernels and put the invertible part in a block $U$. In these coordinates the local equation, up to an invertible factor, is

$$
 L_{H+Z}\sim\begin{pmatrix}U+P&Q\\R&T\end{pmatrix},\qquad
 \det\bigl(T-R(U+P)^{-1}Q\bigr)=0,\qquad
 T_{ji}=\langle Z,F(A_i,B_j)\rangle.
$$

The perturbation blocks are linear. The degree-$k$ part is proportional to $\det T$. If every kernel pair solves the original equation, $T$ vanishes identically and the multiplicity is at least $2k$. Even exact multiplicity only describes the first nonzero degree. Higher-order cancellation along special paths requires another argument.

## 2. Which general tools enter the proofs

A length-$l$ jet solves the equations modulo $t^l$. For an integral hypersurface of dimension $d$, jets with smooth center form an irreducible set of dimension $ld$. Jets over singular centers must have dimension strictly less than $ld$ for every length to give canonical singularities. This is [Mustaţă, Theorem 0.1](https://arxiv.org/pdf/math/0008002#page=1) together with the dimension bound from the number of equations. For local complete intersections in characteristic zero, rational singularities are equivalent to normal canonical singularities.

Where integrality is not known initially, the strict bound for $l=2$ rules out both generic nonreducedness and divisorial singularities, since the tangent space at a singular point of a hypersurface is the full ambient space. The hypersurface is Cohen–Macaulay, so Serre's criterion gives normality. For a homogeneous equation all components contain the origin, forcing integrality.

Rational singularities lift from a nonzero linear section by [Elkik's deformation theorem](https://doi.org/10.1007/BF01578068). Add back one coordinate at a time. Its vanishing defines a Cartier divisor because the restricted equation is nonzero. The same argument works for an initial form of degree $e$ by using the flat family $t^{-e}f(tx)$. All nonzero fibers are isomorphic by dilation. The rational locus is open, and for a cone rationality near its vertex suffices by scaling.

For the tree polynomial in [the second-order proof](second-order.md) we use [Bath, Mustaţă and Walther, Theorem 1.1](https://arxiv.org/pdf/2412.11309#page=1). It gives rational singularities for an irreducible polynomial of degree at most one in each variable. We apply it after taking a section. The full $D_n$ is generally of higher degree in an entry.

[Bath and Mustaţă, Theorem 1.3](https://arxiv.org/pdf/2601.22072#page=2) compare the determinant and the projective kernel incidence of a square matrix of regular functions on a smooth irreducible complex base. For a proper nonempty determinant locus, rational singularities on it are equivalent to rational singularities on the incidence together with the stated pure codimension and local complete intersection condition. This comparison alone does not identify the incidence with the original two-matrix solution variety.
