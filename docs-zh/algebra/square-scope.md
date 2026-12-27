# 平方判据与秩维等式的适用范围

[研究目录](../README.md) · D028 · [适用范围与复现](../reproducing.md) · [English](../../docs/algebra/square-scope.md)

全篇在域 $F$ 上讨论。重合方程给出

$$
R(A)=\{X:AX=A\circ X\},\quad M_j=A-\operatorname{diag}(Ae_j),\quad K_j=\ker M_j.
$$

先把 $K_j\le F^n$ 换成任意子空间，记

$$
\mathcal S=\bigoplus_{j=1}^n K_j e_j^T,\quad
J=\{j:K_j\ne0\},\quad m=|J|,\quad
r=\max_{X\in\mathcal S}\operatorname{rank}X,\quad d=\dim\mathcal S .
$$

这个直和是在矩阵空间里取的。不同的 $K_j$ 在 $F^n$ 中可以相交，甚至相等。除专门说明外，$H$ 是同一个固定的环境矩阵，允许奇异，**无须属于** $\mathcal S$。称乘法有单位时要求 $\mathcal S\ne0$ 且单位 $B\in\mathcal S$。

## 1　平方判据到底用了什么

### 1.1　两列就够，特征二也成立

写 $Q_H(X)=XHX$。下列条件等价。

$$
\begin{aligned}
&\forall X,Y\in\mathcal S,\quad XHY\in\mathcal S \\
\iff{}&\forall X\in\mathcal S,\quad Q_H(X)\in\mathcal S\\
\iff{}&\text{只检验至多两列非零的 }X\text{ 即全部通过}\\
\iff{}&e_i^THK_j\ne0\ \Longrightarrow\ K_i\subseteq K_j\qquad(\forall i,j).
\end{aligned}
$$

**证明。** 前两步直接。对 $i\ne j$，取 $x\in K_i,y\in K_j$，令 $Z=xe_i^T+ye_j^T$。则

$$
Q_H(Z)e_j=(e_i^THy)x+(e_j^THy)y.
$$

左端与第二项同属 $K_j$。若第一个系数非零，就能推出所有 $x\in K_i$ 都属于 $K_j$。反过来，$(XHY)e_j=\sum_i(e_i^THy_j)x_i$ 的每一项都在 $K_j$ 中。证毕。

这里没有把 $XHY+YHX$ 除以二。混合项分别落在不同列，故能分开。固定每个 $K_i$ 的一组基后，逐对检查不同列的两个基向量之和即可，最多检验 $\sum_{i<j}\dim K_i\dim K_j$ 次。单列矩阵的平方总是自身的倍数，无法见证失败。

右乘保持 $\mathcal S$ 的矩阵恰为

$$
\mathcal P=\{T:t_{ij}=0\text{ 若 }K_i\not\subseteq K_j\}.
$$

必要性用 $xe_i^T$ 单独测试，充分性逐列求和。包含关系具有自反性、传递性，因此 $\mathcal P$ 是含单位的结构矩阵代数。所有可行 $H$ 构成线性空间，维数正好是

$$
\sum_{i=1}^n\left(n-\dim\sum_{j:K_i\not\subseteq K_j} K_j\right).
$$

因为第 $i$ 行只须消掉括号中的子空间，各行条件独立。第 27 篇定理 1 及其右乘判据通过。

### 1.2　平方判据比一般的极化多了哪一步

只要求空间由秩一矩阵张成仍不够。任意域上，二阶对称矩阵空间由 $E_{11},E_{22},\mathbf1\mathbf1^T$ 张成。取 $H=I$，每个平方对称，而 $E_{11}\mathbf1\mathbf1^T$ 不对称。这也给出最小阶反例。

还可以把充分条件说得更宽。假设一个矩阵空间由秩一矩阵张成，并可由一族标量方程 $f^TXg=0$ 精确刻画。则它也满足平方判据。对秩一生成元 $U=uv^T,V=st^T$，若某条方程上 $f^TUHVg\ne0$，必有 $f^Tu\ne0,t^Tg\ne0$。由 $f^TUg=f^TVg=0$ 得 $v^Tg=f^Ts=0$。于是 $f^TVHUg=0$，与 $Q_H(U+V)-Q_H(U)-Q_H(V)$ 满足该方程矛盾。对生成元再用双线性即可。

