# 上三角搭档与左右共同解

[研究目录](../README.md) · D030 · [适用范围与复现](../reproducing.md) · [English](../../docs/algebra/triangular-partners.md)

参照 Copenhaver、Hiller、Sciortino 的 [A Schur-fire Way to Make Matrix Products Coincide](https://scholarship.claremont.edu/jhm/vol16/iss1/4/)，*Journal of Humanistic Mathematics* 16(1)，2026 年，第 29–40 页。下文主要对照第 34–38 页。本节区分上三角搭档、任意搭档与左右共同搭档，以下各命题的假设在本节单独列出。下面给出与 [26](partners.md)、[27](squares.md) 的精确联系。

记 $R(A)=\{X:AX=A\circ X\}$，$L(A)=\{X:XA=A\circ X\}$。显然

$$
R(A)\cap L(A)=\{X\in R(A):XA=AX\}.
$$

这个恒等式和左右搭档的概念已有直接先例。下面推导的额外条件和一般形式不主张首创。

## 1　上三角情形的完整判据

在任意域上，设 $A$ 上三角。令 $r$ 为 $R(A)$ 的最大秩，$d=\dim R(A)$，定义

$$
T_j=A[\{j,\ldots,n\},\{j+1,\ldots,n\}].
$$

末项 $T_n$ 有零列，按列满秩处理。则

$$
\boxed{
r=d=n\iff
\begin{cases}
a_{ii}\ne a_{ij} & (i<j),\\
\operatorname{rank}T_j=n-j &(1\le j\le n).
\end{cases}}
$$

仅有第一组条件时，仍有 $r=n$，而且

$$
\boxed{\quad d-n=\sum_{j=1}^n\big(n-j-\operatorname{rank}T_j\big).\quad}
$$

**证明。** $M_j=A-\operatorname{diag}(Ae_j)$ 是上三角阵，第 $j$ 个对角元为零，所以每个 $K_j=\ker M_j$ 都包含一个支撑在前 $j$ 项的非零向量。若 $r=d=n$，每个核只能有一维，所有搭档均上三角。若存在 $i<j$ 使 $a_{ii}=a_{ij}$，则 $M_j$ 的前 $j-1$ 阶主块奇异，已有非零核向量支撑在前 $j-1$ 项。因此所有搭档第 $j$ 个对角元都为零，与可逆搭档存在矛盾。

现在假设第一组条件成立。按前 $j-1$ 项、第 $j$ 项、后 $n-j$ 项分块，

$$
M_j=
\begin{pmatrix}
D_j& u_j & W_j\\
0&0&T_j
\end{pmatrix},
\qquad
\det D_j=\prod_{i<j}(a_{ii}-a_{ij})\ne0.
$$

下块有 $n-j+1$ 行。向量的尾部可在 $\ker T_j$ 中任取，第 $j$ 项自由，前 $j-1$ 项由回代唯一确定。因此 $\dim K_j=1+\dim\ker T_j$。各列令尾部为零、第 $j$ 项为一，就得到对角全一的上三角搭档。相加给出公式，两个方向均得证。

**上三角限制的作用。** 只求上三角解时，尾部本来就固定为零，可直接回代。允许任意搭档时，多出的每个自由度都由 $T_j$ 的核精确计数。若 $A$ 可逆，$T_j$ 含可逆的右下主块，第二组条件自动满足。

例如 $A=\operatorname{diag}(1,0)$ 满足第一组条件。上三角搭档只有对角阵，所有搭档却包括全部下三角阵，故 $r=2,d=3$。换成 $\left(\begin{smallmatrix}1&2\\0&0\end{smallmatrix}\right)$，在实数上仍奇异，但 $T_1=(2,0)^T$ 列满秩，$r=d=2$。可见 $A$ 可逆这个充分条件可以精确放宽。

## 2　用 $r=d$ 计算左右共同解的维数

这里 $A$ 可任意，不要求上三角，亦不假设左搭档的维数。假设 $r=d>0$，令 $J=\{j:K_j\ne0\}$。每个活跃核选一个非零列 $b_j$，按原下标补成可逆矩阵 $B$。当 $J\ne[n]$ 时，补出来的 $B$ 本身无需是搭档。写

$$
D=\operatorname{diag}(t_1,\ldots,t_n),\quad
t_i=0\ (i\notin J),\qquad C=B^{-1}AB.
$$

全部右搭档恰为 $X=BD$。于是

$$
\begin{aligned}
X\in R(A)\cap L(A)
&\iff ABD=BDA\\
&\iff CD=DA\\
&\iff c_{ij}t_j=a_{ij}t_i\qquad(1\le i,j\le n).
\end{aligned}
$$

由此可直接求出维数，允许解有零列。

1. 先标记所有 $i\notin J$ 为必须取零。若 $a_{ij}\ne0,c_{ij}=0$，标记 $i$。若 $a_{ij}=0,c_{ij}\ne0$，标记 $j$。两者全零则无约束。
2. 两者均非零时，建立关系 $t_j=(a_{ij}/c_{ij})t_i$。在无向意义下连通，倒走一条边用倒数。保留自环和同一对顶点间来自两条方程的边。
3. 一个连通分量只要含有零标记，就只能全零。其余分量从一个顶点赋值 $1$，沿生成树传递。若有任一条边不相容，该分量仍只能全零。若所有边相容，整块恰有一个自由参数。孤立点也照此处理。

**结论。** $\dim(R(A)\cap L(A))$ 正好等于未被迫归零且比值相容的连通分量数。理由是树边已把分量中所有未知数写成同一标量的非零倍数，余下每条方程只可能恒成立或迫使这个标量为零。任意补基都给出同一维数，因为解空间就是原来的交。

**一个简短推论。** 若 $a_{ij}\ne0$ 时画有向边 $i\to j$，所得图强连通，且 $r=d>0$，则

$$
R(A)\cap L(A)=0
\quad\text{或}\quad
R(A)\cap L(A)=F X_0,\quad X_0\text{ 可逆}.
$$

确实，$t_i\ne0$ 沿每条出边都会迫使 $t_j\ne0$。任意非零共同搭档因而所有 $t_j$ 均非零，特别有 $J=[n]$。固定一个 $t_i$ 后，沿有向路唯一确定其他值。故只要 $r=d<n$ 且图强连通，就绝无非零共同搭档。

当 $J=[n]$ 且要求所有 $t_j\ne0$ 时，问题化为 $C=DAD^{-1}$。此时图上比值相容是经典的对角相似判据，见 [Saunders 与 Schneider 1978，定理 2.1](https://people.math.wisc.edu/hans/paper_archive/scanned_papers/hs058.pdf#page=5)。上面的零标记步骤处理允许部分 $t_i=0$ 的情形。把重合问题化到这组方程有用，但比值传递本身很初等。

## 3　共同搭档的两个边界情形

### 3.1　二阶共同解空间的维数

取 $A=\left(\begin{smallmatrix}a&b\\0&c\end{smallmatrix}\right)$，假设 $a,b,c$ 两两不同。仅凭这个条件不能断定非零共同搭档只差标量，因为还允许 $b=0$。取 $(a,b,c)=(1,0,2)$，则 $E_{11},E_{22}$ 都是共同搭档，维数为二。

补上 $b\ne0$ 即可。令 $X=\left(\begin{smallmatrix}u&v\\w&z\end{smallmatrix}\right)$，共同解条件给出

$$
aw=cw=bw=0,\qquad bz=(b-a)v,\qquad bu=(b-c)v.
$$

故当 $b\ne0$ 时，解空间恰为

$$
F\begin{pmatrix}b-c&b\\0&b-a\end{pmatrix}.
$$

这一计算甚至不要求 $a,b,c$ 互异。$b=0$ 且三数互异时 $a,c\ne0$，恰得到全部对角阵。这个例外不影响本项目第 26、27 篇的证明。

### 3.2　从三阶向高阶延拓

下面直接验证每个 $n>2$ 都可使左右搭档空间分别非零、交却为零。三阶起点可取下列矩阵

$$
T=\begin{pmatrix}1&3&5\\0&2&4\\0&0&6\end{pmatrix}.
$$

由第 1 节，所有右搭档均上三角。对两个相邻二阶块分别用上式，任何共同搭档只能形如

$$
X=\begin{pmatrix}s&3s&z\\0&2s&-4s\\0&0&-2s\end{pmatrix}.
$$

右搭档方程的 $(1,3)$ 项要求 $z=-11s/2$，左搭档方程要求 $z=-17s$。在实数上只得 $s=z=0$，这也处理了不能先除以 $s$ 的情形。

仅规定高阶上三角矩阵的左上块为 $T$，只能推出共同搭档的左上块为零。例如 $\operatorname{diag}(T,1)$ 仍有共同搭档 $E_{44}$。以下构造可以排除这些额外的共同搭档。

保留 $T$，其后对角元均填 $1$，第 $(i,i+1)$ 位均填 $2$（$3\le i<n$），其余新增项为零。所得实矩阵 $A_n$ 可逆，满足第 1 节第一组条件。所有右搭档均上三角。对任意共同搭档 $X$，左上块为零。若 $x_{ii}=0$，$i\ge3$，则

$$
(XA_n)_{i,i+1}=(A_n\circ X)_{i,i+1}
\quad\Longrightarrow\quad
2x_{ii}+x_{i,i+1}=2x_{i,i+1}
\quad\Longrightarrow\quad x_{i,i+1}=0.
$$

再用 $(A_nX)_{i,i+1}=2x_{i,i+1}$ 得 $2x_{i+1,i+1}=0$。归纳可知整条对角线为零，回代唯一性给出 $X=0$。另一方面 $E_{11}\in R(A_n)$，$E_{nn}\in L(A_n)$，故左右两空间各自非零。

## 4　核验范围

[rank_dimension.py](../../checks/rank_dimension.py) 对二元域的全部 1024 个四阶上三角阵、三元域的全部 729 个三阶上三角阵，直接枚举列核，分别有 5 个、160 个满足 $r=d=n$。这些例子中又逐一比较了 $CD=DA$ 与原始左右方程。脚本另在有理数上独立求共同解线性方程组的秩，核对上述二阶例外、直和反例和从三阶到八阶的延拓。任意阶的证明见第 3 节。

另对二元域所有三阶矩阵检查了第 2 节的分量计数。满足 $r=d>0$ 的 175 个输入中，159 个有未启用的列。二元域中非零边的比值只能是一，故这个检验主要覆盖零标记和分量合并。[第 24 篇](products.md) 第 3 节的三阶实矩阵则给出了强连通且交空间恰为一维的例子，脚本用有理数重算了该维数。
