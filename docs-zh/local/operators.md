# 从解关系到全体线性算子

[研究目录](../README.md) · D050 · [适用范围与复现](../reproducing.md) · [English](../../docs/local/operators.md)

本篇是可选的代数拓展。取 $V=M_n(\mathbb F)$，$\mathbb F=\mathbb R$ 或 $\mathbb C$，$n\ge2$。已知的是
$$
\Gamma_0=\{(A,B):AB=A\circ B\}.
$$
把所有在这个集合上恒为零的标量双线性式收集起来。每个式子借助迹配对可以看成一个作用在矩阵上的线性算子。记这批算子的空间为 $\mathcal S$。

**结论。**

- 恰好三个算子的复合所张成的空间，能把任意一个给定的非零矩阵送到任意指定矩阵。
- 若要同一个线性组合同时规定所有输入的像，二阶时三步已经足够，三阶起恰好需要四步。
- 在本例中，即便允许把较短的复合与恒等算子加进来，以上两个最小步数也不变。

这些步数统计的是**算子复合后取线性组合**。并不声称单个复合就能实现任意映射。也不涉及连续重合链的长度。

## 1　从解关系读取算子

先取无须任何额外识别的双线性式空间
$$
\mathcal B=\{b:V\times V\to\mathbb F\text{ 双线性},\ b|_{\Gamma_0}=0\}.
$$

**命题。** $\mathcal B$ 恰由 $\Delta(A,B)=AB-A\circ B$ 的 $n^2$ 个坐标张成，它们线性独立。

**证明。** 把 $A$ 的第 $i$ 行写成 $x_i^T$，把 $B$ 的第 $j$ 列写成 $y_j$。任一双线性式唯一写成 $\sum_{ij} x_i^T C_{ij} y_j$。只保留第 $i$ 行和第 $j$ 列，这时重合关系变为单个标量条件
$$
x_i^T H_{ij}y_j=0,\qquad H_{ij}=I-e_j e_i^T.
$$
故对每个 $y$ 都有 $C_{ij}y\in\langle H_{ij}y\rangle$。特别是 $\ker H_{ij}\subseteq\ker C_{ij}$，所以在 $\operatorname{im}H_{ij}$ 上可定义 $H_{ij}y\mapsto C_{ij}y$。此线性映射保持每条直线，因而是一个标量倍数。于是 $C_{ij}=c_{ij}H_{ij}$。不同 $(i,j)$ 属于不同块，且 $n\ge2$ 时 $H_{ij}\ne0$，故系数唯一。$\square$

**再作一项识别。** 双线性式自然给出 $V\to V^*$ 的线性映射。要谈复合，还须识别 $V^*$ 与 $V$。本文用非退化双线性配对
$$
(A,B)\longmapsto\operatorname{tr}(AB).
$$
复数域这里仍不用共轭。对每个 $C=(c_{ij})$，定义 $T_C$ 使
$$
\operatorname{tr}(A\,T_C B)=\sum_{ij}c_{ij}\Delta(A,B)_{ij}.
$$
逐项展开得到
$$
\boxed{T_C B=BC^T-(B\circ C)^T,\qquad
\mathcal S=\{T_C:C\in M_n\}.} \tag{1}
$$

若输入已是通常的矩阵，迹配对直接给定。若从抽象向量空间、有序关系和指定的 $I$ 出发，$n\ge3$ 时 [22 的重构](../algebra/reconstruction.md) 在标准模型假设下给出矩阵单位，唯一的不确定性是同时重编号。故这个配对也随之确定。二阶下面的计算以标准矩阵坐标为前提，不把第 22 篇的高阶重构结论用于二阶。若随意改用另一种对偶识别，复合规律需要重算。

## 2　三种已有研究读到同一个算子空间

1. **固定一边。** 记 $W^{\perp_{\rm tr}}=\{A:\operatorname{tr}(AB)=0\ (\forall B\in W)\}$，则左搭档空间正是 $(\mathcal S B)^{\perp_{\rm tr}}$，其中 $\mathcal S B=\{TB:T\in\mathcal S\}$。
2. **双边线性补全。** 令 $\mathcal S W=\operatorname{span}\{TB:T\in\mathcal S,B\in W\}$。则 $U\times W\subseteq\Gamma_0$ 恰当 $U\subseteq(\mathcal S W)^{\perp_{\rm tr}}$。因此 [42](linear-sections.md) 的极值定理等价于
$$
\boxed{\min_{W\ne0,\ \mathcal S W\ne V}
(\dim\mathcal S W-\dim W)=n-2.}
$$
给定 $W$ 后直接取 $U=(\mathcal S W)^{\perp_{\rm tr}}$ 即可双向推出。等号例子取 $W=\langle E_{11}\rangle$。这给出一次作用时确切的最小维数增加量。
3. **局部线性化。** 在 $(A,B)\in\Gamma_0$ 处，[43](linearization.md) 的一阶候选方向 $(X,Y)$ 恰满足
$$
\operatorname{tr}(X\,TB)+\operatorname{tr}(A\,TY)=0\qquad(\forall T\in\mathcal S).
$$
若要求整条直线都是解，再加 $\operatorname{tr}(X\,TY)=0$ 对所有 $T$ 成立。因此同一批算子既读出搭档，也读出一阶、直线与双边线性空间。