按列约束时可取 $g=e_j$，使 $f$ 遍历消掉 $K_j$ 的线性泛函。这个证明连固定的列坐标也能删掉。上面的对称矩阵反例无法用这类方程刻画，因其唯一定义方程 $x_{12}-x_{21}=0$ 的系数矩阵秩为二。

### 1.3　系数相等判据实际依赖的结构

令 $P,Q$ 为两张互不相关的矩阵，$q_j=Qe_j$。改为

$$
PX=Q\circ X,\qquad K_j=\ker(P-\operatorname{diag}q_j).
$$

记 $S$ 为解空间中可以非零的位置的并。对 $x\in K_i$ 有

$$
(P-\operatorname{diag}q_j)x=(q_i-q_j)\circ x .
$$

故 $K_i\subseteq K_j$ 当且仅当对每个 $(p,i)\in S$ 都有 $q_{pi}=q_{pj}$。代入 $H=I$ 得

$$
\boxed{\quad\text{乘法封闭}\iff
 (p,i),(i,j)\in S\ \Longrightarrow\ q_{pi}=q_{pj}.\quad}
$$

若失败，选 $x\in K_i,y\in K_j$ 使 $x_py_i\ne0$。因 $i\ne j$，拼成的 $Z=xe_i^T+ye_j^T$ 满足

$$
(PZ^2-Q\circ Z^2)_{pj}=(q_{pi}-q_{pj})x_p y_i\ne0.
$$

这里依赖各个核来自同一个左乘算子减去不同的对角阵。左端的 $P$ 在相减时消掉了。**直到把 $q_{pi},q_{pj}$ 读成 $A$ 的元素，才需要置 $P=Q=A$。** 给出这个等价式后仍须求出 $S$，不能把它换成 $A$ 的非零位置。

第 27 篇定理 2 的反例 $A=\left(\begin{smallmatrix}1&0\\1&2\end{smallmatrix}\right)$、$Z=\left(\begin{smallmatrix}-1&0\\1&1\end{smallmatrix}\right)$ 满足 $AZ=A\circ Z$、$Z^2=I$、$(AI-A\circ I)_{21}=1$，包括特征二。

**两个推论均成立。** 有可逆解且普通平方封闭时，由乘法封闭和 Cayley–Hamilton 得 $I\in R(A)$，故 $A$ 对角。反向按行代入。若 $S$ 是全表，普通平方封闭等价于 $A$ 所有列相同。两项条件同时满足时，$n\ge2$ 才能推出 $A=0$。一阶时每个 $A$ 都有 $R(A)=F$。在一般 $P,Q$ 情形，$I$ 为解只给出 $P=\operatorname{diag}(q_{11},\ldots,q_{nn})$，不会迫使 $Q$ 对角。

## 2　$r=d$ 的实质

### 2.1　可独立截列的版本

$$
d-r=\underbrace{\sum_{j\in J}(\dim K_j-1)}_{d-m}
     +\underbrace{\max_{I\subseteq J}
       \left(|I|-\dim\sum_{j\in I}K_j\right)}_{m-r}.
$$

