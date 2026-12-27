# Ordinary–Hadamard product coincidence

[Research draft v1.0.0](https://github.com/yemaodiaoling-max/product-coincidence/releases/tag/v1.0.0) · [中文首页](README.md) · [Research index](docs/README.md) · [Verification](docs/reproducing.md) · [Changes](CHANGELOG.md) · [CI](https://github.com/yemaodiaoling-max/product-coincidence/actions/workflows/checks.yml)

This research draft studies pairs of complex square matrices satisfying $AB=A\circ B$, where $\circ$ denotes entrywise multiplication. Fixing $A$ makes the columns of $B$ independent kernel problems. Allowing both factors to vary leads to a bilinear incidence variety.

The [classification manuscript](docs/core/classification.md) treats $AB=\Lambda\circ A\circ B$ with unit diagonal weights and arbitrary nonzero off-diagonal weights. For $n\ge4$ it gives one full-support direction component and $2^{n+1}-1$ affine irreducible components of dimension $n^2$. At $n=3$ the affine count is 21. The [recognition algorithm](docs/core/recognition.md) produces a change-of-basis certificate for this family.

[Graph deletion](docs/core/graph-deletion.md) and [cycle geometry](docs/core/cycles.md) address more general bilinear systems. A [four-dimensional example](docs/core/hidden-singularity.md) passes every simple-cycle smoothness test and has a singularity in the full system. The exact integer example and the generic-family statement have different scopes.

The detailed proofs are in Chinese. From the repository root, use Python 3.11+ and run

```sh
python -m pip install -r requirements.txt
python -m checks
python -m checks --all
```

The package uses exact arithmetic for branch membership and recognition. The checks include sample computations and numerical diagnostics. They do not constitute a formal verification of the general proofs. This is an AI-assisted research draft without independent peer review or a claim of priority.

## Citation and reuse

Cite the [versioned draft](CITING.md) with the chapter and precise claim. See [CFF](CITATION.cff), [BibTeX](CITATION.bib), the [bibliography](docs/bibliography.md) and [provenance and AI disclosure](docs/provenance.md). Credit prior results directly to their authors.

Original prose and figures are licensed under CC BY 4.0, code under MIT, and project-generated numerical CSV and JSON files in `data/` under CC0 1.0. The [license map](LICENSE) explains the scope, including mixed HTML demos and third-party material.
