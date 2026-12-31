# Squares and cubes determine coincidence of ordinary and Hadamard powers over the reals

[English PDF](powers-en.pdf) · [中文 PDF](powers-zh.pdf) · [Preprint DOI 10.5281/zenodo.25817718](https://doi.org/10.5281/zenodo.25817718) · [BibTeX](powers.bib) · [Source](powers.tex) · [Checks](check_powers.py)

**yemaodiaoling-max** · Preprint v1.0.0 · 31 December 2026

For a real square matrix of any size, testing the square and the cube suffices for equality of all positive ordinary and Hadamard powers. For complex matrices, a family of order $n\ge3$ passes every test through $n-1$ and fails at $n$. The exponent bound over the complex numbers remains between $n$ and $n+1$ for general $n\ge3$.

[Reading guide](https://yemaodiaoling-max.github.io/product-coincidence/powers/) · [中文导读](https://yemaodiaoling-max.github.io/product-coincidence/zh/powers/)

## Relation to prior work

The all-powers structure is prior work. See [Omarjee's problem](https://ilasic.org/wp-content/uploads/IMAGE/image50.pdf#page=44), the [correction and solutions of Herman and Kuzma](https://ilasic.org/wp-content/uploads/IMAGE/image51.pdf#page=38) and [Drnovšek's finite test](https://doi.org/10.1515/spma-2015-0002). The research question here is the length of the test. The proof deduces the weighted two-step structure from just two exponents over the reals. The formal series construction over the complex numbers gives an explicit discrepancy.

This paper develops [our earlier note](https://github.com/yemaodiaoling-max/product-coincidence/blob/v1.3.0/docs/algebra/power-test.md) from the [v1.3.0 collection](https://doi.org/10.5281/zenodo.25747940). Section 3 includes the loop at the intermediate vertex in the induction hypothesis. Section 4 calculates the first discrepancy. No priority claim is made.

## Reproduction

Run each XeLaTeX command twice, then run the Python script without optimization.

~~~sh
xelatex -no-shell-escape -jobname=powers-en powers.tex
xelatex -no-shell-escape -jobname=powers-zh "\def\Chinese{1}\input{powers.tex}"
python check_powers.py
~~~

The checks enumerate 91,780 small real matrices across three fixed alphabets and verify complex power sums via Newton identities in orders 3–80. They do not replace the proofs.

中文论文第 1 节给出两个条件各自不可删的例子，第 2–3 节证明实矩阵判据，第 4 节构造复数反例，第 5 节说明前人工作和适用范围。

AI-assisted mathematics, writing, translation and checks. No independent peer review. Text CC BY 4.0, code MIT.
