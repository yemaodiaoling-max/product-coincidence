# Squares and cubes suffice for all powers over the reals

[Research index](../README.md) · [Coincidence subalgebras](subalgebras.md) · [中文对照](../../docs-zh/algebra/power-test.md)

For the problem and early solutions, see [references D1–D4](../references.md). Here we focus on how far the range of exponents to be tested can be reduced over the real numbers.

Let $A$ be an arbitrary real square matrix. If $A^2=A^{\circ 2}$ and $A^3=A^{\circ 3}$, then for every positive integer $m$ we have $A^m=A^{\circ m}$. This page concerns powers of a single matrix. For the classification of irreducible components for two independent matrices, see the [main theorem](../core/classification.md).

Testing squares alone misses some counterexamples. Take
$$
A=\begin{pmatrix}0&3&4&5\\0&3&0&3\\0&0&4&4\\0&0&0&0\end{pmatrix}.
$$
In the upper right corner, we have $3^2+4^2=5^2$, but $3^3+4^3=91\ne125$. The equality for squares can be verified entry by entry at all other positions.

## The real case

Regard each nonzero entry $a_{ij}$ as an edge $i\to j$. Call a pair $(p,q)$ **admissible** if the following conditions hold. When $a_{pq}=0$, there is no two-step walk $p\to k\to q$. When $a_{pq}\neq0$, there is exactly one such walk, and both edges have weight $a_{pq}$.

If every pair is admissible, then $(A^{m+1})_{ij}=\sum_ka_{ik}^ma_{kj}=a_{ij}^{m+1}$, so coincidence of all powers follows by induction. We now prove that every pair is admissible.

### 1 No cycles other than loops

Suppose that some strongly connected component contains at least two vertices. A walk that starts and ends in the component cannot leave it, so both conditions remain valid upon restricting $A$ to this component. We may therefore assume that $A$ is irreducible and of order at least 2.

Let $B=A^2=A\circ A$. This matrix is nonnegative and has the same nonzero positions as $A$, so it is irreducible. By the Perron–Frobenius theorem, $B$ has a positive eigenvector $w$ corresponding to a simple eigenvalue $\rho>0$. Since $A$ commutes with $B$, we have $Aw=\mu w$, where $\mu$ is real and $\mu^2=\rho$. Substituting $A/\mu$ for $A$ leaves the conditions unchanged, so

$$
\sum_ja_{ij}^2w_j=w_i,\qquad \sum_ja_{ij}^3w_j=w_i .
$$

Choose $i$ for which $w_i$ is minimal. Since $w_j\ge w_i$, the first identity gives $a_{ij}^2\le1$. Subtracting the second identity from the first gives

$$
\sum_ja_{ij}^2(1-a_{ij})\,w_j=0,
$$

Every term is nonnegative, so $a_{ij}\in\{0,1\}$. Returning to the first identity, we see that there is exactly one $j$ for which $a_{ij}=1$, and $w_j=w_i$ is also minimal. Repeat the same argument at $j$. By strong connectivity, every vertex is eventually reached, so each vertex has exactly one outgoing edge of weight 1, and $A$ is the permutation matrix of a single cycle. But $A^2=A\circ A=A$, so $A=I$, contradicting irreducibility in order at least 2.

### 2 Induction along the network

After removing the loops, define $s\prec t$ by strict reachability. When $s=t$, a two-step walk can only repeat a loop. If $s\ne t$ and $t$ is unreachable from $s$, there is neither an edge nor a two-step walk. These pairs are admissible. For $s\prec t$, induct on the size of the open interval $\{k:s\prec k\prec t\}$. Every proper subinterval is smaller. On those subintervals we may use the following two facts.

- **Fact 1**. There is no edge between two distinct vertices that both have loops. Otherwise, $d\to d\to e$ and $d\to e\to e$ would be two distinct walks.
- **Fact 2**. For every edge $p\to q$, the unique intermediate vertex $h$ has a loop, and $a_{ph}=a_{hh}=a_{hq}=a_{pq}$. Let the intermediate vertex for $p\to h$ be $m$. Then $m\to h\to q$ implies that the edge $m\to q$ exists, so $p\to m\to q$ is also a walk. Hence $m=h$.

Write $a=a_{st}$, $u=a_{ss}$, and $v=a_{tt}$, and let $k$ range over the strictly intermediate vertices for which $s\to k\to t$ is a walk.

**(a) The entries $u,v$ are both nonzero.** The unique intermediate vertex for $s\to k$ is $s$, so $a_{sk}=u$. Similarly, $a_{kt}=v$. If the number of such vertices $k$ is $m$, then

$$
a^2=(u+v)a+muv,\qquad a^3=u^2a+va^2+mu^2v .
$$

