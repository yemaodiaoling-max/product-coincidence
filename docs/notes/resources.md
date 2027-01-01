# How many inputs and detectors distinguish Fourier devices?

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/resources.md)

Use the [two-device model](precision.md) with an odd prime $p$, order $n=p^2$, fixed unknown permutations and phases, exact intensities and deterministic worst-case decisions. Vary one resource at a time.

## 1. A fixed subset of outputs

With at most $p$ two-input settings the minimum number of fixed detectors is $2p+1$. Read absolute probabilities on a prescribed subset. Total intensity is known. A short orbit takes at most $p$ values. Each value on a full orbit occurs at most twice. In the [star test](fourier.md) at least one cyclic orbit is full, so any $2p+1$ detectors suffice.

For the converse put all selected detectors in two layers $r=\pm1$, each of size $p$, with index $q$ within a layer. Use rows $r+pq$ and $(rq,r)$ respectively. Complete the permutations arbitrarily. During the first $p-1$ queries use the [interval adversary](precision.md). All previous differences see only $r$. If the components still fit after the last query, the same construction finishes. Otherwise the last edge joins two trees. Translate their internal coordinates modulo $p$ to put both endpoints at zero and give the trees labels zero and one. The new differences are $1$ and $(1,0)$. Free relative phases between trees absorb the input phases and give the two cosine terms

$$
\cos(2\pi q/p+2\pi r/p^2),\qquad \cos(2\pi rq/p+2\pi/p^2).
$$

They agree pointwise in both layers, including for unbalanced weights. The unobserved total is determined by normalization.

For balanced inputs sort the $2p+1$ probabilities and take the smallest gap two ranks apart. It vanishes on a short orbit by the pigeonhole principle. Any three folded angles on a full orbit span at least $2\pi/n$, since each of two shorter unfolded arcs contains at most one grid point. The smallest possible cosine drop over this span occurs at an endpoint of $[0,\pi]$. Thus the gap is at least $2\sin^2(\pi/n)/n$. Sorting does not enlarge the maximum error, so a per-entry error below $\sin^2(\pi/n)/(2n)$ suffices with a halfway threshold. Sharpness here is open.

## 2. More coherent inputs per setting

Restore all outputs. With at most $s\ge2$ coherent inputs the exact setting count is

$$
Q(p,s)=\left\lceil p/(s-1)\right\rceil .
$$

A single input always gives uniform probabilities. For $p=5$ the counts for $s=2,3,4,5,6$ are $5,3,2,2,1$. The last test uses all 25 outputs. Its existence proof allows arbitrary amplitude ratios and exact feasibility decisions.

**Lower bound.** Join each support by a tree with at most $s-1$ edges. With fewer than $p$ edges in total, concatenate the intervals of all components touched by each query before replying. Every component fits in one residue class. The same labelled column ratios reproduce the interference of any weights, so two fixed devices realize the transcript.

**Upper bound.** Partition $p$ partners of a fixed reference into batches of at most $s-1$. Include the reference first in every batch. For a batch of length $m$ including the reference, normalize the amplitudes $1,\epsilon,\ldots,\epsilon^{m-1}$. At least one cyclic batch leaves the residue class of its reference. We prove that for sufficiently small positive $\epsilon$ depending only on $p$, such a batch is incompatible with every vector device.

### Compare the leading characters

Suppose failures persist along $\epsilon\downarrow0$. Pass to a subsequence with fixed discrete labels, permutations and length, and convergent phases on both sides. Divide out the first character and phase. After subtracting constants and undoing normalization the two signals have the form

$$
\sum_{0\le i<j<m}\epsilon^{i+j}\operatorname{Re}
\left(e^{i(\phi_j-\phi_i)}\chi_j\overline{\chi_i}\right),\qquad \chi_0=1.
$$

Divide by $\epsilon$ and take limits. The first cosines agree. Multiplicities force the first cyclic pair to lie in one residue class. Each first character partitions the outputs into $p$ fibers of size $p$. Join fibers from opposite sides when they overlap. On a connected component the limiting cosine is constant. At most two roots give a prescribed cosine on either side, and the two vertex counts agree by fiber size. Hence components have sizes $1+1$ or $2+2$, with at least one singleton pair by oddness.

### Remove lower orders before taking limits

Let $h$ be the first index leaving the cyclic residue class or the affine line of the first vector pair. Quotient by the sum of the two spaces of functions constant on the respective first fibers. Every term involving only earlier indices vanishes for each finite $\epsilon$, even with varying phases. Divide by $\epsilon^h$ and take limits. Only $(0,h)$ remains. Thus the two new cosines agree after adding constants separately on their own fibers. If only one side leaves, the singleton pair compares a constant with a full short orbit, impossible.

### Exclude simultaneous departures

The vector character runs through the same short orbit on every fiber. On cyclic fiber $r$ the angles are $\alpha+2\pi br/p^2+2\pi j/p$ with $p\nmid b$. By the leading coefficient and roots of the Chebyshev polynomial, extending to repeated roots by continuity,

$$
\prod_{j=0}^{p-1}(z-\cos(\theta+2\pi j/p))
=2^{1-p}(T_p(z)-\cos(p\theta)).
$$

Thus the unshifted multisets are specified by $c_r=\cos(p\alpha+2\pi br/p)$ and a common $w$ on the vector side. Each has mean zero and second moment $1/2$. On a singleton pair means force equal shifts, hence $c_r=w$. On a double pair the first two moments force the same unordered shifts $A,B$. Put $X=T_p(z-A),Y=T_p(z-B)$. Then

$$
(X-c_r)(Y-c_s)=(X-w)(Y-w).
$$

Cancel $XY$ and compare degree $p$ to get $c_r+c_s=2w$. If $c_r\ne w$, the difference $X-Y$ must be a nonzero constant. It is either zero or of degree $p-1$. This forces all $c_r=w$, impossible for the distinct equally spaced angles. Compactness of the phases and finiteness of the discrete choices give a uniform positive range for $\epsilon$.

## 3. Odd abelian groups

For a noncyclic abelian group $G$ of odd order $N$ and exponent $e$, distinguishing $F_G$ from $F_N$ takes exactly $e$ settings with two inputs and full readout. For a ratio character of order $d$, balanced cosine multiplicities are $N/d$ or $2N/d$. Since $N$ is odd, all are divisible by $N/e$ exactly when $d\mid e$. In the cycle only $e$ labels including the reference differ from it by an element killed by $e$. Compare with $e$ partners.

Conversely, with fewer than $e$ edges, each nontrivial component has size at most $e$ and their total size is at most $2(e-1)$. Use the interval replies with modulus $e$. At the end pack whole intervals into bins of capacity $e$, always taking the first bin that fits. The final loads of any two bins sum to more than $e$, since the first item of the later one could not fit in the earlier one. Four bins would exceed $2e$. Both groups contain a cyclic subgroup of size $e$ with at least three cosets. In the invariant factor decomposition of $G$ take the last factor, and in the cycle take step $N/e$. Each restricted output character occurs $N/e$ times, so pair the rows in advance by restriction. Translating the intervals into their assigned cosets preserves old differences. This realizes the same replies on both fixed devices.
