# From linear fibers to the full solution set

[Home](../README.md) · [Research index](README.md) · [Geometric demonstration](../demos/geometry.html) · [中文对照](../docs-zh/tour.md)

## Step 1. Vary just one column

Fix $A$. Write $B=[b_1,\ldots,b_n]$ and substitute each column into the original equation to obtain

$$
 (A-\operatorname{diag}(Ae_j))b_j=0.
$$

The dimension of the partner space is therefore the sum of the dimensions of these kernels. For example, if $A=I$, column $j$ must be a scalar multiple of $e_j$, so the partners are precisely the diagonal matrices. If every entry of $A$ is one and $n>1$, each coefficient matrix is the all-ones matrix minus the identity. This matrix is invertible over the real or complex numbers, so the unique solution is $B=0$.

## Step 2. Linear in each argument separately and quadratic in the pair

In order four, take $A$ with only its first row possibly nonzero and $B$ with only its fourth column possibly nonzero. Specifically, write

$$
a_1=(1,x,0,0),\qquad b_4=(z,-y,0,1)^T .
$$

All equations hold automatically except the one in position $(1,4)$. The remaining equation is $z=xy$. Holding $x$ constant gives one family of lines on the surface, and holding $y$ constant gives another. This surface is a section obtained by choosing affine coordinates. The homogeneous equations of the preceding step describe the full one-sided solution set.

## Step 3. The six permutations in order three

Choose an ordering of the indices that makes both matrices upper triangular. The first matrix has $n(n+1)/2$ free parameters. For a general first matrix, each triangular coefficient matrix has exactly one zero diagonal entry. Back substitution uniquely determines the direction of each column of its partner, leaving $n$ free scale factors. The difference between the expected dimension of the full solution set and the dimension of this family is

$$
 n^2-\left(\frac{n(n+1)}2+n\right)=\frac{n(n-3)}2.
$$

In order three, the difference is zero. The six irreducible closures have distinct generic supports, and the classification below gives the dimension upper bound. Thus each is a component. In order four, the difference is two, so these families no longer have sufficient dimension. Ruling out further components undetected by this construction also requires the [proof by reducing the order on both sides](core/classification.md). There, §3 treats components passing through coordinate directions, and §§4–7 rule out additional components that avoid all such directions.

## Step 4. From one component to thirty-one

From order four onward, the direction space is irreducible. Back in matrix space, once zero rows and zero columns are allowed, we must record separately the nonzero rows of $A$ and the nonzero columns of $B$. By the [support classification](core/classification.md), one principal component, together with one component for each of the $2^n-1$ proper subsets on each side, gives $2^{n+1}-1$ components in all. Components are named according to the support of a general point. A special point may lie on several components simultaneously.

More generally, in a graph with constraints on its edges, set the vectors at the vertices in $Z$ equal to zero. The number of parameters lost minus the number of equations that disappear is

$$
\sum_{v\in Z}(d_v-\deg v)+\#E(G[Z]).
$$

Under the hypotheses of the [general graph theorem](core/graph-deletion.md), the vector dimension at each vertex is at least its degree. Hence only independent sets of vertices of full degree make this expression vanish. The formula explains why the same component counts arise for different pairings.

## Similar numbers correspond to different problems

| Number | What it counts | Reference |
|---|---|---|
| 31 | Linear components of the locus of single matrices of order three for which ordinary and Hadamard powers coincide for every positive integer exponent | [Coincidence subalgebras](algebra/subalgebras.md) |
| 21 | Affine irreducible components for pairs of matrices of order three | [Classification in order three](global/order-three.md) |
| 31 | Affine irreducible components for pairs of matrices of order four | [Classification in all orders](core/classification.md) |
| 178 | Top-dimensional complex analytic branches of the singular locus at the identity point in order four | [Counting orientations](local/singular-locus.md) |
| 90 | Solutions in the direction space for order four after imposing the specified number of general linear conditions | [Linear sections](global/sections.md) |
| 9 | Complex solutions for the directions in a four-user example with fixed channels | [Integer certificate](applications/nine-solutions.md) |

Before reading on, decide which object you wish to study. To determine which components contain a given pair of matrices, see [Component membership](global/membership.md). To find the directions in which the two matrices can move together, see [Velocities at the identity](local/velocities.md).