Multiplying the first identity by $a$ and subtracting the second gives $(1+m)\,auv=0$, so $a=0$. The first identity then gives $m=0$. The pair is admissible.

**(b) Exactly one is nonzero, say $u\ne0=v$.** If there is such a vertex $k$, then by Fact 1, $k$ has no loop. The intermediate vertex $h$ for $k\to t$ has a loop, and $h\ne k,t$. The walk $s\to k\to h$ implies that the edge $s\to h$ exists, contradicting Fact 1. Thus there is no such $k$, and $a^2=ua$. Hence $a=0$ or $a=u$, and the pair is admissible in either case. The other case is symmetric.

**(c) $u=v=0$.** We first prove that every $k$ has a loop. Otherwise, for $s\to k$ and $k\to t$ the respective intermediate vertices $h,h'$ both have loops and are distinct from $k$, and we have $h\to k\to h'$. If $h=h'$, there is a cycle. If $h\neq h'$, the edge $h\to h'$ exists. Both alternatives yield a contradiction. Thus, by Fact 2, $a_{sk}=a_{kt}=a_{kk}=:x_k$, and

$$
a^2=\sum_kx_k^2,\qquad a^3=\sum_kx_k^3 .
$$

If $a=0$, there is no walk. If $a\ne0$, set $t_k=x_k/a$. Then $\sum t_k^2=\sum t_k^3=1$. Each term satisfies $t_k^2(1-t_k)\ge0$, and the sum of these terms is zero. Hence every nonzero $t_k$ must equal 1, and there is exactly one such term. The pair is admissible. $\blacksquare$

**Where we use the real field.** We use it in the Perron argument in Step 1 and in the argument with normalized weights in (c). The complex counterexample exploits precisely case (c).

## Over the complex numbers there is no uniform test bound independent of matrix order

For every $n\ge3$, there exists $A\in M_n(\mathbb C)$ such that $A^r=A^{\circ r}$ holds for $2\le r\le n-1$ but fails for $r=n$.

*Construction.* Let $m=n-2$. Take a source $s$, a sink $t$, and $m$ hubs. The weight of hub $k$ is $x_k$. Set

$$
a_{kk}=a_{sk}=a_{kt}=x_k,\qquad a_{st}=1,\qquad \text{all other entries are }0 .
$$

For each edge other than $s\to t$, there is a unique walk of each positive length between its endpoints. No walk produces a new edge. For $r\ge2$, every walk from the source to the sink goes through exactly one hub, so $(A^r)_{st}=\sum_kx_k^r$. It suffices to arrange that

$$
\sum_{k=1}^m x_k^r=1\quad(2\le r\le m+1),\qquad \sum_k x_k^{m+2}\neq1 .
$$

Let $u=-(m+1)$ and choose the $x_k$ so that $\prod_k(1+x_kt)$ is the truncation of $(1+t)e^{ut}$ through the term in $t^m$. The truncation has constant term $1$, so it admits this factorization over the complex numbers. For two series with constant term $1$, their formal logarithms first differ in the same degree and by the same coefficient. This follows by taking the logarithm of their quotient.

- In $(1+t)e^{ut}$, the coefficient of $t^{m+1}$ is $\frac{u^m}{(m+1)!}(u+m+1)=0$, so the truncation is in fact exact through $t^{m+1}$. Taking logarithms gives $\sum x_k=1+u$ and $\sum x_k^r=1$ for $2\le r\le m+1$.
- The coefficient of $t^{m+2}$ is $\frac{u^{m+1}}{(m+2)!}\ne0$, whereas the left-hand side is a polynomial of degree $m$ whose corresponding coefficient is 0. Thus the power sum of order $m+2=n$ is not 1. $\blacksquare$

**An exact example for $n=4$** (two walks with weights $3$ and $1+2\sqrt2\,i$)

$$
A=\begin{pmatrix}3&0&0&3\\0&y&0&y\\3&y&0&a\\0&0&0&0\end{pmatrix},\quad y=1+2\sqrt2\,i,\quad a=-2-\sqrt2\,i .
$$

The indices correspond, in order, to hub 1, hub 2, the source, and the sink. Here $9+y^2=a^2$ and $27+y^3=a^3$, but $81+y^4\neq a^4$. The matrix passes both the square and cube tests but fails the fourth-power test.

**Consequence.** For arbitrary complex matrices, the test range $2,\dots,n+1$ in [Drnovšek, Theorem 1](https://arxiv.org/pdf/1509.00241) can be shortened by at most one exponent. For $n\ge3$, testing only through $n-1$ never suffices. When $n=2$, the example $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ shows that the bound $n+1=3$ cannot be lowered.

The [offline demonstration](../../demos/powers.html) gives a separate direct proof using the three conditions on squares, cubes, and fourth powers. The proof above dispenses with the fourth-power condition.
