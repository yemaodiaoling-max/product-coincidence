# 正补全谱与最小值有向图

[研究目录](../README.md) · D014 · [适用范围与复现](../reproducing.md) · [English](../../docs/applications/positive.md)

给定 $n\ge2$，$c_{ij}>0$（$i\ne j$），$c_{ii}=0$。令

$$
A=C+\operatorname{diag}x,\qquad
\Sigma_\lambda^+(C)=
\{x>0:\ \exists B>0,\ AB=\lambda(A\circ B)\}.
$$

本篇 $>0$ 表示每个元素严格为正，不表示正定。只在 $\lambda>0$ 上计数。伙伴矩阵 $B$ 的列可独立缩放。下文的阈值与计数定理均不要求数据代数一般。

## 1　一个可直接验证的问题

甲、乙各有 $n$ 种起点，编号均为 $1,\ldots,n$，终点也用这些编号。从 $i$ 出发的甲按行概率 $P_{ik}$ 独立选择终点 $k$，从 $j$ 出发的乙按行概率 $Q_{jk}$ 独立选择终点 $k$。要求对全部起点对，包括 $i=j$，都有

$$
\Pr(\text{同一终点}\mid i,j)
=\lambda\,\Pr(\text{甲选 }j\text{ 且乙选 }i\mid i,j).
$$

甲只给定不留在原地时的相对权重，允许调整各起点的原地权重。乙的整张规则表待求。问有多少种严格正的方案。

取 $P$ 为 $A$ 逐行归一化，$Q$ 为 $B^T$ 逐行归一化。上式正好是 $PQ^T=\lambda P\circ Q^T$。各行至少有一个已知的正权重，所以每个可行 $P$ 唯一还原 $x$。第 2 节证明 $Q$ 也唯一。因此所求方案数恰为 $|\Sigma_\lambda^+(C)|$。

**四个位置的精确结果**　取 $\lambda=20$。两张表中每行的三个已知数都是 $1,2,2$。

$$
C_1=\begin{pmatrix}0&1&2&2\\2&0&1&2\\2&2&0&1\\1&2&2&0\end{pmatrix},
\qquad C_2=\begin{pmatrix}0&1&2&2\\1&0&2&2\\2&2&0&1\\2&2&1&0\end{pmatrix}.
$$

第一张恰有 **2** 种方案，第二张恰有 **4** 种。第一张的最小值构成一个四环，第二张构成两个二环。这是第 4 节的一般定理在临界估计值上的直接应用。

## 2　列谱、伙伴与唯一性

固定正矩阵 $A$。记

$$
T_j(A)=\operatorname{diag}(Ae_j)^{-1}A,\qquad r_j(A)=\rho(T_j(A)).
$$

正的第 $j$ 列伙伴满足 $T_j(A)b_j=\lambda b_j$。Perron–Frobenius 定理给出

$$
x\in\Sigma_\lambda^+(C)
\iff r_1(A)=\cdots=r_n(A)=\lambda.
$$

每列正向量在缩放下唯一，按列和为一得到 $\Phi_\lambda(A)$。按行和为一后，$\Psi_\lambda(P)=Q$。交换甲乙并转置乘积，$QP^T=\lambda Q\circ P^T$，由同样的正向量唯一性，$\Psi_\lambda(Q)=P$。这里无需额外假定两端的子式非零。

相反，只检查 $\det(A-\lambda\operatorname{diag}(Ae_j))=0$ 会把变号特征向量也计入。正谱在原补全谱中规定了特征值所在的位置。

**下界**　把全部等式除以 $a_{ij}b_{ij}$，对 $i,j$ 求和。因每个分子因子和分母因子出现次数相同，

$$
\frac{\lambda}{n}
=\frac1{n^3}\sum_{i,j,k}\frac{a_{ik}b_{kj}}{a_{ij}b_{ij}}
\ge
\left(\prod_{i,j,k}\frac{a_{ik}b_{kj}}{a_{ij}b_{ij}}\right)^{1/n^3}=1 .
$$

等号要求所有比值为一。分别取 $k=i$ 和 $k=j$，得 $A$ 每行常值，$B$ 每列常值。故 $\lambda=n$ 当且仅当两张概率表都均匀。

## 3　任意正数据的精确存在阈值

记 $z_i=\log x_i$，令

$$
f_j(z)=\log r_j(C+\operatorname{diag}(e^z)),\quad
L(z)=\max_j f_j(z),\quad
\lambda_*(C)=\exp\min_{z\in\mathbb R^n}L(z).
$$