第一项逐列计数，第二项来自 [Rado 独立代表定理](https://doi.org/10.1093/qmath/os-13.1.83)。具体地，记右端的最大亏数为 $h$。把各 $K_j$ 的一组基分别添上同一组 $h$ 个辅助向量，它们是外加直和空间的一组基。对每个非空指标集 $I$，新秩至少为 $|I|$。由独立代表定理可选出 $m$ 个独立代表，其中至多 $h$ 个为辅助向量。因此可达秩至少 $m-h$。反向只需将 $I$ 内外的代表分开计数，取达到最大亏数的指标集即得。只判断等号时完全用不到最大秩公式。由 $r\le m\le d$ 得

$$
r=d\iff
\text{各非零 }K_j\text{ 均为一维，且这些直线的和为直和。}
$$

按下标计数。两列给出同一条非零直线时等号失败。行和条件的内容也很明确。映射 $X\mapsto X\mathbf1$ 就是 $\bigoplus_j K_j\to F^n$ 的求和映射。单射等价于各列空间直和，**单射本身不保证一维**。取 $A=\operatorname{diag}(1,\mathbf1_2\mathbf1_2^T)$，则 $K_1=\langle e_1,e_2-e_3\rangle$，$K_2=K_3=0$。行和映射单射而 $r=1<d=2$。第 27 篇定理 3 第四条保留 $d=m$ 确有必要。第 26 篇定理 1 则有 $m=n$，单射自动给出 $n=m\le d\le n$。

### 2.2　更一般的等价定理

**命题。** 任意非零矩阵线性空间 $\mathcal T\subseteq M_n(F)$，若由秩一矩阵张成，记 $r$ 为其最大秩，$d$ 为其维数。下列三条等价。

1. $r=d$。
2. 经独立的可逆行变换和列变换，它化为 $\{\operatorname{diag}(t_1,\ldots,t_d,0,\ldots,0)\}$。
3. 存在固定 $H\in M_n(F)$，使 $XHY$ 在 $\mathcal T$ 上封闭、交换、有双侧单位元。

**证明。** 取秩一基 $L_i=u_iv_i^T$，令 $U=[u_1,\ldots,u_d]$，$V=[v_1,\ldots,v_d]$。每个元素都可表示为

$$
X=U\operatorname{diag}(t_1,\ldots,t_d)V^T.
$$

若有秩 $d$ 的 $X$，则 $U,V$ 均列满秩。两边分别换基即得 2。反过来，两族向量各自独立时，取全部 $t_i=1$ 即得秩 $d$。再取 $H$ 满足 $V^THU=I_d$，可由补基构造，甚至能取可逆的 $H$。由

$$
L_iHL_j=\delta_{ij}L_i
$$

得交换乘法，单位元为 $\sum_iL_i$。

最后假设 3。若 $i\ne j$，则 $L_iHL_j=L_jHL_i$。若这个矩阵非零，它的列空间同时为 $Fu_i,Fu_j$，行空间同时为 $Fv_i^T,Fv_j^T$，这会使两个基元成比例。因此异指标乘积全为零。把单位写成 $B=\sum_i b_i L_i$，由 $L_iHB=L_i$ 得

$$
b_i v_i^THu_i=1,\qquad v_i^THu_j=0\quad(i\ne j).
$$

所以 $V^THU$ 是可逆对角阵，两族向量都独立。证毕。

上述反向证明只用了交换律和单位元。给定秩一基时，这两条已推出封闭性。$R(A)$ 自动有秩一基，分别取每个 $K_j$ 的基并放在单列即可。

**删去秩一生成后的两个反例。**

- 取 $\mathcal T=FI_2,H=I_2$，有交换乘法和单位，但 $r=2,d=1$。即使有秩一生成，若删去单位要求，$H=0$ 也总给出交换的零乘法。
- 反方向最小阶为三。$\mathcal T=\operatorname{span}(I_3,E_{12},E_{23})$ 满足 $r=d=3$。若有单位 $B$，代入 $I_3$ 得 $H=B^{-1}$，因而 $h_{22}\ne0$，但 $E_{12}HE_{23}=h_{22}E_{13}\notin\mathcal T$。二阶时 $r=d=1$ 显然成立。若 $r=d=2$，取可逆 $B\in\mathcal T$，$B^{-1}\mathcal T$ 为含 $I$ 的二维空间 $\operatorname{span}(I,T)$，由二阶 Cayley–Hamilton 即为交换代数。

### 2.3　等式成立时可选的乘法有多少

在上面的秩一基下，$r=d$ 时封闭当且仅当 $V^THU$ 对角。因为 $i\ne j$ 时，$u_iv_j^T$ 在独立换基后是非对角矩阵单位，不能落在 $\mathcal T$。写 $V^THU=\operatorname{diag}(\lambda_i)$，则

$$
(s*t)_i=\lambda_i s_i t_i,\qquad
\text{有单位}\iff\prod_i\lambda_i\ne0,\qquad
B=\sum_i\lambda_i^{-1}L_i.
$$

映射 $H\mapsto V^THU$ 满射。故使乘法封闭的 $H$ 共 $n^2-d(d-1)$ 维。在 $\mathbb F_q$ 上，其中恰有 $(q-1)^d q^{n^2-d^2}$ 个使乘法带单位。特别地，$r=d$ 保证存在可用的 $H$，对预先给定的 $H=I$ 并无保证。

## 3　量词修订与一般带单位乘法

### 3.1　若把 $H$ 也限定为搭档，原命题会变假

第 27 篇第 3 节开头建议改成

> 只考虑 $R(A)\ne0$。允许选取一个固定的 $H\in M_n(F)$，另选 $B\in R(A)$ 作双侧单位元。二者均不预设可逆。所有乘积使用同一个 $H$。

第 27 篇自己的实数例子已经能排除另一种读法。令

$$
A=\begin{pmatrix}3&1&1\\1&3&1\\1&1&1\end{pmatrix},\quad
B=\begin{pmatrix}1&-1&0\\-1&1&0\\1&1&0\end{pmatrix},\quad
H_0=\tfrac12\begin{pmatrix}1&0&1\\-1&0&1\\0&0&0\end{pmatrix}.
$$

三个核维数为 $1,1,0$，$R(A)=\{B\operatorname{diag}(s,t,0)\}$。$H_0B=\operatorname{diag}(1,1,0)$，所以 $B$ 确实是单位。但每个 $H\in R(A)$ 都满足 $He_3=0$，而 $b_1+b_2=2e_3$。故对任意候选单位 $B'\in R(A)$，$\operatorname{rank}(HB')\le1$。右单位条件 $XHB'=X$ 逐列测试，要求 $HB'$ 的前两行分别为 $e_1^T,e_2^T$，矛盾。

