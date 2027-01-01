# Distinguishing two Fourier devices with five input settings

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/fourier.md)

**Fourier extensions** · [Sharp error radius](precision.md) · [Input and detector budgets](resources.md) · [Coherent matching in arbitrary dimension](matching.md)

A 25-port device implements either the Fourier transform on a cycle of length 25 or the tensor product of two length-five transforms. A single input always spreads power uniformly. The labels and phases of inputs and outputs may be unknown. How many two-port interference measurements identify the device?

## An exact query count

Let $p$ be an odd prime, $n=p^2$. The promise is one of the two tables below, up to fixed row and column phases and permutations. A setting prepares any coherent input supported on at most two ports and reads the full intensity distribution exactly. The deterministic worst-case minimum, allowing adaptive settings, is **$p$**.

$$
(G,m)=(\mathbf F_p^2,p)\quad\text{or}\quad(\mathbf Z/p^2\mathbf Z,p^2),
\qquad \chi(t)=e^{2\pi it/m},\qquad U_{xk}=p^{-1}\chi(-x^tk).
$$

**Sufficiency.** Compare one label $a$ with $p$ distinct others $b$, using $(e_a+e_b)/\sqrt2$. The readings $nP_i-1$ are cosines of a common unknown phase plus the arguments of a column ratio. In the vector case each of the $p$ roots occurs $p$ times, so every intensity multiplicity is divisible by $p$. On the cycle this also occurs when the labels agree modulo $p$. Only $p-1$ other labels can do so. At least one comparison runs through all $p^2$ roots exactly once. Each cosine then occurs at most twice.

**Necessity.** With at most $p-1$ queries, draw an edge for each pair used. Every connected component has at most $p$ vertices. Maintain distinct consecutive coordinates $t_v$ in each component, starting at zero for each singleton. When an edge joins components, translate one interval to concatenate the two. All previously queried differences survive. For output row $(q,r)$, reply using the column ratio $\exp(-2\pi i r(t_b-t_a)/p)$, which determines the intensity for any input weights.

At the end assign distinct residues $c$ to the at most $p-1$ nonsingleton components. Both tables realize the entire transcript under the following labels. Unused labels extend to permutations. This constructs indistinguishable devices even for an adaptive strategy.

$$
\begin{array}{c|cc}
G & v & \text{row}\\ \hline
\mathbf F_p^2 &(c,t_v)&(q,r)\\
\mathbf Z/p^2\mathbf Z &c+pt_v&r+pq
\end{array}
$$

## A statistic for imperfect data

For the balanced inputs above, sort each distribution in decreasing order starting at zero. Group successive entries into blocks of $p$ and sum the absolute deviations from each block median. Put $\ell=(p-1)/2$.

$$
R(P)=\sum_{k=0}^{p-1}\sum_{s=1}^{\ell}
(P^\downarrow_{kp+\ell-s}-P^\downarrow_{kp+\ell+s}).
$$

Repeated levels give zero. For a full cyclic orbit the minimum over phases is

$$
d_p=\frac{2\cos(\pi/(2p^2))}{p^2\sin(\pi/(2p))}
\sum_{s=1}^{\ell}\sin(s\pi/p^2).
$$

Indeed, set $t=\pi/p^2$. Rotate and reflect the initial angle into $[0,t]$. Interlacing the angles on opposite sides of zero gives the folded sorted angles $\theta_j=(j+1/2)t+(-1)^j\tau$, $|\tau|\le t/2$. At symmetric positions about $j=kp+\ell$ the offsets are equal. The cosine difference is

$$
2\sin(st)\sin((k+1/2)\pi/p+(-1)^{k+\ell+s}\tau).
$$

Upon summing in $k$, the alternating cosine terms cancel by reflection. The sine sum is $1/\sin(\pi/(2p))$ by a geometric series. This leaves the expression for $d_p$ with $\cos\tau$ in the numerator. Endpoints attain the minimum. Sorting contracts the $\ell^1$ distance by pairing in order, and every coefficient has magnitude at most one. Thus the maximum across settings can be compared to $d_p/2$ whenever every distribution has total absolute error strictly below $d_p/2$. For $p=5$ the tolerance is about $0.04832$. This counts settings, with no bound claimed here on the number of particles.

## Why these two devices arose

The query result uses Fourier characters alone. The role of product coincidence is to select a pair of devices with different phase-matching capabilities. Add a second stage $V$ as below, with division by two in the corresponding ring. Orthogonality and completing the square give

$$
Q(k)=\chi(k^tk/2),\quad V_{kz}=Q(k)\chi(-k^tz)/p,\quad
W_{xz}=(UV)_{xz}=g\overline{Q(x+z)}/p,\quad g=p^{-1}\sum_k Q(k).
$$

All three matrices are unitary and flat, so $|g|=1$. For context see [Triplets of Mutually Unbiased Bases, §3](https://arxiv.org/abs/2503.14752). Scalar matching $UV=c(U\circ V)$ requires $|c|=p$. Keep the middle labels fixed and relabel the two outer sets by bijections $i=\alpha(x)$, $j=\beta(z)$. Define

$$
F_{ij}=p(U\circ V)_{ij}/W_{ij}
=\bar g Q(\alpha(x))Q(x+z)\chi(-x^t\beta(z)-\alpha(x)^tz).
$$

Rephasing the middle basis multiplies this by $\bar d_i d_j$. Thus scalar matching is possible exactly for rank one with constant diagonal. For rank one, $d_j=\overline{F_{0j}}$ reduces each row to its diagonal entry. Vanishing of all two-by-two minors is equivalent to the following identity for all increments, with $\Delta_h\alpha(x)=\alpha(x+h)-\alpha(x)$.

$$
h^tl=h^t\Delta_l\beta(z)+\Delta_h\alpha(x)^tl .
$$

Varying one base point at a time shows that each increment is constant. Additivity over these groups gives

$$
\alpha(x)=Ax+b,\quad\beta(z)=Bz+d,\quad B=I-A^t,\quad
L=I-A^{-1}-B^{-1},\quad\delta=A^{-1}b+B^{-1}d.
$$

Here $A,B$ are invertible. Conversely these affine pairs give rank one. The diagonal is $\bar g Q(Lk+\delta)$. Comparing $k,-k,0$ and polarizing shows constancy exactly when $L^tL=0$ and $L^t\delta=0$.

* **Vector case.** Choose $r^2+s^2=-3$ over the field. The sets of squares and of minus three minus squares each have $(p+1)/2$ elements and intersect. For $J=((r,s),(s,-r))$ in row notation, $J^2=-3I$. Take $A=(I+J)/2$, $B=(I-J)/2$. Then $A+B=AB=I$, giving $L=0$.
* **Cycle.** Here $A=a$, $B=1-a$, $L=-(a^2-a+1)/(a(1-a))$. Its square vanishes modulo $p^2$ exactly when the numerator vanishes modulo $p$. Zero translations suffice. For $p\ne3$, $-a$ must be a nontrivial cube root of unity. Thus a match exists exactly for $p=3$ or $p\equiv1\bmod3$.

In dimension 25 only the vector model admits scalar matching. After rank-one rephasing, both models reproduce their own serial position probabilities conditional on a coherent meeting, since $p(U\circ V)$ differs from $W$ by a row phase. Success has probability $1/25$. This requires retaining coherence when projecting onto equal outputs. Destructive position counting cannot test the remaining phase.

[Five-setting simulation](../../checks/five_settings.py) · [Two-quadrature comparison and coherent return](../../checks/phase_ports.py). All data are synthetic.
