# 一般对角补全与错位排列数

[研究目录](../README.md) · D000 · [适用范围与复现](../reproducing.md) · [English](../../docs/completion/derangements.md)

| $n$ | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| $D_n$ | 1 | 2 | 9 | 44 | 265 |
| 有限补全数 $D_n-1$ | 0 | 1 | 8 | 43 | 264 |

## 0. 定理

全文在 $\mathbb C$ 上工作（任何特征 0 的代数闭域都可以），$n\ge2$。记 $A=(a_{ij})$，对角元单独写成 $x_i=a_{ii}$，非对角元合记为 $c=(a_{ij})_{i\ne j}\in\mathbb C^{n^2-n}$。

“对一般的 $c$ 成立”是指：存在一个不恒为零的多项式 $\Delta(c)$，只要 $\Delta(c)\neq0$ 就成立。从绝对连续分布抽取的 $c$ 以概率 1 满足。有限多个“一般”条件可以同时要求。

> **定理。** 对一般的 $c$，恰有 $D_n-1$ 组互不相同的对角元 $x\in\mathbb C^n$，使得存在各列都不为零的 $B$ 满足 $AB=A\circ B$。对每一组这样的 $x$，$B$ 在相差列缩放的意义下唯一。

**证明分三步。**

1. 把问题化成 $n$ 个方程，第 $j$ 个方程里没有 $x_j$（第 1 节）。
2. 按重数数解：总数是 $D_n$，其中恰有一个在无穷远（第 2、3 节）。
3. 证明这些解互不相同：把 $A$ 的一列缩小到零，看解怎样分成三类，再对 $n$ 归纳（第 4 到第 6 节）。

第 2 步是主干，读完它就明白错位排列从哪里来。第 3 步比较技术性。

---

## 1. 化成 $n$ 个方程

$AB=A\circ B$ 的第 $j$ 列写成 $\sum_k a_{ik}b_{kj}=a_{ij}b_{ij}$（对所有 $i$），也就是

$$
M_j\,\beta_j=0,\qquad M_j:=A-\operatorname{diag}(a_{1j},a_{2j},\dots,a_{nj}),
$$

其中 $\beta_j$ 是 $B$ 的第 $j$ 列。各列互不相干。（物理上：$\beta_j$ 是 $A$ 减去势能后的零能态，势能就是 $A$ 自己的第 $j$ 列。）所以各列非零的 $B$ 存在，当且仅当

$$
F_j(x):=\det M_j=0,\qquad j=1,\dots,n .
$$

$M_j$ 的对角元是 $x_i-a_{ij}$（$i\neq j$），而第 $j$ 个对角元是 $x_j-a_{jj}=0$。于是：

> **关键事实。** $F_j$ 不含 $x_j$，而对其余每个 $x_i$ 的次数至多是 1。

对含 $j$ 的指标集 $T$，用 $M_j[T]$ 表示取 $T$ 中行列的主子式矩阵，用 $M_j^0$ 表示令 $x=0$ 的 $M_j$。按对角元展开：

$$
F_j=\sum_{S\subseteq[n]\setminus j}\Big(\prod_{i\in S}x_i\Big)\,\det M_j^0\big[[n]\setminus S\big].\tag{1}
$$

以后反复用到两个最小的系数，记 $p_{jk}=a_{jk}a_{kj}$：

$$
\det M_j^0[\{j\}]=0,\qquad \det M_j^0[\{j,k\}]=\det\begin{pmatrix}0&a_{jk}\\a_{kj}&-a_{kj}\end{pmatrix}=-p_{jk}.\tag{2}
$$

---

## 2. 总数是错位排列数

把每个 $x_i$ 放进射影直线：$x_i=[u_i:x_i]\in\mathbb P^1$，$u_i=0$ 表示 $x_i=\infty$。把 $F_j$ 对每个 $x_i$（$i\ne j$）齐次化，它就是 $(\mathbb P^1)^n$ 上的线丛截面。当截面不恒为零时，其零除子类为 $H_j=\sum_{i\neq j}h_i$，$h_i$ 是第 $i$ 个因子的点类，$h_i^2=0$。记公共零点集（作为概形）为 $Z_c$。

