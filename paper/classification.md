# Irreducible components of ordinary–Hadamard product coincidence under deletion of equations

[English PDF](classification-en.pdf) · [中文 PDF](classification-zh.pdf) · [BibTeX](classification.bib) · [Preprint DOI 10.5281/zenodo.25817716](https://doi.org/10.5281/zenodo.25817716) · [Reading guide](https://yemaodiaoling-max.github.io/product-coincidence/classification/)

**yemaodiaoling-max** · Preprint v1.0.0 · 29 December 2026

For two complex square matrices of order at least three, keep every variable and delete any subset of the equations equating the matrix product with a weighted entrywise product. Diagonal weights are one and all other weights are nonzero. Theorem A gives the dimension, reducedness and irreducible components. Theorem B describes the map on components after further deletions. Without deletions the count is 21 in order three and $2^{n+1}-1$ in orders $n\ge4$.

The standalone edition preserves the proofs and figures of the [v1.3.0 collection](https://doi.org/10.5281/zenodo.25747940) and changes the citation line and running footers. Cite this article by its own DOI and theorem number. The collection retains its own DOI.

## Reproduce the article

Extract [the source archive](classification-source-1.0.0.zip) from this directory or the article record. Run XeLaTeX twice on core-en.tex and core-zh.tex in its core directory, with shell escape disabled. Figures are included. Python with NumPy can run test_rectangles.py, test_maps.py and the audit function in check_masks.py from that directory. Keep the sibling data directory in place for test_maps.py. The tagged [original files](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.3.0/paper) also remain available.

中文全文与英文版使用相同的定理编号。引用分类请注明定理 A，引用继续删格后的分支映射请注明定理 B。[中文导读](https://yemaodiaoling-max.github.io/product-coincidence/zh/classification/)

AI-assisted mathematics, writing, translation and checks. No independent peer review. Text and figures CC BY 4.0, code MIT, data/deletion-3.csv CC0 1.0.
