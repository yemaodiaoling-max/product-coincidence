# 两种玩法的共同输出离均匀有多远

[研究目录](../README.md) · D021 · [适用范围与复现](../reproducing.md) · [English](../../docs/applications/uniform.md)

接 [15](convolution.md)、[16](dice.md)、[17](inverse.md)。以下结论均在实数、严格正概率下讨论，未做优先权认定。

## 1　模加法骰子的最优下界

令 $n\ge2$，$p,q$ 是两枚独立骰子在 $\mathbb Z_n$ 上的概率表。假设模加法与等到同点的输出同分布，即

$$
r=p*q=\lambda(p_iq_i)_{i=0}^{n-1},\qquad
\alpha=\sum_i p_iq_i=1/\lambda,\qquad u=\mathbf1/n.
$$

各轮独立同分布时，$\lambda$ 是等到同点的平均轮数。固定它，共同输出最接近均匀时有多近？

**定理 1**　每个 $\lambda\ge n$ 都有

$$
\boxed{\min_{p,q}\|r-u\|_2=
\frac{1-n/\lambda}{\sqrt{n(n-1)}}.}
$$

因此，若观测到输出离均匀的欧氏距离至多为 $\delta<1/\sqrt{n(n-1)}$，则

$$
\lambda\le\frac n{1-\sqrt{n(n-1)}\,\delta}.
$$

这里的 $\delta$ 指真实分布偏差。若用样本估计，另需控制抽样误差。

**最短证明。** 取不带归一因子的离散 Fourier 变换。由 Parseval 和卷积公式，

$$
1-n\alpha =
-\sum_{k\ne0}\widehat p(k)\overline{\widehat q(k)}
\le\sum_{k\ne0}|\widehat r(k)|
\le\sqrt{n(n-1)}\,\|r-u\|_2.
$$

首个和是实数。$\lambda\ge n$ 见 [16 第 3 节](dice.md)，也可由下节的几何平均论证得到。非均匀情形取等恰当且仅当全部非零频率都满足

$$
\widehat p(k)\overline{\widehat q(k)}=-\frac{1-n/\lambda}{n-1}.
$$

**每个参数都能取等。** 记 $P(a)=(a,(1-a)/(n-1),\ldots,(1-a)/(n-1))$。取 $p=P(a),q=P(d)$，其中 $a,d$ 是

$$
x^2-[1-(n-1)\alpha+n\alpha^2]x+\alpha^2=0
$$

的两根。若 $0<\alpha<1/n$，根和小于 $1$，并且根和减 $2\alpha$ 等于 $(1-\alpha)(1-n\alpha)>0$，故有两个不同的正根且都小于 $1$。又

$$
ad=\alpha^2,\qquad (1-a)(1-d)=(n-1)\alpha(1-\alpha).
$$

于是逐点乘积为 $\alpha P(\alpha)$。卷积在零点为 $\alpha$，其余位置等值，故 $r=P(\alpha)$，直接取范数即得等号。$\alpha=1/n$ 时取两枚均匀骰子。证毕。

[17 第 1 节](inverse.md)的五面两组无序解都达到同一最小值。因此即使增加“共同输出已尽可能接近均匀”这一条件，反演仍未必唯一。

## 2　SVD 给出的矩阵版本

设 $A,B$ 是严格正的实双随机矩阵，且 $AB=\lambda(A\circ B)$。这里要求每张表的行和、列和都为一，比 [15](convolution.md) 的一般规范更强。令

$$
U=\mathbf1\mathbf1^T/n,\quad X=A-U,\quad Y=B-U,\quad
Z=AB-U=XY,\quad \Delta=1-n/\lambda .
$$

对方程每个位置的 $n$ 个比值 $a_{ik}b_{kj}/(a_{ij}b_{ij})$ 取全体 $i,j,k$ 的平均，算术平均为 $\lambda/n$，几何平均为 $1$。取等时所有比值为 $1$，令 $k=i,j$ 可见 $A$ 各行恒定且 $B$ 各列恒定，故 $A=B=U$。另一方面，求和给出

$$
\boxed{\operatorname{tr}(X^TY)=\langle X,Y\rangle_F=n/\lambda-1=-\Delta.}
$$

**定理 2**　若 $A$ 正规，即 $AA^T=A^TA$，则

$$
\boxed{\Delta\le\|AB-U\|_*
\le\sqrt{\operatorname{rank}(AB-U)}\,\|AB-U\|_F
\le\sqrt{n-1}\,\|AB-U\|_F.}
$$

$\|\cdot\|_*$ 表示奇异值之和。只要求 $B$ 正规也成立。

**证明。** $X$ 正规，故

$$
(X^TY)^T(X^TY)=Y^TXX^TY=Y^TX^TXY=Z^TZ .
$$

所以 $X^TY$ 与 $Z$ 有完全相同的奇异值。对任意实方阵 $M=L\Sigma R^T$，有 $|\operatorname{tr}M|\le\sum_i\sigma_i(M)$，因为 $R^TL$ 的对角元绝对值至多为一。再对非零奇异值使用 Cauchy 不等式即可。若 $B$ 正规，对 $(B^T,A^T)$ 应用同一证明。证毕。

