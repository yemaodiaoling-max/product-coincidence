# 错位排列定理的加强

[研究目录](../README.md) · D006 · [适用范围与复现](../reproducing.md) · [English](../../docs/completion/generic-pairs.md)

设 $n\ge3$。预先给定 $A$ 的非对角元 $c=(a_{ij})_{i\ne j}$，只允许改变 $x_i=a_{ii}$。要求

$$
AB=A\circ B,\qquad B=[\beta_1,\ldots,\beta_n],\qquad \beta_j\ne0.
$$

$B$ 的各列可独立乘非零常数。下文的解按这个等价关系计数。一般指在非空 Zariski 开集上，基域为 $\mathbb C$。

**定理 1**　对一般的 $c$，恰有 $D_n-1$ 组解，$D_n$ 是错位排列数。每一组解都满足

$$
\boxed{\quad \det A\,\det B\ne0,\qquad
             \prod_{i,j}a_{ij}b_{ij}\ne0.\quad}
$$

所以即使预先要求两个矩阵都可逆、所有元素都非零，计数仍是

$$
1,\quad 8,\quad 43,\quad 264,\quad 1853,\ \ldots.
$$

[错位排列定理](derangements.md)证明了解数和列缩放唯一性。这里沿用它的退化，证明两个矩阵的可逆性和逐项非零性。最费事的是 $\det B$。退化时确有两列趋于同一个向量，要把它们的差多算一阶。

配套的 [部分补全定理](partial.md) 与 [四阶的实解与伽罗瓦群](order-four.md) 可独立阅读。最后一篇的四阶结论有单独的精确计算证书。

## 1　计数证明中的几何事实

记

$$
M_j=A-\operatorname{diag}(Ae_j),\qquad F_j=\det M_j.
$$

条件逐列化为 $M_j\beta_j=0$。第 $j$ 个对角元在 $M_j$ 中抵消。把 $F_j$ 按每个 $i\ne j$ 一次、按 $j$ 零次齐次化，得到 $X=(\mathbb P^1)^n$ 上的截面。令 $p=(\infty,\ldots,\infty)$，$Z=V(F_1,\ldots,F_n)$。若 $u_i=1/x_i$，则在 $p$ 附近

$$
\widehat F_j=-\sum_{i\ne j}a_{ij}a_{ji}u_i+O(u^2),\qquad
P_{ji}=\begin{cases}a_{ij}a_{ji}&i\ne j,\\0&i=j.\end{cases}
$$

一般的 $P$ 可逆。原稿第 2–6 节证明一般的 $Z$ 由 $D_n$ 个单点组成，边界上只有 $p$。相交数的来源是

$$
\prod_{j=1}^n\left(\sum_{i\ne j} h_i\right)=D_n h_1\cdots h_n,\qquad h_i^2=0.
$$

有限单点处每一行 $\nabla F_j$ 非零，故 $\operatorname{rank}M_j=n-1$。于是 $\ker M_j$ 是一条直线。以下引用原稿的计数及引理 K、S。为便于检验，列出用到的具体性质。

把阶数改为 $N=n-1\ge3$，用撇号表示小矩阵对应的量。删去第 $j$ 个方程得到

