# 同一套二次坐标，两种提升代价

**工作稿 · 构造** · [提升判据](lifting.md) · [二次坐标](../../paper/coordinates.md) · [程序](../../checks/lifts/block_pencil.py) · [English](../../docs/notes/chord-chart.md)

指定两个不同指标 $p,q$，其余指标任意排在前面。对 $n\ge4$ 令 $m=n-2$，使用 $n^2$ 个自由输入

$$
R\in\mathbb C^{m\times m},\quad L\in\mathbb C^{2\times m},\quad
Y\in\mathbb C^{m\times2},\quad \kappa,h,\ell,r\in\mathbb C.
$$

## 1. 同时求出可见部分

第一矩阵的可见行为 $[X\ Y]$，第二矩阵的可见列为 $G=\binom RL$。独立求解每条行方程，形成两侧核基。这里 $s,t=1,2$ 表示末两指标，$e_s$ 为二维标准基。

$$
Z_i=-L(R-\operatorname{diag}G_{i*})^{-1},\qquad X_{i*}=Y_{i*}Z_i\quad(i\le m),
$$
$$
P_s=\binom{Z_{m+s}^T}{I_2},\qquad Q_s=\binom{-(X-\operatorname{diag}Y_{*s})^{-1}Y}{I_2}.
$$

对全部 $n$ 行计算 $Z_i$。顶部行方程为 $X_{i*}(R-\operatorname{diag}G_{i*})=-Y_{i*}L$，同一方程及其转置给出核基。

## 2. 四个运动向量

$$
\begin{pmatrix}M&N\\O&D\end{pmatrix}=(P_s^TQ_t-e_te_s^T)_{st},\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$
$$
U=(I_2+\kappa JM^T)^{-1},\quad V=I_2-U,\quad W=\ell JOV,\quad T=rJN^TU.
$$
$$
C=W^TDT,\quad (a,b,c)=(C_{22},C_{12}+C_{21},C_{11}),\quad\Delta=b^2-4ac.
$$

将 $A$ 的末两行转置，再与 $B$ 的末两列依次竖排。关于 $w$ 的常数项与一次项分别是下式两列

$$
\begin{pmatrix}P_1U\\P_2W\\Q_1V\\Q_2T\end{pmatrix}
h\begin{pmatrix}1&0\\-b/(2a)&1/(2a)\end{pmatrix}.
$$

由 $V=\kappa JM^TU$ 和 $J$ 的交替性，四条余下方程中有三条恒成立。最后一条将 $C$ 配对在 $h(1,(w-b)/(2a))^T$ 上。于是

$$
F(A,B)=\frac{h^2}{4a}(w^2-\Delta)E_{qq}.
$$

要求所写逆存在，可见方向非零，四配对可逆且 $\kappa h\ell r a\Delta\ne0$。一般二重补全使用上方预印本第 3–4 节。反解时，记两条新行转置后的末两坐标为 $x,u$，两列对应坐标为 $y,v$。由下式读回尺度及参数

$$
y=\kappa JM^Tx,\quad u=\ell JOy,\quad v=rJN^Tx,\quad h=(x+y)_1,\quad w=2a(x+y)_2/h+b .
$$

可见指标没有固定次序。在公共图册内，交换并转置两侧使输入变为 $(X^T,Y^T,L^T,-1/(\kappa\det M),h,r,\ell)$，可用 $JMJM^T=-\det(M)I$ 验证。程序也可按对角值和互换位置上的数值比较，分段选择指标。在不可约输入空间上，这类比较并非单套有理运算。非零有理秩一误差的一般支撑为矩形，在所有同步置换下等变迫使两个指标投影都取全集，故一套有理式无法等变选出单格。

## 3. 两个四阶算例

先取 $(\kappa,h,\ell,r)=(-1,1,1,1)$ 及

$$
R=\begin{pmatrix}1&4\\-1&1\end{pmatrix},\quad L=\begin{pmatrix}1&-1\\1&3\end{pmatrix},\quad Y=\begin{pmatrix}0&1\\1&3\end{pmatrix}.
$$
$$
F=-\tfrac23(w^2-171/400)E_{44},\qquad H=(6400w^2-10560w+4329)/18 .
$$

函数 $H$ 的两个根都在两精确端点所夹实线段之外。每个内部点有效补全都要增加两阶。

再取 $(\kappa,h,\ell,r)=(2,1,1,3)$ 和 $w=-10z-5/2$。可见块从下式直接读取

$$
A=\begin{pmatrix}0&0&-1&-1\\1&1&-1&-2\\1-z&z-1&-z&-1\\-3z-3&-z-1&8-2z&9-z\end{pmatrix},
\quad B=\begin{pmatrix}1&1&3-z&7-4z\\1&-1&1-z&2-2z\\-1&-1&z+1&2z+1\\1&1&2-2z&6-6z\end{pmatrix}.
$$

此时 $H=0$ 恒成立。取 $\alpha=2z+3,\beta=5-5z$，第一矩阵右上列和第二矩阵左下行分别取 $\alpha e_4,\beta e_4^T$，抵消误差 $F=-\alpha\beta E_{44}$。新增的完整行列取

$$
(5z-15,0,5z+5,20,16-2z),\qquad(\alpha,0,-\alpha,\alpha,4z+5)^T .
$$

直接相乘得到一条五阶有效解直线，包含两个端点。[符号复算](../../checks/lifts/verify_scale_cover.py)保留参数逐格检验。

## 实区间的限制

第一例中，所有内部点都不能有效增一阶。这个结论依赖参数。保留第一例的可见块，只改 $\kappa=-1/2$. 此时

$$
\Delta=684/4225,\qquad H(w)=46475w^2/108-1300w/9+32/3 .
$$

在 $0,1/6,1/3$ 处符号依次为正、负、正，三个点都在两精确端点之间。因此有两个内部点可以有效增一阶，整条线仍不能统一增一阶。
