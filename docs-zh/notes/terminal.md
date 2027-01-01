# 任意阶的可逆解与终端奇点

[专题目录](index.md) · [复算说明](../reproducing.md) · [English](../../docs/notes/terminal.md)

下面 $n=6$ 的例子局部维数为 $36$，切空间维数为 $40$，重数为 $16$。两张矩阵都可逆，每一格都非零。仅一个局部分支就有这么大的切空间。

**定理。** 在复数域上令 $\Phi(A,B)=AB-A\circ B$。每个 $n\ge4$ 的 $\Phi^{-1}(0)$ 中都存在这样一对矩阵，满足

$$
c=n^2-\operatorname{rank}d\Phi=\left\lfloor (n-2)^2/4\right\rfloor,\qquad
\dim T=n^2+c,\qquad \operatorname{mult}=2^c.
$$

该点是维数 $n^2$ 的完全交终端奇点。普通切锥为切空间内 $c$ 个二次式的整完全交。将 $A$ 各行和 $B$ 各列射影化后，两个维数各减 $2n$，其余局部结论保持。这里的余秩针对原方程的微分，尚未断言它达到最大值。

终端性的含义是正规局部空间的典范除子为有理 Cartier 除子，且其上每个例外除子的差异都严格为正。证明把局部问题化到经典的矩阵零乘积。很高的重数仍然允许这样的化简。

## 一、构造矩形

更一般地，每个有序分拆 $n=k+l$，只要 $k,l\ge2$，都能构造出 $c=(k-1)(l-1)$ 的例子。让两块大小尽量接近即得定理。记 $J$ 为相应尺寸的全一块，取

$$
a=\frac1{2k},\quad b=\frac1{2l},\quad C=(k-1)a^2,\quad D=(l-1)b^2,\quad H=1+aD+bC,
$$

$$
A=\begin{pmatrix}I-aJ&J\\ U&I+bJ\end{pmatrix},\qquad
B=\begin{pmatrix}I+aJ&J\\ V&I-bJ\end{pmatrix}.
$$

右上块的乘积为 $(2-ak-bl)J=J$。对角两块要求 $V$ 列和为 $C$，$U$ 行和为 $D$。于是左下乘积为 $U+V+(aD+bC)J$。还需选择 $w=J-U$，使

$$
J-V=H/w,\qquad \operatorname{rank}(H/w^2)>1 .
$$

这里逐项相除、逐项乘方。第一个条件给出原等式，第二个条件用来保证局部消元时其余三块的自由度。令

$$
t=1-D/k,\qquad s=t(1-C/l)/H.
$$

由于 $C,D\le1/16$ 且 $a,b\le1/4$，有 $1>s\ge(31/32)^2/(33/32)>9/10$。把行和列各自尽量等分为两组。记首组行数占比为 $f$，首组列数与次组列数之比为 $q$。

$$
f=\lfloor l/2\rfloor/l,\qquad q=\lfloor k/2\rfloor/\lceil k/2\rceil,\qquad
\alpha=s+f-1,\quad\beta=s-f,\quad L=(q-1)(1-s)/q .
$$

在四个矩形内分别填入常值，参数满足

$$
w=t\begin{pmatrix}1+x&1-qx\\1+y&1-qy\end{pmatrix},
\qquad xy=\frac{1-s}{sq},\qquad \alpha x+\beta y=L .
$$

方程有非实解 $x,y$。事实上 $1/3\le f\le1/2$ 且 $1/2\le q\le1$，故 $\alpha,\beta>1/5$ 且 $|L|\le1-s$。关于 $x$ 的二次式判别式为 $L^2-4\alpha\beta(1-s)/(sq)<0$。两实部 $\operatorname{Re}x=L/(2\alpha)$ 和 $\operatorname{Re}y=L/(2\beta)$ 都在 $(-1/4,0]$。

行和为 $kt=k-D$。当 $z=1,-q$ 时，下式移到左侧并清分母所得的分子是 $sxy(z-1)(z+q)$，故为零。因此 $H/w$ 的列和为 $l-C$。

$$
s=\frac f{1+zx}+\frac{1-f}{1+zy}.
$$

两个乘积 $(1+x)(1-qy)$ 与 $(1-qx)(1+y)$ 之差为 $(1+q)(x-y)\ne0$。两者的实部都至少为 $3/4-(1-s)/s>0$，也不互为相反数。故平方不同，秩条件成立。

两张矩阵均逐项非零。对 $A$ 左上块和 $B$ 右下块分别取舒尔补得到 $I+(b-2D)J$ 与 $I+(a-2C)J$。各自唯一可能异于一的特征值为 $1+1/(2l)$ 与 $1+1/(2k)$，两张矩阵均可逆。

## 二、消去三个块

将增量分块为

$$
X=\begin{pmatrix}E&R\\ X_{21}&X_{22}\end{pmatrix},\qquad
Y=\begin{pmatrix}Y_{11}&S\\ Y_{21}&T\end{pmatrix}.
$$

右上只涉及 $E,R,S,T$。其余三块对剩余变量的微分满射。先用 $Y_{11}$ 的各列解左上，再用 $X_{22}$ 的各行解右下。对应算子为

$$
(1+a)I_k-e_je_j^t-aJ,\qquad(1+b)I_l-e_ie_i^t-bJ .
$$

第一式由行列式引理得到非零因子 $1-a(1/a+(k-1)/(1+a))$。第二式同理。再取行和为零的 $X_{21}$ 和列和为零的 $Y_{21}$，已解出的两块不变，左下增量为

$$
(J-V)\circ X_{21}+(J-U)\circ Y_{21}.
$$

