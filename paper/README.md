# Irreducible components of ordinary–Hadamard product coincidence under deletion of equations

[English paper](classification-en.pdf) · [中文对照](classification-zh.pdf) · [Results and prior work](../docs/core/deletions.md) · [中文提要与文献边界](../docs-zh/core/deletions.md) · [Citation](../CITING.md)

[Standalone classification and BibTeX](classification.md) · [Component strata](strata.md) · [Squares and cubes](powers.md) · [Quadratic coordinates](coordinates.md) · [Coupled shifts](coupled-shifts/README.md)

The linked classification PDFs use the independent preprint DOI. The source instructions below reproduce the original collection edition. The standalone source archive is linked from the article guide.

The two PDFs present the same paper. Theorems A and B are on the first page. All proofs, including the higher-order induction, are in the paper. The [English research collection](../docs/README.md) and [Chinese collection](../docs-zh/README.md) give background and further results.

| Question | Where to read |
|---|---|
| When does the projective system control affine components? | §2 gives the transfer theorem, including a reducible case. |
| Why do the weighted matrix coefficients work? | §4 proves the full-space induction. Sections 4.4.2 and 4.7 treat exceptional weights. |
| Why does order three behave differently? | §3 identifies the six orders and proves their exact survival rule. Section 5 counts the fibers of the maps. |

## Source and checks

Use XeLaTeX with the fonts and packages in [layout.tex](layout.tex). Run each command twice inside this directory. The two vector figures are included. Rebuilding them with Python and ReportLab is optional.

~~~sh
xelatex -no-shell-escape -halt-on-error core-en.tex
xelatex -no-shell-escape -halt-on-error core-zh.tex
~~~

From the repository root with Python 3.10 or later and NumPy installed, run the following checks.

~~~sh
python paper/test_rectangles.py
python paper/test_maps.py
python -c "from paper.check_masks import audit; audit()"
~~~

The first compares the six entries of the rectangle table with the original coefficients and evaluates the dependence loci on 2,028 rational inputs. The second checks label composition, surjectivity and every fiber size for 19,683 nested pairs of masks in order three. The third checks 64 supports per mask and exact transverse ranks at six triangular points for each of three weight arrays. To regenerate [the table](../data/deletion-3.csv), including the independent finite-field point counts, run `python paper/check_masks.py`. The count for each field uses the ranks of the three column systems. The file uses bit $3(i-1)+j-1$ for omission of equation $(i,j)$. Component counts in the table come from the theorem. Finite point counts and rank tests do not compute primary decompositions.

## 中文说明

两个 PDF 的章节编号一致，定理 A 给出分类，定理 B 给出分支在继续删格时的去向。第 2 节证明方向空间判据，第 3 节处理三阶，第 4 节给出高阶的完整证明，第 5 节计算每个新分支接收多少旧分支。上面的三个检查分别核对矩形引理、分支映射和三角样点处的秩。表中的分支数由定理计算，有限域点数独立计算。样点与枚举不能替代一般证明。

AI assisted with the mathematics, writing and checks. This is a working paper without independent peer review. See the [license map](../LICENSE) and [review notes](../REVIEW.md).
