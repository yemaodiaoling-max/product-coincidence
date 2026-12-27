# Verification data

[Reproducing the computations](../docs/reproducing.md) · [中文说明](#验证数据)

| File | Role | Check or regeneration |
|---|---|---|
| [five_centers.json](five_centers.json) | Centers for interval certificates for two order-five systems | `python -m checks.five_real` verifies the supplied centers without repeating the search. |
| [checked108.json](checked108.json) | Real directions and certificates for four users at five parameter values | `python -m checks.alignment` produces JSON. The stability check reads it. |
| [stability110.csv](stability110.csv) | Singular-value estimates and lower bounds for perturbation radii | `python -m checks.stability` compares the certificate entries. Displayed singular values are approximate. |
| [counts.csv](counts.csv) | Idempotent units, algebras and maximal algebras by order and rank | `python -m checks.subalgebras` |
| [brute.csv](brute.csv) | Direct enumeration for small binary matrices | The same module uses integer arithmetic for characteristic zero. |

Checks leave these files unchanged by default. The explicit option `python -m checks.subalgebras --save` regenerates the final two tables. The data are [CC0 1.0](../LICENSES/CC0-1.0.txt) and the prose is [CC BY 4.0](../LICENSES/CC-BY-4.0.txt). See the [subalgebra chapter](../docs/algebra/subalgebras.md) for external comparisons.

---

# 验证数据

[流程和依赖](../docs-zh/reproducing.md)

| 文件 | 用途 | 来源与再生 |
|---|---|---|
| [five_centers.json](five_centers.json) | 两组五阶系统的区间认证中心，需随包分发 | `python -m checks.five_real` 验收这些中心。此命令不重新搜索中心 |
| [checked108.json](checked108.json) | 四用户、五个参数档的实方向解及证书 | `python -m checks.alignment` 输出 JSON，`stability` 读取此文件 |
| [stability110.csv](stability110.csv) | 各解的奇异值估计与半径下界 | `python -m checks.stability` 输出表格。奇异值显示列为近似，其余证书列逐项比较 |
| [counts.csv](counts.csv) | 按阶数和秩列出的幂等单位、全部代数与极大代数计数 | `python -m checks.subalgebras` |
| [brute.csv](brute.csv) | 用小阶二元矩阵相容族直接枚举作对照 | 同上，特征 0 表示整数运算 |

常规核验不覆写文件。显式运行 `python -m checks.subalgebras --save` 会重建最后两份 CSV。文件名中的旧编号用于定位证书。

本目录的 CSV 和 JSON 是项目计算数据，按 [CC0 1.0](../LICENSES/CC0-1.0.txt) 提供。表值的外部对照见[子代数计数](../docs-zh/algebra/subalgebras.md)。说明文字适用 [CC BY 4.0](../LICENSES/CC-BY-4.0.txt)。
