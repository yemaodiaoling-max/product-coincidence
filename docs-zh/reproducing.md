# 复现与证书

**跨阶几何。** 在仓库根目录运行 `python -B -m checks chord_geometry`。[入口](../checks/chord_geometry.py) · [提升公式](../checks/lifts/chord_lifts.py) · [尺度见证](../checks/lifts/verify_scale_cover.py)。检验两条四阶直线、四至九阶坐标、二至七阶各误差秩、本原边框及模 17 的两组极限三次式。它们不验证复数域变形、平滑后的不可约性或纯点邻接证明。

## 研究札记

[研究地图](notes/index.md)中的端口和矩阵束算例、四模态、循环消元与归纳表使用精确运算。另两项循环程序保留早期分频推导的交叉检验。最后一行只模拟读数。

```sh
python -B -m checks port_threshold rectangle_pencil four_modes cyclic_scalar transition_table
python -B -m checks cyclic_modes cyclic_zero
python -B -m checks five_settings phase_ports
```

## 对偶行列式与检索

复算[这组证明](dual/index.md)的例子时，沿用仓库依赖，在根目录执行下列命令。请保留断言。第一组的最后一条指令单独核算四十一阶实例，可能需要几分钟。

```sh
python -B checks/dual/blocks.py
python -B checks/dual/corank.py
python -B checks/dual/doubling.py
python -B checks/dual/join.py
python -B checks/dual/quadratic.py
python -B checks/dual/self_pair.py
python -B checks/dual/qmap.py
python -B checks/dual/qmap7.py
python -B -c "import sys; sys.path.insert(0, 'checks/dual'); from quadratic import check; check(20,1)"
```

前五个脚本检查压缩、低阶例子和重数见证。后三个脚本检查极化零对、射影基点和单点纤维。用[检索程序](../tools/find.py)搜索英中正文，也可以生成独立的离线网页。检索本身不需要服务器，点击结果可在 GitHub 查看对应版本的源码。

```sh
python tools/find.py "corank"
python tools/find.py --html find-1.3.0.html
```

[首页](../README.zh-CN.md) · [研究目录](README.md) · [数据字典](../data/README.md) · [English](../docs/reproducing.md)

[D122](core/coupled-shifts.md) 的[六项独立核验](../paper/coupled-shifts/README.md)包括符号路径、坐标读数、有限域计算和判别式。运行命令与有限检查范围见链接。

## 安装与运行

从仓库根目录执行。建议使用独立的 Python 3.11+ 环境。安装时需要包源，核验本身只读本地文件。不要启用 `-O` 或 `PYTHONOPTIMIZE`，脚本用断言检验结果。

```sh
python -m pip install -r requirements.txt
python tools/check_docs.py
python -m checks
python -m checks --list
python -m checks --all
```

快速组依次运行 `coefficients`、`cycles`、`hidden_singularity`、`solutions`、`inversion`。完整组会重新生成九解证书并与提交的 JSON 比较，还核对抗扰动表的每个区间。用 `python -m checks -v cycles hidden_singularity` 查看两项输出。也可直接运行 `python -m checks.hidden_singularity`。

## 证据按问题分组

| 主题 | 模块名（传给 `python -m checks`） | 验证内容 |
|---|---|---|
| 系数与全局 | `coefficients` | 三阶符号恒等式、有限范围余维算术、生成的换基样本、反例拒绝 |
| 方向空间 | `cycles`、`hidden_singularity` | 光滑环陈类积分与有限域计数，四阶 204 个简单环的有理数证书 |
| 局部 | `geometry_examples`、`ruled_surface`、`tangents`、`local_counts` | 直线族、显式标签、切向公式及有限分类计数 |
| 小阶 | `order_three`、`solutions` | 二、三阶的小有限域计数和补全样例。三阶只枚举 3 元、5 元域 |
| 代数 | `subalgebras`、`rank_dimension`、`partners`、`products` | 分拆与原子计数，有限域的平方、乘法和秩维检验 |
| 刚性 | `rank_spectrum`、`reconstruction`、`defect`、`chains` | 秩构造、关系重构、缺陷阈值、复数链和群卷积样例 |
| 补全 | `derangements`、`four_real`、`five_real` | 四阶消元的两种路线，五阶使用已给近似中心进行精确验收 |
| 概率 | `positive`、`positive_count`、`uniform`、`inversion` | 数值回归、正解计数与五面反演的恒等式 |
| 干扰对齐 | `alignment`、`stability` | 复解、实解、相互分离与扰动半径，检查标准数据 |

单独运行 `python coincidence/branches.py` 可再检查分支标签。`python -m coincidence.rank_pairs 5 2 5 --digits 35` 生成指定秩的近似实例，这个命令不在通过率统计中。

## 算法与约定

| 入口 | 输入、输出与限制 |
|---|---|
| [kernels / diagonals / recover / mixed](../coincidence/core.py) | 固定左因子求核、双侧对角线补全、按已知列恢复以及混合补全。输入使用精确数，下标从零开始 |
| [branch_info](../coincidence/branches.py) | 全一权重，$n\ge4$，精确矩阵对。返回的是复代数分支，标签从一开始 |
| [recognize / gauge_equal](../coincidence/recognition.py) | 各格为精确矩阵，奇异匹配已排到对角。拒绝表示未通过这个家族的识别，不能推断该系数表的解集一定可约 |
| [complete](../coincidence/completion.py) | 两行两列缺失的方向问题，用零基下标选择位置；特殊输入可能退化 |
| [generate](../coincidence/rank_pairs.py) | 高精度浮点构造。秩的存在性证明见 [D031](algebra/rank-pairs.md) |

系数识别给出的四个返回值可直接验回原始矩阵。

```python
from sympy import eye
from coincidence import recognize

n = 4
E = eye(n)
H = [[E - E[:,j]*E[:,i].T for j in range(n)] for i in range(n)]
L, F, G, C = recognize(H)
for i in range(n):
    for j in range(n):
        assert F[i]*H[i][j]*G[j] == C[i,j]*(E - L[i,j]*E[:,j]*E[:,i].T)
```

## 复核范围

首轮本地核验环境为 Python 3.14.7、SymPy 1.14.0、NumPy 2.5.4、mpmath 1.3.0。保留模块名和标准输入可以逐项复验。CI 另设 Linux / Python 3.13。独立性的证明、无遗漏的论证和几何一般点的判断仍依赖文稿。有限范围断言全部通过也不等于一般定理已经形式化。

### 局部几何与傅里叶界

```sh
python -B -m checks terminal_blocks fourier_bounds
```

[终端奇点分块](notes/terminal.md)用精确算术复算四至十阶的 28 种有序分块，在更高阶抽查标量恒等式。[傅里叶界](notes/precision.md)复算有限配对和数值距离。一般结论仍需阅读证明。
