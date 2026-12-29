# 对偶行列式的一阶全消失与二阶拼接

[对偶行列式](index.md) · [English](../../docs/dual/second-order.md) · [精确检验](../../checks/dual/quadratic.py)

在 $\mathbb C$ 上用逐项相乘再求和的双线性配对，不取共轭。双积重合方程的对偶算子满足

$$
 L_H(A)=A^TH-A\circ H,\quad D_n(H)=\det L_H,\qquad
 \langle L_H(A),B\rangle=\langle H,AB-A\circ B\rangle.
$$

若 $L_H$ 的余秩为 $k$，消去最大可逆子块后，局部方程只差一个可逆因子就等于一个常数项为零的 $k$ 阶矩阵的行列式。这个矩阵的一次项称为一阶压缩，在扰动方向 $Z$ 上给出右核和左核间的配对 $(A,B)\mapsto\langle Z,AB-A\circ B\rangle$。若配对恒为零，行列式的重数至少为 $2k$。

**定理。** 对每个 $n\ge8$，令

$$
 m=\lfloor n/2\rfloor,\quad a=\lceil m/2\rceil,\quad b=\lfloor m/2\rfloor,\quad
 k=(a-1)(b-1)=n^2/16+O(n).
$$

存在可逆且每一项都非零的 $H$，满足

$$
 \dim\ker L_H=k,\quad
 AB=A\circ B=0\quad(A\in\ker L_H,\ B\in\ker L_H^*),\qquad
 \operatorname{mult}_H D_n=2k.
$$

第 $2k$ 次的首项定义的超曲面是整的、正规的，只有典范奇点。行列式的局部胚也有此性质。定理在每一阶给出一族例子，未覆盖任意全非零矩阵。

## 1. 两个相同的矩形矩阵空间

用 $J$ 表示全一矩阵，设 $Q=J_m+\operatorname{diag}(2I_a,\tfrac12 I_b)$。则

$$
 \ker L_Q=\left\{A(C)=\begin{pmatrix}0&C\\2C^T&0\end{pmatrix}
                 : C\in M_{a,b},\ C\mathbf1=C^T\mathbf1=0\right\}.
$$

记列和为 $s_i$，对角增量为 $d_i$。方程为 $A_{ii}=s_i$，以及 $i\ne j$ 时 $A_{ij}=s_i+d_j A_{ji}$。跨组的方程迫使两组列和分别为常数 $u,-2u$。两组内部的非对角元分别为 $-u,-4u$，左下块为 $2C^T-2uJ$。于是 $C$ 的行和为 $(a-1+2b)u/2$，列和为 $4(b-1)u$。比较总和得

$$
 \big[a(a-1+2b)-8b(b-1)\big]u=0 .
$$

方括号内为 $b(7-5b)$ 或 $b(11-5b)$，对整数 $b\ge2$ 均非零。因此 $u=0$，反向代入即得所述的核。

置 $\delta=n-2m$，$p=m+\delta$，令 $E$ 把向量嵌入 $p$ 维空间的前 $m$ 个坐标。取

$$
 (P,R)=
 \begin{cases}
 (Q,Q)&\delta=0,\\
 \left(\begin{pmatrix}Q&\eta\mathbf1\\\eta\mathbf1^T&1\end{pmatrix},
             [Q\;\mathbf1]\right)&\delta=1,
 \end{cases}
 \qquad
 H_\tau=\begin{pmatrix}P&\tau J_{p,m}\\ R&Q\end{pmatrix}.
$$

需要补边时取充分小的非零实数 $\eta$。两对角块都正定，将参数取零即可看出一般的 $\tau$ 使 $H_\tau$ 可逆。

在矩形矩阵空间中取实正交归一基 $C_i$，写 $A_i=A(C_i)$，$\widehat A_i=EA_iE^T$。后者张成 $\ker L_P$。行列和为零保证补边后它们仍在核中。取 $\eta=0$ 时仅多出最后一个对角元的自由度。将其定为一，原有核坐标设为零，用固定的可逆子式消去其余变量。由左下方程得右上列 $-\eta Q^{-1}\mathbf1+O(\eta^2)$。最后一个标量方程的残差为 $-\eta^2\mathbf1^TQ^{-1}\mathbf1+O(\eta^3)$，故充分小的 $\eta\ne0$ 排除了多余方向。

