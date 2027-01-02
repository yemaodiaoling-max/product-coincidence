# Change log · 更新记录

## Active lifts of chords · Independent preprint v1.0.0 · 2027-01-02

[English and Chinese paper](paper/lifts.md) · [Zenodo 10.5281/zenodo.25894796](https://zenodo.org/records/25894796). For every order from four onward the new paper proves sharp degree on a dominant family, full symmetric monodromy and minimum ordinary cost one between pure component labels. The [check script](paper/check_lifts.py) covers finite calculations. Earlier article and collection identifiers stay fixed.

[整弦提升](paper/lifts-zh.pdf)给出一族覆盖一般起点的弦上的最小扩域次数、全对称群和不同分支纯点的最低普通代价。修正了工作稿中实区间的量词。某个例子中所有内部点都失败，此现象不能推广到一般输入。见[反例](docs-zh/notes/chord-chart.md)。

## Geometry across orders · Working notes · Unreleased

[Chord lifts](docs/notes/lifting.md), [rank intervals](docs/notes/border-ranks.md), two quadratic examples and exact checks. The adjacency and six-sheeted cover arguments were first circulated here and are developed in the independent lifts preprint. These notes do not change any archived paper or collection DOI.

[整弦提升](docs-zh/notes/lifting.md)、[秩区间](docs-zh/notes/border-ranks.md)、两组坐标算例与精确复算。分支邻接、六重覆盖的早期证明已收入整弦提升预印本。原有论文及合集 DOI 保持不变。

## Tensor embeddings · Independent preprint v1.0.0 · 2027-01-02

[Linear sections, tensor embeddings and return times](paper/embeddings.md) · [Zenodo 10.5281/zenodo.25888538](https://zenodo.org/records/25888538). Bilingual article, exact checks and a versioned source archive. The collection remains at v1.4.0.

[张量积嵌入论文](paper/embeddings-zh.pdf)单独归档，区分方程延拓、整个分支的返回与单点首次进入。合集仍为 v1.4.0。

## Working notes · Unreleased

Added a [family of terminal singularities](docs/notes/terminal.md), an interactive example, [sharp Fourier noise bounds](docs/notes/precision.md), resource tradeoffs and a parity theorem for coherent matching. Added two reproducible checks.

新增[终端奇点族](docs-zh/notes/terminal.md)、交互示例、[傅里叶误差边界](docs-zh/notes/precision.md)、资源权衡、相干匹配奇偶定理和两项复算。

Three [external problems and three proof notes](docs/notes/index.md) with reproducible checks, bilingual guides and independent web pages for the applications. Existing paper releases and identifiers are unchanged.

新增[三项外部问题和三份证明札记](docs-zh/notes/index.md)、复算程序与双语导航，外部问题另设独立网页。已归档的论文和标识符保持不变。

## Independent preprint · 2026-12-31

[Parametrizing the component strata](paper/strata.md) v1.0.0 adds an incidence atlas and exact examples. The collection release and its DOI are unchanged.

## v1.4.0 · 2026-12-30

[Zenodo · 10.5281/zenodo.25780381](https://doi.org/10.5281/zenodo.25780381) · [Quadratic coordinates](paper/coordinates.md) · [中文论文](paper/coordinates-zh.pdf)

Add an explicit two-sheeted entry projection, rank-two differences and an infinite-order product of root exchanges. The paper includes the order-four example and a genus-one specialization. The earlier classification, dual papers and search index retain their v1.3.0 filenames.

新增双积重合方程的二次坐标、换根对合与椭圆曲线证明，附可复算的四阶例子和源文件。

## v1.3.0 · 2026-12-29

[Zenodo · 10.5281/zenodo.25747940](https://doi.org/10.5281/zenodo.25747940)

[Dual determinants](docs/dual/index.md) · [中文对照](docs-zh/dual/index.md) · [Reproduce](docs/reproducing.md) · [Search](tools/find.py)

Prove an extremal corank bound, a degree criterion for symmetric determinants, a second-order cancellation theorem and a gluing result across a zero rectangle. Add a bilingual subject guide, exact checks and a searchable edition. The classification and deletion proofs are unchanged. The new examples do not prove the unrestricted square-root lower bound.

新收录全非零对偶矩阵的核维数上界、二次映射判据、二阶抵消与零矩形拼接，附双语专题导读、全文检索和精确算例。原有分类与删格定理保持不变。任意阶开方下界仍未解决。

Add a [six-topic reading guide](paper/guide/README.md) in English and Chinese. Its outlines of work in progress are separate from the archived papers. 新增双语六页导读和逐节证明索引。两篇存档论文与 DOI 保持不变。

[Home](README.md) · [Contributing](CONTRIBUTING.md) · [Release process](RELEASING.md) · [History](https://github.com/yemaodiaoling-max/product-coincidence/commits/main/)

## Independent preprint · 2026-12-27

[Zenodo v1.0 · 10.5281/zenodo.25680364](https://doi.org/10.5281/zenodo.25680364) · [BibTeX](paper/coupled-shifts/CITATION.bib)

[Coupled diagonal shifts](paper/coupled-shifts/README.md) adds an independent bilingual article and six exact checks. The classification, DOI and release files for the core project v1.2.0 are unchanged.

[共享对角平移](paper/coupled-shifts/README.md)为独立论文，附中英文全文与六项核验。原项目 v1.2.0 的定理、DOI 和发行文件保持不变。

## v1.2.0 · 2026-12-27

[DOI 10.5281/zenodo.25676730](https://doi.org/10.5281/zenodo.25676730) · [Release](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.2.0) · [Fixed source](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.2.0) · [English PDF](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.2.0/product-coincidence-1.2.0-en.pdf) · [中文 PDF](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.2.0/product-coincidence-1.2.0-zh.pdf)

The [standalone paper](paper/README.md) includes the transfer proof, classification in every order from three on and the deletion maps. [D117](docs/core/deletions.md) records how the order-three exception changes with the mask. New tests cover the rectangle lemma, all 512 masks and all 19,683 nested pairs. The [review record](REVIEW.md) describes the corrected shear table in the unpublished draft and the shorter induction. No statement of v1.1.0 is withdrawn. Use the version DOI above to cite this release.

新增[双语核心论文](paper/README.md)及 [D117](docs-zh/core/deletions.md)，给出三阶删格修正、分支合并法则及每个目标分支的原像大小。高阶证明末步简化。旧版全部章节保留。

## v1.1.0 · 2026-12-27

[DOI 10.5281/zenodo.25675576](https://doi.org/10.5281/zenodo.25675576) · [Release](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.1.0) · [Fixed source](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.1.0) · [English PDF](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.1.0/product-coincidence-1.1.0-en.pdf) · [中文 PDF](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.1.0/product-coincidence-1.1.0-zh.pdf)

The [English edition](docs/README.md) includes the full mathematical text, proofs and references. The [Chinese edition](docs-zh/README.md) follows the same chapter order. Both editions incorporate the [corrections to v1.0.0](REVIEW.md), including a sign in the rank-pair construction, a missing term in the three-cycle example, and hypotheses on low orders and degeneracy. The component counts in D114 are unchanged.

The automated checks now compare both editions and their bibliographies. The geometry examples test the three-cycle arc and its tangent line symbolically. Use the version DOI above to cite this release. The previous [v1.0.0 release](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.0.0) is unchanged.

本版新增完整英文数学正文及证明，中文对应稿同步修订。两版可逐篇切换。主要勘误、证明补充及适用范围见[复核说明](REVIEW.md)。D114 的全阶分支数不变。首版的归档和版本标签保留。

## v1.0.0 · 2026-12-27

[DOI 10.5281/zenodo.25673502](https://doi.org/10.5281/zenodo.25673502) · [固定版本](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.0.0) · [发布说明](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.0.0)

- 首个编号版本。数学文字与图示、程序、原始数值分别采用 CC BY 4.0、MIT、CC0 1.0，范围见 [LICENSE](LICENSE)。
- 增加 [CFF](CITATION.cff)、[BibTeX](CITATION.bib)、[来源与 AI 参与说明](docs/provenance.md)和[版本规则](RELEASING.md)。
- 补充同题论文的整篇页码与实际引用位置，补回错排、逆特征值、骰子反演、矩阵空间与干扰对齐等出处。列出[书目和使用位置](docs/bibliography.md)，说明逆特征值问题的计重依据。
- 自动检查新增书目对应关系、引文格式和版本一致性。主分类的数学陈述及计算证书保持不变。

## 首次公开整理

- [全阶分类](docs/core/classification.md)按阶数区分方向空间与仿射解集，保留低阶例外。[系数识别](docs/core/recognition.md)说明哪些输入能化到这类方程。
- [删格问题](docs/core/graph-deletion.md)与[奇点反例](docs/core/hidden-singularity.md)说明分类与光滑性判据各自的适用范围。
- [研究目录](docs/README.md)串联局部几何、全局分支、代数、补全与应用。[复现指南](docs/reproducing.md)列明 26 项核验的证据类型和局限，另附[五个离线演示](demos/README.md)。

本版为研究工作稿。程序检查覆盖列明的算例与证书，一般性命题仍须逐步核对证明。
