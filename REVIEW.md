# Review notes for v1.1.0

[English manuscript](docs/README.md) · [中文对照](docs-zh/README.md) · [Change log](CHANGELOG.md) · [Earlier text](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.0.0/docs)

Both editions incorporate the corrections below. The classification in [D114](docs/core/classification.md) still gives 21 affine components in order three and $2^{n+1}-1$ in each order $n\ge4$ under the stated weight hypotheses. The count of 178 in [D054](docs/local/singular-locus.md) concerns **top-dimensional local branches of the singular locus** at the identity pair in order four.

## Changes to the arguments

| Location | Correction and effect |
|---|---|
| [D003](docs/algebra/powers.md) | The old order of the matrix-unit tests left a gap for order two. Test $e_{11}$ first, then $e_{k1}$ for $k\ne1$. The polar identity and dimension bound are unchanged. |
| [D002](docs/algebra/subalgebras.md), [D027](docs/algebra/squares.md), [D028](docs/algebra/square-scope.md) | Carry the characteristic hypothesis into the algebra counts. For the unital criterion the space must be nonzero. The multiplier $H$ may be chosen in the ambient matrix space. The identity belongs to the partner space. |
| [D030 §3](docs/algebra/triangular-partners.md) | The two lower-left equations $aw=cw=0$ matter when $b=0$. The assumptions and the extension to higher orders are now stated independently of the wording of the earlier paper. |
| [D031 §4.2](docs/algebra/rank-pairs.md) | The last entry has leading term $+1$ for $j\le p$. The corresponding principal block tends to $-I_p$. The proof uses its invertibility, which is unchanged. |
| [D032](docs/algebra/tensor-powers.md), [D033](docs/algebra/rank-threshold.md) | Restrict the chain obstruction to nondegenerate chains. Specify the invertible slice and the independent-representative argument in the rank-threshold proof. |
| [D041 §3](docs/local/velocities.md) | For the directed three-cycle, the ordinary product on the tangent line is $I-4t^2P^2$ and the entrywise product is $I-4t^2P$. Their difference is $4t^2(P-P^2)$. The curved lift still solves the equation. [Symbolic check](checks/geometry_examples.py). |
| [D042](docs/local/linear-sections.md), [D047](docs/local/relaxed-rank.md), [D048](docs/local/motion-algebra.md) | Consistency needs the augmented matrix. The distance bounds refer to normalized distances. The cycle obstruction to a straight completion requires all three entries to be nonzero. |
| [D054](docs/local/singular-locus.md), [D060](docs/global/degrees.md) | Choose the implicit-function equations to be independent on the selected columns and normalize the dependence matrix to unit norm. In the four-edge model the return map must have exactly two fixed directions. |
| [D111](docs/core/directions.md), [D114](docs/core/classification.md), [D115](docs/core/recognition.md) | Separate the general transfer result from its application to weighted coincidence in orders at least four. In order three apply transpose-swap to nonzero kernel columns before passing to closures. Transpose the weights as well. |
| [D112](docs/core/cycles.md), [D116](docs/core/hidden-singularity.md) | Use reduced intersections in the variety class calculation. In D116 the marked point proves nonemptiness. The dimension bound applies separately to each component. The quadratic Taylor term uses half the restricted Hessian. |
| [D000](docs/completion/derangements.md), [D007](docs/completion/partial.md) | Use properness for the open condition on simple roots. Two independent linear constraints exclude a zero leading coordinate in the escaping family. Extra columns are excluded by a dimension drop. |
| [Normalized involution](docs/completion/involution.md), [D036](docs/completion/monodromy.md), [D038](docs/completion/two-columns.md) | Prove order-three fixed-point uniqueness over the complex numbers. Differentiate with the deformation parameter held fixed. A transposition requires order at least four. For arbitrary zero patterns, the affine completion space allows zero columns. |
| [D016](docs/applications/dice.md), [D017](docs/applications/inverse.md) | Independent repetitions are required for the geometric waiting law. The optimization and local two-dice counts assume $n\ge2$. |
| [Finite groups](docs/applications/chains.md), [D107](docs/applications/alignment.md) | Give the Fourier normalization and the real Jacobian argument. For separation at an unread vertex allow agreement at other unread vertices. |

## Scope of the checks

The English edition was prepared from the Chinese manuscript. A second, AI-assisted review examined the arguments by topic. This is a working paper without independent peer review or formal proof verification. The notes record the main changes, not a claim of correctness for every statement.

- The [parallel-text check](tools/check_bilingual.py) compares the page sets, heading levels, formula occurrences, paired navigation and link targets. It accounts for translated labels inside formulas. It cannot decide whether two mathematical sentences have the same meaning.
- The [bibliography check](tools/check_references.py) checks both directions between sources and chapters in each language. It groups arXiv abstract and PDF links and distinguishes the two IMAGE solutions. The [literature notes](docs/references.md) separate earlier results from the claims here.
- Bibliographic metadata and selected numbered results were checked against publication records and available texts. The journal record for Copenhaver, Hiller and Sciortino was available, but its PDF could not be retrieved for this revision. The page range in D030 is inherited from the earlier notes. No conclusion about the exact wording of their Theorem 2 is needed for our calculation.
- The [computational checks](docs/reproducing.md) exercise examples, certificates and finite enumerations. Numerical searches have the scope indicated in their chapters. Neither successful computations nor the literature comparison establish priority.

## 中文复核说明

两版同步修订。D003 补足二阶论证，D031 修正首项符号，D041 补回逐项乘积的二次项。D000 补证各坐标发散的阶，D036 明确三阶只有一个有限补全。D016、D017 补入独立重复和面数限制。D114 的全阶分支数不变。D054 的 178 仅计四阶单位矩阵对处奇异集的最高维局部分支。

本轮核对了书目记录和可取得的部分定理原文。D030 所引同题论文的期刊信息可查，全文未能重新取得，页码沿用旧稿。第 3 节直接列出假设并验算，不据此判定原文有误。文献对照不构成首创性认定。程序核验、AI 辅助审阅与独立同行评议的范围不同，本文仍为工作稿。
