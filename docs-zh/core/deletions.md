# 删格后的不可约分支

[目录](../README.md) · D117 · [独立论文与核验](../../paper/README.md) · [英文对照](../../docs/core/deletions.md)

[独立论文](../../paper/README.md)给出以下两个结论的完整证明。两张矩阵的变量全部保留，只删去 $D$ 处的标量等式。

## 定理 A 与 B

在 $\mathbb C$ 上取 $n\ge3$，在 $D$ 以外要求 $(AB)_{ij}=\lambda_{ij}A_{ij}B_{ij}$，其中 $\lambda_{ii}=1$ 且 $\lambda_{ij}\ne0$。记没有删过格的行、列数为 $r,s$。三阶的 $l_D$ 统计对每个 $(i,j)\in D$ 均满足 $i\prec j$ 的全序。更高阶取 $l_D=0$。

$$
\dim\Gamma_D=n^2+|D|,\qquad
\#\operatorname{Irr}\Gamma_D=2^r+2^s-1+l_D.
$$

该概形是约化完全交。标签包括一个主分支、未触及行或列的非空子集（指定一般点上恰为零的向量），以及三阶的相容全序。

若 $D\subseteq E$，每个旧分支包含于唯一的新分支。零标签限制到仍未触及的顶点，全序仍相容则保留。限制为空或不再相容时归入主分支。若新触及的行列数为 $a,b$，则新的主分支、各零行标签、各零列标签、各全序标签接收的旧分支数依次为

$$
2^a+2^b-1+l_D-l_E,\qquad 2^a,\qquad 2^b,\qquad 1.
$$

## 文献与结论边界

- [Copenhaver、Hiller 和 Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/) 讨论无权情形两种乘积重合。期刊摘要可确认这一重叠，仅凭摘要无法断定原文没有更强结果。
- 对森林，任意配对的根性已由 [Conca、De Negri 和 Gorla，定理 4.1](https://arxiv.org/abs/2203.08732) 推出。论文第 5 节比较四环 $K_{2,2}$ 上的标准配对，并将相容全序的存在性联系到删格辅助图上的正匹配。
- [Conca 和 Welker，推论 1.2(2)](https://arxiv.org/abs/1801.07916) 对各边共用同一配对的理想给出素性或完全交性质向子图的传递。[Liwski，定理 3.18 和 4.2](https://arxiv.org/abs/2512.22954) 给出森林情形的零集分类与维数。这里配对随边改变，完整的图有环。支撑计数本身不主张首创。
- [旧版](https://doi.org/10.5281/zenodo.25675576)已含[整方向空间传递论证](directions.md)、[图引理](graph-deletion.md)、[完整方程分类](classification.md)及高阶删格计数。本次新增可约情形的传递论证、三阶任意删格的全序存活判据和显式仿射映射。证明采用标准约化判据 [Stacks，Tag 031R](https://stacks.math.columbia.edu/tag/031R)。期望公式与纤维大小是直接推论。检索不足以证明优先权。

[全部 512 种删法](../../data/deletion-3.csv) · [审校及检索范围](../../REVIEW.md) · [书目](../bibliography.md)
