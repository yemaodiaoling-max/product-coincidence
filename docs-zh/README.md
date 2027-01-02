# 研究目录

[跨阶几何](notes/lifting.md) · [误差秩区间](notes/border-ranks.md) · [两组算例](notes/chord-chart.md)

[研究地图 · 主干论文、外部问题与证明进展](notes/index.md)

[按问题读](dual/landscape.md) · [对偶行列式](dual/index.md) · [文献与归属](dual/prior-art.md) · [两页简介](../paper/dual/dual-zh.pdf) · [English PDF](../paper/dual/dual-en.pdf)

[首页](../README.zh-CN.md) · [入门](tour.md) · [核验](reproducing.md) · [文献与边界](references.md) · [引用书目](bibliography.md) · [成果来源](provenance.md) · [引用版本](../CITING.md) · [演示](../demos/README.md) · [English](../docs/README.md)

[独立论文 D122 · 共享对角平移的完美匹配与单值群](core/coupled-shifts.md)

## 证明依赖

| 使用的事实 | 证明从哪里来 | 能继续推出什么 |
|---|---|---|
| 逐列求核 | [搭档空间](algebra/partners.md) | [平方判据](algebra/squares.md)、[混合补全](completion/mixed.md) |
| 非零逐格权重，保留对角 | [双侧降阶分类](core/classification.md) | [单点归属](global/membership.md)、[分支交集](global/intersections.md) |
| 满图方向空间不可约且维数正确 | [方向空间定理](core/directions.md) | [任意删格后的恢复](applications/recovery.md) |
| 一般图方向空间整、预期维、顶点投影非常值，度不超过向量维数 | [异维图删边](core/graph-deletion.md) | 仿射分支按满度顶点的独立集计数 |
| 可逆配对组成的简单环 | [环积谱判据](core/cycles.md) | [光滑性不能从简单环传到满图](core/hidden-singularity.md) |

**阅读约定**　D 编号保留旧稿的交叉引用。D000 是错位排列计数的基础证明。编号有间隔，因为已被替代的逐阶归纳、选题和复核过程没有列为独立章节。正文中的一般点均按各篇指定的域和空间理解。数学论证为工作稿。

## 主线 · 分类、系数与图

先读 D114 的定理、§8 和 §9，再读完整归纳。D115 识别加权家族。D111、D113 说明如何向子图传递。D112、D116 比较分支计数看不到的奇点。

- D117　[核心论文与分支之间的映射](core/deletions.md)
- D114　[任意非零逐格权重的全阶分类](core/classification.md)
- D115　[从系数表识别双积重合并读取几何](core/recognition.md)
- D111　[一个不可约性判据如何控制所有删格](core/directions.md)
- D113　[一般图上的删边与仿射分支定理](core/graph-deletion.md)
- D112　[四个格子分开一般配对和双积重合](core/cycles.md)
- D116　[所有简单环都光滑，满图仍有奇点](core/hidden-singularity.md)


## 全局几何 · 一对解属于哪些分支

D101 和 D076 使用 D114 在全一权重下的分类。D037 另给三阶独立推导，D094 研究固定系数而改变附加线性条件的截面。

- D037　[三阶解集的全部分支与精确计数](global/order-three.md)
- D082　[三阶到四阶，三角形里的零能否全部去掉](global/triangular.md)
- D104　[用一次秩一更新直接造出任意真标签分支](global/labels.md)
- D101　[怎样判定一对解属于哪些分支](global/membership.md)
- D076　[任意多片的交集与方程理想](global/intersections.md)
- D060　[分支的次数与两行两列的局部模型](global/degrees.md)
- D094　[固定配对的线性截面，九十个解的任意置换](global/sections.md)


## 局部几何 · 速度、弯曲与奇异集

从 D041 开始。D046 讨论对角点局部环。D051 的中心判据注意邻域限制。D054 的 178 是奇异集的最高维局部分支数。

