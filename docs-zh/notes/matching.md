# 任意向量维数的傅里叶网络相干匹配

[专题目录](index.md) · [复算说明](../reproducing.md) · [English](../../docs/notes/matching.md)

[辨认傅里叶表](fourier.md)用到强度。匹配要求同一套接线和相位使两个振幅映射对每个输入都成比例。九端口就能看出两问的区别。

## 1. 测量对象

令 $U,V$ 为 $n$ 阶等模酉矩阵。按 $Ee_j=e_j\otimes e_j$ 编码基标签，叠加态由此得到纠缠编码。两路并行通过网络，相干投影到相同出口后解码，再与串联实验比较。

$$
W=UV,\qquad E^*(U\otimes V)E=U\circ V=H/\sqrt n .
$$

逐项计算即得此压缩式。相关后选择操作见 [Holmes 等](https://arxiv.org/pdf/2112.12307)。单位向量 $\psi$ 的成功率为 $\|H\psi\|^2/n$。与参照系统最大纠缠时成功率为 $1/n$，因为 $\|H\|_F^2=\|W\|_F^2=n$。当 $n>1$ 时，范数排除系数一的方程。允许公共成功因子后，$UV=c(U\circ V)$ 要求 $|c|=\sqrt n$。固定相位时，柯西不等式给出精确检验

$$
P=|\operatorname{tr}(W^*H)|^2/n^2,\qquad
\min_{|\lambda|=1}\|H-\lambda W\|_F^2/n=2(1-\sqrt P).
$$

再设 $W$ 等模，令 $F_{ij}=H_{ij}/W_{ij}$。中间基改相 $U\mapsto UD,V\mapsto D^*V$ 将比值乘以 $\bar d_i d_j$。取锚点 $a$，令 $d_j=\bar F_{aj}$。校正后的比值为 $F_{ai}F_{ij}\bar F_{aj}$，与初始改相无关。匹配恰当所有三角乘积相同，等价于 $F$ 秩一且对角恒定。共享的中间指标迫使两处使用同一个对角校正。

## 2. 标准二次相位的奇偶定理

设 $G=\mathbf F_p^d$，其中 $p$ 为奇素数，$n=p^d$，$\chi(t)=\exp(2\pi it/p)$，$Q(k)=\chi(k^tk/2)$。配方与字符正交性给出

$$
U_{xk}=\chi(-x^tk)/\sqrt n,\quad V_{kz}=Q(k)\chi(-k^tz)/\sqrt n,\quad
W_{xz}=g\overline{Q(x+z)}/\sqrt n,\quad g=n^{-1/2}\sum_kQ(k),\quad |g|=1 .
$$

**定理。** 允许外侧各自重排和中间共同改相，存在匹配的充要条件为

$$
2\mid d\qquad\text{or}\qquad p=3\qquad\text{or}\qquad p\equiv1\pmod3.
$$

确实，外侧标签写作 $i=\alpha(x),j=\beta(z)$。[四角相除](fourier.md)只用到配对非退化，故任意维数下秩一都要求

$$
h^tl=h^t\Delta_l\beta(z)+\Delta_h\alpha(x)^tl .
$$

分别改变基点，增量必恒定。因此秩一等价于 $\alpha(x)=Ax+b,\ \beta(z)=Bz+d_0$，其中 $A,B$ 可逆且 $B=I-A^t$。对角为 $\bar g Q(Lk+\delta)$。比较相反输入并极化得

$$
L=I-A^{-1}-B^{-1},\qquad\delta=A^{-1}b+B^{-1}d_0,\qquad
L^tL=0,\quad L^t\delta=0 .
$$

**构造。** 令平移为零。若 $a^2-a+1=0$ 有根，取 $A=aI$。考察三次单位根 $-a$，可知恰在 $p=3$ 或 $p\equiv1\bmod3$ 时有根。偶数维重复使用二维块。平方数与负三减平方数两集合各有 $(p+1)/2$ 个元素，必有交，故可取 $r^2+s^2=-3$。此时

$$
J=\begin{pmatrix}r&s\\s&-r\end{pmatrix},\qquad
A=(I+J)/2,\quad B=(I-J)/2,\quad A+B=AB=I,\quad L=0.
$$

**必要性。** 设 $p\equiv2\bmod3$，故 $-3$ 非平方。不能假定 $L=0$。例如在 $\mathbf F_5$ 上用迷向基 $(1,2),(1,-2)$，取伴随时两个对角元交换。取 $A=B=\operatorname{diag}(-1,2)$，得 $L=\operatorname{diag}(3,0)$ 且 $L^tL=0$，此处转置指原配对下的伴随。

令 $T=\operatorname{im}L$，$H_0=T^\perp=\ker L^t$，则 $T\subseteq H_0$。记 $S=A^{-t}, K=2S-I$。直接相乘得

$$
(S^t-I)L^t=-(S^tS-S+I).
$$

于是 $H_0$ 上有 $S^tSx=Sx-x$。利用对称性展开，对 $x,y\in H_0$ 得

$$
\langle Kx,y\rangle=\langle x,Ky\rangle,\qquad
\langle Kx,Ky\rangle=-3\langle x,y\rangle .
$$

像未必落在 $H_0$ 内。若 $E_0=\ker(K|_{H_0})$ 非零，第二式给出 $E_0$ 包含于 $T$，第一式给出 $K(H_0)$ 包含于 $E_0^\perp$。在非退化空间 $E_0^\perp/E_0$ 上取部分映射 $[x]\mapsto[Kx]$，定义域为 $H_0/E_0$。两式保留，定义域的正交补仍包含于定义域。每次降去 $2\dim E_0$ 维，反复进行直到单射。

以 $D$ 表示最后的环境维数，仍记 $T=H_0^\perp$，$r=\dim T$。正交关系和维数给出 $K(H_0)=(KT)^\perp$。两个非退化商 $H_0/T$ 与 $K(H_0)/KT$ 的判别式同平方类。给任一根基空间的全迷向基配一组对偶向量，再将对偶向量减去其格拉姆矩阵的一半乘原基。所得双曲对在同一环境空间的两次分解中都贡献 $(-1)^r$。而诱导相似比为 $-3$，故 $(-3)^{D-2r}$ 必为平方。于是 $D$ 为偶数，$d$ 也为偶数。

## 3. 返回实验的含义

[素数平方循环模型](fourier.md)要求 $p=3$ 或 $p\equiv1\bmod3$。在 $p=3$ 时两张表都能匹配，三组双输入却能将它们区分。秩一锚点校正后的 $H$ 等于 $\operatorname{diag}(\bar g Q(Lk+\delta))W$。对基输入，条件位置概率与串联相同。相干施加 $W^*$ 检查是否回到原输入。等模性给出

$$
P_{\rm ret}=\left|n^{-1}\sum_k Q(Lk+\delta)\right|^2 .
$$

25 端口时向量构造返回率为一。循环侧所有秩一接法按此校正都给出 $1/25$，因为 $L$ 可逆且高斯和模长为五。成功并返回的联合概率依次为 $1/25$ 与 $1/625$。这要求相干投影、解码、逆演化和所有输入共用同一接法。低返回率本身不能鉴别未知器件。

## 4. 实验范围

[光学网络直接表征](https://arxiv.org/pdf/1210.6463)用到双输入干涉。[通用线性光学](https://arxiv.org/pdf/1505.01182)图 3 研究傅里叶和复 Hadamard 干涉仪。这些工作提供实验背景。本文两表择一与相干返回方案属于理论模型，未使用实测数据。重合方程给出匹配问题和耦合相位约束。精确组数依靠特征标与查询图，独立于分支分类。

等权全输出下，每组从理想分布独立采样 $M$ 次。[星形测试](precision.md)误判概率的一个上界为

$$
p\,2^{p^2}\exp(-M\rho_p^2/2).
$$

由 [Hoeffding 不等式](https://doi.org/10.1080/01621459.1963.10500830)，任一指定子集上正偏差至少 $\rho_p/2$ 的概率至多为 $\exp(-M\rho_p^2/2)$。在所有子集上取最大值得绝对误差和的一半，再对各组取并界。取 $p=5,M=22000$ 得到小于 $0.0012$ 的保守上界。这里未计入相位漂移、系统误差和校准成本。
