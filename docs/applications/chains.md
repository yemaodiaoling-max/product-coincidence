# 三连重合与有限群上的均匀输出

[研究目录](../README.md) · [精确核验](../../checks/chains.py)

## 1　连续重合链可以走三步（复数域）

**定理 1。** 存在两张可逆、逐项非零的 4 阶复矩阵 $A,B$，使

$$
AB=BA=A\circ B,\qquad ABA=-\,A\circ B\circ A .
$$

于是 16 阶矩阵 $\mathcal A=A\otimes A,\ \mathcal B=B\otimes B$ 满足

$$
\mathcal A\mathcal B=\mathcal A\circ\mathcal B,\quad \mathcal B\mathcal A=\mathcal B\circ\mathcal A,\quad \mathcal A\mathcal B\mathcal A=\mathcal A\circ\mathcal B\circ\mathcal A,
$$

即 $m_{\max}(16)\ge3$。**猜想 2a（对一切 $n\ge3$ 恒有 $m_{\max}(n)=2$）在复数域上不成立。** 再取张量幂，$n=16^d$ 时都有三连链。

一句话：4 阶时前两步全对，第三步每一格都恰好差一个负号；和自己配一次对，负负得正。

### 构造

令 $a,b,c$ 为 $3t^3-3t-2=0$ 的三个根，即

$$
a+b+c=0,\qquad ab+bc+ca=-1,\qquad abc=\tfrac23 .
$$

令 $x=-\dfrac a{1+a},\ y=-\dfrac b{1+b},\ z=-\dfrac c{1+c}$，并取

$$A=\begin{pmatrix}1&a&b&c\\a&1&c&b\\b&c&1&a\\c&b&a&1\end{pmatrix},\qquad
B=\begin{pmatrix}1&x&y&z\\x&1&z&y\\y&z&1&x\\z&y&x&1\end{pmatrix}.$$

数值上 $a\approx1.24001$，$b,c\approx-0.62001\pm0.39144\,i$，$x\approx-0.55357$，$y,z\approx0.27679\mp1.31523\,i$。

### 证明

这种形状的矩阵由第一行决定，彼此相乘仍是这种形状，所以只需比较第一行；又因为构造对 $(a,x),(b,y),(c,z)$ 对称，只需比较前两格。

**准备三个等式。**

1. 由 $x$ 的定义，$a+x+ax=0$。
2. $bc=(ab+bc+ca)-a(b+c)=a^2-1$。
3. $\prod(1+a)=1+0-1+\frac23=\frac23$，所以各 $1+a\ne0$。由 2，$\dfrac1{1+a}=\dfrac{a-1}{bc}=\dfrac32(a^2-a)$，故 $x=\frac32(a^2-a)-1$。用 $\sum a^2=2$ 得 $x+y+z=0$。再由 1，$ax+by+cz=-\sum a-\sum x=0$。

**第一步 $AB=A\circ B$。**

- 第 1 格：$1+(ax+by+cz)=1$。
- 第 2 格：$a+x+(bz+cy)$。因 $(b+c)(y+z)=ax$，且 $by+cz=-ax$，得 $bz+cy=2ax$。总和为 $(a+x+ax)+ax=ax$。

**第二步。** 两者可交换，故 $BA=B\circ A$ 自动成立。

**第三步 $ABA=-A\circ B\circ A$。** $AB$ 的第一行为 $(1,ax,by,cz)$，再乘 $A$。

- 第 1 格：$1+\sum a\cdot ax=1-\sum(a^2+ax)=1-2-0=-1$。
- 第 2 格：$a+ax+b\,(cz)+c\,(by)=a+ax+bc(y+z)=a+ax-(a^2-1)x=(a+x+ax)-a^2x=-a^2x$。

右边 $-A\circ B\circ A$ 的对应项正是 $-1$ 与 $-a^2x$。

