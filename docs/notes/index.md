# Research map for ordinary–Hadamard coincidence

[Manuscript guide](../README.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/index.md)

## 1. Main results

The equation $AB=A\circ B$ gives a linear kernel for each column once the other factor is fixed. Vary both factors and the kernels change dimension. Five papers connect fixed-order geometry with embeddings and chord lifts.

1. [Classification](../../paper/classification.md) counts the irreducible components of the whole solution set.
2. [Strata](../../paper/strata.md) locates a given solution among those components.
3. [Coordinates](../../paper/coordinates.md) constructs a chart and identifies the two completions interchanged by a square root.

4. [Tensor embeddings](../../paper/embeddings.md) follow a solution and its component into larger orders.
5. [Active lifts](../../paper/lifts.md) determine the least extension degree and monodromy on a dominant family of chords.

### Geometry across orders · Working notes

Start with [lifting a line](lifting.md). Two solutions can fail to coincide anywhere between them. The rank of their difference defect gives the exact cost of an ordinary lift. Requiring all rows and columns to participate leads to a second test.

| Read next | Role |
|---|---|
| [Two order-four lines](chord-chart.md) | Construct both lines from the same chart. Only one lifts actively to order five. |
| [The exact rank interval](border-ranks.md) | Classify all ranks reachable from a fixed corner and construct active lifts. |
| [Adjacency of components](chord-graph.md) | Separates boundary paths from paths of active pairs. |
| [The six-sheeted cover](scale-cover.md) | Explains why pointwise lifts may resist rational selection. |

[Verification and scope](../reproducing.md) · [Code](../../checks/chord_geometry.py). These notes belong to the current branch. The archived papers above have their own fixed citations.

[Local geometry](terminal.md) · In every order from four on, one branch can have a large tangent space even at an invertible pair with no zero entries.

## 2. External problems

The following working notes can be read independently. Each uses a different part of the project.

| Problem | Takeaway | Role of the equation |
|---|---|---|
| [Passive network diagnostics](ports.md) | Sharp error threshold and all critical pairs | The same intermediate index constrains both experiments. |
| [Fourier device identification](fourier.md) | Exactly five settings for the two 25-port models | A scaled coincidence condition separates the models. A query graph proves optimality. |
| [Reversible dynamics](rectangles.md) | Two consecutive observations detect all distinctions visible over time | Matrix completion supplies a four-dimensional pencil. The observation rule works for any two such exchanges. |

**Fourier extensions** · [Sharp error radius](precision.md) · [Input and detector budgets](resources.md) · [Coherent matching in arbitrary dimension](matching.md)

## 3. Steps inside the proofs

Start with [the induction table](coverage.md) for its hypotheses and first gap. The [order-seven classification](seven.md) turns a rank search into four small exact tests. [Cyclic elimination](circulant.md) removes two summation directions before counting orbits. Each check has a narrower scope than the all-orders question.

These notes are AI-assisted working material, outside the archived editions. Cite a commit for a specific version. [Sources](../bibliography.md) · [Provenance](../provenance.md).
