# What is special to this equation

[Results](index.md) · [Tools](foundations.md) · [Bibliography](../bibliography.md) · [中文对照](../../docs-zh/dual/prior-art.md)

The search covered papers and preprints available on 29 December 2026. A negative search cannot establish priority over unpublished work or results indexed under other names.

## 1. From product coincidence to an extremal problem

[Copenhaver, Hiller and Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) study the equality itself. The kernel of $L_H$ asks how many left matrices annihilate a prescribed linear functional of the product difference for **every** right matrix. Searching for ordinary and Hadamard product coincidence, transpose matrix equations, nullity and linear matrix spaces did not locate the formula in [the corank theorem](extremum.md). Nonzero entries, common labels and diagonal cancellation enter the proof.

A nearby invariant is the [geometric rank of a tensor, Theorem 3.1](https://arxiv.org/abs/2002.09472). It minimizes matrix rank plus the codimension of a rank stratum. Here we maximize nullity on a specified open set, even if the maximizing orbit has large codimension.

## 2. A criterion outside the product equation

Terminology matters here. A linear system of quadrics defines a symmetric determinant, also called a symmetroid. [Lanteri and Muñoz, §§1–2](https://arxiv.org/abs/math/0701870) study discriminants of generated ample systems and the effect of the rank of the associated morphism. [Helsø, Lemma 2.4, citing Wall](https://arxiv.org/pdf/1708.04101#page=3) records the corank-one singularity test in terms of the base locus. The corank-one derivative in our proof is classical.

The [degree criterion](quadrics.md) combines the dimension of the double locus, polarization and successive nullity bounds for symmetric matrices over truncated power series. Under the no-base-point hypothesis it compares generic degree one with an **integral** determinant hypersurface having rational singularities. Mere irreducibility of the set of singular quadrics would be weaker. We did not find this full equivalence in the above sources. A priority claim for this general criterion needs a specialist check.

**Direction of the implication.** The converse is already a short consequence of the [Bath–Mustaţă incidence theorem](foundations.md) and the dimension calculation in §1 of the degree test. Rational singularities force the incidence to be normal. It is connected since each vector fiber meets the connected zero section. Thus it is irreducible, ruling out degree greater than one. The direct argument in §3 gives an alternative proof.

**Where the forward implication adds something.** [Chau and Kummini, Theorem 1.1](https://arxiv.org/abs/2506.08385) prove rational singularities for maximal minors of 1-generic matrices. In our symmetric case 1-genericity excludes every nonzero polar pair. Generic injectivity permits such pairs. For example, $(x^2,y^2,z^2,xy,yz)$ has no base point, recovers $[x:y:z]$ where $y\ne0$, and has the polar pair $(e_1,e_3)$. The six- and seven-label applications have polar pairs as well. The extra step is bounding the cost of every higher jet over the exceptional locus. For a related use of polarization in **real** quadratic recovery see [Huang, Rong, Wang and Xu, Theorem 3.3](https://arxiv.org/abs/1909.08874). That question concerns almost-everywhere recovery.

## 3. Second order, tree polynomials and gluing

Schur elimination gives the lower bound $2k$ immediately when the first compression is zero. In fact an unrestricted block matrix with diagonal blocks $I,0$ and both off-diagonal blocks $tI$ already has determinant $(-t^2)^k$. This observation carries no priority claim.

The complement-of-spanning-tree polynomial is a classical configuration polynomial. See [Denham, Schulze and Walther](https://arxiv.org/abs/1902.06507) for the matroid and its connectivity. Rational singularities of the irreducible multiaffine section also follow from a [general theorem](foundations.md).

The strongest candidate for a contribution specific to this problem is the [matched reciprocal construction](second-order.md). It enforces both products zero on the two full kernels, quadratic growth of corank, exact multiplicity and a canonical tangent cone within one restricted pencil in every size from eight. The [zero-rectangle proof](gluing.md) derives a cubic transverse equation from unequal transfer orders. The surface singularity $ab=z^3$ itself is classical. Searches on corank, determinantal tangent cones, Schur complements, symmetric pencils and configuration hypersurfaces did not locate these specific constructions.

For the relation between multiplicity, corank and the linear part of a reduced presentation see [Kerner and Vinnikov, Property 2.12](https://arxiv.org/abs/1009.2517). For the broader method of passing from sections to ambient singularities see [Ein, Mustaţă and Yasuda, Theorem 1.6](https://arxiv.org/abs/math/0209392), with the hypotheses there. The special section arguments here include their own proofs. We claim no priority for a general adjunction principle.
