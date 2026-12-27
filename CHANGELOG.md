# 更新记录

[首页](README.md) · [维护流程](CONTRIBUTING.md) · [完整提交历史](https://github.com/yemaodiaoling-max/product-coincidence/commits/main/)

记录影响阅读、引用和复现的变化。后续条目按日期倒序排列。

## 待发布

- GitHub 首页和引用说明改为英文优先，保留[中文首页](README.zh-CN.md)。扩充[英文导读](README.en.md)，说明分支计数与低阶例外。已归档的中文工作稿和版本标签保持原样。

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
