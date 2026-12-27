# Interference alignment and monodromy for fixed channels

[Contents](../README.md) · D107 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/alignment.md)

## 1 The Actual Communication Equations Require the Desired Signals to Survive

There are $n$ transmitter–receiver pairs, with $n$ complex coordinates at each endpoint and one data stream per user. Let $b_j$ be the transmit direction and $a_i=u_i^*$ the receive combining row vector. We take the row vector itself as an algebraic variable. Fix the cross channels
$$
H_{ij}=I-e_je_i^T,\quad i\ne j.
$$
Each matrix is an invertible rank-one perturbation of the identity, with inverse $I+e_je_i^T$. Let the direct channels be arbitrary prescribed nonzero matrices $D_i$. The ideal signal after combining is
$$
a_i D_i b_i s_i+\sum_{ij\in E}a_i H_{ij}b_j s_j.
$$
The set $E$ contains only the cross-interference links that are present. We require all interference coefficients to vanish and every desired-signal coefficient to be nonzero. Links not listed in $E$ are either absent from this model or eliminated by other mechanisms. Algebraically, this gives precisely the direction solution space obtained by deleting cells and then removing a collection of closed subsets. Using the original diagonal equations directly to null the desired signals would invalidate the model.

**Theorem C.** Let $G\subseteq K_{n,n}\setminus\{ii\}$, and let $Y_G$ be as in the [cell deletion theorem](../core/directions.md). Fix the channels as above and independently prescribe a general linear subspace of dimension $(c_v+1)$ at each endpoint, where $0\le c_v\le n-1$. A valid solution in complex directions exists if and only if
$$
\boxed{\ \sum_{v\in S}c_v\ge e(S)\quad\text{for every vertex set }S.\ }
$$
Here $e(S)$ is the number of internal edges. When the problem is feasible, the general valid solution set has dimension $\sum c_v-|E|$. If equality holds for the full vertex set, then all complex solutions are valid and distinct, and their number is the number of orientations with indegrees exactly $c_v$.

**Proof.** Any solution on a subset of the vertices extends to a solution on the entire graph one vertex at a time, since at most $N=n-1$ known linear constraints arise at each step. Thus the projection onto $S$ is precisely the solution set of the corresponding induced graph, of dimension $N|S|-e(S)$. In particular, the projection onto any row–column pair with the same index is surjective, since there is no edge between them. By irreducibility, for any fixed choice of nonzero direct-channel matrices, all direct responses are simultaneously nonzero on a common dense open subset.

Impose $d_v=N-c_v$ general hyperplane conditions at each endpoint. If an inequality fails, the corresponding projection has insufficient dimension, and the general section is empty. If all the inequalities hold, use Hall's theorem with capacities to select one endpoint of each edge so that the resulting indegrees satisfy $c'_v\le c_v$. Specifically, make $c_v$ copies of each vertex and assign a distinct copy to each edge. For any set of edges, its set of endpoints is precisely the set $S$ to be checked. Make $c_v-c'_v$ additional cuts at each vertex. By the intersection number formula in [106](recovery.md), we obtain at least one point. A general zero-dimensional section avoids any prescribed proper closed subset, including the singular locus and the locus where a direct gain vanishes. Removing the additional conditions preserves feasibility. The upper bound from the incidence dimension agrees with the lower bound from the number of equations, giving the dimension formula. $\square$

In the critical case, if general real subspaces yield an odd number of complex solutions, at least one valid real solution exists. Even if the real subspaces are specialized, compactness still guarantees a real solution that cancels interference, although it may fail to preserve the desired signals.

## 2 A Stronger Form of the Same Geometric Result for Arbitrary Topologies

