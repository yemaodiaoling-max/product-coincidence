# 从循环行列式中消去两个变量

[专题目录](index.md) · [复算说明](../reproducing.md) · [English](../../docs/notes/circulant.md)

常向量全一是逐项乘法的单位元，单位脉冲是卷积的单位元。把这两个方向同时拆出来，原来的系数提取就能分成二次式消元和一次特征多项式计算。

## 待求系数

取素数 $p\ge5$，指标属于 $\mathbf F_p$，记 $q=p-1$、$m=p-2$、$h=q/2$。给定向量 $w$，定义算子

$$
D_x(w)y=w*y-w\circ y+x(\sum w_i)(\sum y_i)\mathbf1,\qquad
(w*y)_a=\sum_i w_i y_{a-i}.
$$

在 $x=0$ 时，这个算子比较循环矩阵与其首列构成的对角阵，恰是双积重合方程的首列检验。要计算的多项式为

$$
C_p(x)=\left[\prod_i w_i^q\right]\det(D_x(w))^q .
$$

最高项系数在素域可逆换元下不变。模去所有 $w_i^p$ 后，剪切与置换保持最高单项式，缩放则乘以非零元的 $q$ 次幂，也就是一。这些变换生成一般线性群。输入、输出换基引入的行列式因子取 $q$ 次幂后也为一。

## 两次消元

记 $z=1+x$。两个输入都按下式分解，第二个输入的变量加撇。由于 $b=\sum_i w_i$、$\lambda=2b-w_0$，分解可逆。

$$
V=\{v:v_0=\sum_i v_i=0\},\qquad w=(b-\lambda)\mathbf1+be_0+v.
$$

对 $v,u\in V$ 记

$$
L(v,u)=\sum_i v_i u_i,\qquad K(v,u)=L(v,u)+\sum_i v_i u_{-i},
$$

$$
B_vu=v*u-v\circ u-K(v,u)\mathbf1+L(v,u)e_0\in V.
$$

用输出基 $\mathbf1,e_0,V$ 展开，得到作用在 $b',\lambda',u$ 上的矩阵。右下角只多了一个标量平移。

$$
\begin{pmatrix}zb&-\lambda&K(v,-)\\
\lambda-2b&b&-L(v,-)\\0&v&H\end{pmatrix},
\qquad H=\lambda I_m+B_v.
$$

设 $d=\det H$、$t=\operatorname{adj}(H)v$、$T=\lambda d$、$R=L(v,t)$、$A=T+K(v,t)$。取舒尔补得到

$$
zd\,b^2+(zR-2A)b+\lambda A.
$$

多项式恒等式延拓到 $d=0$。在 $(ab^2+cb+e)^q$ 中，$b^q$ 的系数为 $(c^2-4ae)^h$，因为两边 $a^je^jc^{q-2j}$ 的系数在素域里都是 $\binom{2j}j=(-4)^j\binom hj$。即使首项消失，第一次消元依然成立。第二次在 $\lambda^p=0$ 的截断环里计算

$$
F_v(z)=[\lambda^q]\big((A-zR/2)^2-zAT\big)^h.
$$

求 $t$ 无需计算子式。若 $d=\sum_{k=0}^m c_k\lambda^{m-k}$ 且 $c_0=1$，比较 $Ht=dv$ 的系数便得

$$
t=\sum_{k=0}^{m-1}w_k'\lambda^{m-1-k},\qquad
w_0'=v,\quad w_k'=c_kv-B_vw_{k-1}'.
$$

## 余下的求和

关于 $v$ 的次数为 $mq$。对整个 $V$ 求和时，凡有指数为零或不是 $q$ 倍数的单项式都消失。余下唯一的单项式各指数均为 $q$，乘子为 $(-1)^m$。每个射影点重复 $q$ 次。因 $m$ 为奇数，

$$
C_p(z-1)=\sum_{[v]\in\mathbf P(V)(\mathbf F_p)}F_v(z).
$$

指标缩放保持两种乘法和两个特殊方向。在基 $a\mapsto a^i$（$1\le i\le p-2$）下，阶为 $r$ 的缩放有一个维数为 $q/r-1$ 的特征空间，另有 $r-1$ 个维数为 $q/r$ 的特征空间。固定直线恰为这些空间内的直线。平均固定直线数便得到代表数

$$
N_p=\frac1{q^2}\sum_{r\mid q}\varphi(r)
\left((r-1)(p^{q/r}-1)+p^{q/r-1}-1\right).
$$

每个代表还要乘以轨道大小。这里数的是消元后的求和项，单项未必等于原枚举的局部点数。

| 素数 | 代表数 | $C_p$ 的升幂系数 |
|---:|---:|---|
| 5 | 11 | 2, 1, 0, 2, 0 |
| 7 | 485 | 2, 3, 5, 5, 0, 2, 5 |
| 11 | 23,581,257 | 只核对代表数 |
| 13 | 12,445,595,323 | 只核对代表数 |

[小阶精确检查](../../checks/cyclic_scalar.py)将新算法得到的系数与先前点计数的余数相比较。末两行没有验证大阶系数或几何升阶结论。