相交数是

$$
\prod_{j=1}^n\sum_{i\neq j}h_i=\#\{\sigma\in S_n:\ \sigma(j)\ne j\ \ \forall j\}\cdot h_1\cdots h_n=D_n\,h_1\cdots h_n .
$$

因为 $h_i^2=0$，展开时每个方程要领走一个不同的 $h_i$，而第 $j$ 个方程里没有 $h_j$。**这就是帽子问题：谁都不能领自己的。**

由多重齐次 Bézout 定理，**只要 $Z_c$ 是有限集，它的点按重数计恰好 $D_n$ 个。**

---

## 3. 恰好一个解在无穷远

记 $\infty=(\infty,\dots,\infty)$。

> **命题 1。** 对一般的 $c$，$Z_c$ 是有限集，$\infty$ 是它的点，重数为 1，其余的点坐标都有限。因此有限解按重数计恰好 $D_n-1$ 个。

*证明。* 对 $n$ 归纳。

**(a) $\infty$ 是单点。** 在 $\infty$ 附近用坐标 $u_i=1/x_i$。由 (1)、(2)，$F_j$ 齐次化后是

$$
-\sum_{k\neq j}p_{jk}u_k+O(|u|^2).
$$

常数项为零，所以 $\infty\in Z_c$。线性部分的矩阵是 $-P$，$P=(p_{jk})$ 对称且对角为零。所有 $p_{jk}=1$ 时 $\det P=(-1)^{n-1}(n-1)\neq0$，所以对一般的 $c$ 有 $\det P\ne0$。于是 $\infty$ 是孤立点，重数为 1。

**(b) 没有别的点在边界上。** 设 $z\in Z_c$，令 $U=\{i:u_i=0\}$，$T=[n]\setminus U$，并设 $U$、$T$ 都非空。在 (1) 中令 $x_i=\infty$（$i\in U$），方程变成

$$
\det M_j[T\cup\{j\}]=0\qquad\text{对所有 }j.\tag{3}
$$

记 $m=|T|$。

- $m=1$，$T=\{k\}$：取 $j\in U$，(3) 的左边是 $-p_{jk}\neq0$，矛盾。
- $m=2$，$T=\{k,l\}$：取 $j=k$，(3) 的左边是 $-p_{kl}\ne0$，矛盾。
- $m\ge3$：$j\in T$ 的那些方程，恰是 $A[T]$ 的同类方程组。由归纳假设，对一般的 $c_T$，它只有有限个有限解 $y$。再取 $j\in U$，记 $\rho=(a_{ij})_{i\in T}$（列）、$\omega=(a_{ji})_{i\in T}$（行），(3) 要求
$$
\det\begin{pmatrix}A_T(y)-\operatorname{diag}\rho&\rho\\ \omega&0\end{pmatrix}=0 .
$$

  $\rho,\omega$ 与 $c_T$、$y$ 无关。取 $\rho=s\cdot\mathbf 1$，$s\ne0$ 且不是 $A_T(y)$ 的特征值，左边等于 $-s\det(A_T-s)\cdot\omega(A_T-s)^{-1}\mathbf 1$，选合适的 $\omega$ 就不为零。所以左边是 $(\rho,\omega)$ 的非零多项式，对固定的一般 $c_T$，可能的 $y$ 只有有限个，剔除有限个真闭集即可同时避开。坏参数的关联集因而维数严格较小，对一般的 $c$ 左边不为零，矛盾。

**(c) 有限。** 若 $Z_c$ 有正维数的分支，它是射影的，不能整个落在仿射空间 $\mathbb C^n$ 里，所以必碰到边界。由 (b)，只能碰到 $\infty$。但 $\infty$ 是孤立点，矛盾。

