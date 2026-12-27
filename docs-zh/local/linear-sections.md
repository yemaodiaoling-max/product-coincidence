# 双边线性补全及其最大维数

[研究目录](../README.md) · D042 · [适用范围与复现](../reproducing.md) · [English](../../docs/local/linear-sections.md)

设 $\Delta(A,B)=AB-A\circ B$，在实数或复数上讨论。把已知数据写成 $A_0,B_0$，把未知部分写成 $X,Y$。恒有

$$
\Delta(A_0+X,B_0+Y)
=\Delta(A_0,B_0)+\Delta(X,B_0)+\Delta(A_0,Y)+\Delta(X,Y).
\tag{1}
$$

用同一个式子可以处理两件事。第一件是给两张矩阵留空，要求一次线性消元就能给出全体解。第二件是找出 $\Gamma_0$ 中真正的线性子空间。

## 1　未知量怎样分配

设 $X\in U,\ Y\in V$ 可以独立选取，$U,V$ 都是线性空间。原方程在这批参数上是仿射线性的充要条件为

$$
\boxed{\quad \Delta(U,V)=0.\quad}
$$

即每个 $X\in U$ 和每个 $Y\in V$ 都重合。只需对两组基向量两两验证。必要性可让 $(X,Y)$ 同时乘以 $t$，比较 $t^2$ 的系数。

若通过，剩余方程为

$$
\Delta(X,B_0)+\Delta(A_0,Y)=-\Delta(A_0,B_0).
$$

增广矩阵决定相容性与通解。若相容，自由度等于未知数个数减去系数矩阵的秩。恰好 $\Delta(A_0,B_0)=0$ 时，解集是穿过原解的一片仿射子空间。取 $U=0$ 就是原来的固定 $A$。取 $U=V=$ 对角矩阵空间就是 [38 的双边对角补全](../completion/two-columns.md)。

### 任意空位的判定

若未知量就是各个独立空格，有

$$
\Delta(E_{ik},E_{\ell j})
=\left(\mathbf1_{k=\ell}-\mathbf1_{i=\ell,\ k=j}\right)E_{ij}.
$$

故只需要排除两类冲突。

- $A$ 的第 $k$ 列和 $B$ 的第 $k$ 行都留有空格，且这两个空格不同时为 $(k,k)$。
- 两边在同一个非对角位置留空。

同一对角位置可以两边同时留空，因为两种乘法正好抵消。判定与已知数据的数值完全无关。

**对称的选法。** 将指标分成 $I,J$ 两组。$X$ 仅在第 $I$ 组列中留空，$Y$ 仅在第 $J$ 组行中留空。交叠的 $J\times I$ 矩形逐格分配给其中一边。于是 $XY=X\circ Y=0$，两边共有 $n^2-|I||J|$ 个独立空格。若 $n$ 为偶数、两组等大，且交叠矩形能均分，两边可各给 $3n^2/8$ 个空格。

四阶的一种具体分配如下。星号表示未知，点表示已知。

$$
A=\begin{pmatrix}
 *&*&\cdot&\cdot\\ *&*&\cdot&\cdot\\
 *&\cdot&\cdot&\cdot\\ \cdot&*&\cdot&\cdot
\end{pmatrix},\qquad
B=\begin{pmatrix}
 \cdot&\cdot&\cdot&\cdot\\ \cdot&\cdot&\cdot&\cdot\\
 \cdot&*&*&*\\ *&\cdot&*&*
\end{pmatrix}.
$$

还可把部分空格暂时作为外部参数，先使其余空格无冲突，再做线性消元。若少量外部参数最后需要求根，就把非线性运算集中在这些参数上。这种方法允许两边一起提供已知信息。线性化条件本身不保证相容或唯一。

## 2　最多能保留多少个线性未知量

**定理。** 对 $n\ge2$，若 $U,V\le M_n$ 都非零，且 $\Delta(U,V)=0$，则

$$
\boxed{\dim U+\dim V\le n^2-n+2.} \tag{2}
$$

