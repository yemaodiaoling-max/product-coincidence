# 文献与结论边界

[研究目录](README.md) · [English](../docs/references.md)

本页讨论关键结论与既有工作的分界。按题名、作者、出处和引用位置检索，见[全库书目](bibliography.md)。查阅本项目各项结论的证据类型及 AI 参与情况，见[成果来源与研究说明](provenance.md)。D1–D4 是本页的四条文献标识，D002 等三位编号指本项目章节。

## 双积重合、图正交理想与箭图格拉斯曼簇

Keith Copenhaver、Josh Hiller、Christopher Sciortino 的 [A Schur-fire Way to Make Matrix Products Coincide](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) 直接研究两种矩阵乘积相等的条件。见 *Journal of Humanistic Mathematics* 16(1) (2026), 29–40，[DOI 10.5642/jhummath.LUKM2785](https://doi.org/10.5642/jhummath.LUKM2785)。有关上三角搭档的量词及左右搭档的比较，见 [D030](algebra/triangular-partners.md)。

局部分析中，单位点的二次方程可与 [Bulois 关于环面余切表示的工作](https://arxiv.org/abs/1706.05456) 对照。切锥的判据与原解弧的存在性需要区分。参见 [D041](local/velocities.md) 及 [D046](local/diagonal.md)。

以下按实际重叠的数学内容列出。检索覆盖图正交理想、箭图格拉斯曼簇、乘积射影空间多重次数、带模、普通乘积与 Hadamard 乘积重合及环奇异性。没有找到相同表述不等于取得优先权。

| 方向与原文 | 已经覆盖的内容 | 本项目仍应单独证明的部分 |
|---|---|---|
| [When powers of a matrix coincide with its Hadamard powers](https://doi.org/10.1515/spma-2015-0002) | 同一个矩阵的普通幂和 Hadamard 幂重合 | 两个矩阵独立变化、逐格非零权重、整个解集的分支分类是另一组问题 |
| [Conca–Welker，Corollary 1.2(2)、Theorem 1.3](https://arxiv.org/pdf/1801.07916) | LSS 仿射理想的素性、完全交向任意子图传递，正匹配分解给充分条件 | 一般图删边定理的输入为方向空间整，允许仿射多分支、逐边异配对及顶点异维。不能把“向子图传递”本身声称为新 |
| [Liwski，Theorems 3.18、4.2、5.8](https://arxiv.org/pdf/2512.22954) | 森林的标准图正交表示按零向量集分层、求维数和准素分解 | 独立集计数在共同范围内有重合。这里处理满足方向输入的任意图，不取代森林专门定理 |
| [Castillo 等，Theorem A](https://arxiv.org/pdf/2005.07808) | 多重次数正性与各投影维数 | [D111](core/directions.md) 中小交数的构造是具体运用，不把投影原理列作原创 |
| [Cerulli Irelli–Feigin–Reineke，Theorem 1.1](https://arxiv.org/pdf/1106.2399) 与 [Theorem A](https://arxiv.org/pdf/2607.20336) | Dynkin 箭图的特定射影加内射表示及其退化，研究预期维不可约区域 | 完全二部箭图和 [D114](core/classification.md) 的稀疏边映射不在上述定理的直接范围内。共同问题是识别哪些具体表示仍有预期几何 |
| [Poettering，Theorem 1.2(b)](https://arxiv.org/pdf/1002.3040) 与 [Caldero–Chapoton，Proposition 3.6](https://arxiv.org/pdf/math/0410187#page=9)，亦见 [Caldero–Reineke，Proposition 1](https://arxiv.org/pdf/math/0611074) | 仿射 A 型带模欧拉数及直和卷积 | [D112](core/cycles.md) 的欧拉数已可由这些工具算出，单块代入即 $(n-1)^{2k}$。任意环积按 Jordan 块分解再作卷积。该卷积本身不直接给任意直和的动机乘法 |
| [Lorscheid–Weist，§2](https://arxiv.org/pdf/1706.00860) 与 [Cerulli Irelli 等，Theorem 26](https://arxiv.org/pdf/1804.07736) | 齐次管奇异性、扩张分层等已有大量方法 | 此次未找到直接给出 [D116](core/hidden-singularity.md) 的同一完全二部图、可逆边、全部简单环光滑而指定九格产生在非零数乘意义下唯一的微分关系的结果 |

## 单矩阵各次幂

**[D1] Moubinool Omarjee，2013。** [IMAGE 50，第 44 页，问题 50-4](https://ilasic.org/wp-content/uploads/IMAGE/image50.pdf#page=44)。问实矩阵以及一般交换域上普通幂与逐项幂何时相等。下一期有编辑勘误，明确指数取**正整数**。若加入零次幂，两个单位 $I$ 和 $J$ 在 $n>1$ 已经不同。

**[D2] Eugene A. Herman，2013。** [IMAGE 51，第 38–40 页，解答 50-4.1](https://ilasic.org/wp-content/uploads/IMAGE/image51.pdf#page=38)。以含唯一对角锚点的常值矩形描述支撑，给出一般域上的充分性和零特征的必要性。还明确写出特征 $p$ 下的 $J_{p+1}$ 障碍。常值矩形表述在此已有明确先例。

**[D3] Bojan Kuzma，2013。** [同一期，第 40–41 页，解答 50-4.2](https://ilasic.org/wp-content/uploads/IMAGE/image51.pdf#page=40)。针对实矩阵，把问题转成带权有向图的两步路径和权值条件，允许自环。当支撑的 0–1 邻接矩阵在实数上幂等时，从 $i$ 到 $j$ 的两步走法数恰为邻接矩阵的对应元素。枢纽本身带有自环。

**[D4] Roman Drnovšek，2015。** [Special Matrices 3, 18–21](https://doi.org/10.1515/spma-2015-0002)，[公开全文](https://arxiv.org/pdf/1509.00241)。期刊版和 arXiv 版合计一项。以公开全文编号为准。

| 定理 | 具体结论 | 与本项目的关系 |
|---|---|---|
| 1 | 任意域，检验 $2,\dots,n+1$ 次即可。等价于按不同非零取值分解成两种乘法下均正交的 0–1 幂等元 | [子代数](algebra/subalgebras.md)中的插值思路有直接先例。还能把无限多个方程化成有限多个 |
| 2 | 特征 0 或 $p>n$ 的 0–1 幂等矩阵分块标准型 | 本项目分块时调整了块的次序 |
| 3 | 同样特征下的秩一展开，系数允许重复。证明使用所有幂等元之和，再把各元表达为若干秩一项之和 | [固定单位 $P$ 的分解](algebra/subalgebras.md)用到这一思路 |

## 哪些结果需要继续核查

- **证明**。复核 [D114](core/classification.md) 的三阶起点、坐标方向附着、共核排除与最后的失秩补偿。一般参数的结论本身不能保证全部特殊系数。
- **几何**。[D116](core/hidden-singularity.md) 的指定整数例认证局部奇点。整个参数族一般成员的正规不可约性另有证明。
- **应用**。[D107](applications/alignment.md) 的严格预算是充分条件。[D110](applications/stability.md) 给出可认证半径，不声称它最大。固定信道上的数学结论不能自动外推到实际通信性能。