若非零 $Z$ 在逐项配对下消去这个像，则 $Z\circ(J-V)$ 逐行恒定，$Z\circ(J-U)$ 逐列恒定。权重均非零，一个非零项迫使全表非零。相除即知比值表 $H/w^2$ 秩一，矛盾。

用隐函数定理消元，除光滑自由坐标外只余下列精确方程，其中 $\mathbf1$ 是相应长度的全一列。

$$
(E\mathbf1-bR\mathbf1)\mathbf1^t+
\mathbf1(\mathbf1^tT-a\mathbf1^tS)+ES+RT-R\circ S=0.
$$

线性像是行常数与列常数之和，维数为 $k+l-1$。于是 $c=kl-(k+l-1)=(k-1)(l-1)$。

## 三、分离两种消失阶数

记 $P=I_k-J/k$, $Q=I_l-J/l$。线性像是 $M\mapsto PMQ$ 的核。消去独立线性方程，取 $EP,QT,R,S,h$ 为自由坐标。线性关系含一个标量 $h$，具体为

$$
E\mathbf1=bR\mathbf1+h\mathbf1,\qquad
\mathbf1^tT=a\mathbf1^t S-h\mathbf1^t.
$$

这些关系的修正从普通二次开始。投影消去整个线性部分，修正对剩余方程的贡献从三次开始。完整的二次部分为

$$
(PEP)(PSQ)+(PRQ)(QTQ)
+\frac1{kl}(PR\mathbf1)(\mathbf1^t SQ)-P(R\circ S)Q.
$$

这里 $b/k+a/l=1/(kl)$。每个障碍方向都能取到。给定 $Z=PZQ$，取 $E=P,S=Z,R=T=0$，再补齐其余三块得到切向量。二次取值为 $Z$，非零时该速度不能延伸到二阶。

给 $EP,QT$ 权二，给 $R,S,h$ 权三。普通三次及以上的项权至少六。只有前两个乘积为权五。令 $r=k-1,u=l-1$，在两个零和空间中取基。四个压缩块是相互独立的坐标。拼接后首项方程就是

$$
MN=0,\quad M=(PEP\ \ PRQ)\in\operatorname{Mat}_{r,r+u},
\qquad N=\begin{pmatrix}PSQ\\QTQ\end{pmatrix}\in\operatorname{Mat}_{r+u,u}.
$$

## 四、小解消与原局部空间

背景见 [De Concini 与 Strickland 的复形簇研究](https://iris.uniroma1.it/handle/11573/454036)。这里直接处理所需尺寸。加入维数为 $u$ 的子空间 $L$，满足 $\operatorname{im}N\subseteq L\subseteq\ker M$。关联空间是 Grassmann 簇上的向量丛，总维数 $ru+r^2+u^2$。忘掉 $L$ 是射影满射，在任一矩阵满秩处有正则逆。

因此像不可约，余维为 $ru$。这 $ru$ 个方程构成完全交，一般点光滑，因而约化。每个丛纤维上两张映射由独立方阵表示，同时降秩的部分余维为二。故像在余维一处正则，由完全交性质知其正规。此光滑解消无例外除子。底空间为 Gorenstein，故其典范类拉回为解消空间的典范类。底空间上方的每个例外除子在光滑解消上的中心仍有余维至少二，差异为正。零乘积簇因此终端。

将每个坐标乘以参数 $z$ 的相应权次，剩余方程各除以 $z^5$。该族在零处解析，中心纤维是上述完全交乘光滑因子。在环境正则局部环里，先取 $z$ 再取这些方程构成正则序列。换序说明 $z$ 在总空间上为非零因子，在参数的离散赋值环上无挠，因而平坦，中心纤维为 Cartier 除子。

由 [Fujino 定理 1.1](https://www.math.kyoto-u.ac.jp/~fujino/deformations5.pdf)，总空间在该中心点附近终端。对 $z\ne0$，沿零截面反向缩放，局部得到原空间乘一条光滑曲线。例外除子与光滑曲线相乘后差异不变，故终端性可下降。正则序列同时给出所述维数。行列缩放在局部可拆出光滑代数环面。

只对普通二次项施行同样的加权变形，中心纤维完全相同。因此二次式在顶点定义整完全交，由齐次性知全锥亦然。二次初形构成正则序列，故生成普通初理想。具体地，每一步商环中，分次环上的非零因子使得乘以其提升时阶数相加，故伴随分次环就是对这些二次式取商。其 Hilbert 级数为

$$
\frac{(1-t^2)^c}{(1-t)^{n^2+c}}=\frac{(1+t)^c}{(1-t)^{n^2}} .
$$

由此得到重数。该论证只覆盖所构造的点。[归纳路线](coverage.md)中对所有奇点的控制仍未完成。[精确复算](../../checks/terminal_blocks.py)直接计算了十阶以内的原方程雅可比。

## 五、局部化简的适用范围

上述小解消用于加权极限。普通切锥还保留两项。这里并未给出原奇点的小解消。

若两张矩阵右上块都是 $J$，其余三块的微分满足第二节的满射条件，且 $A_{11}=I+\mathbf1 v^t$, $B_{22}=I+d\mathbf1^t$ 和 $1+\sum v_i+\sum d_j=0$，上述计算仍适用。线性约束改为

$$
E\mathbf1+Rd=h\mathbf1,\qquad \mathbf1^tT+v^t S=-h\mathbf1^t .
$$

第三节的普通交叉项变为 $-(PRd)(\mathbf1^t SQ)/k-(PR\mathbf1)(v^t SQ)/l$，权仍为六。要实现 $Z=PZQ$，取 $E=P,R=0,S=Z,T=-\mathbf1 v^tZ/l$。这个取法满足新约束，二次取值仍为 $Z$。