**定理 A**　极小点唯一，且所有列在极小点恰好取到同一个值。正补全的数目满足

$$
\begin{array}{c|c}
0<\lambda<\lambda_* & 0\\
\lambda=\lambda_* & 1\\
\lambda>\lambda_* & \text{至少 }2
\end{array}
$$

当 $\lambda$ 从右侧充分靠近 $\lambda_*$ 时恰有两个正补全。$\lambda_*\ge n$，等号当且仅当 $C$ 每行的非对角元相等。

### 3.1　严格凸性与极小点

固定 $j$，沿直线 $z+\tau h$ 写 $T_{ik}(\tau)=T_{ik}(0)e^{\tau v_{ik}}$，则

$$
v_{ik}=\mathbf1_{i=k}h_i-\mathbf1_{i=j}h_j.
$$

取解析正右特征向量 $e^{u_i}$，写 $f=\log\rho(T)$，定义正随机矩阵
$K_{ik}=T_{ik}e^{u_k-u_i-f}$，$\pi$ 为其平稳分布。将每行和为一的等式求导两次，并用 $\pi^TK=\pi^T$ 消去 $u''$，得

$$
f'=\sum_{i,k}\pi_iK_{ik}v_{ik},\qquad
f''=\sum_{i,k}\pi_iK_{ik}
(v_{ik}+u'_k-u'_i-f')^2.
$$

若 $f''=0$，先取 $i=k=j$ 得 $f'=0$，再取 $k=j$ 得全部 $u'_i$ 相同。于是所有 $v_{ik}=0$，强制 $h=0$。所以每个 $f_j$ 的 Hessian 都正定。其一阶偏导满足

$$
\partial_i f_j=\pi_iK_{ii}>0\quad(i\ne j),\qquad
\partial_j f_j=-\pi_j(1-K_{jj})<0.
$$

由 $r_j\ge x_i/c_{ij}$（$i\ne j$）以及 $r_j^2\ge c_{jk}/x_j$（$k\ne j$，取两步乘积），$L$ 的次水平集紧。有限个严格凸函数的最大值严格凸，故极小点 $z^*$ 唯一。若 $f_i(z^*)<L(z^*)$，略降 $z_i$ 会严格降低所有其余函数，而 $f_i$ 仍低于原最大值，矛盾。因此所有列活跃。下界及等号条件由第 2 节得出。

### 3.2　阈值以上至少两个

固定 $s>\log\lambda_*$。令 $K_s=\{z:L(z)\le s\}$。在此紧集上极小化 $\sum_i z_i$。若某个 $f_i<s$，可略降 $z_i$ 仍留在集合内，矛盾。故得到一个共同解 $z^-$。

$K_s$ 对逐坐标取小封闭。因为当 $w_i=\min(u_i,v_i)=u_i$ 时，其余 $w_k\le u_k$，故 $f_i(w)\le f_i(u)$。因此 $z^-$ 是整个集合的逐坐标最小元。由于 $z^*$ 是内部点，$h=z^*-z^->0$。

令 $F=(f_1,\ldots,f_n)$，$J=DF(z^-)$。凸性给 $Jh\le F(z^*)-s\mathbf1<0$。故 $-J\operatorname{diag}(h)$ 严格行对角占优，$z^-$ 是单根。

$F:\mathbb R^n\to\mathbb R^n$ 是固有映射，因为有界目标的原像落在紧次水平集内。其 Brouwer 度为零，取 $s'<\log\lambda_*$ 时 $s'\mathbf1$ 就没有原像。若 $z^-$ 是 $s\mathbf1$ 的唯一原像，度数为 $\operatorname{sign}\det J=\pm1$，矛盾。因此至少还有一个不同的解。若全部解简单，紧性及度数为零还说明正解数为偶数。

### 3.3　阈值处的二次分岔

在 $z^*$，最大值极小的一阶条件给出 $a\ge0$，$\sum a_i=1$，$a^TJ_*=0$，其中 $J_*=DF(z^*)$。若某个 $a_i=0$，看第 $i$ 列，其余各项非负。权重和为一，且非对角偏导严格为正，故至少一项严格为正，矛盾。故 $a>0$。

$J_*+\gamma I$ 对充分大的 $\gamma$ 严格为正，正左特征向量 $a$ 对应特征值 $\gamma$。Perron 定理给出 $\ker J_*=\langle h\rangle$，$h>0$。在方程 $F(z)-s\mathbf1=0$ 中，$s$ 的导数与左核配对为 $-1$，增广导数满秩，局部解集为光滑曲线。沿切向 $(h,0)$ 的参数 $\tau$ 有

$$
s'(0)=0,\qquad
s''(0)=\sum_j a_j h^T\nabla^2 f_j(z^*)h>0.
$$

故右侧局部有且只有两支。紧性与阈值解唯一排除了从远处出现的额外解。证毕。

## 4　大比例下的精确正解数

设每行最小非对角元 $m_i=c_{i,\nu(i)}$ 唯一。画有向边 $i\to\nu(i)$。每个弱连通分量恰有一个有向环，记环数为 $r$。定义

$$
R=\max_i\sum_{k\ne i} c_{ik},\qquad
g=\min\big(\{m_i\}_i\cup
\{c_{ij}-m_i:j\ne i,\ j\ne\nu(i)\}\big).
$$

**定理 B**　若 $\lambda\ge4R/g$，则

$$
\boxed{|\Sigma_\lambda^+(C)|=2^r.}
$$

每个环独立选取或不选取。令 $\sigma$ 在选取的环上为 $\nu$，其余指标固定。对应补全有

$$
x_i=\lambda c_{i,\sigma(i)}+O(\lambda^{-1}),
\qquad
\Phi_\lambda(A)_{\cdot j}\longrightarrow e_{\sigma^{-1}(j)} .
$$

这里 $c_{ii}=0$，$\Phi$ 取列和规范。故乙的极限规则是逆置换。所有解均为简单解。

### 4.1　任何正解都给出一个置换

令 $t=1/\lambda$，$s_i=t x_i$。对伙伴的第 $j$ 列 $b$，方程等价于

$$
d_i^{(j)}b_i=\eta_i^{(j)}\sum_{k\ne i}c_{ik} b_k,\quad
(d_i^{(j)},\eta_i^{(j)})=
\begin{cases}
(c_{ij}-s_i,t)&i\ne j,\\
(s_j,t^2/(1-t))&i=j.
\end{cases}
$$

故 $0<s_i<m_i$。记 $E=tR\le g/4$，$\eta_i^{(j)}\le t$。每列选其最大分量所在行 $i$，则 $0<d_i^{(j)}\le E$。若 $i=j$ 则 $s_i\le E$。若 $i\ne j$ 则只能有 $j=\nu(i)$ 且 $m_i-s_i\le E$。同一行不能同时满足两种要求，也不能对应两个不同的非对角列。$n$ 列选出的行互异，故形成置换 $\sigma:i\mapsto j$。置换的非平凡循环只能是原图中的完整有向环。

### 4.2　每个选择恰给出一解

令 $a_i=c_{i,\sigma(i)}$。在闭盒 $\|s-a\|_\infty\le g/4$ 中，逐列取 $i=\sigma^{-1}(j)$，归一化 $b_i=1$。其余各行的 $d_k^{(j)}$ 均至少 $3g/4$。剩余线性系统的非对角行和至多 $E$，故严格对角占优，逆矩阵非负，逆的无穷范数至多 $2/g$。可由非负 Neumann 级数或行最大分量估计验证。解满足

$$
0<b_k\le 2E/g\le1/2\quad(k\ne i).
$$

留下的第 $i$ 行给出更新式

$$
\mathcal T_i(s)=a_i+\epsilon_i\eta_i^{(j)}
\sum_{k\ne i}c_{ik}b_k(s),\qquad
\epsilon_i=\begin{cases}1&i=j,\\-1&i\ne j.\end{cases}
$$

估计得到 $\|\mathcal T(s)-a\|_\infty\le2E^2/g\le g/8$。对两个 $s$ 作差，剩余线性系统只有对角项有变化，故

$$
\|b_{-i}(s)-b_{-i}(s')\|_\infty
\le (2/g)(2E/g)\|s-s'\|_\infty,
$$
$$
\|\mathcal T(s)-\mathcal T(s')\|_\infty
\le(2E/g)^2\|s-s'\|_\infty\le\tfrac14\|s-s'\|_\infty.
$$

因此每个盒中恰有一个不动点。更新的符号使 $0<s_i<m_i$，得到严格正解。反向由 4.1，每个正解已经在某个这样的盒中。消去其余行时只除去了非零行列式，余下的标量方程是 $s_i-\mathcal T_i(s)=0$ 乘非零因子，导数可逆，故各根简单。由盒内误差 $O(t^2)$ 得所列渐近式。证毕。

**直接结果**　一般的正权重表在大比例区间可以实现 $2,4,\ldots,2^{\lfloor n/2\rfloor}$ 中每个二的整数幂。固定 $r$ 个互不相交的二环，剩余顶点指向某一环即可。若 $r\ge2$，阈值附近只有两解，大比例下至少四解，故中间必有其他临界值。不能把局部二支误读为全局只有两解。

## 5　一般复解中的排列编号

对复数据，再要求每一行的 $0,c_{ij}$（$j\ne i$） 两两不同。令 $g_0$ 为这些同一行数之间的最小距离，$R_0=\max_i\sum_{k\ne i}|c_{ik}|$。当 $|\lambda|\ge4R_0/g_0$ 时，上一证明的复数版本给出 $n!$ 个简单仿射解，分别满足

$$
x_i/\lambda\longrightarrow c_{i,\sigma(i)}\quad(\sigma\in S_n).
$$

具体地，在任一非零列取模最大分量，得 $|d_i^{(j)}|\le R_0/|\lambda|$。同行各候选圆盘不交，故又得置换。反向在各复闭多圆盘上用同一对角占优和收缩估计，舍去正性和符号判定。只要 $|\lambda|\ge2$ 就有 $|t^2/(1-t)|\le|t|$，这里的界自动满足。所有置换均可使用。

这一编号有具体的极限和对应的核向量，适用于大 $|\lambda|$。在 $\lambda=1$ 附近不能据此假定沿不同延拓路径仍有同一个全局编号。

## 6　正解数会先增加再减少

**反例**　固定下列有理数矩阵，第三个元素始终不随 $\lambda$ 改变。

$$
C=\begin{pmatrix}
0&1&1-10^{-9}&2\\
1&0&2&2\\
12&2&0&1\\
2&2&1&0
\end{pmatrix}.
$$

图的边为 $1\to3,\ 2\to1,\ 3\to4,\ 4\to3$，只有一个环。$R=15,\ g=10^{-9}$，定理 B 保证所有 $\lambda\ge6\cdot10^{10}$ 恰有两组正补全。在 $\lambda=1000$ 时却有至少四个互异简单正解。下表列出 $s=x/\lambda$ 的近似值，非认证区间端点。

| $s_1$ | $s_2$ | $s_3$ | $s_4$ |
|---:|---:|---:|---:|
| $4.0113\cdot10^{-9}$ | $5.0241\cdot10^{-9}$ | $1.5058\cdot10^{-8}$ | $5.0241\cdot10^{-9}$ |
| $6.1098\cdot10^{-9}$ | $9.0512\cdot10^{-9}$ | 0.999991992 | 0.999993995 |
| 0.999991980 | 0.999997665 | 0.004007301 | $9.0554\cdot10^{-9}$ |
| 0.999984863 | 0.999996519 | 0.999983973 | 0.716218879 |

**认证方法**　取第 4.1 节逐行缩放后的系数阵 $M_j=\operatorname{diag}(d^{(j)})-\operatorname{diag}(\eta^{(j)})C$，令 $F=(\det M_j)_{j=1}^4$。[positive_count.py](../../checks/positive_count.py) 给出分母 $10^{48}$ 的四个有理中心 $v$ 以及半径 $\epsilon=10^{-25}$。各闭盒互不相交且位于 $(0,1)^4$。对 $Y=F'(v)^{-1}$，用有理数验证

$$
\|YF(v)\|_\infty<\epsilon/4,\qquad
\|Y\|_\infty L\epsilon<1/4,
\qquad
L=\max_j\sum_{\alpha}|[s^\alpha]F_j|\,|\alpha|(|\alpha|-1).
$$

故 $s\mapsto s-YF(s)$ 在每个盒内自映且收缩，各有唯一简单零点。验证正性用 $\operatorname{adj}(M_j)e_j$ 的每个分量 $p$。计算得到 $p(v)>\epsilon\sum_\alpha |[s^\alpha]p|\,|\alpha|$，故整个盒上均严格为正。根处这些列即为所需伙伴。这里既没有假定总解数恰为四，也没有用浮点数判定符号。

四个单根可随比例作局部延拓，故阈值严格小于 $1000$。结合定理 A，同一固定的 $C$ 在不同区间依次出现两解、至少四解、两解。极限的环数不能控制整个参数区间内的最大解数。

## 7　结果来源与限制

正矩阵的谱半径对数凸性属于经典理论，可参见 [Altenberg 对 Kingman 及严格性条件的整理](https://arxiv.org/abs/1208.1036)。本篇直接计算了这里所需的方向导数和严格性。阈值、分支及环数来自本题各列共享对角元的特殊形式。大比例界是充分条件，未主张最优。重合谱的原始值 $\lambda=1$ 上没有严格正解，本篇解决的是其带参数版本。