**非退化。** $abc\ne0$，故 $a,b,c,x,y,z$ 均非零。$A$ 的特征值为 $1+a+b+c=1$ 与 $1+2a,1+2b,1+2c$，

$$
\det A=1+2\cdot0+4\cdot(-1)+8\cdot\tfrac23=\tfrac73 .
$$

$B$ 的特征值为 $1$ 与 $1+2x=\frac{1-a}{1+a}$ 等，$\det B=\dfrac{\prod(1-a)}{\prod(1+a)}=\dfrac{1-1-\frac23}{\frac23}=-1$。

张量积对两种乘法都相容，$(-1)\cdot(-1)=1$，定理得证。$\blacksquare$

### 整族与背后的办法

把条件放宽为 $AB=\lambda A\circ B$、$ABA=-\lambda^2A\circ B\circ A$，对一般的 $\lambda$ 都有同形解：$a,b,c$ 满足

$$
a+b+c=\lambda-1,\quad ab+bc+ca=-1,\quad abc=\frac{\lambda^2-\lambda+2}{\lambda+2},\qquad x=\frac\lambda{1+a}-1 .
$$

所以 $\lambda$ 与 $1/\lambda$ 两个成员的张量积也是 16 阶精确三连链，它们不止一个，而是连成一族。

**可复用的办法：比例常数在张量积下相乘。** 与其直接求解常数全为 1 的超定方程，不如先在小群上求带常数的链，再拼到常数抵消。

### 没有解决的

- **实数域仍然开放。** 上面这族三次方程的判别式为 $-4\lambda^2(\lambda+2)^2(\lambda^4-2\lambda^3+11\lambda^2-8\lambda+16)$，其中四次式等于 $(\lambda^2-\lambda+4)^2+2\lambda^2>0$，所以对非退化的实 $\lambda$ 没有三个实根。带常数的实三连链在 $C_3,C_4,C_5$ 上数值存在，常数还没能拼成 1。
- **四连链。** 在 $C_2,C_3,C_4,C_2^2,C_5,S_3$ 上各随机搜索约 2500 至 3000 次，带常数的非退化四连链一条也没找到。这不是不存在的证明。
- 最小能有三连链的阶数未知，只知在 5 与 16 之间（$n\le4$ 由 [24](../algebra/products.md)、[25](../algebra/golden-ratio.md) 排除）。

---

## 2　均匀输出的完整分界

记 $u\equiv1/|G|$，$\cdot$ 为逐点乘积。

**定理 2。** 设 $G$ 为有限群。存在严格正的**非均匀**分布 $p,q$ 使 $p*q=\lambda(p\cdot q)=u$，当且仅当 $G$ **既不是阿贝尔群，也不是 $Q_8\times C_2^a$（$a\ge0$）**。

原有结果覆盖了「不能」的全部与「有非正规子群就能」。**中间漏掉的正是 $Q_8\times C_2^a\times O$，$O$ 为非平凡奇数阶阿贝尔群**：它的子群全部正规，却不满足「共轭元只落在 $\{g,g^{-1}\}$」。最小的是 24 阶的 $Q_8\times C_3$，答案是能。

### 24 面骰子的显式解

任取 $0<|r|<1$。在 $Q_8\times C_3$ 上令 $p=1+f$，$f(\pm1,\cdot)=0$，其余取值为（负元素取相反数）

| | $t^0$ | $t^1$ | $t^2$ |
|---|---:|---:|---:|
| $i$ | $r$ | $-r/2$ | $-r/2$ |
| $j$ | $-r/2$ | $-r/2$ | $r$ |
| $k$ | $-r/2$ | $r$ | $-r/2$ |

令 $q=1/p$，各自归一化。则 $p*q$ 与 $p\cdot q$ 都恒定。取 $r=1/2$，全部概率为有理数，$\lambda=134/5>24$。

