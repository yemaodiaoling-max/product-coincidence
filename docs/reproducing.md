# Reproducing the computations

**Geometry across orders.** Run `python -B -m checks chord_geometry` from the repository root. [Source](../checks/chord_geometry.py) · [Lift formulas](../checks/lifts/chord_lifts.py) · [Scale witnesses](../checks/lifts/verify_scale_cover.py). Tests cover both order-four lines, the chart at orders 4 through 9, every defect rank at orders 2 through 7, primitive borders and two limiting cubics modulo 17. They do not certify the complex deformation, irreducibility after smoothing or pure-component adjacency.

## Working notes

The [research map](notes/index.md) links the exact port examples, pencil, four modes, cyclic elimination and arithmetic coverage. Two supplemental cyclic checks retain cross-checks from the earlier frequency split. The last line simulates intensities only.

```sh
python -B -m checks port_threshold rectangle_pencil four_modes cyclic_scalar transition_table
python -B -m checks cyclic_modes cyclic_zero
python -B -m checks five_settings phase_ports
```

## Dual determinants and search

For [these proofs](dual/index.md), use the following commands from the repository root with the normal requirements installed. Run without disabling assertions. The last command in the first block checks the larger order-41 example separately and may take several minutes.

```sh
python -B checks/dual/blocks.py
python -B checks/dual/corank.py
python -B checks/dual/doubling.py
python -B checks/dual/join.py
python -B checks/dual/quadratic.py
python -B checks/dual/self_pair.py
python -B checks/dual/qmap.py
python -B checks/dual/qmap7.py
python -B -c "import sys; sys.path.insert(0, 'checks/dual'); from quadratic import check; check(20,1)"
```

The first five check compressions, small examples, and multiplicity witnesses. The last three address polar pairs and the projective base and fiber tests. To search both languages or build the offline HTML, use the [search script](../tools/find.py). The offline text index requires no server. Its links open the corresponding version of the source on GitHub.

```sh
python tools/find.py "corank"
python tools/find.py --html find-1.3.0.html
```

[Home](../README.md) · [Research Guide](README.md) · [Data Dictionary](../data/README.md) · [中文对照](../docs-zh/reproducing.md)

[D122](core/coupled-shifts.md) has [six separate checks](../paper/coupled-shifts/README.md) covering the symbolic path, coordinate readings, finite fields and discriminants. That page gives commands and scope.

## Installation and Execution

Run the following commands from the repository root. A separate Python 3.11+ environment is recommended. Installation requires access to a package source. Verification itself only reads local files. Do not enable `-O` or `PYTHONOPTIMIZE`, since the scripts use assertions to check the results.

```sh
python -m pip install -r requirements.txt
python tools/check_docs.py
python -m checks
python -m checks --list
python -m checks --all
```

The quick suite runs `coefficients`, `cycles`, `hidden_singularity`, `solutions`, and `inversion` in that order. The full suite regenerates the nine-solution certificate and compares it with the committed JSON file. It also checks every interval in the perturbation tolerance table. Use `python -m checks -v cycles hidden_singularity` to view the output of these two checks. Alternatively, run `python -m checks.hidden_singularity` directly.

## Evidence by Problem

| Topic | Module names (passed to `python -m checks`) | What is verified |
|---|---|---|
| Coefficients and global geometry | `coefficients` | Symbolic identities in order three, codimension arithmetic over a finite range, generated change-of-basis samples, and rejection of counterexamples |
| Direction spaces | `cycles`, `hidden_singularity` | Chern class integrals and finite-field counts for smooth cycles, and rational certificates for the 204 simple cycles in order four |
| Local geometry | `geometry_examples`, `ruled_surface`, `tangents`, `local_counts` | Families of lines, explicit labels, tangent formulas, and counts in finite classifications |
| Small orders | `order_three`, `solutions` | Counts over small finite fields and examples of completion in orders two and three. In order three, enumeration is restricted to the fields with 3 and 5 elements |
| Algebra | `subalgebras`, `rank_dimension`, `partners`, `products` | Counts of partitions and atoms, and tests of squares, multiplication, and the rank–dimension relation over finite fields |
| Rigidity | `rank_spectrum`, `reconstruction`, `defect`, `chains` | Rank constructions, reconstruction from relations, defect thresholds, and examples of complex chains and group convolution |
| Completion | `derangements`, `four_real`, `five_real` | Two approaches to elimination in order four, and exact verification in order five using the supplied approximate centers |
| Probability | `positive`, `positive_count`, `uniform`, `inversion` | Numerical regression tests, counts of positive solutions, and identities for five-sided inversion |
| Interference alignment | `alignment`, `stability` | Checks of the reference data for complex solutions, real solutions, pairwise separation, and perturbation radii |

Run `python coincidence/branches.py` separately for an additional check of the component labels. The command `python -m coincidence.rank_pairs 5 2 5 --digits 35` generates an approximate example with the specified ranks. This command is not included in the pass-rate statistics.

## Algorithms and Conventions

| Entry point | Inputs, outputs, and limitations |
|---|---|
| [kernels / diagonals / recover / mixed](../coincidence/core.py) | Kernel computation for a fixed left factor, two-sided diagonal completion, recovery from known columns, and mixed completion. Inputs are exact numbers. Indices start at zero |
| [branch_info](../coincidence/branches.py) | All weights equal to one, $n\ge4$, and an exact matrix pair. The function returns complex algebraic irreducible components. Labels start at one |
| [recognize / gauge_equal](../coincidence/recognition.py) | Each cell contains an exact matrix, and the matching of singular cells has already been placed on the diagonal. Rejection means that the array has failed the recognition test for this family. It does not imply that the solution set of the coefficient array is necessarily reducible |
| [complete](../coincidence/completion.py) | The direction problem with two rows and two columns missing. Positions are selected using zero-based indices. Special inputs may be degenerate |
| [generate](../coincidence/rank_pairs.py) | High-precision floating-point construction. For the proof of existence for the prescribed ranks, see [D031](algebra/rank-pairs.md) |

The four values returned by coefficient recognition can be checked directly against the original matrices.

```python
from sympy import eye
from coincidence import recognize

n = 4
E = eye(n)
H = [[E - E[:,j]*E[:,i].T for j in range(n)] for i in range(n)]
L, F, G, C = recognize(H)
for i in range(n):
    for j in range(n):
        assert F[i]*H[i][j]*G[j] == C[i,j]*(E - L[i,j]*E[:,j]*E[:,i].T)
```

## Scope of Verification

The initial local verification environment used Python 3.14.7, SymPy 1.14.0, NumPy 2.5.4, and mpmath 1.3.0. Retaining the module names and reference inputs allows each check to be repeated individually. CI is also configured for Linux / Python 3.13. Proofs of independence, arguments establishing exhaustiveness, and determinations of geometric genericity still depend on the manuscript. Passing every assertion over a finite range does not mean that the general theorem has been formalized.

### Local geometry and Fourier bounds

```sh
python -B -m checks terminal_blocks fourier_bounds
```

[Terminal blocks](notes/terminal.md) checks 28 ordered splits in orders 4–10 by exact arithmetic and samples scalar identities in higher orders. [Fourier bounds](notes/precision.md) checks finite couplings and numerical distances. Neither test replaces the general proof.