## 3　恰好几步与至多几步

记
$$
\mathcal S^m=\operatorname{span}\{T_1\cdots T_m:T_i\in\mathcal S\},
\qquad
\mathcal S^{\le m}=\sum_{a=0}^m\mathcal S^a,\quad \mathcal S^0=\mathbb F I_V.
$$
$I_V$ 是作用于整个矩阵空间的恒等算子。$\mathcal S$ 不包含它，故区别这两个记号很有必要。约定 $\mathcal S^m$ **传递**是指对每个 $B\ne0$ 都有 $\mathcal S^mB=V$。

**定理。** 令 $N=n^2$。在 $\operatorname{End}(V)=M_N$ 中有

| 复合长度 $m$ | $\dim\mathcal S^m$ | 传递性 |
|---|---:|---|
| $1$ | $n^2$ | 否 |
| $2$ | $n^3$ | 否 |
| $3$ | $n^4-\frac32n(n-1)(n-2)$ | 是 |
| $4$ | $n^4$ | 是 |

此外 $\mathcal S^{\le3}=\mathcal S^3$，$\mathcal S^{\le2}$ 不传递。因此对于恰好长度和累计长度，最小传递步数均为 3，最小张成全体算子的步数在 $n=2$ 时为 3，$n\ge3$ 时为 4。

**分块方法。** 以列为单元排列 $B$，由 (1) 得
$$
T_{E_{ij}}=E_{ij}\otimes H_{ij}.
$$
它只读取 $B$ 的第 $j$ 列 $y_j$，将 $H_{ij}y_j$ 放进输出的第 $i$ 列。特别地，若要恒等算子在 $\mathcal S$ 中，每个对角块都必须由 $H_{ii}=I-e_ie_i^T$ 的标量倍数给出，这是不可能的。

对固定输出块 $i$ 和输入块 $j$，$\mathcal S^m$ 的该块是下列矩阵的线性张成
$$
H_{i a_1}H_{a_1a_2}\cdots H_{a_{m-1}j}.
$$
每一条指标路径可用相应的 $T_{E_{ab}}$ 相乘，单独放进这一块，其余块全零。因此各块独立，维数可相加。

两步时每块有 $n$ 个生成元
$$
H_{ia}H_{aj}=I-E_{ai}-E_{ja}+\mathbf1_{i=j}E_{aa}. \tag{2}
$$
它们线性独立。若 $i=j$，在零线性组合中看 $(a,i)$ 元即消去所有 $a\ne i$ 的系数，余下 $H_{ii}^2\ne0$。若 $i\ne j$，先同样看 $a\notin\{i,j\}$，再看 $(i,i),(j,j)$ 两项即可。因此 $\dim\mathcal S^2=n^3$。

即使累计到两步，也不能从 $E_{jj}$ 产生任意输出。对 $i\ne j$，其第 $i$ 个输出块的一步像及两步像都在 $\langle e_j\rangle$ 中，因为 $H_{ij}e_j=e_j$，且 (2) 作用于 $e_j$ 只得 $e_j$ 或零。零步时该块为零。这证明了传递性所需步数的下界。

## 4　三步时每一块恰好缺什么

按双线性配对 $\langle Z,T\rangle=\sum_{a,b}z_{ab}T_{ab}$，令 $\mathcal N_{ij}$ 表示三步第 $(i,j)$ 块的零化空间，即与该块所有路径矩阵配对均为零的 $Z$ 的集合。则
$$
\boxed{
\begin{aligned}
\mathcal N_{ii}
&=\{Z:Z^T=Z,\ z_{aa}=0\ (\forall a),\ Ze_i=0\},\\
\mathcal N_{ij}
&=\{p\mathbf1^T-\mathbf1p^T:p_i=p_j=0\},\quad i\ne j .
\end{aligned}} \tag{3}
$$

