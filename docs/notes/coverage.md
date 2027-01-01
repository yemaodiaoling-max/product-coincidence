# Which orders does the induction table reach?

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/coverage.md)

The [coordinate paper](../../paper/coordinates.md) gives a chart with one square root. To show a root is necessary one must rule out **every** rational parametrization of the relevant kind. A quadratic equation in one chart alone cannot do that.

One possible approach uses the projective directions of nonzero rows and columns. Write $C_n$ for the proposed assertion that $W_n$ is integral and normal with canonical singularities over the complex numbers, where

$$
W_n=\{a_i^t(I-e_je_i^t)b_j=0\ (1\le i,j\le n)\}\subset(\mathbf P^{n-1})^{2n}.
$$

Why seek this property? For a complete intersection, each factor contributes degree $n$ across the equations. This cancels its canonical degree $-n$ by adjunction. Canonical singularities would allow the resulting top form to survive on a resolution. The difficult input is control of singularities.

## Conditional arithmetic only

Suppose the seeds $C_4,C_5$ are granted and the following tests each suffice for $C_{n-1}\Rightarrow C_n$ when $n\ge6$. Define $H(k)$ to mean that at least one of $7,11,13$ divides $k$. Each row adds to the preceding union. The last column counts residue classes in a period of $30030$.

| Step | Condition | Cumulative |
|---|---|---:|
| Base | $n\bmod3\ne2$ or $n\bmod5\in\{0,3,4\}$ or $n\bmod7\in\{0,3,4,5\}$ or $n\bmod11=4$ | 28470 |
| One | $H(n-1)$ | 29166 |
| Two | $n\equiv5\bmod6,\ H(n-2)$ | 29422 |
| Three | $n\equiv2\bmod6,\ H(n-3)$ | 29502 |
| Seven | $n\equiv2\bmod6,\ 11\mid n-7,\ 7\nmid n-7$ | 29546 |

The first gap after row three is $62$. The last rule applies because $62=7+5\cdot11$. It adds 44 classes beyond the preceding four rows. The table then covers every step through $85$ and misses $86$. It leaves 484 classes per period. A covered step beyond a gap still needs its predecessor.

[Run the table](../../checks/transition_table.py). This check proves the arithmetic just stated. [Order seven](seven.md) treats a specific local rank obstruction and [cyclic elimination](circulant.md) reduces a coefficient calculation. Neither supplies the full specialization, transfer and singularity arguments. **This page makes no unconditional lower-bound claim through order 85.**