界可以达到。只把 $a_{11}$ 留空，同时允许 $B$ 除第一行的非对角位置外全部未知，即

$$
U=\langle E_{11}\rangle,\qquad V=\{Y:y_{1j}=0\ (j\ne1)\}.
$$

此时 $E_{11}Y=E_{11}\circ Y=y_{11}E_{11}$。翻转给出反向构造。

| 阶数 | 仅一边未知时的最大参数数 | 两边都参与时的最大参数数 | 差 |
|---|---:|---:|---:|
| 1 | 1 | 2 | $-1$ |
| 2 | 4 | 4 | 0 |
| 3 | 9 | 8 | 1 |
| 4 | 16 | 14 | 2 |
| $n\ge2$ | $n^2$ | $n^2-n+2$ | $n-2$ |

一阶的 $\Delta$ 恒为零。二阶确实可以在两边都有未知量时保留全部四个参数。这说明低阶的差别在最基本的线性子空间问题中已经存在。表中计的是输入参数数目。解完线性方程还要扣掉系数矩阵的秩。

### 证明

把 $X$ 的第 $i$ 行写成 $x^T$，这一行在 $U$ 上的所有可能列向量 $x$ 构成 $U_i$。类似地令 $V_j$ 是 $V$ 的第 $j$ 列投影。记

$$
a_i=\dim U_i,\quad b_j=\dim V_j,\quad a=\max a_i,\quad b=\max b_j.
$$

第 $(i,j)$ 格只涉及这两个向量，故

$$
\dim U+\dim V\le\sum_i (a_i+b_i),\qquad
H_{ij} V_j\subseteq W_i=U_i^\perp,\quad H_{ij}=I-e_j e_i^T .
$$

复数时 $\perp$ 用双线性配对 $x^Ty$。$i\ne j$ 时 $H_{ij}$ 可逆，$H_{ii}$ 的核一维。因此

$$
a_i+b_j\le n+\mathbf1_{i=j}.
$$

若 $a+b\le n-1$，已够。若 $a+b=n+1$，两边最大值只能在同一个唯一指标处取得，其余每个指标上两边都至少少一维，所以总和至多 $(n+1)+(n-1)^2=n^2-n+2$。

余下 $a+b=n$。令 $S=\{i:a_i=a,\ b_i=b\}$，$s=|S|$。每个 $i\notin S$ 至少损失一维。若 $s\le2$，已够。以下 $s\ge3$。

**同时达到两边最大值的指标。** 对 $i,j\in S,\ i\ne j$，维数迫使 $H_{ij}V_j=W_i$。令 $P_i=I-e_ie_i^T$。有

$$
P_jW_i=P_jV_j\subseteq W_j,\qquad P_iP_j W_i\subseteq W_i.
$$

因 $I-P_iP_j=E_{ii}+E_{jj}$，每个这样的和都保持 $W_i$。取两个不同于 $i$ 的指标相乘即得 $E_{ii}$，再相减得到其余 $E_{jj}$。因此 $W_i$ 在 $S$ 上任一坐标能取非零值，就包含该坐标轴。

若某个 $W_i$ 含 $e_k,\ k\in S$，由 $P_jW_i\subseteq W_j$，所有 $j\in S\setminus\{k\}$ 的 $W_j$ 都含 $e_k$。对 $\ell\in S\setminus\{k\}$，取 $j$ 与 $\ell,k$ 均不同，得到

$$
H_{k\ell}H_{j\ell}^{-1}e_k=e_k-e_\ell\in W_k .
$$

按上段的坐标投影，$W_k$ 包含 $E_S=\langle e_i:i\in S\rangle$。由于两指标都在 $S$ 内的非对角 $H_{ij}$ 及其逆都保持任何包含 $E_S$ 的子空间，用 $W_j=H_{j\ell}H_{k\ell}^{-1}W_k$ 得所有 $W_j$ 相同，$V_j$ 也等于它。