**证明。** 记 $\omega=e^{2\pi i/3}$。在 $f$ 所在的分量（对 $-1$ 为奇、$C_3$ 频率 $\pm1$）上，群代数同构于 $\mathbb H\otimes\mathbb C\cong M_2(\mathbb C)$，$f$ 对应 $r\alpha$，$\alpha=i+\omega j+\omega^2k$。

轮换 $i\to j\to k\to i$ 配合 $C_3$ 平移一格保持 $f$ 不变，因而也保持 $q=1/(1+f)$ 不变。所以 $q$ 在该分量上的坐标也按 $1,\omega,\omega^2$ 轮换，又因 $q$ 在 $\pm1$ 处取常数，实部分量为零，故它是 $\alpha$ 的复数倍。而

$$
\alpha^2=-(1+\omega^2+\omega^4)=0 .
$$

$f$ 与 $q$ 的其余分量相乘为零，所以 $f*q=0$，$p*q=(1+f)*q=\sum q$ 为常数。$\blacksquare$

### 一般情形

- **不能**：阿贝尔群与 $Q_8\times C_2^a$，见 [34 第三节](quaternion.md)。
- **能，有非正规子群**：[21 定理 3](uniform.md)。
- **能，剩余情形**：子群全正规的非阿贝尔群必为 $Q_8\times C_2^a\times O$（Dedekind–Baer）。$O\ne1$ 时它有商群 $Q_8\times C_\ell$，$\ell$ 为奇素数。商群上的解沿商映射拉回并归一化仍是解。$\ell=3$ 已显式给出。

**$\ell\ge5$。** 仍取 $f$ 只落在频率 $\pm1$ 的那个分量，$f(\pm u,t^k)=\pm r\operatorname{Re}(\alpha_u\zeta^k)$，$\zeta=e^{2\pi i/\ell}$，$\alpha=\alpha_0+\alpha_1i+\alpha_2j+\alpha_3k$。同上只需 $\alpha\beta=0$，$\beta$ 为 $1/(1+f)$ 在该分量的坐标。$\ell$ 为奇数时立方不产生额外的频率 $\pm1$，展开得

$$
\beta=-r\big(\alpha+\tfrac34r^2c+O(r^4)\big),\qquad c_u=|\alpha_u|^2\alpha_u .
$$

令 $\alpha_0=r^2s$，并限制 $\sum\alpha_u^2=0$，则 $\alpha^2=2\alpha_0\alpha$，

$$
\alpha\beta=-r^3\big[2s\alpha+\tfrac34\alpha c+O(r^2)\big]\in\alpha\,\mathbb H_{\mathbb C},
$$

右边是复二维空间。在 $r=0,\ s=0,\ (\alpha_1,\alpha_2,\alpha_3)=(1,\omega,\omega^2)$ 处括号为零。对 $s$ 求导给出方向 $2\alpha$；标量部分为 $-\frac34\sum|\alpha_u|^2\alpha_u^2$，沿 $\alpha_u^2=(1,\ \omega^2(1+\varepsilon),\ \omega(1-\omega\varepsilon))$ 求导得 $\frac12(\omega^2-1)\bar\varepsilon$ 的非零倍数，是满射。由隐函数定理，充分小的 $r>0$ 都有解。$\blacksquare$

数值上 $Q_8\times C_5$、$Q_8\times C_7$ 的解残差均在 $10^{-15}$ 量级。

### 与已有定理的关系（重要）

[Diaconis 与 Shahshahani（1986）](https://www.ams.org/journals/proc/1986-098-02/S0002-9939-1986-0854044-9) 对 $p*p=u$ 得到**同一条分界线**：只有阿贝尔群与 $Q_8\times C_2^a$ 没有非平凡平方根（陈述亦见 [arXiv:1012.2004](https://arxiv.org/abs/1012.2004) 定理 2.7）。所以**界线本身不是新的**。这里多出的是：两张表可以不同，同时要求逐点乘积也恒定，界线仍然不动。

---