循环矩阵 $A_{ij}=p_{i-j}, B_{ij}=q_{i-j}$ 自动正规，$AB$ 是 $r$ 的循环矩阵，故 $\|Z\|_F=\sqrt n\|r-u\|_2$。这又证明了定理 1 的下界，并说明定理 2 末尾的常数不能改小。任意有限交换群的卷积矩阵也正规，同样适用。

**左右奇异子空间的作用。** 写紧 SVD 为 $X=L_X\Sigma_XR_X^T$ 和 $Y=L_Y\Sigma_YR_Y^T$。于是

$$
AB=U\iff R_X^TL_Y=0.
$$

即 $X$ 的行空间垂直于 $Y$ 的列空间。若 $X$ 的行空间等于列空间，则必有 $X^TY=0$，迫使 $\Delta=0$。因此仅对精确均匀性的刚性而言，行列空间相等已足够，正规性可以减弱。对 $Y$ 亦同理。

还能量化。令 $P=R_XR_X^T$。若 $AB=U$ 且 $\lambda>n$，则 $PY=0$，故

$$
\|(I-P)X\|_F\ge\frac{1-n/\lambda}{\|Y\|_F}.
$$

这测出了 $X$ 的列向量必须有多少分量落在它自身的行空间之外。

## 3　六面反例和一族推广

把六面标成 $S_3$ 的六个排列。独立取 $g,h$，第一种玩法记录 $gh$（先作用 $h$），第二种等到 $g=h$ 时记录该排列。下表中每格为**单个排列**的概率，每列包含两个排列。

| $g(1)$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| $p(g)$ | $3/22$ | $6/22$ | $2/22$ |
| $q(g)$ | $2/12$ | $1/12$ | $3/12$ |

逐点乘积恒为 $1/44$，故 $\lambda=22/3>6$。给定 $g(1)=i$，$g$ 在两种可能排列上等概率。对固定 $k$，若 $k(1)=i$，则 $q(g^{-1}k)=2/12$，否则其平均为 $(1/12+3/12)/2=1/6$。故

$$
(p*q)(k)=\mathbb E_{g\sim p}q(g^{-1}k)=1/6.
$$

两种玩法都均匀。反顺序 $q*p$ 在三类上分别为 $1/6,23/132,7/44$，已经不均匀。此处改变的是运算规则，模六加法的结论保持不变。

**定理 3**　若有限群 $G$ 有非正规子群 $H$，则对每个 $\lambda>|G|$ 都有严格正的非均匀 $p,q$ 满足 $p*q=\lambda p\cdot q=u$，其中 $\cdot$ 表示逐点乘积。

**证明。** 设 $N=|G|$，选 $a$ 使 $HaH$ 中含至少两个不同的 $xH$。这样的 $a$ 存在，否则每个 $HaH=aH$ 就推出 $H$ 正规。在其中两块 $xH$ 上分别令 $b=1+t,1-t$，其余处取 $1$，$0<t<1$。于是

$$
b(gh)=b(g)\quad(h\in H),\qquad
\frac1{|H|}\sum_{h\in H}b(h^{-1}k)=1\quad(k\in G).
$$

第二式成立是因为 $H$ 在每个双陪集所含的各块 $xH$ 上传递作用，平均时每块等权。置

$$
q(g)=b(g)/N,\quad p(g)=1/(\lambda b(g)),\quad
\lambda=\sum_g b(g)^{-1}=N+\frac{2|H|t^2}{1-t^2}.
$$

两者均已归一化，且 $\lambda p(g)q(g)=1/N$。在卷积和中把 $g$ 换为 $gh$ 并对 $h\in H$ 平均，第一因子保持不变，第二因子平均为 $1/N$。这就证明 $p*q=u$。参数遍历所需区间。证毕。

取 $A_{ij}=p(ij^{-1}), B_{ij}=q(ij^{-1})$ 即得到定理 2 去掉正规假设后的反例。上述充分条件没有给出全部有限群的分类。相关的经典问题 [Diaconis 与 Shahshahani 的均匀分布平方根](https://statistics.stanford.edu/technical-reports/square-roots-uniform-distribution-compact-groups) 考虑 $p*p=u$，这里允许两张不同的表，同时要求 $p(g)q(g)$ 恒定。

## 4　对原始重合谱的建议

对 $AB=\lambda(A\circ B)$，列算子 $M_j=A-\lambda\operatorname{diag}(Ae_j)$ 才直接作用于伙伴列。若 $\ker M_j$ 为一维，最小正奇异值为 $\gamma_j$，则对任意候选列 $b$，

$$
\operatorname{dist}_2(b,\ker M_j)\le \frac{\|M_jb\|_2}{\gamma_j}.
$$

把 $b$ 按右奇异向量展开即证。控制核线后若要令 $b_j=1$，还要检查单位核向量第 $j$ 分量是否远离零。该估计只控制给定 $A$ 的列残差，不能直接当作 $A$ 到同时满足全部列方程的最近矩阵的距离。

配套程序 checks/uniform.py 用有理数核对了定理 1 的取等公式及六面反例的两种乘法顺序。
