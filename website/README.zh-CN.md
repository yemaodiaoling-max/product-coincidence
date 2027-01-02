# 学术主页维护

[英文主页](https://yemaodiaoling-max.github.io/product-coincidence/) · [中文主页](https://yemaodiaoling-max.github.io/product-coincidence/zh/) · [项目发布流程](../RELEASING.md)

首页固定为英文。切换语言后进入同一篇文章的中文页，所有中文页都在 `zh/` 下。无需根据浏览器语言跳转。关掉脚本也能阅读摘要、下载全文和切换语言。

## 保持三处一致

papers.json 中各独立论文使用各自的 DOI。合集版本只读根目录 CITATION.cff。旧版对偶札记和文献背景仍由 edition.json 锁定。不要因为独立预印本升级就更改合集 DOI。

1. 在 Zenodo 对既有预印本创建新版本，先预留版本 DOI。核对日期、标题、作者、双语文件和来源关系。保留单篇版本记录与项目合集的区别。
2. 同步修改 paper/ 下对应的 .bib、导读和排版源稿，生成两份 PDF 和相应源码包。论文摘要和译名在 papers.json 中。分类、张量积嵌入、分支关联与幂判据的源码包命名为文章简称加 -source-版本号.zip，保留旧版存档。
3. 核对 Zenodo 原件后，更新 archive.json 内的版本、日期、DOI 和 SHA-256。更新根目录 CITING.md。三份根目录 README 指向固定导读，若其中显示版本信息也要更新。将关联改动作为一次发布核对。
4. 构建会检查所有独立论文元数据、入口、PDF、各独立论文的源码包及对应引文。构建只比较已确认的存档清单，不自动登录 Zenodo。发布后用 DOI 解析器和网站的中英文下载逐项复核。
5. 导读与开放问题保持原有网址。检查 Google Search Console 中的站点地图。定期按 DOI 和题名检查 OpenAlex、Semantic Scholar 与 Google Scholar，把合集和每篇文章分开记录。

## 日常改动

- 修改标题、摘要、例子时，只改 [papers.json](papers.json) 中的相应条目，核对两种语言与原文。保留已有网址。
- 新增独立预印本时，照着 `shifts` 添加条目。另取网址简称，填好两种语言的简称、标题、摘要和算例。`article` 对应 `paper/` 下的文件夹名，其中放同名的 `-en.pdf` 和 `-zh.pdf` 以及现行格式的 `CITATION.bib`。`guide` 指向正式标签中两种语言文档目录下相同的相对路径。核对作者顺序和 DOI。首页、论文页、引用和站点地图一起生成。
- 导航、首页与札记在[模板](templates/)中，样式见 [site.css](site.css)，交互逻辑见 [count.js](count.js)。改动公式后检查三阶、四阶的完整方程和删去对角、非对角一格的结果。
- 具有独立 DOI 的论文使用自己的引文。

在仓库根目录用 Python 3.11 或更新版本执行以下命令。

```sh
python -m pip install -r website/requirements.txt
python -B website/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory build/pages
```

打开[本地预览](http://127.0.0.1:8000/)检查两种语言。离线构建时可给第二条命令加上 `--pdf-dir 正式发布附件目录`。生成目录会被整体替换，切勿编辑或提交。

## 切换到新的正式版

等 GitHub 发布完成、Zenodo 版本 DOI 验证通过且 `CITATION.cff` 两处 DOI 已同步，再执行以下命令。附件目录需包含发布的对偶札记和随附的 PDF 和 `SHA256SUMS.txt`。

```sh
python -B website/pin.py 正式发布附件目录
python -B website/build.py --pdf-dir 正式发布附件目录
```

核对 [edition.json](edition.json)、摘要、算例、简报及标签链接后，一起提交。日常修改研究稿不会提前更换主页上的核心论文。

## 上线和收录

推送相关改动到主分支后，[部署流程](../.github/workflows/pages.yml)自动运行。也可以在 GitHub Actions 手动启动。按提交号确认部署成功，再用同一提交构建并执行 `python -B website/check_live.py`，逐份比对公网文件、下载类型和索引限制。缓存尚未更新时稍后重试。回退时用新提交撤销对应的网站改动。

在 [Search Console](https://search.google.com/search-console/) 选择与英文主页完全相同的网址前缀。用 HTML 标记验证时，只把公开验证标签的 content 值保存在 `website/google-verification.txt`，验证完成后保留。不要放账号凭据。提交[站点地图](https://yemaodiaoling-max.github.io/product-coincidence/sitemap.xml)，再检查英文首页和各篇论文的网址。按 [Google 学术收录规范](https://scholar.google.com/intl/en/scholar/inclusion.html)保留独立网页、完整摘要、引文标签和同目录 PDF。上线检查无法证明已被收录。

更新分支关联论文时，运行 python -B paper/check_strata.py。同步更新 ZIP 内的两个 Python 文件、TeX 和 BibTeX。构建会校对这些文件、两个 PDF 与存档清单。

## 研究札记的维护

主页按主干论文、外部问题和证明进展排序。外部问题的双语标题、摘要和复算入口集中在 [notes.json](notes.json)。更新结论时同步检查 [页面与示例](templates/note.html)、[交互计算](notes.js)、同名中英文正文及对应检查。构建程序核对两种正文和复算文件是否存在。工作稿链接指向主分支，归档论文保持固定版本。单独修改正文无需重新生成网站，修改网页摘要时必须同步更新元数据。

更新张量积嵌入论文时，先运行 python -B paper/check_embeddings.py 和 python paper/build_embeddings.py，再将两份脚本、TeX、BibTeX 和许可证收入源码包。核对导读页码与三个文件的 SHA-256。

跨阶几何页由 templates/lifting.html 与 lifting.js 生成。两种语言在同一模板中维护。五份工作稿在 docs/notes 与 docs-zh/notes 下成对更新，运行 python -B -m checks chord_geometry 复算。正式归档前以提交版本引用。