**验证。** 令 $\tau=\operatorname{tr}Z$。把 $H_{ia}H_{ab}H_{bj}$ 展开，条件就是对所有 $a,b$，
$$
0=\tau-z_{ai}-z_{ba}-z_{jb}
+\mathbf1_{b=i}z_{aa}+\mathbf1_{a=j}z_{bb}
+(\mathbf1_{i=j}-\mathbf1_{b=i}\mathbf1_{a=j})z_{ab}. \tag{4}
$$

若 $i=j$，先取 $a=b=i$ 得 $z_{ii}=\tau$。对 $h\ne i$ 依次取 $(a,b)=(h,h),(h,i),(i,h)$，得到
$$
z_{hi}+z_{ih}=\tau,\qquad z_{hh}=z_{ih}=z_{hi}.
$$
所以 $\tau=z_{ii}+\sum_{h\ne i}z_{hh}=\tau+(n-1)\tau/2$，必有 $\tau=0$。这时 (4) 在余下指标上只要求对称。反向代入也成立。

若 $i\ne j$，记 $p_a=z_{ai},\ q_b=z_{jb},\ s=z_{ji}$。取 $(a,b)=(i,i),(j,j),(i,j)$ 依次得到
$$
z_{ii}=z_{jj}=\tau-s,\qquad s=\tau-z_{ii}-z_{jj}.
$$
所以 $s=\tau,\ z_{ii}=z_{jj}=0$。再取 $a=i,\ b=h\notin\{i,j\}$ 得 $p_h+q_h=\tau$。取 $a=b=h$ 得 $z_{hh}=0$。全部对角元已为零，故 $\tau=s=0$，$p_i=p_j=0$，且 $q=-p$。代回 (4) 有 $z_{ba}=p_b-p_a$ 对全部 $a,b$ 成立。反向也直接成立。证明了 (3)。

**计数。** 对角块缺 $\binom{n-1}{2}$ 维，非对角块缺 $n-2$ 维。后一项是因为 $p\mapsto p\mathbf1^T-\mathbf1p^T$ 在限制 $p_i=p_j=0$ 下为单射。共有 $n$ 个对角块、$n(n-1)$ 个非对角块，总缺额为
$$
n\binom{n-1}{2}+n(n-1)(n-2)=\frac32 n(n-1)(n-2).
$$

**为何已经传递。** (3) 中两类空间都没有秩一矩阵。对称且零对角的非零矩阵，任一非零非对角项对应非零的二阶主子式。非零反对称矩阵同理。若给定 $B\ne0$ 却有 $\mathcal S^3B\ne V$，就有某个非零行泛函零化所有输出。取其一个非零块 $x_i^T$ 和 $B$ 的一个非零列 $y_j$。因每条路径可单独取出，必有 $x_i y_j^T\in\mathcal N_{ij}$，矛盾。

**为何累计长度也一样。** (3) 中每个 $Z$ 都零化对应的 $H_{ij}$ 和 (2)。在对角块上这是因为 $Z$ 对角及第 $i$ 行列全零，在非对角块上则用 $p_i=p_j=0$ 及 $z_{ai}+z_{ja}=0$。对角块的 $Z$ 也零化该块的恒等阵。故 $\mathcal S^0,\mathcal S,\mathcal S^2$ 都包含于 $\mathcal S^3$。

## 5　第四步填满缺额

若 $n=2$，第三步已满。以下取 $n\ge3$，固定第 $(i,j)$ 块。设 $Z$ 零化所有四步路径，按第一因子分组有
$$
Z_k=H_{ik}^T Z=(I-e_i e_k^T)Z\in\mathcal N_{kj}\qquad(\forall k).
$$
这相当于将 $Z$ 的第 $i$ 行减去第 $k$ 行。

若 $i\ne j$，取 $k=i$，$Z_i$ 的第 $i$ 行为零。按 (3) 的差值形式，任一整行为零都会强制整个差值矩阵为零。于是 $Z$ 最多仅第 $i$ 行非零。再取 $k$ 同时不同于 $i,j$，此时 $Z_k=Z$，由反对称性得 $Z=0$。

若 $i=j$，取 $k=j$，由 (3) 可知 $Z$ 删去第 $j$ 行列后的子阵对称，且第 $j$ 列除对角元外全零。对 $k\ne j$ 这个子阵不受行变换影响，又必须反对称，故为零。于是 $Z$ 仅第 $j$ 行可能非零，$Z_k=Z$ 的反对称性同样强制它为零。

