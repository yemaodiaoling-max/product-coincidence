# The exact noise threshold for two-input Fourier tests

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/precision.md)

A detector histogram on 25 ports has 25 entries. If the sum of the absolute errors in each histogram is below $0.048319034659\ldots$, five settings suffice for the two devices below. At the exact boundary an adversary can make the two devices look identical throughout the experiment.

## 1. Model and sharp result

Fix an odd prime $p$ and $n=p^2$. The device implements $F_{p^2}$ or $F_p\otimes F_p$, up to fixed, unknown input and output permutations and phases. Each setting excites at most two inputs coherently with arbitrary normalized weights. Read the full probability vector with persistent output labels. The error in each setting is bounded separately in $\ell^1$. Reported vectors must be probability distributions.

For deterministic adaptive strategies using at most $p$ settings, the supremum of tolerable closed-ball radii is

$$
\rho_p=\frac{\cos(\pi/(2p^2))}{p^2\sin(\pi/(2p))}
\sum_{s=1}^{(p-1)/2}\sin(s\pi/p^2).
$$

The earlier [sorting argument](fourier.md) gives success with errors strictly below $\rho_p=d_p/2$. For balanced comparisons, short orbits have zero within-block absolute deviation from the median. A full cyclic orbit has deviation at least $2\rho_p$. The bound is attained at zero phase. We prove failure at equality even when the inputs are chosen adaptively.

## 2. Make all earlier replies identical

Join each queried pair by an edge. In each connected component assign consecutive integer coordinates $t_v$ starting at zero. On merging components translate one interval to concatenate them. Existing internal differences survive. For each output labelled $(q,r)$, reply with the intensity determined by the column ratio

$$
\exp(-2\pi i r(t_b-t_a)/p).
$$

Single inputs are uniform. While every component has at most $p$ vertices, assign distinct residues $c$ to the at most $p$ nonsingleton components. Use input labels $(c,t_v)$ and output rows $(q,r)$ in the vector device. Use inputs $c+pt_v$ and rows $r+pq$ on the cycle. Unused labels complete both permutations. All previous answers are realized at once.

This works for the first $p-1$ settings. The only remaining case is a tree on $p+1$ vertices using the entire budget. Its last edge joins two components. Neither their relative input phase nor the permutations within each row layer $r$ are constrained by the earlier replies.

## 3. Couple the last comparison

Give the two components numbers zero and one. For the final weights $a,b$ put $v=2|ab|$. The ideal probabilities have the form $(1+v\cos\theta)/n$. Translate the two component phases on the cycle so that the full orbit starts at zero. In descending cosine order the integer angle labels can be taken as

$$
h_0,h_1,\ldots=0,-1,1,-2,2,\ldots,\qquad
h_{2j}=j,\quad h_{2j+1}=-j-1.
$$

Write $\Delta$ for the cyclic input difference, a unit modulo $n$. Output row $s$ has $\Delta s=h_j\bmod n$ up to a common sign. Its historical layer is $r=s\bmod p$. Two facts allow us to match the last distribution without changing the first ones.

1. Each block of indices $kp,\ldots,kp+p-1$ contains every residue once. With $\ell=(p-1)/2$, even blocks reduce to $0,-1,1,\ldots,-\ell,\ell$. Odd blocks alternate the negatives $-\ell-1,\ldots,-p$ with the positives $\ell+1,\ldots,p-1$. Thus each block uses every layer once.
2. The median angles have the form $(k+1/2)\pi/p+(-1)^k\tau'$ with $|\tau'|=\pi/(2p^2)$ by folding the ordered circle, as in [the statistic proof](fourier.md). Negate the odd-indexed angles. The cosines are unchanged and the angles now form a rotation of the regular $p$-gon.

The vector device traverses all $p$ phases in each layer because the last edge crosses components. Choose the component phase difference to realize that rotation. Within each layer permute rows to send each cyclic value to its block median. Thus the distance is exactly $2v\rho_p\le2\rho_p$. The midpoint is a legal common reply. Fix both devices at the end and replay the strategy. Determinism guarantees precisely the same queries. This proves the claim for fixed hardware.

## 4. What one randomized setting can do

With exact probabilities and a worst-case device fixed before the random seed, the minimum possible maximum error probability in one setting is $1/(p+2)$. Pick a uniformly random pair and use balanced weights. Report the cycle for a full orbit, and with probability $x$ for a short one. Errors are $x$ and $(1-x)/(p+1)$, equal at $x=1/(p+2)$.

Conversely average over independent uniform row and column permutations and uniform column phases. For any pair the cycle gives a short orbit with probability $1/(p+1)$. Conditional on this event the entire labelled distribution has the same law as on the vector device, for any weights. A single input is identical on both. Thus if the average vector error is $x$, the average cyclic error is at least $(1-x)/(p+1)$, even after averaging over the strategy. A worst-case device does at least this badly on one side.

[Checks of the coupling](../../checks/fourier_bounds.py) · [Changing the input and detector budgets](resources.md) · [Experimental assumptions](matching.md).
