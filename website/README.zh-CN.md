# 学术主页维护

[英文主页](https://yemaodiaoling-max.github.io/product-coincidence/) · [中文主页](https://yemaodiaoling-max.github.io/product-coincidence/zh/) · [项目发布流程](../RELEASING.md)

首页固定为英文。切换语言后进入同一篇文章的中文页，所有中文页都在 `zh/` 下。无需根据浏览器语言跳转。关掉脚本也能阅读摘要、下载全文和切换语言。

## 保持三处一致

- 当前合集从根目录 CITATION.cff 自动读取，两处引文须一致。分类与对偶札记使用 edition.json 锁定的历史版本。仅更新合集时无需重新锁定四份旧 PDF。
- 独立二次坐标论文先预留版本 DOI，再一起更新 paper/coordinates.bib、源稿、导读与两份 PDF。将两份全文上传至同一 Zenodo 记录并关联所属合集。逐份比对存档原件后，把核验过的版本、日期、DOI 和 PDF 的 SHA-256 写入 archive.json。构建离线核对上次确认的存档，不能仅为通过检查重填哈希。
- 编辑 [problems.json](problems.json) 即可同时维护两种语言的目录与详情。保留问题编号对应的链接标识。每次发布复查问题状态、章节与阅读路线。
- 部署后检查 DOI 落地页、引文、两种语言的全文与站点地图。工作流不会自行发布 Zenodo 或签发 DOI。

换版时将根目录三份 README、CITING.md 和引文文件一起提交。构建程序逐项检查合集 DOI、单篇存档链接、论文 DOI 和 BibTeX 路径，也检查导读页的论文与问题目录是否指向对应语种。校验失败会停止部署。

## 日常改动

- 修改标题、摘要、例子时，只改 [papers.json](papers.json) 中的相应条目，核对两种语言与原文。保留已有网址。
- 新增独立预印本时，照着 `shifts` 添加条目。另取网址简称，填好两种语言的简称、标题、摘要和算例。`article` 对应 `paper/` 下的文件夹名，其中放同名的 `-en.pdf` 和 `-zh.pdf` 以及现行格式的 `CITATION.bib`。`guide` 指向正式标签中两种语言文档目录下相同的相对路径。核对作者顺序和 DOI。首页、论文页、引用和站点地图一起生成。
- 导航、首页与札记在[模板](templates/)中，样式见 [site.css](site.css)，交互逻辑见 [count.js](count.js)。改动公式后检查三阶、四阶的完整方程和删去对角、非对角一格的结果。
- 核心分类论文随工作稿引用。具有独立 DOI 的论文使用自己的引文。

在仓库根目录用 Python 3.11 或更新版本执行以下命令。

```sh
python -m pip install -r website/requirements.txt
python -B website/build.py
python -m http.server 8000 --bind 127.0.0.1 --directory build/pages
```

打开[本地预览](http://127.0.0.1:8000/)检查两种语言。离线构建时可给第二条命令加上 `--pdf-dir 正式发布附件目录`。生成目录会被整体替换，切勿编辑或提交。

## 切换到新的正式版

等 GitHub 发布完成、Zenodo 版本 DOI 验证通过且 `CITATION.cff` 两处 DOI 已同步，再执行以下命令。附件目录需包含发布的四份 PDF 和 `SHA256SUMS.txt`。

```sh
python -B website/pin.py 正式发布附件目录
python -B website/build.py --pdf-dir 正式发布附件目录
```

核对 [edition.json](edition.json)、摘要、算例、简报及标签链接后，一起提交。日常修改研究稿不会提前更换主页上的核心论文。

## 上线和收录

推送相关改动到主分支后，[部署流程](../.github/workflows/pages.yml)自动运行。也可以在 GitHub Actions 手动启动。按提交号确认部署成功，再用同一提交构建并执行 `python -B website/check_live.py`，逐份比对公网文件、下载类型和索引限制。缓存尚未更新时稍后重试。回退时用新提交撤销对应的网站改动。

在 [Search Console](https://search.google.com/search-console/) 选择与英文主页完全相同的网址前缀。用 HTML 标记验证时，只把公开验证标签的 content 值保存在 `website/google-verification.txt`，验证完成后保留。不要放账号凭据。提交[站点地图](https://yemaodiaoling-max.github.io/product-coincidence/sitemap.xml)，再检查英文首页和各篇论文的网址。按 [Google 学术收录规范](https://scholar.google.com/intl/en/scholar/inclusion.html)保留独立网页、完整摘要、引文标签和同目录 PDF。上线检查无法证明已被收录。