- D041　[单位矩阵附近的解与低阶例外](local/velocities.md)
- D042　[双边线性补全及其最大维数](local/linear-sections.md)
- D043　[线性化与不同缺陷秩的局部关系](local/linearization.md)
- D045　[速度障碍与最小弯曲量](local/obstruction.md)
- D046　[对角点的局部代数与分支交集](local/diagonal.md)
- D047　[放宽缺陷秩后的速度分界](local/relaxed-rank.md)
- D048　[一对解的共同代数与可实现的运动](local/motion-algebra.md)
- D049　[五阶例子的临界尺度与距离公式](local/critical-scale.md)
- D050　[从解关系到全体线性算子](local/operators.md)
- D051　[共同代数的中心与奇异点判据](local/jacobian.md)
- D054　[四阶奇异分支的定向分类](local/singular-locus.md)
- D053　[对角补全在无穷远处的分裂](local/at-infinity.md)


## 代数 · 子代数、搭档和关系重构

先区分单矩阵正整数幂与双矩阵重合。固定左因子见 D026、D027 和 D028。完整关系与秩阈值的恢复见 D022、D023 和 D033。

- [平方与立方足以决定所有实矩阵幂](algebra/power-test.md)
- D002　[矩阵乘法与逐项乘法何时在一个代数上相同](algebra/subalgebras.md)
- D003　[从单矩阵解集回到代数，再看双矩阵方程](algebra/powers.md)
- D026　[可逆搭档的前提有多强](algebra/partners.md)
- D027　[任意矩阵的平方判据与乘法分类](algebra/squares.md)
- D024　[搭档的乘法与连续重合](algebra/products.md)
- D025　[四阶的黄金比例例外](algebra/golden-ratio.md)
- D031　[逐项非零重合对的全部秩组合](algebra/rank-pairs.md)
- D032　[黄金比例张量幂与连续重合的障碍](algebra/tensor-powers.md)
- D022　[从重合关系恢复两种乘法](algebra/reconstruction.md)
- D023　[重合关系的全部线性对称性](algebra/symmetries.md)
- D033　[从任一缺陷秩阈值恢复精确重合](algebra/rank-threshold.md)
- D030　[上三角搭档与左右共同解](algebra/triangular-partners.md)
- D028　[平方判据与秩维等式的适用范围](algebra/square-scope.md)


## 补全 · 错位排列与规范搭档

D000 是一般复数据的计数证明，D006 处理非退化，D036 研究单值群。D012 的转置对合要求两端都在定义域内。

- D000　[一般对角补全与错位排列数](completion/derangements.md)
- D006　[错位排列定理的加强](completion/generic-pairs.md)
- D007　[部分对角补全与错位数](completion/partial.md)
- D008　[四阶补全的实解与伽罗瓦群](completion/order-four.md)
- D010　[四阶的独立证明与证书](completion/four-certificate.md)
- D013　[五阶补全的实根计数与伽罗瓦群证书](completion/five-certificate.md)
- D036　[一般补全的全对称群与唯一主分支](completion/monodromy.md)
- D038　[两边的非对角元与两列恢复法](completion/two-columns.md)
- D039　[两行两列补全与主分支的对称性](completion/mixed.md)
- D012　[规范搭档、转置对合与复不动点](completion/involution.md)


## 相邻问题 · 概率、恢复与干扰对齐

D014–D017、D021 允许比例系数或改用卷积。D106–D110 固定具体配对讨论方向与观测。两组应用有不同假设。

- D014　[正补全谱与最小值有向图](applications/positive.md)
- D015　[正卷积方程的全局坐标与伴随对合](applications/convolution.md)
- D016　[独立随机变量的配对问题](applications/dice.md)
- D017　[只从输出恢复两枚骰子](applications/inverse.md)
- D106　[少验一格，恢复一对矩阵要多读几个数？](applications/recovery.md)
- D107　[固定信道的干扰对齐与单值群](applications/alignment.md)
- D108　[四用户、一个调节量、五种实解数](applications/nine-solutions.md)
- D110　[九个解能一起保住多大的信道扰动？](applications/stability.md)
- D021　[两种玩法的共同输出离均匀有多远](applications/uniform.md)
- [三连重合与有限群上的均匀输出](applications/chains.md)
- [四元数群的均匀输出](applications/quaternion.md)