若所有 $W_i$ 在 $S$ 坐标上都为零，同一传递式在这些空间上就是恒等映射，故它们同样相等，此时 $U_i$ 包含 $E_S$。交换并转置两边后归入前一种情形。

**剩余指标的代价。** 于是可设对每个 $h\in S$，$V_h=V_*\supseteq E_S$，$U_h=U_*=V_*^\perp$，维数分别为 $b,a$。因 $a>0$，存在 $r\notin S$ 使 $x_r$ 在 $U_*$ 上不恒零。对任意 $y\in V_r$，

$$
x^Ty=x_r y_h\quad(\forall x\in U_*,\ h\in S).
$$

所以所有 $y_h$ 必等于同一个 $t$，且 $y-te_r\in V_*$。$V_*$ 含 $E_S$，故在 $V_*$ 中指定 $S$ 上的全部坐标都等于同一个任意数，正好损失 $s-1$ 维。映射 $y\mapsto y-te_r$ 在这里单射，因为可从任意 $h\in S$ 读回 $t$。因此 $b_r\le b-s+1$。

合计损失至少 $(s-1)+(n-s-1)=n-2$ 维，证明完毕。$\square$

## 3　允许两边共用同一批参数，界也不变

更一般地，令 $L\le M_n\oplus M_n$，其中每个 $(X,Y)\in L$ 都满足 $\Delta(X,Y)=0$。不要求 $L$ 是两个子空间的直积。只要两侧投影都非零，仍有

$$
\boxed{\dim L\le n^2-n+2\quad(n\ge2).}
$$

因 (1)，这也正是允许两侧未知量有任意线性关联时，原残差仍然对参数保持仿射线性的最大维数。

**证明。** 记 $U=\pi_1L$，$V=\{Y:(0,Y)\in L\}$，则 $\dim L=\dim U+\dim V$。若 $V\ne0$，将 $(X,Y_0)$ 和 $(X,Y_0+Y)$ 的方程相减，得 $\Delta(U,V)=0$，结论由第 2 节成立。

若 $V=0$，则 $L$ 是线性映射 $f:U\to M_n$ 的图像，且 $f$ 不恒为零。选定 $j$ 使 $f(X)$ 第 $j$ 列不恒为零。一般 $X\in U$ 的 $M_j(X)=X-\operatorname{diag}(Xe_j)$ 奇异，因此由多项式恒等性，对全部 $X\in U$ 都奇异。在全矩阵空间中，映射 $X\mapsto M_j(X)$ 的核仅为 $\langle E_{jj}\rangle$。由下面的初等引理，

$$
\dim L=\dim U\le n(n-1)+1<n^2-n+2 .
$$

**引理。** 这是 [Flanders 有界秩定理](https://doi.org/10.1112/jlms/s1-37.1.10) 的特例。下面给出直接证明。在实数或复数上，全部由奇异方阵组成的线性空间 $W$ 维数至多为 $n(n-1)$。

取最大秩 $r<n$。若 $r=0$ 结论显然。左右可逆变换后可设 $D=\operatorname{diag}(I_r,0)\in W$。写 $Z=\begin{pmatrix}A&B\\C&E\end{pmatrix}\in W$，对 $D+tZ$ 作分块消元。因秩至多 $r$，有

$$
tE-t^2 C(I_r+tA)^{-1}B=0
$$

在 $t$ 充分小时恒成立。比较系数得 $E=0,\ CB=0$。故 $(B,C)$ 的像空间上 $\operatorname{tr}(CB)=0$，极化后它包含于自己关于非退化配对 $\operatorname{tr}(CB'+C'B)$ 的正交补中，维数至多 $r(n-r)$。再加 $A$ 的至多 $r^2$ 维，得 $\dim W\le nr$。$\square$

因而对 $n\ge3$，$\Gamma_0$ 中最大的线性子空间只有两个，即 $M_n\times0$ 与 $0\times M_n$。二阶时另有同维的混合空间。这里的维数上界只管整片线性空间。例如二阶有五维的非线性不可约分支，超过线性上界四，见 [D114 第 9 节](../core/classification.md)。
