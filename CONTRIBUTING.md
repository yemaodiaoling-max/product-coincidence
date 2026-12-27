# Reviewing a result

[English manuscript](docs/README.md) · [中文维护说明](#参与复核) · [Review notes](REVIEW.md) · [Release process](RELEASING.md)

For a proposed correction, identify the version, chapter, equation or theorem and state the field, order, weights and nonvanishing assumptions. A counterexample with rational entries or a short exact calculation is especially useful. For numerical evidence, give the precision and residual.

Keep the English text in `docs/` and the Chinese counterpart at the same relative path in `docs-zh/`. Edit both when a mathematical statement, hypothesis, proof, equation number or citation changes. Preserve the chapter identifiers and the link to the other language. In each bibliography, link back to the chapters using that source. Cite prior work at the point of use.

From a clean, up-to-date branch, run the following checks before submitting a change.

```sh
python -m pip install -r requirements-dev.txt
python tools/check_docs.py
python tools/check_references.py
python tools/check_release.py
python -m checks --all
```

Document the scope of a new check in both verification guides. Stage only intended changes and preserve the [licenses](LICENSE) and third-party attribution. Keep private paths, credentials, exploration logs and media projects out of the repository.

---

# 参与复核

最有帮助的反馈是能定位到原式的一步推导、一个反例或一个缺失的适用条件。请注明文档路径、章节或公式、矩阵阶数、基域与权重，列出你使用的非零、可逆和一般性条件。

- 修改定理时同步检查 [研究目录](docs/README.md) 与引用它的结论。明确区分一般点、全部输入、样本及特殊纤维。
- 给出反例时优先保留整数或有理数矩阵，附最短的验证方法。若只能提供数值证据，记录精度和残差。
- 添加核验程序时放在 `checks/`，使其能从根目录运行且默认不改写输入。将测试范围登记到 [复现说明](docs/reproducing.md)。
- 新的过程记录、搜索缓存和媒体工程不进入研究正文。数学文献在使用处链接原文，尽量标到定理或章节，并同步[引用书目](docs/bibliography.md)的来源及反向链接。相同成果的预印本、期刊版合列。新增贡献要说明已有工作与本稿推导的分界。
- 运行 `python tools/check_docs.py` 和 `python -m checks --all`。如果对某一结论提出异议，请保留旧命题的准确表述以便比较。

本项目采用[分区授权](LICENSE)。贡献前请确认有权按相应条款提供内容。第三方材料要保留原署名、来源和许可。正式引用时请记录实际使用的版本、文档名和命题编号，勿将项目内复核标成同行评议。

## 维护者的更新流程

[项目首页](README.md) · [更新记录](CHANGELOG.md) · [版本管理](RELEASING.md) · [自动检查](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)

### 1. 同步工作区

只需在新电脑上克隆一次。已有本地仓库时，直接进入它的根目录。

```sh
git clone https://github.com/yemaodiaoling-max/product-coincidence.git
cd product-coincidence
```

开始修改前用 `git status --short --branch` 查看分支和未提交的改动。在干净的 `main` 分支上执行 `git pull --ff-only`。若本地有未保存到 Git 的工作，先保留它。遇到分叉时先查看双方改动，避免强制覆盖。

### 2. 同步修改正文、证据与入口

| 改动 | 一起检查 |
|---|---|
| 新增命题或修正证明 | 英文正文放进 `docs/` 下对应专题，中文对应稿同步放进 `docs-zh/`，从[研究目录](docs/README.md)链入。变动涉及主结论时同步中英文首页。保留稳定路径和命题编号 |
| 修改算法或证书 | 检查 `coincidence/`、`checks/` 和 `data/` 中的对应项。更新[数据说明](data/README.md)和[复现说明](docs/reproducing.md)，留下可以重现的输入 |
| 调整演示 | 检查[演示入口](demos/README.md)和[离线目录](demos/index.html)，断网打开页面，核对例子和公式 |
| 结论范围变化 | 在[更新记录](CHANGELOG.md)顶部写明旧结论、修正、受影响章节和依据。纯排版修改可省略 |

一个提交集中说明一件事。修正证明时，把导致修正的反例或失败条件与正文放在同一个提交里。稿件只用仓库内的相对路径，引用外部文献时给出稳定链接。

### 3. 核验并挑选文件

首次安装或依赖更新后先执行 `python -m pip install -r requirements.txt`。在仓库根目录依次执行，遇到失败先查原因。

```sh
python tools/check_docs.py
python tools/check_references.py
python -m checks --all
git status --short
git diff --check
```

例如修订分类定理且改了更新记录时，只暂存这两个文件。其他情况按实际路径列出。检查差异中是否包含本机路径、账号凭据、原始日志及无关数据。

```sh
git add -- docs/core/classification.md docs-zh/core/classification.md CHANGELOG.md
git diff --cached --check
git diff --cached --stat
git diff --cached
```

### 4. 提交并核对远端

以下示例用于有写权限且已跟踪 `origin/main` 的本地 `main`。提交说明要与实际改动相符。

```sh
git commit -m "docs: 补全分类定理的权重条件"
git push
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

核对最后两条命令的提交编号，在[自动检查](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)确认同一提交通过。若推送被拒绝，先用 `git fetch origin` 查看远端变化，再合并或提交修正。引用某次结果时，在 GitHub 的文件页按 `y` 切换到固定版本，再复制地址。

发布版本前另按[版本管理](RELEASING.md)核对 CFF、BibTeX、版本号与许可。日常修订保留上一发行版的固定引用链接，未发布稿按提交号引用。书目检查只比较 `docs/` 中普通 Markdown 外链与书目行的对应关系，作者、题名、版本、定理号和实际用途仍需逐项查原文。
