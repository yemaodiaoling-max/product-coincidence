# 线性化与不同缺陷秩的局部关系

[研究目录](../README.md) · D043 · [适用范围与复现](../reproducing.md) · [English](../../docs/local/linearization.md)

设 $\Delta(A,B)=AB-A\circ B$，$\Gamma_k=\{(A,B):\operatorname{rank}\Delta(A,B)\le k\}$。在实数或复数上研究。$\Gamma_0$ 是精确解集。

下面用 $C_p\Gamma_k$ 表示点 $p$ 处的切锥，按割线极限定义。即取 $p_m\in\Gamma_k$，$t_m\to0$ 且 $t_m\ne0$，令 $(p_m-p)/t_m$ 收敛，收集所有极限。这个定义不自动保证每个方向都能由二次可微的曲线实现。

## 1　双方各自的线性空间怎样拼合

取 $p=(A,B)\in\Gamma_0$。记

$$
U(X)=\Delta(X,B),\qquad V(Y)=\Delta(A,Y),\qquad
D_p(X,Y)=U(X)+V(Y).
$$

固定 $B$ 看到 $\ker U$，固定 $A$ 看到 $\ker V$。两边同时动，一阶条件的完整结构是

$$
0\longrightarrow\ker U\oplus\ker V
\longrightarrow\ker D_p
\xrightarrow{\ (X,Y)\mapsto U(X)\ }
\operatorname{im}U\cap\operatorname{im}V
\longrightarrow0 .
$$

因为在 $\ker D_p$ 内有 $U(X)=-V(Y)$。给定共同像中的任一矩阵 $C$，分别解 $U(X)=C,\ V(Y)=-C$ 即得原像，解的歧义正是两侧的核。故

$$
\dim\ker D_p=\dim\ker U+\dim\ker V+
\dim(\operatorname{im}U\cap\operatorname{im}V). \tag{1}
$$

最后一项恰好计数两侧各自产生非零变化、合在一起却能相互抵消的独立方式。翻转 $(A,B)\mapsto(B^T,A^T)$ 交换两侧，共同像取转置。

取 $n\ge3$，限制在双侧各列核与行核均为一维、对角补全雅可比可逆的开集。在 [36](../completion/monodromy.md) 与 [39](../completion/mixed.md) 的主分支一般点，$\ker U=\{DA:D\text{ 对角}\}$，$\ker V=\{BE:E\text{ 对角}\}$，各 $n$ 维，$D_p$ 满射。满射性可由对角补全雅可比验证。每列的 $M_j(A)$ 秩 $n-1$，改动 $B$ 能填充每列 $n-1$ 维，剩余一维由左核向量检测。若 $\operatorname{adj}M_j=b_j\ell_j^T$，则

$$
d(\det M_j)[X]=\ell_j^T\Delta(X,B)_{\bullet j}.
$$

对角雅可比可逆恰好保证改动 $A$ 的对角线能补齐这 $n$ 个剩余方向。因此一般点的 $n^2$ 个自由度中，$2n$ 个是两边独立缩放，其余 $n(n-2)$ 个就来自共同像。

## 2　一阶之后的精确局部解法

取 $z=(X,Y)$，$Q(z)=\Delta(X,Y)$。对任意增量恒有

$$
\Delta(p+z)=D_pz+Q(z).
$$

对 $z\in\ker D_p$ 有三个不同层次。

- $Q(z)=0$ 当且仅当 $p+tz$ 整条直线在 $\Gamma_0$ 内。
- 若存在解弧 $p+tz+t^2w+o(t^2)$，则 $D_pw=-Q(z)$，故 $Q(z)\in\operatorname{im}D_p$。
- 若 $D_p$ 满射，所有一阶方向都能延拓为解析解弧。$D_p$ 不满射时，能消去二阶项也可能还有更高阶障碍。

**可对称地求出实际解。** 在两边使用相同的 Frobenius 内积。$D^+$ 为 $D=D_p$ 的 Moore–Penrose 伪逆，$P=DD^+$ 为到 $\operatorname{im}D$ 的正交投影。把小增量分解为 $z+w$，其中 $z\in\ker D$，$w\perp\ker D$。先解

$$
w=-D^+Q(z+w).
$$

右端关于 $w$ 在原点的微分为零，故对充分小的 $z$ 存在唯一的小解析解 $w(z)$。也可从零开始迭代，因二次项在足够小的球上给出收缩。此时邻域内的全部真解恰为

$$
\boxed{p+z+w(z),\qquad (I-P)Q(z+w(z))=0.}
$$

这是把能线性消去的部分全部消去后，还必须满足的方程。$w(z)=-D^+Q(z)+O(\|z\|^3)$，其中二次项是相对于所选内积的法向修正。满射时没有剩余方程。这个局部解法平等地改动 $A,B$，它也可以限制到指定的允许增量子空间内。

**二阶检查有时不够。** 在 $p=(I,0)$，$D_p(X,Y)=\operatorname{off}(Y)$。取 $Y=I$，则任意 $X$ 的二阶误差 $\operatorname{off}(X)$ 都可以补掉。若真有 $A(t)=I+tX+O(t^2)$，$B(t)=tI+t^2Z+o(t^2)$，必有 $Z_{ki}=-X_{ki}$ 对 $k\ne i$ 成立。对角式只含非对角项的乘积，故下一项要求

$$
0=\sum_{k\ne i}A_{ik}(t)B_{ki}(t)
=-t^3\sum_{k\ne i}X_{ik}X_{ki}+o(t^3).
$$