再用第 2 节的 Bézout，有限解按重数计是 $D_n-1$ 个。$\blacksquare$

> **到这里已经证明了：** 有限补全数按重数计恰好 $D_n-1$ 种。剩下的是证明它们一般互不相同。

---

## 4. 互不相同：要证的命题和工具

> **命题 $\mathbf P(n)$。** 对一般的 $c$，$Z_c$ 由 $D_n$ 个互不相同的点组成，每个都是单零点（雅可比矩阵可逆）。

**只需找到一个例子。** 如果某个 $c_0$ 处能找到 $D_n$ 个互异的单零点，那么由隐函数定理，附近的 $c$ 也至少有这么多。在附近取一个满足命题 1 的 $c$，总数只有 $D_n$，所以全部是单零点。“$Z_c$ 的点全是单零点”是关于 $c$ 的开条件（非单零点构成闭集，沿 $(\mathbb P^1)^n$ 的投影是固有映射，故其像是闭集），于是对一般的 $c$ 成立。

**小情形。**

- $n=2$：$F_1=F_2=-p_{12}$，只有 $\infty$，$D_2=1$。成立。
- $n=3$：$F_j$ 对 $x$ 是一次的，线性部分的行列式为 $\pm2p_{12}p_{13}p_{23}\ne0$，恰有一个有限单零点，加上 $\infty$ 共 $D_3=2$ 个。成立。

以下设 $n\ge4$，令 $N=n-1\ge3$，并假设 $\mathbf P(2),\dots,\mathbf P(N)$ 已成立。

**记号。** 把 $A$ 写成

$$
A=\begin{pmatrix}A'&q\\ r&x_n\end{pmatrix},
$$

$A'$ 是 $N$ 阶的，对角元 $x'=(x_1,\dots,x_N)$，非对角元 $c'$。$F'_j,M'_j$ 是 $A'$ 对应的量，$j\le N$。直接按最后一行一列展开：

$$
F_j=(x_n-r_j)F'_j(x')-r\,\mathrm{adj}(M'_j)\,q\quad(j\le N),\qquad F_n=-r\,\mathrm{adj}(A'-\operatorname{diag}q)\,q.\tag{4}
$$

第 6 节要把 $q$ 换成 $\varepsilon q$ 再令 $\varepsilon\to0$。这时 $F_j\to(x_n-r_j)F'_j$，而 $F_n/\varepsilon\to G$，其中

$$
G(x'):=-r\,\mathrm{adj}(A')\,q=\det\begin{pmatrix}A'&q\\r&0\end{pmatrix}.\tag{5}
$$

所以先要弄清：从 $F'_1,\dots,F'_N$ 里去掉一个，换上 $G$，得到的方程组有多少解。

---

## 5. 两个引理

固定 $j\le N$，令 $Y_j\subset(\mathbb P^1)^N$ 为 $\{F'_{j'}=0:\ j'\le N,\ j'\neq j\}$ 定义的概形。它由 $N-1$ 个方程给出，每个分支的维数至少是 1。

对边界点也要能谈 $G$：若 $z$ 的有限坐标集是 $T$，则 $G$ 在 $z$ 处的值是 $-r_T\,\mathrm{adj}(A'_T)\,q_T$；$T=\varnothing$（即 $z=\infty$）时值为 0。约定 1 阶矩阵的 $\mathrm{adj}$ 是 1。

### 引理 K（没有坏点）

> 对一般的 $c'$ 和每个 $j$，$Y_j$ 上除 $\infty$ 外没有点使 $\mathrm{adj}(A'_T)=0$。

*证明。* 对 $N$ 归纳，$N\geq2$。把 $\{z\in Y_j:\ G_{r,q}(z)=0\ \forall r,q\}$ 叫作坏集，它在 $c'$-空间 $\times(\mathbb P^1)^N$ 中是闭的，总含 $\infty$。在 $\infty$ 附近，取 $r=q=e_k$ 得到 $G=-u_k+O(|u|^2)$，所以 $\infty$ 是坏集的孤立点，而且这对 $c'$ 局部一致。具体地，将这组 $G$ 写作局部矩阵乘 $u$，该矩阵沿无穷远截面可逆，故此截面在坏集中开闭。其补集由固有投影映到闭集。因此“坏集只有 $\infty$”是开条件，只需找到一个这样的 $c'$。

