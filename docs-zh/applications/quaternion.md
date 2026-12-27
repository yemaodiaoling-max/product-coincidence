# 四元数群的均匀输出

[研究目录](../README.md) · [English](../../docs/applications/quaternion.md)

设 $G$ 是有限群，其每个元素 $g$ 的所有共轭元都属于 $\{g,g^{-1}\}$。$Q_8$ 满足此条件，$Q_8\times(C_2)^a$ 也满足。设 $N=|G|$，$u(g)=1/N$，$p,q$ 是严格正概率分布。则

$$
p*q=\lambda(p\cdot q)=u\quad\Longrightarrow\quad p=q=u,\quad\lambda=N.
$$

**证明。** 在实群代数中记 $\check f(g)=f(g^{-1})$。由共轭条件，$f+\check f$ 为中心元，因为它在每个共轭类上为常数。因此 $f$ 与 $\check f$ 交换。左卷积算子 $C_f$ 的转置为 $C_{\check f}$，所以 $C_f$ 正规。

取 $x=p-u,y=q-u$，则 $C_x y=0$。由正规性，$\|C_x^T y\|=\|C_x y\|=0$。在单位元处求值得

$$
0=\sum_{g\in G}x(g)y(g)=\sum_g p(g)q(g)-1/N.
$$

而 $p(g)q(g)$ 处处相同，故 $p(g)q(g)=1/N^2$。于是 $\sum_g\sqrt{p(g)q(g)}=1$。Cauchy–Schwarz 取等迫使 $p=q$，再由逐项乘积恒定得 $p=q=u$。证毕。

一般有限群上的正反例见 [均匀输出的分类](chains.md)。