$X=E_{12}+E_{21}$ 就会失败。即使在奇异的线性化处，仍可逐阶分清能消去的变化与真正的障碍。

## 3　同一条直线怎样联系不同的 $\Gamma_k$

对每个一阶方向 $z\in\ker D_p$ 和 $t\ne0$，恒有

$$
\boxed{\operatorname{rank}\Delta(p+tz)=\operatorname{rank}Q(z).}
$$

所以要研究离开 $\Gamma_0$ 后直线落在哪一层，只需给方向本身算一次缺陷秩。

但允许弯曲后，所需的秩可以更低。若取 $p+tz+t^2w+o(t^2)$，二阶首项可遍历 $Q(z)+\operatorname{im}D_p$。因此

$$
\min_{H\in\operatorname{im}D_p}\operatorname{rank}(Q(z)+H)
$$

是这种解弧要留在 $\Gamma_k$ 内时 $k$ 的下界。高阶项可能另有限制。

例如 $p=(I,I)$，$D_p(X,Y)=\operatorname{off}(X+Y)$，像为全体零对角矩阵。上述最小秩只取 $0,1$。若给定的对角线全零则取零，否则任意给定的对角线 $d$ 都是秩一矩阵 $d\mathbf1^T$ 的对角线。下一节说明切锥层面也有清楚的分界。

## 4　单位矩阵处的全部秩层

**定理。** 对 $p=(I,I)$ 及 $1\le k\le n$，

$$
\boxed{\ C_p\Gamma_k
=\{(X,Y):\operatorname{rank}\operatorname{off}(X+Y)\le k\}.\ } \tag{2}
$$

相比之下，[41](velocities.md) 证明

$$
C_p\Gamma_0=\{(X,Y):\operatorname{off}(X+Y)=0,\
\operatorname{diag}((\operatorname{off}X)^2)=0\}.
$$

特别地，把 (2) 的 $k$ 形式上改成 $0$，当 $n\ge2$ 时就会多算方向。$\Gamma_0$ 的二次平衡条件需要另外保留。

**证明。** 任一割线极限方向都必须使一阶矩阵 $R=\operatorname{off}(X+Y)$ 的秩至多 $k$，因为把缺陷除以割线参数再取极限时，所有 $k+1$ 阶子式仍为零。

反过来，取 $R=LM^T$，其中 $L,M$ 均为 $n\times k$ 矩阵，秩不足时添零列。设第 $i$ 行对应的两个向量为 $\ell_i,m_i$。它们满足 $\ell_i^Tm_i=0$。先假设对每个 $i$ 这两个向量不同时为零。

令 $A(t)=I+tX,\ B(t)=I+t(Y+C(t))$，其中 $C$ 对角为零且 $C(0)=0$。要解

$$
R+C+t\Delta(X,Y+C)=L(t)M(t)^T,\qquad L(0)=L,\ M(0)=M.
$$

在 $t=0$，$C$ 可以独立调节全部非对角项。右侧的第 $i$ 个对角项是 $\ell_i^Tm_i$，对其某个分量有非零偏导，且改动这对行向量不影响其他对角项。每个 $i$ 取这样一个变量，合并 $C$ 的全部非对角变量，整个微分是可逆的分块三角矩阵。由隐函数定理，可解出所需的解析曲线。实际缺陷为 $tL(t)M(t)^T$，秩始终至多 $k$。

若某个 $\ell_i,m_i$ 同时为零，把 $\ell_i$ 改成任意小的非零向量，保留 $m_i=0$。新的 $R'$ 对角仍为零，秩仍至多 $k$，且趋于 $R$。把 $Y$ 改为 $Y+R'-R$ 即得到已证的方向。割线极限组成闭集，再取极限可得原方向。最后一步只保证切锥归属。$\square$

**一个具体差别。** 取 $X=E_{12}+E_{21}$。直线 $(I+tX,I-tX)$ 的缺陷为

$$
t^2(E_{12}+E_{21}-E_{11}-E_{22}).
$$

$t\ne0$ 时它恰为秩一，故整条直线在 $\Gamma_1$ 中。它的一阶缺陷为零，但 $q_1=q_2=1$，所以连同初速的可微 $\Gamma_0$ 曲线也没有。

## 5　满射点附近与单位矩阵附近的区别

若 $p\in\Gamma_0$ 且 $D_p$ 满射，可把 $\Delta$ 的 $n^2$ 个分量取作局部坐标的一半，另一半取 $\ker D_p$ 上的线性坐标。逆函数定理给出**同一次换元**，对所有 $k$ 同时有效

$$
(\Gamma_k,p)\ \simeq\
(\mathbb F^{n^2},0)\times
\big(\{R\in M_n(\mathbb F):\operatorname{rank}R\le k\},0\big).
$$

故在这种点，$\Gamma_0$ 是把后半坐标全部取零，$\Gamma_k$ 是让后半坐标取秩至多 $k$ 的矩阵。在原坐标下，$\Gamma_0$ 仍可弯曲，二阶修正由第 2 节给出。在 $(I,I)$ 处，缺陷微分缺少整个对角方向，不能这样换元，第 4 节则给出了不同秩层在这里的一阶极限。

[33 的关系恢复](../algebra/rank-threshold.md) 讨论的是从整个秩阈值关系反推原关系。这里讨论同一点附近的形状。把一个点的局部方向全部知道，仍不等于知道全局的阈值关系。
