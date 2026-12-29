# Release and citation workflow

After verifying the new DOI and updating the citation files, [pin the academic site to the new release](website/README.md).

[History](CHANGELOG.md) · [Citation guide](CITING.md) · [中文版本管理](#版本管理)

Version the paper, software and certificates together. Increment the major version for a change that invalidates a main result, substantially restricts its scope or breaks a documented interface. Use a minor release for a new result, a language edition or a compatible feature. Use a patch for local corrections that leave the scope and conclusions intact.

1. Synchronize the default branch. Update both manuscripts, both bibliographies, the change log, citation files and reading guides. State exactly which arguments change. Preserve historical releases and their DOIs.
2. Run the [repository checks](CONTRIBUTING.md) and `python tools/check_release.py --tag vX.Y.Z --schema official` with the intended tag. Use UTC for the release date.
3. Confirm that the remote commit passed its checks. Create an annotated tag on that commit. Verify the archive and both PDFs against the tagged source, including formulas, links and the version on the title pages. Attach them to the release with a checksum manifest.
4. Use the existing [Zenodo series](https://doi.org/10.5281/zenodo.25673501) for subsequent deposits. Check for an automatic deposit before uploading. Use the versioned GitHub URL until a version DOI has been issued. Verify the record, file checksums and registered metadata before adding the version DOI to current citation files and release notes. Leave the published tag and source archive intact.

---

# 版本管理

新 DOI 验证通过、引用文件同步后，按[学术主页维护说明](website/README.zh-CN.md)切换网站版本。

[更新流程](CONTRIBUTING.md) · [变更记录](CHANGELOG.md) · [引用说明](CITING.md) · [版本列表](https://github.com/yemaodiaoling-max/product-coincidence/releases)

## 版本号的含义

本项目以研究稿、代码与计算证书的同一份快照为单位。版本号采用三段数字，标签加小写 `v`。首个版本为 `v1.0.0`。编号固定引用对象，不代表文稿已通过同行评议。

| 变化 | 增加的位置 |
|---|---|
| 推翻已发布的主定理、实质缩小适用范围、改变核心记号含义或破坏可复现接口 | 第一位 |
| 新语种版本、新定理、新证书、新演示或向后兼容的功能 | 第二位 |
| 结论不变的证明补充、勘误、引用与排版修订 | 第三位 |

增加某一位时，后续位归零。修正数学错误时，在更新记录最前面写明旧命题及影响范围，链接受影响的旧版。若只修改日常工作稿，在 `CHANGELOG.md` 的“待发布”下积累条目。

## 准备发布

1. 以干净的 `main` 为起点，按[日常维护说明](CONTRIBUTING.md)同步。将待发布条目改为 `## v主.次.修订 · YYYY-MM-DD`，日期按 UTC。保留已有版本条目。确认相关文献均在正文和[书目](docs/bibliography.md)中双向可查。
2. 同步 `CITATION.cff` 的版本、日期、固定链接与首选引文，以及 `CITATION.bib`、`CITING.md`、中英文首页。新增贡献者须据实际贡献和署名意愿更新，第三方作品单列原授权。核实分区边界及数据来源。
3. 安装 `requirements-dev.txt`，执行下列命令。最后一行检查当前版本信息与待发标签，示例中的版本号换成待发版本。

```sh
python -m pip install -r requirements-dev.txt
python tools/check_docs.py
python tools/check_references.py
python -m checks --all
python tools/check_release.py --tag vX.Y.Z
```

正式发布前按 [CFF 1.2.0 官方规范](https://github.com/citation-file-format/citation-file-format/blob/1.2.0/schema.json) 核验。将该文件下载至仓库之外，使用 `python tools/check_release.py --schema ../schema.json`。自动检查会下载已固定版本和校验值的同一份规范。离线运行数学算例不依赖此下载。

## 固定提交并发布

1. 只暂存准备发布的文件，检查差异后提交并推送 `main`。核对本地、远端和 GitHub Actions 三者的提交编号一致，等待所有检查通过。
2. 创建指向该提交的附注标签并单独推送。先确认远端没有同名标签。示例里的版本号需要与引文一致。

```sh
git rev-parse HEAD
git ls-remote origin refs/heads/main
git tag -a vX.Y.Z -m "Ordinary–Hadamard product coincidence vX.Y.Z"
git push origin refs/tags/vX.Y.Z
```

3. 在 GitHub Releases 选择已有标签。说明学术状态、主要变化、核验范围、引用和授权。可用 `git archive --format=zip --prefix=product-coincidence-X.Y.Z/ -o ../product-coincidence-X.Y.Z.zip vX.Y.Z` 导出该标签，在仓库外计算 SHA-256，随版本附上校验值。不要打包上级目录。
4. 匿名检查标签所指提交、下载文件与校验值、引文和许可。对已公开版本的修正另发新版本，保留历史标签及归档。

## DOI 与长期存档

GitHub 的固定标签可以直接引用。DOI 由存档服务签发。申请前先查重，确保同一快照没有重复记录。

- 若已[连接 Zenodo](https://help.zenodo.org/docs/vcs/enable-repository/)，核对归档所用的提交、版本、署名和分区授权。此仓库保留单份 [CFF 元数据](CITATION.cff)，避免叠加会覆盖它的另一份配置。
- 对连接前已发布的版本，可按[存档说明](https://help.zenodo.org/docs/vcs/)操作，或以这次发布的 ZIP 手动存档。归档时注明研究工作稿、版本链接及三类许可的适用范围。若平台只能展示单一授权，请用自定义授权说明准确列出各部分。
- 核实 DOI 落地页与具体版本吻合后，将分配的版本 DOI 补入对应版本的引用记录及发布说明。引用特定结论优先用该版 DOI。已归档快照和已签发的地址原样保留。

本项目的 [Zenodo 全版本记录](https://doi.org/10.5281/zenodo.25673501) 已建立。首版按 GitHub Release 的 ZIP 手动存档。以后归档时从已有记录选择 **New version**，在同一版本序列中发布。若改为自动归档，先确认不会重复建档。

准备新版本时，移除上版的版本 DOI，保留历史条目的链接。新版本公开后，匿名访问 DOI 并验证落地页、文件校验值及 DataCite 的版本信息。把新版本 DOI 同步到 CFF 顶层与首选引文、BibTeX、引用说明、中英文首页及导读、更新记录和对应的 GitHub Release。只更新引用元数据时保留原标签和 ZIP。
