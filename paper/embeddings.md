# Linear sections, tensor embeddings and return times for ordinary–Hadamard product coincidence

**yemaodiaoling-max** · Preprint v1.0.0 · 2 January 2027 · [DOI 10.5281/zenodo.25888538](https://zenodo.org/records/25888538) · [BibTeX](embeddings.bib)

[English PDF](embeddings-en.pdf) · [中文 PDF](embeddings-zh.pdf) · [Article page](https://yemaodiaoling-max.github.io/product-coincidence/embeddings/) · [中文导读](https://yemaodiaoling-max.github.io/product-coincidence/zh/embeddings/) · [Source archive](embeddings-source-1.0.0.zip)

The [classification](classification.md) gives the components of $AB=A\circ B$. The [strata paper](strata.md) locates a solution among them. This paper follows solutions across matrix orders under a fixed tensor embedding.

## Three different observations

| Object | Question | Where to read |
|---|---|---|
| Equation | Can the two occurrences of A vary independently in the same target? | §§2–3a, pp. 2–4 |
| Component | Which ambient components contain an entire image? | §§4–6, pp. 5–7 |
| Principal component | At which steps does every point of its image lie in the new principal component? | §§7–8, pp. 8–9 |
| Individual point | How long can it take to enter for the first time? | §§9–16, pp. 10–17 |

Start with the pair on page 9. Changing the second matrix leaves every component incidence unchanged at every step but changes the answer to the extension problem. Changing one integer from 4 to 5 instead changes the schedule from every third step to no positive return.

**Scope.** We work over the complex numbers with global irreducible components. The extension criterion separates preservation of the equations from injectivity on variables. A single arbitrary direction does not force full extension. In input order two there is no comparison of distinct off-diagonal entries in the same row. The order-three example of unbounded first entry in §14 uses entrywise nonzero matrices. The order-four minimum in §11 concerns active factors giving universal entry in one step.

The common product must be nonzero to recover the source equation from the tensor image. The return theorem allows both matrices nonzero even when their product vanishes. Its paired integer construction has nonzero common product.

## Proofs, attribution and checks

The article uses the project classification and simultaneous completion method, classical two-pencil calculations and a [comparison with matricial dimension](https://arxiv.org/abs/2407.15571). The comparison concerns representation size. No claim of computational speedup or priority is made. See page 18 for references and dependencies. This AI-assisted preprint has not undergone independent peer review.

Run `python -B paper/check_embeddings.py` with Python 3.10+ and SymPy. [Exact checks](check_embeddings.py) include the two extension exceptions, the paired factors, 60 support witnesses and examples for first entry. [TeX](embeddings.tex) contains both languages. Run `python paper/build_embeddings.py` with XeLaTeX and the TeX Live fonts to typeset both editions. Text CC BY 4.0, code MIT.
