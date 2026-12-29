# Dual determinants and matrix-product coincidence

[Manuscript](../README.md) · [Other directions](landscape.md) · [Literature](prior-art.md) · [中文对照](../../docs-zh/dual/index.md)

Take $H$ with all entries nonzero. How far into the determinant expansion must one go to see a nonzero term? For the equation $AB=A\circ B$, the relevant determinant acts on a space of dimension $n^2$.

$$
 L_H(A)=A^TH-A\circ H,\qquad D_n(H)=\det L_H,\qquad k=\dim\ker L_H .
$$

**Two order-41 examples.** At $H=J+I$ the kernel has dimension $779$ and the first nonzero term has degree $779$. In a different full-support example the kernel has dimension $81$ and the first nonzero term has degree $162$. The larger kernel determines neither the delay relative to the predicted degree nor the difficulty of controlling special directions.

## 1. What controls the first term

[Start with the pairing](foundations.md). Take bases $A_i,B_j$ for the right and left kernels. The degree-$k$ part is proportional to

$$
        \det\bigl(\langle Z,A_iB_j-A_i\circ B_j\rangle\bigr)_{j,i}.
$$

The original equation reappears in every entry. If every pair solves it, the first compression vanishes. The [second-order construction](second-order.md) produces this phenomenon in every size $n\ge8$, proves exact multiplicity $2k$ with $k=n^2/16+O(n)$, and controls the actual tangent cone for general parameters. For the specific numerical example only multiplicity is certified.

## 2. What happens at maximum corank

[The sharp bound](extremum.md) is $k\le n(n-3)/2$ for $n\ge6$. From order seven equality determines $H$ up to row and column scaling. At the representative $J+I$ the kernel consists of symmetric hollow matrices with row sums zero. The identity direction gives a nondegenerate trace pairing there.

A [criterion for a symmetric linear family](quadrics.md) asks whether a projective system of quadrics has generic degree one, under a no-base-point hypothesis. Applied to $X\mapsto X^2-X\circ X$ on this kernel it gives complete certificates in sizes six and seven. The same argument in size eight and higher is open.

## 3. What glues across sizes

[Block gluing](gluing.md) starts at a zero rectangle with invertible diagonal blocks. When the two smaller determinant germs satisfy the stated test, the larger one does too. Turning on the rectangle along a fixed direction leaves at most finitely many exceptional scalar values. Even an explicit family in every order does not settle the lower bound on square roots for rationally generating the principal component. That remains a separate global problem.

[Reproduce the certificates](../reproducing.md) · [Scope and attribution](../provenance.md)