$$
C_j=V(F'_\ell:\ell\ne j)\subset(\mathbb P^1)^N.
$$

1. $C_j$ 是纯一维的，每个不可约分支都含 $Z'$ 的点，边界有限。原稿引理 S(a,b) 证明了这件事。这里不要求 $C_j$ 不可约。
2. 对一般行 $r$、列 $q$，用 $G=-r\operatorname{adj}(A')q$ 切 $C_j$，恰有 $D_N+D_{N-1}-1$ 个有限交点，均横截，且 $F'_j\ne0$。
3. 还可让这些交点避开 $C_j$ 上任意预先指定的有限个仿射点。事实上，原稿引理 K 给出这些点处 $\operatorname{adj}(A')\ne0$，每一点只排除参数空间中一个真闭子集。

第 3 条中“预先指定”很重要。涉及 $q$ 本身的条件将在第 3 节单独处理。

## 2　删去一列后的独立性

对 $N$ 阶假定定理 1 成立。则在 $C_j$ 每个分支的一般仿射点 $z$ 处，

$$
\det A'\ne0,\quad \prod_i x_i\ne0,\quad F'_j\ne0,\quad
\dim\ker M'_\ell=1\quad(\ell\ne j).
$$

而且各取 $0\ne b_\ell\in\ker M'_\ell$，有

$$
H(z)=\langle b_\ell:\ell\ne j\rangle,\qquad \dim H(z)=N-1.
$$

**证明**　$F'_j$ 在 $C_j$ 上只有有限个零点。其余条件都是开条件。若分支经过有限的全解，在该点由归纳假设成立。

若分支经过 $p'$，将 $A'$ 的每行乘 $u_i$，在 $p'$ 得到单位阵。对 $M'_\ell$ 只将 $i\ne\ell$ 的行乘 $u_i$。在 $p'$ 处，这些行是 $e_i^T$，第 $\ell$ 行的第 $\ell$ 个元素为零，故核恰是 $\langle e_\ell\rangle$。这些核线独立。又因边界有限，附近的仿射点上所有 $x_i$ 都非零。证毕。

基例 $N=3$ 可用一个有理数样本验证。取

$$
A=\begin{pmatrix}47/16&1&2\\3&147/20&4\\5&6&55/6\end{pmatrix},
\quad
B=\begin{pmatrix}47/30&-4/3&-96/5\\-2&7/12&16\\1&1&1\end{pmatrix}.
$$

直接代入即可，$\det A=10549/128$，$\det B=521/360$。三阶方程为非退化线性方程组，唯一解随参数有理变化，故一个样本即足够。

## 3　切曲线时同时避开坏方向

在第 2 节的开集上写

$$
L=A'^{-1},\quad K=M_j'^{-1},\quad
T=L-K=-A'^{-1}\operatorname{diag}(A'e_j)M_j'^{-1}.
$$

$T$ 可逆，因为第 $j$ 列的元素全部非零。交点条件 $G=0$ 等价于

$$
rLq=0.
$$

**引理**　对一般的 $(r,q)$，所有有限交点同时满足

$$
(Lq)_i\ne0\quad (1\le i\le N),\qquad Tq\notin H(z).
$$

**证明**　先按第 1 节第 3 条避开第 2 节的有限例外集。固定余下的 $z$。每一种坏条件都令 $q$ 落在一个真超平面内，因 $L,T$ 可逆。取 $q\ne0$，则 $rLq=0$ 又给 $r$ 一个独立的线性条件。坏三元组 $(z,q,r)$ 的维数至多

$$
1+(N-1)+(N-1)=2N-1<2N.
$$

投影的闭包不可能充满参数空间。分支及条件只有有限多个。证毕。

## 4　两列重合时的一阶差

沿原稿第 6 节的族取

$$
A_\varepsilon=\begin{pmatrix}A'&\varepsilon q\\r&y\end{pmatrix}.
$$

先看原稿的第二类解。令 $\varepsilon\to0$，此时 $y\to r_j\ne0$，$x'\to z$ 是上述交点。因而 $\det A_\varepsilon\to r_j\det A'(z)\ne0$，所有对角元非零。

对 $\ell\ne j,n$，第 $\ell$ 列的极限在适当缩放后是

$$
\binom{b_\ell}{-rb_\ell/(r_j-r_\ell)}.
$$

这是由最后一行直接解出的。对第 $j,n$ 列把末坐标都归一为 $1$。由上方 $N$ 行精确得到

$$
\beta_j=\binom{-\varepsilon M'_j(x')^{-1}q}{1},
\qquad
\beta_n=\binom{-\varepsilon (A'(x')-\varepsilon\operatorname{diag}q)^{-1}q}{1}.
$$

两列都趋于 $e_n$，但

$$
\lim_{\varepsilon\to0}\frac{\beta_j-\beta_n}{\varepsilon}
=\binom{Tq}{0}.
$$

把 $B$ 的第 $j$ 列换成这个差商，再沿极限的第 $n$ 列展开。余下的 $N$ 列由 $N-1$ 个独立的 $b_\ell$ 和 $Tq\notin H$ 组成。因此 $\det B/\varepsilon$ 的极限非零。又因 $(Lq)_i\ne0$，第 $n$ 列没有零元素。

