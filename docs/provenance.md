# Provenance and authorship

[Active chord lifts](../paper/lifts.md) grew from AI-assisted derivations and independent model checks. Ordinary cost uses rank factorization. Weighted kernel cancellation, the order increase and pure endpoint constructions use the specific coincidence equation. The finite checks do not replace peer review of the analytic proofs.

## Working notes

The [research map](notes/index.md) includes AI-assisted derivations and editorial synthesis. Separate AI sessions checked the port, Fourier, involution and order-seven arguments. Reproduction includes exact algebra and synthetic readings. The notes have no independent peer review. The references provide context and do not establish priority.

[Component strata](../paper/strata.md) extends the full unweighted results of D076 and D101, using D106 and D111. See [Laumann et al.](https://arxiv.org/pdf/0903.1904) on cycle transfer, [Theorem 1](https://arxiv.org/pdf/0910.2058) on existence via matching, and [Benedetti and Varbaro](https://doi.org/10.1093/imrn/rnu191) on dual graphs.

The [new proofs](dual/index.md) use established results on jet schemes, deformation and configuration polynomials. [Prior work](dual/prior-art.md) separates those results from the new calculations. AI systems contributed to both discovery and review. No independent human peer review is claimed.

[Home](../README.md) · [Topic index](README.md) · [Comparison with the literature](references.md) · [Bibliography](bibliography.md) · [How to cite](../CITING.md) · [中文对照](../docs-zh/provenance.md)

[D122](core/coupled-shifts.md) uses the unshifted classification to prove irreducibility. The permanent formula and elimination template are classical. The covering reduction adapts an earlier sensor-selection construction. See §§9–12 of the independent preprint.

The [core paper](core/deletions.md) separates the results of the previous archive from the new deletion rules. AI-assisted reviews led to the corrected rectangle calculation and a shorter final step in the induction. See the [review record](../REVIEW.md).

## How to identify a contribution

“Known” means that the table cites a precedent. “Derived here” means that this manuscript supplies an argument. Even if a result was obtained independently, that fact alone does not establish priority. “Pending comparison” identifies material whose hypotheses and conclusions still need to be compared point by point with the existing literature. A result is not listed as an independent discovery if there is no verifiable record of the chronology of its independent derivation.

| Topic and main text | Known results or tools used | What is derived here and what remains to be compared |
|---|---|---|
| [Powers of a single matrix](algebra/power-test.md) and [coincidence subalgebras](algebra/subalgebras.md) | [D1–D4](references.md) give the original problem, anchored rectangles, a path formulation, and a finite test. Counts of 0–1 idempotent matrices already have entries in the OEIS | The proof that checking squares and cubes suffices over the reals, the example giving a lower bound over the complex numbers, and the count of labeled subalgebras should each be checked separately. The formulation of the general power problem cannot be attributed to this manuscript |
| [Upper triangular partners](algebra/triangular-partners.md) and [invertible partners](algebra/partners.md) | Copenhaver, Hiller, and Sciortino have studied the same equation. Rado’s theorem is used to select linearly independent representatives | Computing the kernels column by column is a matter of linear elimination. The special form of the column kernels, the [scope of the square criterion](algebra/square-scope.md), and the general column selection theorem are discussed separately |
| [Classification in all orders](core/classification.md) and [coefficient recognition](core/recognition.md) | There is prior work on this very problem, as well as an extensive literature on the irreducibility of quiver Grassmannians. See the [comparison table](references.md) | What remains to be compared is the family with entrywise weights and the diagonal retained, the attachment of the additional components of the direction space in order three, and the verifiable change-of-basis certificates. If the algorithm rejects an input, no conclusion about its geometric type is warranted |
| [Direction space](core/directions.md) and [edge deletion in general graphs](core/graph-deletion.md) | Conca–Welker give results on passage to subgraphs, and Liwski studies forests. Castillo et al. give a projection criterion for positivity of multidegrees | The main points to compare are the hypothesis on the direction space, the use of different pairings on different edges, the constraints on vertex dimensions and degrees, and the conditions for counting affine irreducible components |
| [Cycles](core/cycles.md) and [singularities of the full graph](core/hidden-singularity.md) | Poettering’s formula for band modules and the direct sum formula of Caldero–Chapoton already yield the corresponding Euler characteristics | The integer example in this manuscript tests all simple cycles and the full graph simultaneously. The certificate for the specific example and the argument for general parameters must be used separately |
| [Velocities at the identity](local/velocities.md), [diagonal points](local/diagonal.md), and [the singular locus in order four](local/singular-locus.md) | Bulois’s results on zero fibers for torus actions provide a point of comparison for the quadratic model | Realizability by solution arcs and higher-order obstructions require separate proofs. In order four, 178 counts only the top-dimensional branches of the particular local singular locus specified in the text. It cannot be used in place of the number of irreducible components of the global solution set |
| [Diagonal completion](completion/derangements.md) and [the monodromy group](completion/monodromy.md) | The equilibrium count of McKelvey–McLennan, Friedland’s inverse eigenvalue problem, and Esterov’s work on generic systems with prescribed supports provide points of comparison | The shared matrix parameters, the point with all coordinates at infinity, and the remaining finite roots are constraints specific to this problem. Similar permutation counts do not by themselves establish that the roots in this problem are simple |
| [Dice](applications/dice.md), [inversion](applications/inverse.md), and [group convolution](applications/chains.md) | The conditional distribution given equal outcomes, inversion for ordinary sums, and convolution square roots of the uniform distribution all have precedents | The inversion uses the constraint that the distribution of the modular sum equals the conditional distribution given equal outcomes. The finite group analysis retains the established distinction between classes of groups and also treats two distinct inputs and pointwise constraints |
| [Interference alignment](applications/alignment.md), [the nine-solution example](applications/nine-solutions.md), and [robustness to perturbations](applications/stability.md) | For feasibility, counts of 0–1 tables, and the occurrence of derangements for generic channels, see the communications literature cited in the original text | This manuscript fixes structured channels and varies the readings or control parameters. The numerical examples give verifiable sufficient bounds. No measured data yet support extrapolation to engineering applications |

## Who did what

The maintainer, who publishes under the GitHub username **yemaodiaoling-max**, posed the research questions, chose the directions of inquiry, requested counterexamples and verification, and decided what to include and publish. The project made extensive use of AI in exploration, derivation, searches for counterexamples, software implementation, literature searches, and manuscript preparation. The tools involved included Codex, Claude, and Gemini. The extent of their involvement varied from chapter to chapter. No fictitious breakdown of author contributions by paper has been constructed on that basis. AI tools are not listed as authors of the papers.

This manuscript has not undergone independent peer review. For the scope of the computational checks, see the [reproduction instructions](reproducing.md) and the [data dictionary](../data/README.md). This page records only traceable contributions and related work. The literature search was not exhaustive. When citing an external result, verify the hypotheses and the version of the original source.

## Corrections and revision history

If you find an earlier occurrence of the same result, a misattribution, or a gap in a proof, please provide the page or proposition number in the original source in addition to the information listed in the [review guidelines](../CONTRIBUTING.md). When revising, retain the previous version and record the previous conclusion, the changes in hypotheses, the chapters affected, and the evidence supporting the correction.

## Editorial work on v1.1.0

AI tools assisted with the English translation and a second reading of the proofs. The two texts were revised together. Chapter identifiers and numbered formulas refer to the same results in both languages. See the [review notes](../REVIEW.md) for substantive corrections and the limits of the checks.

Six additional AI review sessions examined the local geometry and Fourier extensions. The revised proofs cover unequal block sizes, distinguish the weighted limit from the original germ and allow the final input offset to vary. These are working notes without external peer review.

Method comparison in the preprint · [F. Sottile and T. Yahl, Galois Groups in Enumerative Geometry and Applications, Thm. 1](https://arxiv.org/abs/2108.07905).

Method comparison in the preprint · [I. Degani, J. Schiff and D. Tannor, Commuting Extensions and Cubature Formulae, Thm. 2](https://arxiv.org/abs/math/0408076).

Method comparison in the preprint · [M. Aldi, S. Gharibian and D. Rudolph, An unholy trinity, Thm. 1](https://arxiv.org/abs/2412.19623).