### 3.2　第 27 篇定理 4 的两个关键步骤

对每个不同的非零列空间 $W$ 记

$$
U=\sum_i K_i,\quad W_-=\sum_{i:K_i\subsetneq W}K_i,\quad
c(W)=\#\{i:K_i=W\}.
$$

设 $\mathcal S\ne0$。带双侧单位的封闭乘法存在，当且仅当

$$
\dim U=m,\qquad \dim W-\dim W_-=c(W)\quad(\text{每个 }W).
$$

**必要性。** 右单位给出 $e_i^THB=e_i^T$ 对所有 $i\in J$ 成立，故活跃列 $b_i$ 独立。左单位给出 $BH|_U=I_U$，所以这些列张成 $U$。平方判据保证

$$
K_j=\operatorname{span}\{b_i:i\in J,\ K_i\subseteq K_j\}.
$$

其中从左到右用 $y=BHy$ 展开，从右到左用 $b_i\in K_i$。由此 $W_-$ 恰由严格较小的那些下标对应的 $b_i$ 张成，扣去这些独立向量便得 $c(W)$。

**充分性。** 按维数递增，在每个 $W$ 中选出 $c(W)$ 个向量，其像给出 $W/W_-$ 的一组基。归纳可知较小空间选出的向量张成 $W_-$，所以按包含关系选出的向量张成每个 $W$。此时还不能直接断言它们独立。最后所有 $m$ 个向量张成 $m$ 维的 $U$，独立性才成立。令 $Hb_i=e_i$ 并作任意延拓即得双侧单位和封闭性。原稿用到了这一步，没有遗漏。

还可明确写出所得代数。设 $\widetilde B$ 的列是活跃 $b_i$，每个 $X\in\mathcal S$ 的活跃部分写成 $\widetilde B C_X$。则

$$
(C_X)_{ij}=0\text{ 若 }K_i\not\subseteq K_j,\qquad C_{XHY}=C_XC_Y.
$$

所有允许位置可独立填写。这把存在性与最终得到的结构矩阵代数分开了。

两条维数条件缺一不可。例如 $K_1=K_2=\langle e_1\rangle,K_3=\langle e_2,e_3\rangle$ 满足 $\dim U=m$，重数不符。反之，三条互异的共面直线满足每一条局部条件，$\dim U=2<3$。后一个例子正由第 26 篇第 3 节实现。
