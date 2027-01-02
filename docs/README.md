# Guide to the manuscript

[Geometry across orders](notes/lifting.md) · [Range of defect ranks](notes/border-ranks.md) · [Two worked examples](notes/chord-chart.md)

[Research map · Core papers, external problems and proof advances](notes/index.md)

[Read by problem](dual/landscape.md) · [Dual determinants](dual/index.md) · [Priority and scope](dual/prior-art.md) · [Two-page PDF](../paper/dual/dual-en.pdf) · [Chinese PDF](../paper/dual/dual-zh.pdf)

[Home](../README.md) · [Introduction](tour.md) · [Verification](reproducing.md) · [Literature and Scope](references.md) · [Bibliography](bibliography.md) · [Provenance of Results](provenance.md) · [Version to Cite](../CITING.md) · [Demonstrations](../demos/README.md) · [中文对照](../docs-zh/README.md)

[Independent paper D122 · Perfect matchings and monodromy of coupled diagonal shifts](core/coupled-shifts.md)

## Proof Dependencies

| Fact used | Source of the proof | Further consequences |
|---|---|---|
| Computing kernels column by column | [Partner spaces](algebra/partners.md) | [Square criterion](algebra/squares.md), [mixed completion](completion/mixed.md) |
| Nonzero weights in every cell, with the diagonal retained | [Classification by two-sided reduction in order](core/classification.md) | [Component membership of a single point](global/membership.md), [intersections of irreducible components](global/intersections.md) |
| The direction space of the full graph is irreducible and has the correct dimension | [Direction space theorem](core/directions.md) | [Recovery after arbitrary cell deletions](applications/recovery.md) |
| For a general graph, an integral direction space of the expected dimension, nonconstant vertex projections, and vertex degrees not exceeding the corresponding vector space dimensions | [Edge deletion for graphs with unequal dimensions](core/graph-deletion.md) | Affine irreducible components are counted by independent sets of full-degree vertices |
| A simple cycle of invertible pairings | [Spectral criterion for cycle products](core/cycles.md) | [Smoothness does not pass from simple cycles to the full graph](core/hidden-singularity.md) |

**Reading conventions** The D numbers preserve cross-references from earlier drafts. D000 gives the foundational proof of the derangement count. There are gaps in the numbering because superseded inductions by order, the selection of research topics, and the review process are not presented as separate chapters. Throughout the text, general points are understood relative to the fields and spaces specified in the individual chapters. The mathematical arguments are in working-draft form.

## Main Results · Classification, Coefficients, and Graphs

First read the theorem, §8, and §9 of D114, then the full induction. D115 identifies the weighted family. D111 and D113 explain how the results pass to subgraphs. D112 and D116 compare singularities that component counts fail to detect.

- D117 [The core paper and the maps between components](core/deletions.md)
- D114 [Classification in all orders with unit diagonal weights and nonzero off-diagonal weights](core/classification.md)
- D115 [Recognizing the weighted equation from its coefficients](core/recognition.md)
- D111 [An irreducibility criterion for deleting equations](core/directions.md)
- D113 [Edge deletion and affine components for general graphs](core/graph-deletion.md)
- D112 [Distinguishing coincidence from general pairings with four equations](core/cycles.md)
- D116 [A singularity undetected by simple cycles](core/hidden-singularity.md)


## Global Geometry · Which Irreducible Components Contain a Given Solution Pair

D101 and D076 use the classification in D114 with all weights equal to one. D037 gives an independent derivation in order three. D094 studies sections obtained by fixing the coefficients and varying the additional linear conditions.

- D037 [Components and exact point counts in order three](global/order-three.md)
- D082 [Triangular solutions and independent bilinear pairings](global/triangular.md)
- D104 [Components with prescribed support via a rank-one update](global/labels.md)
- D101 [Components through a given solution pair](global/membership.md)
- D076 [Intersections of components and the defining ideal](global/intersections.md)
- D060 [Component degrees and a local model with two rows and two columns](global/degrees.md)
- D094 [Linear sections of fixed pairings and the monodromy of ninety solutions](global/sections.md)


## Local Geometry · Velocities, Bending, and the Singular Locus

Begin with D041. D046 discusses the local ring at a diagonal point. Note the neighborhood restriction in the center criterion of D051. The number 178 in D054 counts the local branches of maximal dimension of the singular locus.