由对称性可取转置矩阵为左核的基。对支撑在单组内、分量和为零的向量，$Q$ 和 $P$ 的相应部分在两组上的作用恰为乘以互为倒数的权重。特别有

$$
 \langle A_j^T,A_i\rangle=4\delta_{ij},\quad Q^{-1}A_iQ^{-1}=A_i,\quad
 A_i^T R P^{-1}=A_i^TE^T,\quad Q^{-1}A_i E^TP^{-1}=A_i E^T .
$$

## 2. 第一个非零项

将右上块记为 $T=\tau J_{p,m}$。把未知矩阵按行分成四块 $U,V,W,Z$，方程为

$$
 \begin{aligned}
 L_P(U)+W^TR&=0, & U^T T+W^TQ-V\circ T&=0,\\
 V^TP+Z^TR-W\circ R&=0, & L_Q(Z)+V^T T&=0 .
 \end{aligned}
$$

在 $\tau=0$，非对角块的方程给出 $W=0$ 和 $V^T=-Z^TRP^{-1}$。消去这两块及两对角算子的可逆部分，剩下一个在零附近正则的 $2k$ 阶矩阵。输入 $U,Z$ 用上述右核基，两对角方程分别直接与 $\widehat A_j^T,A_j^T$ 配对，不再归一化。

取 $Z=A_i$，则初始的 $V$ 为 $-EA_i$。令 $U$ 初值为零，在零处对 $\tau$ 求导得 $W'^TQ=-EA_i$，故 $W'^TR=-\widehat A_i$。于是约化矩阵右上块为 $G=-4\tau I_k+O(\tau^2)$。支撑在左上块的右核输入和支撑在右下块的左核输出都消去全一块，始终保留。因此只有 $G$ 这一块可能非零，且一般的 $\tau$ 使它可逆。两个核分居互不相交的对角块，两种乘积都为零。

令 $\tau=s^2$，给 $H_\tau$ 加上扰动

$$
 \epsilon\begin{pmatrix}
 E(zI+sX)E^T&zE\\0&zI+sY
 \end{pmatrix}.
$$

其中 $z$ 为标量，$X,Y$ 是独立的 $m$ 阶矩阵，仅在右上方 $a\times b$ 的矩形内取值。记小矩阵的一阶压缩为

$$
 C(X)_{ji}=\langle A_j^T,L_X(A_i)\rangle
        =-2\sum_{u,v}X_{u,a+v}(C_i)_{uv}(C_j)_{uv}.
$$

在这个矩形上只有逐项乘积有贡献。沿用约化坐标，展开得

$$
 \begin{pmatrix}
 \epsilon B_1+O(\epsilon^2)&G+O(\epsilon)\\
 \epsilon^2 N_2+O(\epsilon^3)&\epsilon F_1+O(\epsilon^2)
 \end{pmatrix}.
$$

左下块的一次项就是两核之间恒为零的一阶压缩。将下方各行与左侧各列分别除以 $\epsilon$，可知原行列式的 $2k$ 次项系数与上述四个首项块组成的行列式只差一个可逆因子。缩放后各块的极限为

$$
 B_1/s\longrightarrow C(X),\quad F_1/s\longrightarrow C(Y),\quad
 G/s^2\longrightarrow-4I_k,\quad N_2\longrightarrow-4z^2 I_k.
$$

计算两个对角极限时，变动 $\tau$ 引入的项是 $O(s^2)$，可固定扰动在 $\tau=0$ 处计算。输入 $U=\widehat A_i$ 时，一阶修正满足 $W_1^T Q=-z EA_i^T$，于是 $W_1^TR=-z\widehat A_i^T$ 抵消对角的标量项。输入 $Z=A_i$ 时，$zV^TE=-z A_i^T$ 给出另一处抵消。余下的一阶导数配对后为 $sC(X),sC(Y)$。

计算左下块时令 $s=0$，取左上输入。由于初始 $V$ 为零，右下未知块自身的核坐标也固定为零，该块没有一阶修正。因此

$$
 W_1=-zQ^{-1}A_i E^T,\qquad
 V_1^T=(W_1\circ R)P^{-1}=-z A_i E^T .
$$