故各块的零化空间均为零。若 $n=2$ 或需要继续升阶，可取一个无固定点置换 $\pi$，则 $\sum_i T_{E_{i,\pi(i)}}$ 是块置换算子，每个非零块 $H_{i,\pi(i)}$ 都可逆。因此 $\mathcal S$ 含可逆元，某次幂满以后所有更高次幂都满。定理得证。

**三步与四步的实际区别。** 在 $n\ge3$ 取输出、输入同一个块 $i$，并取两个异于 $i$ 的不同指标 $a,b$。由 (3)，所有三步结果的这个块都满足 $T_{ab}+T_{ba}=0$。若要把该块中的 $e_b$ 送到 $e_a$，同时把 $e_a$ 送到零，就做不到。只指定一个非零输入的像却始终能做到。四步可以任意指定一整组基向量的像。

## 6　精确复算与适用范围

只需计算起止指标相同和不同两种代表块。下表是用整数矩阵逐条相乘，再按有理数做线性消元的结果。

| $n$ | 一步维数 | 两步维数 | 三步维数 | 四步维数 |
|---:|---:|---:|---:|---:|
| 2 | 4 | 8 | 16 | 16 |
| 3 | 9 | 27 | 72 | 81 |
| 4 | 16 | 64 | 220 | 256 |
| 5 | 25 | 125 | 535 | 625 |

用 Python 和 SymPy 可以复算。

~~~python
from itertools import product
from sympy import eye, Matrix

def block_rank(n, m, j):
    I = eye(n)
    H = [[I - I[:, b] * I[a, :] for b in range(n)] for a in range(n)]
    words = []
    for middle in product(range(n), repeat=m-1):
        path = (0, *middle, j)
        T = I
        for u, v in zip(path, path[1:]):
            T = T * H[u][v]
        words.append(list(T))
    return Matrix(words).rank()

for n in range(2, 6):
    print(n, [n*block_rank(n,m,0)+n*(n-1)*block_rank(n,m,1)
              for m in range(1, 5)])
~~~

一阶矩阵的 $\Delta$ 恒为零，故消失双线性式空间为零，任何正长度的幂都是零。上面的非平凡结论以 $n\ge2$ 为起点。本篇没有向任意特征推广。(4) 的对角块证明用了 $2$ 和 $n-1$ 可逆。

## 7　与已有理论的关系

- **传递算子空间。** 传递性等价于零化空间没有秩一矩阵，这是 [Azoff 判据](https://doi.org/10.1090/memo/0357)的一阶情形，本文据以下转述核对，见 Davidson、Marcoux、Radjavi 的 [Transitive spaces of operators 第 2 页](https://arxiv.org/pdf/0706.2449#page=2)。本文用分块直接验证了这一方向。这里的工作量在于算出 (3) 的两个确切零化空间。
- **恰好长度的乘积张成。** Sanz、Pérez-García、Wolf、Cirac 的 [A quantum version of Wielandt’s inequality 第 1–2 页](https://arxiv.org/pdf/0909.5347#page=2) 区分了每个非零输入经过长度固定的作用能张成全空间，以及长度固定的乘积能张成全矩阵空间。两种步数的概念和可能不同的现象都已有先例。本文并未给算子组假设量子信道的归一化，不能直接套用它的信道结论。
- **含恒等算子的情形。** 在复数域的列排列坐标中，$T_{E_{ij}}^*=T_{E_{ji}}$，故 $\mathbb C I_V+\mathcal S$ 是算子系统。其第 $m$ 次幂即 $\mathcal S^{\le m}$。Chávez-Domínguez 与 Swift 在 [Connectivity for quantum graphs，定义 3.1](https://arxiv.org/pdf/1911.00446#page=4) 用某次幂能否张成全矩阵空间定义连通性。本文证明这个系统连通，并算出最小长度。
- **维数扩张。** Lubotzky、Zelmanov 的 [Dimension expanders](https://doi.org/10.1016/j.jalgebra.2005.12.033) 讨论小子空间在一组算子作用下的乘性扩张。第 2 节在一个特定模型中给出加性扩张的精确下界，条件是像空间尚未充满。

相关文献涵盖矩阵乘积重合、传递算子空间、矩阵空间本原指数、固定长度生成及含单位算子系统的连通性。未见上述同一个 $E_{ij}\otimes(I-e_j e_i^T)$ 算子组的三步零化空间和精确维数公式。这里的原创候选是这一具体计算及其与 $\Gamma_0$ 的联系。一般的传递判据、固定长度生成问题和算子系统连通性均有既有文献，未作首创认定。