**Theorem D.** For any graph in the [cell deletion theorem](../core/directions.md), including the graph of the full system of equations, suppose that $\sum c_v=|E|$ and
$$
\sum_{v\in S}c_v>e(S)\qquad(\varnothing\ne S\subsetneq V).
$$
If there are additional conditions, the resulting $D$ general direction solutions are pairwise distinct at **each individual endpoint**. Designate any one of the additional conditions, fix the others at general values, and vary only the designated complex hyperplane. The monodromy group of the solutions is $S_D$. Thus continuous continuation along closed parameter paths avoiding the bad values realizes every permutation. There is no guarantee that real parameter loops can do the same.

**Proof.** Hall's theorem gives an orientation. Every nonempty proper subset has an incoming edge, so the orientation is strongly connected. Let $O=\{v:d_v>0\}$ be the set of vertices that we call readout endpoints. Write $p(S)=\dim\pi_S(Y_G)$.

Step 1. We prove
$$
p(S)>d(S)\quad(\varnothing\ne S\subsetneq O),\qquad
\pi_O\text{ is generically one-to-one}.\tag{1}
$$
Choose $w\in O\setminus S$ and follow a directed path until it first reaches $S$ at a vertex $v$. Reverse the entire path. The only changes in indegree are an increase of one at $w$ and a decrease of one at $v$, both of which are admissible. Thus we can increase the budget for cuts within $S$ by one while retaining a positive intersection number, which gives the strict inequality. This step avoids the risk of exceeding the capacities of some vertices when all crossing edges are redirected outward.

Every nonreadout endpoint has indegree $N$ and outdegree at most one. A directed cycle among these endpoints would have no outgoing edge, a contradiction. We may therefore restore them one at a time in topological order. At each step, $N$ in-neighbors are already present, and (L) guarantees uniqueness. This gives a rational inverse. In the endpoint cases of uniform slicing of the full graph, one cannot indiscriminately impose the strict projection inequality on every vertex subset, since the readouts may be concentrated on one side.

Step 2. Remove the bad loci where fiber dimensions jump for all projections under consideration. Choose a common dense smooth open subset $U$ of $Y_G$ on which $\pi_O$ is also injective. Set $m=\dim Y_G$. For two distinct points of $U$, let $S$ be the set of readout endpoints at which their directions coincide. The locus of such pairs has dimension at most $2m-p(S)$. Fix a collection $b$ of numbers of cuts, and let $P_b$ be the hyperplane parameter space. Requiring a hyperplane to contain two distinct points imposes two conditions, whereas requiring it to contain a single point imposes one. Hence the two-point incidence locus has dimension at most
$$
\dim P_b+2(m-|b|)-p(S)+b(S).\tag{2}
$$
For the full budget $b=d$, every nonempty $S$ is excluded, so the direction at each readout endpoint distinguishes all candidates. To examine a nonreadout endpoint $v$, apply $p(\{v\})>0$ to all pairs that agree at $v$ and differ at every readout endpoint. Any further coincidences at nonreadout endpoints leave the count of conditions on the readout hyperplanes unchanged. This again gives a strict drop in dimension. The projection is nonconstant, as can be seen from deformations near a full-rank point of the full graph. Alternatively, prescribe any one row, take the remaining rows to be coordinate rows, and solve for a nonzero vector in each column separately. The argument on the other side is symmetric. In general, all points of the finite section lie in $U$.