在 $W_1$ 的支撑上 $R$ 的元素都为一。将 $zV_1^TE=-z^2 A_i$ 与 $A_j^T$ 配对即得最后一个极限。再把首项块矩阵的上方各行和右侧各列分别除以 $s$，行列式就特化为

$$
 \det\begin{pmatrix}C(X)&-4 I_k\\-4z^2I_k&C(Y)\end{pmatrix}
        =\det\big(C(Y)C(X)-16z^2 I_k\big).
$$

## 3. 两个行列式的拼接

多项式 $f(X)=\det C(X)$ 不可约，且对每个变量至多一次。由柯西–比内公式，单项式恰对应矩形空间上坐标泛函的各组基，每项系数都是某个子式的平方乘同一非零常数。这些基也就是 $K_{a,b}$ 的生成树的补集，因为 $a+b-1$ 条边上不存在非零环流恰好等价于这些边组成一棵树。

若能分解，齐次因子的变量集必互不相交，每组基从各集中选出的个数也就固定。最小线性依赖组不能跨越这种划分。否则删去其中一项，把其余项扩成基，再用删去项换下依赖组中属于另一集合的一项，便改变了计数。每行的和都是最小依赖关系，因为任一零和行都能用第二行平衡。列也一样，因此所有变量都在同一因子中。由[多仿射多项式定理](foundations.md)，$f=0$ 只有有理奇点。

**拼接引理。** 对任意像中含单位阵的线性方阵族 $C$，若 $f=\det C$ 定义的超曲面是整的且只有有理奇点，则下式也具有相同性质。

$$
 P(X,Y,w)=\det(C(Y)C(X)-w^2 I).
$$

事实上 $P(X,Y,0)=f(X)f(Y)$，不可约的交集 $T=\{f(X)=f(Y)=w=0\}$ 包含在奇异集中。取满足 $C(e)=I$ 的 $e$。沿 $e$ 的方向导数在 $e$ 处非零，且次数比原多项式 $f$ 低，故不可能在 $f$ 的零集上处处为零。选一个导数非零的零点 $X_*$。此时 $C(X_*)$ 的零特征值为单根，平方后仍为单根。因此在 $X=Y=X_*$ 处 $w^2$ 的系数非零，横截 $T$ 的黑塞矩阵秩为三，从而 $T$ 是奇异集的一个分支。

设环境维数为 $M$。假设 $P=0$ 上以奇异点为中心的长度 $l$ 截断解有一个维数至少为 $(M-1)l$ 的分支。其中心的闭包 $S$ 不可约。由齐次性，同时缩放所有变量保持这个分支并把它收缩到零。因此加上 $w(t)=0\bmod t^l$ 后维数至少是 $(M-2)l$。若 $S\subseteq\{w=0\}$，下界还多一维。

在这个截面上，必有某个 $0\le h\le l$ 使 $\operatorname{ord} f(X(t))\ge h$ 且 $\operatorname{ord} f(Y(t))\ge l-h$。对于每个 $h$，分别对两个因子使用[截断解判据](foundations.md)，再放开未用的高次系数，得到的乘积不可约且维数为 $(M-2)l$。等号要求截面包含一整个这样的乘积。若取端点，就会包含 $P=0$ 的光滑中心，矛盾。其余情形下 $S$ 包含 $T$，故二者相等。这又使下界多出一维，仍矛盾。所得严格维数界在长度二时保证余维一正则，结合超曲面的性质即得正规性。各齐次分支都经过原点，故超曲面为整。所有长度的严格界便证明了引理。

在这里将每个矩形变量取为 $-1/2$ 就得到单位阵。取 $w=4z$ 应用引理，极限多项式非零，其零集只有有理奇点。由[形变与截面提升](foundations.md)，一般非零 $s$ 对应的截面、完整首项及原方程的局部胚依次具有此性质。特别地，第 $2k$ 次项非零，定理得证。

## 4. 一份具体的重数证书

在 $n=41$ 时取 $\eta=3,\ \tau=2$。给[检验程序](../../checks/dual/quadratic.py)传入 $(20,1)$，它在模 $1009$ 下检验 $H_\tau$ 可逆，通过加边消元验证余秩恰为 $81$，并检验沿单位阵方向的二阶压缩可逆。非零子式可提升至特征零，而支撑互不相交保证一阶压缩严格为零。因此重数为 $162$。这份证书核实了指定参数处的重数，典范性的证明使用一般参数。