## 5　从无穷远移入的解

原稿第三类解满足

$$
u_i=1/x_i=\varepsilon w_i+O(\varepsilon^2),\qquad y\to y_0,\qquad
s_i=r_iq_i,\qquad
v_i=\frac{s_i}{y_0-r_i},\qquad
w=-P'^{-1}v,\quad s^Tw=0.
$$

原稿已证一般有 $N-1$ 个单根 $y_0$，都不等于 $r_i$。这里补足两个非消失条件。

固定一般的 $s$，让 $r$ 变动，取 $q_i=s_i/r_i$。在各分母非零的开集上 $(r,y_0)$ 与 $(v,y_0)$ 由 $r_i=y_0-s_i/v_i$ 互换。令 $y_0=0$ 再加 $s^TP'^{-1}v=0$，坏集维数至多 $N-1$。若某个 $w_i=0$，则

$$
s^TP'^{-1}v=e_i^TP'^{-1}v=0.
$$

两条线性约束独立，连同自由的 $y_0$，维数仍至多 $N-1$。故对一般的 $r$，所有根都满足 $y_0\prod_i w_i\ne0$。

将 $A_\varepsilon$ 前 $N$ 行各乘 $u_i$，极限为
$\left(\begin{smallmatrix}I&0\\r&y_0\end{smallmatrix}\right)$，故 $A_\varepsilon$ 可逆，所有对角元非零。第 $n$ 列的公式同上，且

$$
(\beta_n)_i=-\varepsilon^2w_iq_i+O(\varepsilon^3)\quad (i\le N),
\qquad(\beta_n)_n=1.
$$

对于 $\ell\le N$，在 $M_\ell$ 前 $N$ 行中只缩放 $i\ne\ell$ 的行。极限条件给出核向量

$$
\beta_\ell\longrightarrow
\binom{e_\ell}{-r_\ell/(y_0-r_\ell)}.
$$

于是 $B$ 的极限为单位下三角阵，行列式非零。

## 6　从一列推广到所有列

上面两类有限解合计

$$
N(D_N+D_{N-1}-1)+(N-1)=D_n-1.
$$

另有固定的单点 $p$。原稿的隐函数论证可同时延拓所有这些点。也可在延拓的欧氏邻域内再选一般参数，用总数排除多余解。

在全系统只有单点且边界只有 $p$ 的参数开集上，去掉固定截面 $p$ 后，有限解族是有限 étale 覆盖。具体地，射影投影是固有的，纤维有限，局部由可逆雅可比给出互不相交的解支，固定截面既开又闭。核线随解正则变化，坏条件是闭条件，有限投影仍闭。因此刚才验证的性质在非空 Zariski 开集成立。

目前已证所有解的 $A,B$ 可逆，全部对角元非零，且 $\beta_n$ 逐项非零。同时重排行列指标，可将任意一列放到末位。交这 $n$ 个非空开集，再排除 $c$ 中的零元，即得定理 1。$\square$

## 7　原稿的三个核查点

- **引理 K**　四种极限情形覆盖了所有可能。全无穷点附近还可把一致孤立性写成代数证明。取 $r=q=e_i$ 得到 $N$ 个方程，关于 $u$ 的线性部是 $-I$。把方程写成 $H(c',u)u=0$，在 $\det H\ne0$ 的邻域里只能有 $u=0$。删去这个固定截面后，余下坏集仍闭，可用射影投影。
- **引理 S(a)**　可用 Segre 嵌入简化。若缺失方程处处非零，忘掉第 $j$ 个坐标后的射影像落在一个超平面的补集里。射影且仿射的不可约簇只能是点。原稿证明的是各分支在一般点约化，不能据此断言不可约。
- **第三类解**　原稿的首项和根数相符。若只计射影单点，直接在 $u$ 图延拓即可。若逐坐标声称 $x_i$ 都按 $1/\varepsilon$ 发散，则需要 $w_i\ne0$，第 5 节给出了这一补充。

结论限定在一般参数上。这里的加强依赖原稿的计数证明及其引理，尚未经过独立同行审阅。