$N=2$：$T$ 是两点集时，$\mathrm{adj}(A')$ 的非对角元是 $-a_{12},-a_{21}$，不为零；$|T|=1$ 时 $\mathrm{adj}=1$。成立。

$N\ge3$：引理对下标的重排不变，不妨设 $j=N$，也就是缩小的那一列恰是缺方程的那个下标。把 $A'$ 再写成 $\begin{pmatrix}A^-&\varepsilon\hat q\\ \omega&x_N\end{pmatrix}$，令 $\varepsilon\to0$。如果对任意小的 $\varepsilon\ne0$ 都有 $\infty$ 以外的坏点，由紧性取极限，就得到 $\varepsilon=0$ 时的一个坏点 $z\neq\infty$。下面说明这不可能。$\varepsilon=0$ 时矩阵分块下三角，方程成为

$$
(x_N-\omega_{j'})\,F^-_{j'}(x^-)=0,\qquad j'=1,\dots,N-1 .
$$

取 $c^-$ 一般，$\omega_1,\dots,\omega_{N-1}$ 互异、非零且一般。

记 $T^-$ 为 $z$ 的有限坐标集去掉 $N$。

1. **$T^-=\varnothing$，$x_N$ 有限。** 这时 $T=\{N\}$，$\mathrm{adj}=1\ne0$，不是坏点。
2. **$x_N=\infty$。** 方程给出 $F^-_{j'}=0$ 对所有 $j'$ 成立，坏条件给出 $\mathrm{adj}(A^-_{T^-})=0$（或 $T^-=\varnothing$）。由归纳假设 $x^-=\infty$，所以 $z=\infty$，矛盾。
3. **$x_N$ 有限非零，$T^-\neq\varnothing$。** 分块三角矩阵去掉 $T^-$ 中一行一列的子式等于 $x_N$ 乘 $A^-_{T^-}$ 的相应子式，所以 $\mathrm{adj}(A^-_{T^-})=0$。又因 $\omega$ 的分量互异，至多有一个 $j_0$ 使 $x_N=\omega_{j_0}$，其余 $F^-_{j'}=0$。若无这样的指标，则任选一个 $j_0$。所以 $x^-$ 是 $Y^-_{j_0}$ 的坏点，由归纳假设 $x^-=\infty$，与 $T^-\ne\varnothing$ 矛盾。
4. **$x_N=0$，$T^-\ne\varnothing$。** $\omega$ 的分量都不为零，所以所有 $F^-_{j'}=0$，$x^-\in Z_{c^-}$。由命题 1，$x^-$ 是有限个有限点之一。坏条件说 $\begin{pmatrix}A^-&0\\ \omega&0\end{pmatrix}$ 的秩不超过 $N-2$。若 $\det A^-\ne0$，秩是 $N-1$，矛盾。若 $\det A^-=0$，由归纳假设 $\mathrm{adj}A^-\neq0$，$A^-$ 的秩是 $N-2$；$\omega$ 一般，不在 $A^-$ 的行空间里，秩仍是 $N-1$，矛盾。

（$N=3$ 时第 4 种情形是空的，因为 $Z_{c^-}$ 只有 $\infty$。）$\blacksquare$

### 引理 S（换上 $G$ 以后的计数）

> 对一般的 $(c',r,q)$ 和每个 $j\le N$，方程组 $\{F'_{j'}=0\ (j'\ne j),\ G=0\}$ 恰有 $D_N+D_{N-1}-1$ 个互异的有限解，都是单零点，而且在这些点上 $F'_j\neq0$。

*证明。* 取 $c'$ 使命题 1、$\mathbf P(N)$、引理 K 对它成立，并使命题 1、$\mathbf P(N-1)$ 对它去掉下标 $j$ 的部分成立。

**(a) $Y_j$ 是一般既约的曲线。** 设 $C$ 是 $Y_j$ 的一个分支。

*若 $C$ 上有点 $z$ 满足 $F'_j(z)=0$。* 则 $z\in Z_{c'}$，由 $\mathbf P(N)$ 它是单零点。于是 $\mathcal O_{Y_j,z}/(F'_j)$ 是域，$\mathcal O_{Y_j,z}$ 的极大理想由一个元素生成。又因 $\dim C\ge1$，$Y_j$ 在 $z$ 处是光滑曲线，$C$ 是一维且一般既约的。

*若 $F'_j$ 在 $C$ 上处处不为零。* $F'_j$ 是 $\bigotimes_{i\neq j}\mathrm{pr}_i^*\mathcal O(1)$ 的截面，处处非零说明这个线丛限制在 $C$ 上平凡，所以每个 $x_i$（$i\ne j$）在 $C$ 上都是常数，$C=\{x''\}\times\mathbb P^1_{x_j}$。对 $j'\neq j$，把 $F'_{j'}$ 写成 $x_jP_{j'}+Q_{j'}$，两项在 $x''$ 处都要为零。$P_{j'}=0$ 对所有 $j'$ 成立，说明 $x''$ 属于去掉下标 $j$ 的 $N-1$ 阶问题的零点集，所以 $x''=\infty$ 或是有限个单零点 $y$ 之一。

- $x''=\infty$：由 (2)，$Q_{j'}=-p_{jj'}\neq0$，矛盾。
- $x''=y$：令 $M''_{j'}$ 为去掉下标 $j$ 的矩阵，$\det M''_{j'}(y)=0$，所以 $Q_{j'}(y)=-\omega\,\mathrm{adj}(M''_{j'}(y))\,\rho$，其中 $\rho,\omega$ 是第 $j$ 列、第 $j$ 行的元素，与 $M''_{j'}(y)$ 无关。$y$ 是单零点，所以 $\nabla\det M''_{j'}(y)\ne0$，从而 $\mathrm{adj}(M''_{j'}(y))\neq0$。对一般的 $\rho,\omega$，$Q_{j'}(y)\ne0$，矛盾。

**(b) $Y_j$ 与边界只交于有限个点。** 否则有分支 $C$ 落在某个 $\{x_i=\infty\}$ 里。由 (a)，$C$ 含 $Z_{c'}$ 的点；由命题 1，这个点只能是 $\infty$。$Y_j$ 在 $\infty$ 处光滑，切方向 $u$ 满足 $(P'u)_{j'}=0$（$j'\neq j$），即 $u\propto P'^{-1}e_j$，其中 $P'$ 是 $c'$ 对应的矩阵 $(p_{jk})$。对一般的 $c'$，$P'^{-1}$ 的元素全不为零（$p_{jk}\equiv1$ 时 $P'^{-1}=\frac1{N-1}J-I$，$N\geq3$ 时元素全非零）。所以这条分支不会落在边界里，矛盾。

**(c) $G$ 在 $Y_j$ 上的零点都是单的。** 令 $\Sigma$ 为 $Y_j$ 上除 $\infty$ 外的非光滑点、边界点和 $F'_j$ 的零点，由上面它是有限集。$\Sigma$ 只依赖 $c'$。由引理 K，每个 $z\in\Sigma$ 处 $\mathrm{adj}(A'_T)\ne0$，所以对一般的 $(r,q)$，$G$ 在 $\Sigma$ 上处处不为零。同理 $G$ 不在任何分支上恒为零。

在 $\infty$ 处，沿 $Y_j$ 取局部参数 $s$，$u=sP'^{-1}e_j+O(s^2)$，而 $G=-\sum_kr_kq_ku_k+O(|u|^2)$。对一般的 $(r,q)$，$\sum_kr_kq_k(P'^{-1})_{kj}\neq0$，所以 $\infty$ 是 $G$ 的一阶零点。

其余零点落在光滑仿射曲线 $Y^\circ=Y_j\setminus(\Sigma\cup\{\infty\})$ 上。考虑

$$
\mathcal G=\{(z,r,q)\in Y^\circ\times\mathbb C^N\times\mathbb C^N:\ r\,K(z)\,q=0\},\qquad K=\mathrm{adj}(A').
$$

$\mathcal G$ 只在 $K(z)q=0$ 且 $rK(z)=0$ 处可能不光滑。$K(z)\neq0$，所以这两个条件在 $(r,q)$ 空间中余维至少是 2，坏点集的维数至多是 $1+2N-2<2N$，不能支配 $(r,q)$ 空间。对余下的光滑部分用一般光滑性定理（这里用到特征 0）：对一般的 $(r,q)$，$G$ 在 $Y^\circ$ 上的零点都是单的。

**(d) 计数。** $Y_j$ 是完全交，一般既约，$G$ 的类是 $\sum_{i\le N}h_i$，所以 $G$ 在 $Y_j$ 上的零点按重数计共

$$
\prod_{j'\neq j}\sum_{i\ne j'}h_i\cdot\sum_{i}h_i\;\longrightarrow\;D_N+D_{N-1}
$$

个。理由：最后一个因子允许领任何一个 $h_i$。领的不是 $h_j$，得到 $N$ 个指标的错位排列；领的是 $h_j$，其余 $N-1$ 个指标构成错位排列。去掉 $\infty$ 那一个，剩 $D_N+D_{N-1}-1$ 个，全是有限的单零点，而且 $F'_j\neq0$。$\blacksquare$

---

## 6. 归纳步：把最后一列缩小

取一般的 $(c',r,q)$，把 $A$ 的最后一列的非对角部分换成 $\varepsilon q$。由 (4)，$\varepsilon\ne0$ 时方程组等价于

$$
(x_n-r_j)F'_j(x')-\varepsilon\,r\,\mathrm{adj}(M'_j)\,q=0\ \ (j\le N),\qquad G_\varepsilon(x'):=-r\,\mathrm{adj}(A'-\varepsilon\operatorname{diag}q)\,q=0.
$$

我们找出三类单零点。

**第一类：$\infty$，共 1 个。** 此时 $P$ 的最后一行一列是 $\varepsilon s$，$s_k=r_kq_k$，所以 $\det P=-\varepsilon^2\,s^{T}\mathrm{adj}(P')\,s\neq0$，它是单零点。

**第二类：$x'$ 保持有限，共 $N(D_N+D_{N-1}-1)$ 个。** 令 $\varepsilon=0$。任选 $j\le N$，令 $x_n=r_j$，再令 $x'$ 是引理 S 中的一个解，就满足所有方程。这一点的雅可比行列式是

$$
\pm F'_j(x')\cdot\prod_{j'\neq j}(r_j-r_{j'})\cdot\det\big(\nabla F'_{j'}\,(j'\ne j),\ \nabla G\big)\neq0 .
$$

由隐函数定理，每个点对小的 $\varepsilon$ 都延续成一个单零点。不同的 $j$ 给出不同的 $x_n$，所以它们互异。

**第三类：$x'\sim1/\varepsilon$，$x_n$ 有限，共 $N-1$ 个。** 令 $u_i=1/x_i=\varepsilon w_i$（$i\le N$），$x_n=y$。$r\,\mathrm{adj}(M'_j)q$ 中 $\prod_{i\ne j}x_i$ 的系数是 $r_jq_j=s_j$。在倒数坐标图中先作多齐次化，再将方程除以 $\varepsilon$ 后成为

$$
-(y-r_j)(P'w)_j-s_j+O(\varepsilon)=0,\qquad \sum_ks_kw_k+O(\varepsilon)=0.
$$

令 $\varepsilon=0$，先解出 $w=-P'^{-1}\big(s_j/(y-r_j)\big)_j$，代入最后一式：

$$
h(y):=\sum_{k=1}^N\frac{g_k}{y-r_k}=0,\qquad g_k=s_k\,(P'^{-1}s)_k .
$$

对一般的 $s$，所有 $g_k\neq0$，且 $\sum_kg_k=s^TP'^{-1}s\ne0$，所以 $h$ 的分子恰是 $N-1$ 次，根都不等于 $r_k$。固定 $g$、让 $r$ 变动：$\partial h/\partial r_k=g_k/(y-r_k)^2\neq0$，由一般光滑性，对一般的 $r$ 这 $N-1$ 个根互异。（$(s,r)$ 可以任意取，令 $q_k=s_k/r_k$ 即可。）在单根处关于 $(w,y)$ 的雅可比可逆，所以每个根对小的 $\varepsilon\ne0$ 给出一个单零点。还需排除 $w_i=0$。固定一般的 $s$，记 $v_k=s_k/(y-r_k)$。非极点处可反解 $r_k=y-s_k/v_k$。若根满足 $w_i=0$，则 $s^TP'^{-1}v=e_i^TP'^{-1}v=0$。两条件独立，加上 $y$ 后维数至多 $N-1$，故对一般的 $r$ 不发生。这样各坐标都以 $1/\varepsilon$ 的量级增长。

**三类互不重合**：第一类 $x_n=\infty$；第二类 $x'$ 有限；第三类 $x'\to\infty$ 而 $x_n$ 有限。总数是

$$
1+(N-1)+N\,(D_N+D_{N-1}-1)=N\,(D_N+D_{N-1})=D_{N+1}=D_n .
$$

最后一步正是错位排列的经典递推公式。**代数方程的解，自己走出了这条递推。**

于是找到了一个有 $D_n$ 个互异单零点的例子。由第 4 节，$\mathbf P(n)$ 成立。归纳完成。$\blacksquare$

---

## 7. 收尾：$B$ 的唯一性

由命题 1 和 $\mathbf P(n)$，对一般的 $c$ 恰有 $D_n-1$ 个互异的有限解 $x$，每个的雅可比矩阵可逆，所以每个 $\nabla F_j(x)\neq0$。而 $\partial F_j/\partial x_i$ 是 $M_j$ 的一个主子式（$i\ne j$），所以 $\mathrm{adj}M_j\neq0$，$\ker M_j$ 恰好一维。$B$ 的每一列在相差倍数的意义下唯一。定理证毕。$\blacksquare$

**特例核对。** $n=2$ 时 $D_2-1=0$：两个非对角元都不为零时，二阶配不出来。$n=3$ 时 $D_3-1=1$，条件正是 $2p_{12}p_{13}p_{23}\ne0$，另见[三阶分类](../global/order-three.md)。

---

## 8. 相近的已知结果

- **纳什均衡。** 每人两种选择的 $n$ 人博弈里，第 $j$ 个人的无差异条件不含自己的策略，方程组的形状和这里一样。[McKelvey 与 McLennan](https://doi.org/10.1006/jeth.1996.2214) 证明完全混合的正则均衡至多 $D_n$ 个（*J. Econ. Theory* **72** (1997), 411–425）。本文少一个，是因为系数满足 (2)：最高次项恒为零，总有一个解被推到无穷远。
- **指定特征值。** [Friedland（1972）](https://doi.org/10.1007/BF02762620) 讨论固定非对角元和谱时的存在性与有限性，另见其[逆特征值问题论文（1977）](https://www.sciencedirect.com/science/article/pii/0024379577900398)。这里用到的 $n!$ 可直接看出。比较特征多项式系数时，各式最高次齐次项为初等对称多项式，只有原点是公共零点，故无穷远处无解。Bézout 定理给出计重数 $1\cdot2\cdots n$。非对角元全零且谱互异时，各排列给出的解均为单根，故一般复数据有 $n!$ 个不同解。
- 两者之比 $D_n/n!\to1/e$。
