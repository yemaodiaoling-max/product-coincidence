# When two intensity measurements force a port to stay put

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/ports.md)

Send a signal through $B$ and then $A$. In a second experiment send two distinguishable particles through separate devices from the same input and record where they meet. If the two histograms nearly agree and serial loss is small, how much power must **each device** leave at the original label?

**Result.** Below an absolute error of $8/25$, both retain at least one minus the error. At the boundary a port can retain only $1/5$ in each device. If all ports meet the weak bound, every exception belongs to a disjoint lossless pair.

## What is measured

Use complex contractions in the Euclidean norm. Discarded modes cannot re-enter. The embedding $Ve_j=e_j\otimes e_j$ gives $V^*(A\otimes B)V=A\circ B$ by taking matrix entries. For a basis input the meeting probabilities also follow directly by independence. For background on [quantum walk meetings](https://arxiv.org/abs/0705.1985), compare the event being counted. The serial comparison below is an additional experiment.

$$
p_k=|a_{kj}|^2,\quad q_k=|b_{kj}|^2,\quad s_k=|(AB)_{kj}|^2,\quad
c_k=p_kq_k,\quad m=\sum_k c_k.
$$

Add the missing serial power to the absolute differences. Keep the original input normalization, including unsuccessful trials. Write $u_+=\max(u,0)$.

$$
t_j=1-\sum_k s_k+\sum_k|s_k-c_k|
=1-m+2\sum_k(c_k-s_k)_+ .
$$

A failure means $\min(p_j,q_j)<1-t_j$. This is a column estimate. It gives no phase recovery.

## The cost of moving the peak

Suppose $m>1/2$. Choose $i$ maximizing $p_i$, and put $p=p_i$, $q=q_i$, $d=p+q-2pq$. The two column energies are at most one, so

$$
p\ge m,\qquad m\le pq+(1-p)(1-q)=1-d,\qquad (2p-1)(2q-1)\ge2m-1.
$$

Thus $p,q>1/2$. Both peaks are unique and $1-d\le\min(p,q)$. By the arithmetic–geometric mean inequality,

$$
x=\frac{1+\sqrt{2m-1}}2,\qquad p+q\ge2x,\qquad pq=(p+q-d)/2\ge x^2.
$$

If $i\ne j$, then $b=q_j\le1-q$. Split the serial amplitude at the intermediate label $j$. Its large coefficient in the row of $A$ must multiply a small entry of $B$. Cauchy–Schwarz on the rest gives

$$
s_i\le(\sqrt{pb}+\sqrt{(1-p)(1-b)})^2
\le2[(1-p)+(2p-1)b]\le2d\le2(1-m).
$$

The deficit at that one peak already gives the optimal envelope

$$
t_j\ge1-m+2(x^2-2(1-m))_+
=\max\{1-m,\ 4m-3+\sqrt{2m-1}\}.
$$

The two terms decrease and increase respectively. They cross at $m=17/25$, giving $8/25$. Thus below threshold the peak is at $j$ and $\min(p_j,q_j)\ge m\ge1-t_j$. Equality in this last estimate is attainable with $A=I$ and diagonal $B$.

For every admissible $m$, use the order $(j,i)$ and set

$$
R_x=\begin{pmatrix}\sqrt{1-x}&-\sqrt x\\\sqrt x&\sqrt{1-x}\end{pmatrix},
\qquad A=R_x,\qquad B=\operatorname{diag}(1,e^{i\theta})R_x .
$$

Choose $\theta$ so that $s_i=4x(1-x)\cos^2(\theta/2)=\min(x^2,2(1-m))$. This is possible since $m=x^2+(1-x)^2$. Then $s_j=1-s_i\ge c_j$ and the envelope is attained. Append identities in higher orders.

## All boundary exceptions

Assume $t_j\le8/25$. Failure occurs exactly in the following form, with the exceptional pair first, $R=R_{4/5}$, diagonal unitaries $L,D$ on that pair and arbitrary contractions $A_0,K$ of orders $n-2,n-1$.

$$
A=(LRD^*)\oplus A_0,\qquad B=(DR\oplus I_{n-2})(1\oplus K).
$$

Indeed, failure forces a displaced peak and the unique minimum above. There is no positive deficit, hence

$$
16/25\le pq\le s_i\le2d\le16/25 .
$$

Equality forces $p=q=4/5$, $b=1/5$. Thus $Be_j$ has norm one on the pair. Now $m=pq+p_jq_j$ gives $p_j=1/5$. Write $Be_j=DR e_1$ there. Equality in the serial bound forces $|a_{ii}|=1/\sqrt5$ and alignment of $a_{ij}b_{jj}$ with $a_{ii}b_{ij}$.

A unit column of any contraction $T$ is orthogonal to the others since $I-T^*T$ is positive semidefinite and kills the corresponding basis vector. Apply this first to $Ae_j$.

$$
0=\overline{a_{jj}}a_{ji}+\overline{a_{ij}}a_{ii}
\quad\Longrightarrow\quad |a_{ji}|=2/\sqrt5.
$$

Now $Ae_i$ is also saturated. The two columns isolate a unitary block. After multiplying it on the right by $D$, its second row is the second row of $R$ up to phase, so unitarity fixes the first up to phase as well. Finally $(DR\oplus I)^*B$ fixes the first basis vector. This proves the displayed forms. Conversely direct multiplication gives the profiles on the pair

$$
(p_j,p_i)=(q_j,q_i)=(1,4)/5,\qquad
(c_j,c_i)=(1,16)/25,\qquad (s_j,s_i)=(9,16)/25.
$$

For the other input let $z$ be the diagonal entry of $K$ at $i$. On the pair its meeting and serial intensities are $|z|^2(16,1)/25$ and $|z|^2(16,9)/25$. Elsewhere the meeting intensity vanishes. Thus

$$
t_i=1-17|z|^2/25 .
$$

If this port also meets the bound then $|z|=1$. Its row and column in the contraction $K$ decouple. Both ports now fail and form a common lossless block. Repeat on the complement. A single tested port alone leaves $K$ free.
