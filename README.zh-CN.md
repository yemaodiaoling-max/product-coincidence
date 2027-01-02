# 小代数 · 双积重合方程

普通矩阵乘法何时等于逐元素乘法（哈达玛积、舒尔积）？本项目研究矩阵方程 $AB=A\circ B$。

[English](README.md) · [学术主页](https://yemaodiaoling-max.github.io/product-coincidence/zh/) · [分支计数实验](https://yemaodiaoling-max.github.io/product-coincidence/zh/components/) · [开放问题](https://yemaodiaoling-max.github.io/product-coincidence/zh/problems/)

从二阶矩阵算起。[矩阵乘法和逐元素相乘有什么区别？](https://yemaodiaoling-max.github.io/product-coincidence/zh/matrix-vs-elementwise/) · [矩阵平方就是把每个元素平方吗？](https://yemaodiaoling-max.github.io/product-coincidence/zh/matrix-square/)

## 阅读路线

1. **主干论文**　[不可约分支](paper/classification.md) → [解的分层](paper/strata.md) → [二次坐标](paper/coordinates.md)。依次看全体解、给定解的位置和参数表示。再用[张量积嵌入](paper/embeddings.md)跟踪解在高阶的位置。

   **跨阶几何**　[有效整弦提升与全对称群](https://yemaodiaoling-max.github.io/product-coincidence/zh/lifts/) ·　[整条弦的提升](docs-zh/notes/lifting.md) → [两组四阶算例](docs-zh/notes/chord-chart.md) → [完整秩区间](docs-zh/notes/border-ranks.md)。[交互试算](https://yemaodiaoling-max.github.io/product-coincidence/zh/lifting/) · [研究地图与证明](docs-zh/notes/index.md)

2. **外部问题**　[端口失效的临界误差](docs-zh/notes/ports.md) · [五组输入辨认傅里叶器件](docs-zh/notes/fourier.md) · [两次观测与整条轨道](docs-zh/notes/rectangles.md)。
3. **证明进展**　[七阶的四个例外](docs-zh/notes/seven.md) · [循环行列式消元](docs-zh/notes/circulant.md) · [归纳表的覆盖范围与前提](docs-zh/notes/coverage.md)。

**新增工作稿** · [任意阶终端奇点](docs-zh/notes/terminal.md) · [误差边界](docs-zh/notes/precision.md) · [输入与探测器预算](docs-zh/notes/resources.md) · [相干匹配](docs-zh/notes/matching.md)

[研究地图](docs-zh/notes/index.md)区分了独立论文、工作稿与有条件的进展。后两类尚未收入归档版本。

## 七篇独立预印本

初读可从分类开始，再看一组具体的解落在哪些分支上。点击论文名可查证明和复算材料。引用单篇时，请用该行的 DOI。

| 论文 | 研究问题 | 全文 | 引用 |
|---|---|---|---|
| [不可约分支分类](paper/classification.md) | 逐条删去方程，分支如何变化？ | [EN](paper/classification-en.pdf) · [中文](paper/classification-zh.pdf) | [10.5281/zenodo.25817716](https://zenodo.org/records/25817716) · [BibTeX](paper/classification.bib) |
| [分支关联与参数化](paper/strata.md) | 给定一组解，哪些分支经过它？ | [EN](paper/strata-en.pdf) · [中文](paper/strata-zh.pdf) | [10.5281/zenodo.25819259](https://zenodo.org/records/25819259) · [BibTeX](paper/strata.bib) |
| [二次坐标](paper/coordinates.md) | 选定哪些格子，开一次平方就能得到两组补全？ | [EN](paper/coordinates-en.pdf) · [中文](paper/coordinates-zh.pdf) | [10.5281/zenodo.25817068](https://zenodo.org/records/25817068) · [BibTeX](paper/coordinates.bib) |
| [张量积嵌入](paper/embeddings.md) | 升阶后，整个分支何时返回，单点何时首次进入？ | [EN](paper/embeddings-en.pdf) · [中文](paper/embeddings-zh.pdf) | [10.5281/zenodo.25888538](https://zenodo.org/records/25888538) · [BibTeX](paper/embeddings.bib) |
| [有效整弦提升](paper/lifts.md) | 逐点增一阶时，统一选取尺度需要多少次扩域？ | [EN](paper/lifts-en.pdf) · [中文](paper/lifts-zh.pdf) | [10.5281/zenodo.25894796](https://zenodo.org/records/25894796) · [BibTeX](paper/lifts.bib) |
| [平方与立方判据](paper/powers.md) | 对实矩阵，为什么只验平方和立方就够了？ | [EN](paper/powers-en.pdf) · [中文](paper/powers-zh.pdf) | [10.5281/zenodo.25817718](https://zenodo.org/records/25817718) · [BibTeX](paper/powers.bib) |
| [共享对角平移](paper/coupled-shifts/README.md) | 怎样用完美匹配计数使多张矩阵同时奇异的平移？ | [EN](paper/coupled-shifts/coupled-shifts-en.pdf) · [中文](paper/coupled-shifts/coupled-shifts-zh.pdf) | [10.5281/zenodo.25680364](https://zenodo.org/records/25680364) · [BibTeX](paper/coupled-shifts/CITATION.bib) |

[三个方程的区别](https://yemaodiaoling-max.github.io/product-coincidence/zh/#equations) · [四阶分支算例](https://yemaodiaoling-max.github.io/product-coincidence/zh/strata/) · [二次坐标导读](https://yemaodiaoling-max.github.io/product-coincidence/zh/coordinates/) · [精确复算](paper/check_chart.py)

## 研究合集

合集与单篇论文分别更新。v1.4.0 在 v1.3.0 的基础上加入二次坐标论文。引用整套研究可用[系列 DOI](https://doi.org/10.5281/zenodo.25673501)，引用固定版本请用下方的版本 DOI。

[Zenodo · 10.5281/zenodo.25780381](https://doi.org/10.5281/zenodo.25780381) · [GitHub v1.4.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.4.0)

从一张矩阵求搭档，读[按列解方程](docs-zh/algebra/partners.md)。让两张矩阵一起变化，读[不可约分支分类](docs-zh/core/classification.md)和[删格定理](docs-zh/core/deletions.md)。想从自己的问题找到方法，读[六个专题推导](docs-zh/dual/landscape.md)。

**对偶行列式**　四十一阶有一张全非零矩阵，核的维数为 81，行列式到 162 次才出现非零项。由此进入[两页简介](paper/dual/dual-zh.pdf)、[四篇证明](docs-zh/dual/index.md)、[二次映射判据](docs-zh/dual/quadrics.md)和[文献比对](docs-zh/dual/prior-art.md)。

[下载中英双语离线检索页](https://github.com/yemaodiaoling-max/product-coincidence/releases/download/v1.3.0/find-1.3.0.html)，用浏览器打开即可搜索。也可在仓库根目录执行 `python tools/find.py "余秩"`。结果直接指向正文。研究稿由 AI 协助推导和撰写，未经独立同行评议。

**[先读六页精编](paper/guide/digest.zh.md)** · [English](paper/guide/digest.md) · [双语 PDF](paper/guide/coincidence.pdf) · [按问题选读](paper/guide/README.md)

第一至三节讲搭档、分支和截面。第四节对照两种补全计数。第五、六节讲留空位置怎样影响求解难度。[证明与范围](paper/guide/sources.md)标明哪些已有公开证明，哪些只列摘要。

[中文全文](docs-zh/README.md) · [中文 PDF](paper/classification-zh.pdf) · [英文全文](docs/README.md) · [英文 PDF](paper/classification-en.pdf) · [本版勘误](REVIEW.md)

[上版研究工作稿 v1.3.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.3.0) · [如何引用](CITING.md) · [成果来源与 AI 参与](docs-zh/provenance.md) · [引用书目](docs-zh/bibliography.md) · [授权范围](LICENSE)

**分类证明见[核心论文](paper/classification.md)。** 英文 19 页，中文 15 页。定理 A 给出任意删格的分类，[定理 B](docs-zh/core/deletions.md) 给出每个旧分支的去向。完整的高阶证明已收入正文。

$$
\Gamma_n=\{(A,B)\in M_n(\mathbb C)^2: AB=A\circ B\},
\qquad (A\circ B)_{ij}=a_{ij}b_{ij}.
$$

固定 $A$ 时，找出全部 $B$ 只需要解 $n$ 个线性方程组。把两张矩阵一起当作未知量，解集会弯曲，也会分成多片。本项目研究这些分支从哪里来、如何相交，以及改变系数或删去部分方程后哪些性质仍然成立。

[从一个例子开始](docs-zh/tour.md) · [全部专题](docs-zh/README.md) · [交互演示](demos/README.md) · [复现指南](docs-zh/reproducing.md) · [文献与边界](docs-zh/references.md) · [English overview](README.md) · [English mathematical guide](README.en.md)

## 一个贯穿全题的结果

把逐项乘积的每一格独立加权，研究 $AB=\Lambda\circ A\circ B$，要求 $\lambda_{ii}=1$ 且 $\lambda_{ij}\ne0$。取复数域，分支指代数不可约分支。若保留每个非零行 $a_i$ 和非零列 $b_j$ 的方向并分别除掉尺度，就得到方向空间。

| 阶数 | 方向空间的分支数 | 完整仿射解集的分支数 | 仿射分支维数 |
|---|---:|---:|---|
| 1 | 1 | 1 | 2 |
| 2 | 2 | 4 | 两片 5 维、两片 4 维 |
| 3 | 7 | 21 | 9 |
| 4 | 1 | 31 | 16 |
| 5 | 1 | 63 | 25 |
| $n\ge4$ | 1 | $2^{n+1}-1$ | $n^2$ |

三阶的额外六片来自六种同时三角化的坐标次序。四阶起，完整清单由一个主分支和两族真子集标号组成。参见[全阶分类的证明](docs-zh/core/classification.md)及[单点分支归属](docs-zh/global/membership.md)。

## 研究路线

| 想知道什么 | 从哪里开始 | 接下来 |
|---|---|---|
| 固定一侧能解出什么 | [列核与最大秩](docs-zh/algebra/partners.md) | [平方封闭](docs-zh/algebra/squares.md) |
| 为什么三阶和四阶不同 | [单位点的可实现速度](docs-zh/local/velocities.md) | [同时三角族](docs-zh/global/triangular.md) |
| 哪些一般配对也有同样的分类 | [系数识别与换基证书](docs-zh/core/recognition.md) | [全阶分类](docs-zh/core/classification.md) |
| 少验几格会怎样 | [方向空间与删格](docs-zh/core/directions.md) | [一般图上的传递与计数](docs-zh/core/graph-deletion.md) |
| 分支数相同，还能区分什么 | [单环的谱与欧拉数](docs-zh/core/cycles.md) | [所有简单环光滑的反例](docs-zh/core/hidden-singularity.md) |
| 方程能恢复多少数据 | [错位排列与补全](docs-zh/completion/derangements.md) | [局部恢复](docs-zh/applications/recovery.md) · [干扰对齐](docs-zh/applications/alignment.md) |

## 跑一个例子

在仓库根目录使用 Python 3.11 或更高版本，建议先建虚拟环境。运行时无需联网。

```sh
python -m pip install -r requirements.txt
python -m checks
```

下面这个四阶解恰好处在两个全局分支上。列核列表按 Python 从零索引，分支标号与正文一样从一开始。

```python
from sympy import diag, eye
from coincidence import branch_info, kernels

A = eye(4)
B = diag(1, 1, 1, 0)
print([len(K) for K in kernels(A)])  # [1, 1, 1, 1]
print(branch_info(A, B)["number"])    # 2
```

运行 `python -m checks --all` 检查全部有限算例，或直接用浏览器打开下载后的 [demos/index.html](demos/index.html)。[复现指南](docs-zh/reproducing.md) 解释了精确证书、浮点例子与一般性证明的区别。

## 版本与使用范围

本仓库是有人类参与选题和审阅、由多个 AI 模型辅助推导及整理的**研究工作稿**。文稿给出证明和可核验例子，尚未经独立同行评议。没有宣称所有结果首创。复代数分支数不能读成实点集连通分支数。识别算法覆盖指定加权家族，其他系数表仍需独立分析。

英文数学正文在 `docs/`，中文对应稿在 `docs-zh/`，可复用算法在 `coincidence/`，核验和标准数据分别在 `checks/` 与 `data/`。[更新记录](CHANGELOG.md) · [复核与维护流程](CONTRIBUTING.md) · [自动检查](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)

数学文字与原创图示采用 [CC BY 4.0](LICENSES/CC-BY-4.0.txt)，代码采用 [MIT](LICENSES/MIT.txt)，项目生成的原始数据采用 [CC0 1.0](LICENSES/CC0-1.0.txt)。完整边界见[分区授权](LICENSE)。引用定理时请标明版本、文档和命题位置。参见 [BibTeX](CITATION.bib) 及[版本管理](RELEASING.md)。
