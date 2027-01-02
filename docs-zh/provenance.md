# 成果来源与研究说明

[有效整弦提升](../paper/lifts.md)由人工智能辅助推导并经多轮独立模型复核。普通代价使用秩分解。加权核关系、升阶消去和纯点构造依赖双积重合方程。程序核验有限见证，解析证明仍需同行审阅。

## 新增研究札记

[研究地图](notes/index.md)所列工作稿经 AI 分题推导、另组复核与编辑整合。端口误差、傅里叶辨识、双对合和七阶检验经过分开的推导及复核。复算包含精确代数和模拟读数。札记未经独立同行评议，所引文献用于交代背景，未完成优先权检索。

[分支关联与参数化](../paper/strata.md) 推广 D076、D101 的完整无权交集与归属结论，并使用 D106、D111。闭环传递见 [Laumann 等](https://arxiv.org/pdf/0903.1904)，匹配保证存在性见[定理 1](https://arxiv.org/pdf/0910.2058)，对偶图定义参见 [Benedetti 与 Varbaro](https://doi.org/10.1093/imrn/rnu191)。

[本版证明](dual/index.md)用到截断解、形变和配置多项式的已有定理。[文献比对](dual/prior-art.md)逐项区分所用工具和本文推导。AI 参与了发现与复核，文稿尚未经独立同行评议。

[首页](../README.zh-CN.md) · [专题目录](README.md) · [文献对照](references.md) · [引用书目](bibliography.md) · [引用方式](../CITING.md) · [English](../docs/provenance.md)

[D122](core/coupled-shifts.md) 用完整方程的分类证明平移族不可约。永积计数公式与消元模板沿用已有文献。观测集合的覆盖归约改写了已有传感器选择构造。详见独立预印本第 9 至 12 节。

[核心论文](core/deletions.md)区分旧版已有成果和新增删格法则。AI 辅助复核促成了矩形引理的修正与归纳最后一步的简化，详见[审校记录](../REVIEW.md)。

## 怎样辨认一项贡献

“已知”表示表中给出了先例。“本稿推导”表示此处有论证，即使曾独立算出也不据此认定优先权。“待比对”指仍需逐项比较假设、结论与既有文献的部分。独立推导的时间顺序缺少可核实记录时，不列为独立发现。

| 主题与正文 | 已知结果或使用的工具 | 本稿推导及仍需比对的范围 |
|---|---|---|
| [单矩阵幂](algebra/power-test.md)与[重合子代数](algebra/subalgebras.md) | [D1–D4](references.md) 给出原问题、锚定矩形、路径表述和有限次检查。0–1 幂等阵的计数已有 OEIS 条目 | 实数域只验平方与立方的证明、复数域的下界例和带标号子代数计数分别核对。不能把一般幂问题的提出归给本稿 |
| [上三角搭档](algebra/triangular-partners.md)与[可逆搭档](algebra/partners.md) | Copenhaver、Hiller、Sciortino 已研究同一方程。Rado 定理用于线性独立代表 | 逐列求核是线性消元。列核的特殊形状、[平方判据的适用范围](algebra/square-scope.md)与一般选列定理分别讨论 |
| [全阶分类](core/classification.md)与[系数识别](core/recognition.md) | 题目有同题文献，箭图格拉斯曼簇也有广泛的不可约性研究，见[对照表](references.md) | 待比对的是逐格加权且保留对角的一族、三阶额外方向分支的附着以及可复核的换基证书。算法拒绝时不能断言几何类型 |
| [方向空间](core/directions.md)与[一般图删边](core/graph-deletion.md) | Conca–Welker 有子图传递结论，Liwski 研究森林。Castillo 等给出多重次数正性的投影判据 | 重点比较方向空间输入、各边异配对、顶点维数与度约束，以及仿射分支的计数条件 |
| [环](core/cycles.md)与[满图奇点](core/hidden-singularity.md) | Poettering 的带模公式与 Caldero–Chapoton 的直和公式已能给出相应欧拉数 | 本稿的整数例同时检验全部简单环和满图。具体例子的证书与一般参数的论证须分开使用 |
| [单位点速度](local/velocities.md)、[对角点](local/diagonal.md)与[四阶奇异集](local/singular-locus.md) | Bulois 的环面零纤维结果可用于比较二次模型 | 要另证解弧可实现性和高次障碍。四阶的 178 只计文中指定的局部奇异集最高维分支，不能替代全局解集分支数 |
| [对角补全](completion/derangements.md)与[单值群](completion/monodromy.md) | McKelvey–McLennan 的均衡计数、Friedland 的逆特征值问题、Esterov 的一般支撑系统提供对照 | 共享矩阵参数、全无穷点及剩下的有限根是本题的限制。类似的排列计数不能直接推出本题单根性 |
| [骰子](applications/dice.md)、[反演](applications/inverse.md)与[群卷积](applications/chains.md) | 同点条件分布、普通和反演、均匀分布的卷积平方根各有前例 | 反演使用模和与同点条件分布相等的约束。有限群部分沿用已有的群类分界，另处理两个不同输入和逐点约束 |
| [干扰对齐](applications/alignment.md)、[九解例](applications/nine-solutions.md)与[抗扰动](applications/stability.md) | 一般信道下的可行性、零一表计数和错排现象见原文所引通信文献 | 本稿固定结构化信道并改变读数或调节量。算例给出可验收的充分界，尚无实测数据支持工程外推 |

## 谁做了什么

维护者以 GitHub 账号 **yemaodiaoling-max** 发布，提出研究问题，选择方向，要求反例与复核，决定收录和发布范围。项目在探索、推导、寻找反例、程序实现、文献检索及文稿整理中大量使用了 AI，参与工具包括 Codex、Claude 和 Gemini。不同章节的具体参与程度不一，没有据此虚构逐篇作者分工。AI 工具未列为论文作者。

本稿未经过独立同行评议。程序复核的范围见[复现说明](reproducing.md)和[数据字典](../data/README.md)。本页只记录可追溯的贡献与相邻工作，未作穷尽性检索。引用某个外部结论时，应核实原文的假设和版本。

## 改正与追溯

发现更早的相同结果、错误归属或证明缺口时，请在[复核说明](../CONTRIBUTING.md)所列信息之外，给出原文页码或命题号。修订时保留旧版本，记录旧结论、变化的假设、受影响章节及修正证据。

## v1.1.0 版的编辑工作

英文翻译和第二轮证明审读使用了 AI 辅助。中英文稿同步修订，篇号和编号公式两版对应。主要勘误与核验边界见[复核说明](../REVIEW.md)。

另有六次独立 AI 复核，涉及局部几何和傅里叶推广。修订稿覆盖不等分块，区分加权极限与原局部空间，并允许末次输入偏移变化。这些工作稿尚未经过外部同行评审。

相关方法见[F. Sottile and T. Yahl, Galois Groups in Enumerative Geometry and Applications, Thm. 1](https://arxiv.org/abs/2108.07905).

相关方法见[I. Degani, J. Schiff and D. Tannor, Commuting Extensions and Cubature Formulae, Thm. 2](https://arxiv.org/abs/math/0408076).

相关方法见[M. Aldi, S. Gharibian and D. Rudolph, An unholy trinity, Thm. 1](https://arxiv.org/abs/2412.19623).