Step 3. Remove the last cut at $f$ and set $b=d-\mathbf1_f$. The one-point incidence variety is a fiber product of projective space bundles over $Y_G$. It is irreducible and dominates $P_b$, with general fiber a curve. By (1) and (2), both the strata of distinct pairs with nonempty $S$ and the diagonal stratum have dimension at most $\dim P_b+1$. The stratum with empty $S$, when nonempty, is a fiber product of projective space bundles over an irreducible open base. Thus the two-point incidence variety has at most one irreducible component dominating the base and of relative dimension two. If the geometric generic curve had several irreducible components, pairs on the same component and pairs on distinct components would give two nonempty collections of top-dimensional irreducible components, neither containing the other and each stable under the Galois action, a contradiction. Restriction to $U$ loses no irreducible component of the generic curve, since the one-point incidence locus over the bad set has dimension at most $\dim P_b$. By [spreading out geometric irreducibility](https://stacks.math.columbia.edu/tag/0559), the general curve is irreducible.

If $f\in S$, then $b(S)=d(S)-1$, and the bound in (2) drops to $\dim P_b$. Thus on the general curve there are at most finitely many pairs of distinct points with the same image under projection onto $f$. The projection is nonconstant and birational. The image curve has degree $D$. Work in its linear span, where every hyperplane is the restriction of an ambient hyperplane. By [Kadets, Proposition 1.1](https://arxiv.org/abs/1809.07293), the monodromy group of hyperplane sections of an irreducible curve in characteristic zero is the full symmetric group. Excluding finitely many additional bad points and the corresponding hyperplanes does not change the conclusion. $\square$

The strict inequalities are convenient sufficient conditions. The monodromy group cannot be deduced from the count alone. Replace each cell by a product $a_{ij}b_{ij}=0$, with no scalar coordinate reused across cells. The equations still define a reduced complete intersection. A balanced section in order four also has 90 solutions, but once we specify which coordinate vanishes in each cell, every solution can be obtained rationally by solving linear equations. The monodromy group is trivial.

## 3 A Unified Count

Consider a connected $d$-regular bipartite graph with row indegree $k$ and column indegree $d-k$, where $0<k<d$. Allocate a fraction $k/d$ of each edge to its row and the remainder to its column. Every edge crossing a nonempty proper subset contributes positively to the strict inequality. Hence Theorem D applies.

| Pairing | Effective row and column dimensions | Count |
| --- | --- | --- |
| Original equations, $d=n$ | $k+1,n-k+1$ | Number of zero–one tables with all row and column sums equal to $k$, $1\le k\le n-1$ |
| Standard full interference, $d=n-1$ | $k+1,n-k$ | Number of zero–one tables with zero diagonal and all row and column sums equal to $k$, $1\le k\le n-2$ |

The first case extends Paper 94 to both endpoints of the range. In order four, $k=2$ gives 90 and $k=1$ gives 24. In the second case, $k=1$ gives the derangement number $!n$, which is 9 for four users, 44 for five users, and 265 for six users. For even $n$, the number $!n$ is odd, so in this case there is at least one valid real solution for general real subspaces and prescribed nonzero real direct channels. Even when all data except one complex hyperplane are fixed, all candidates can still be permuted arbitrarily. Thus derangements cannot provide a globally continuous labeling of the solutions over all parameter values.

## 4 Relation to the Communications Literature

[González, Beltrán, and Santamaría, Theorem 4 and equation (24)](https://arxiv.org/pdf/1301.6196#page=17) already give the zero-diagonal table count for general single-stream channels and explicitly discuss derangements. For the geometry and feasibility of general channels, see also [Bresler, Cartwright, and Tse](https://arxiv.org/abs/1303.5678). For feasibility and variable budgets, see [Yetis et al.](https://arxiv.org/abs/0904.4526). Here we fix the individual cross-channel matrices and vary the allowed subspaces at the endpoints, thereby affecting all edges incident to the same endpoint simultaneously. For $n=5, k=2$, general $3\times3$ matrices on the 20 cross edges have 160 dimensions even after quotienting by a separate scalar on each edge, whereas the ten local $5\times3$ basis matrices have only 150 parameters. Thus the assertion that “the effective channels are of course general” cannot replace a proof.

[Positivity of multidegrees](https://arxiv.org/abs/2005.07808) gives a related criterion for arbitrary irreducible multiprojective varieties. Here orientations and path reversal explicitly determine the required slack in the projection inequalities. From an engineering perspective, this is an exactly solvable test family of correlated channels. There is as yet no evidence that real wireless environments follow precisely this family of distributions. Neither the candidate count nor the monodromy group directly measures power, rate, or convergence of an iterative method. See the [real experiments in 108](nine-solutions.md).