- D041 [Velocities at the identity and exceptions in low orders](local/velocities.md)
- D042 [Two-sided linear completion and its maximum dimension](local/linear-sections.md)
- D043 [Linearization and strata of different defect ranks](local/linearization.md)
- D045 [Obstructions to prescribed velocities and minimal bending](local/obstruction.md)
- D046 [Local algebra at diagonal points and intersections of branches](local/diagonal.md)
- D047 [Velocity thresholds under a relaxed bound on the rank of the defect](local/relaxed-rank.md)
- D048 [The common algebra of a solution pair and realizable motions](local/motion-algebra.md)
- D049 [Critical scale and distance formulas in order five](local/critical-scale.md)
- D050 [Linear operators determined by the solution relation](local/operators.md)
- D051 [The center of the common algebra and a criterion for singularity](local/jacobian.md)
- D054 [Local branches of the singular locus in order four](local/singular-locus.md)
- D053 [Splitting of diagonal completions at infinity](local/at-infinity.md)


## Algebra · Subalgebras, Partners, and Reconstruction from Relations

First distinguish positive integer powers of a single matrix from coincidence for two matrices. For a fixed left factor, see D026, D027, and D028. For reconstruction from the full relation and from rank thresholds, see D022, D023, and D033.

- [Squares and cubes suffice for all powers over the reals](algebra/power-test.md)
- D002 [Algebras on which ordinary and Hadamard multiplication agree](algebra/subalgebras.md)
- D003 [From powers to subalgebras and two-matrix coincidence](algebra/powers.md)
- D026 [Existence of an invertible partner](algebra/partners.md)
- D027 [The square criterion and the classification of partner multiplications](algebra/squares.md)
- D024 [Products of partners and coincidence on consecutive segments](algebra/products.md)
- D025 [The golden-ratio exception in order four](algebra/golden-ratio.md)
- D031 [Attainable ranks of entrywise nonzero solution pairs](algebra/rank-pairs.md)
- D032 [Tensor powers of the golden-ratio example and an obstruction to longer chains](algebra/tensor-powers.md)
- D022 [Recovering both products from the coincidence relation](algebra/reconstruction.md)
- D023 [All linear symmetries of the coincidence relation](algebra/symmetries.md)
- D033 [Recovering exact coincidence from any defect rank threshold](algebra/rank-threshold.md)
- D030 [Upper triangular partners and common left and right solutions](algebra/triangular-partners.md)
- D028 [Scope of the square criterion and the rank–dimension equality](algebra/square-scope.md)


## Completion · Derangements and Canonical Partners

D000 proves the count for general complex data, D006 treats nondegeneracy, and D036 studies the monodromy group. The transpose involution in D012 requires both endpoints to lie in its domain.

- D000 [Generic diagonal completion and derangement numbers](completion/derangements.md)
- D006 [Nondegeneracy of the generic completions](completion/generic-pairs.md)
- D007 [Partial diagonal completion and derangement numbers](completion/partial.md)
- D008 [Real solutions and the Galois group of diagonal completion in order four](completion/order-four.md)
- D010 [An independent certificate for order-four completion](completion/four-certificate.md)
- D013 [Real root counts and Galois group certificates for order-five completions](completion/five-certificate.md)
- D036 [Symmetric monodromy and the component dominating the data space](completion/monodromy.md)
- D038 [Off-diagonal entries of both matrices and recovery from two columns](completion/two-columns.md)
- D039 [Mixed completion and symmetry of the principal component](completion/mixed.md)
- D012 [The normalized partner involution and its fixed points](completion/involution.md)


## Related Problems · Probability, Recovery, and Interference Alignment

D014–D017 and D021 allow proportionality factors or replace the product with convolution. D106–D110 study directions and observations for specific fixed pairings. The two groups of applications have different hypotheses.

- D014 [The positive completion spectrum and the digraph of row minima](applications/positive.md)
- D015 [Global coordinates and the adjoint involution for positive convolution](applications/convolution.md)
- D016 [Partners for independent random variables](applications/dice.md)
- D017 [Recovering two dice from the output distribution](applications/inverse.md)
- D106 [Recovery from partial equations and additional measurements](applications/recovery.md)
- D107 [Interference alignment and monodromy for fixed channels](applications/alignment.md)
- D108 [Four users, one parameter and five real solution counts](applications/nine-solutions.md)
- D110 [A simultaneous perturbation bound for nine solutions](applications/stability.md)
- D021 [Distance of the common output from the uniform distribution](applications/uniform.md)
- [Three-term coincidence chains and uniform output on finite groups](applications/chains.md)
- [Uniform output on the quaternion group](applications/quaternion.md)
