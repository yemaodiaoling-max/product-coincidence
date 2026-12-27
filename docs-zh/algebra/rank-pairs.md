# 逐项非零重合对的全部秩组合

[研究目录](../README.md) · D031 · [适用范围与复现](../reproducing.md) · [English](../../docs/algebra/rank-pairs.md)

以下只讨论普通重合方程，比例固定为一。逐项非零是指包括对角在内的每个元素都不为零，不要求元素为正。

## 1　主定理

令 $F=\mathbb R$ 或 $\mathbb C$，记

$$
\mathcal R_n(F)=
\{(\operatorname{rank}A,\operatorname{rank}B):
 A,B\in M_n(F),\ a_{ij}b_{ij}\ne0\ (\forall i,j),\ AB=A\circ B\}.
$$

**定理 1（秩组合的完全分类）。**

$$
\boxed{
\mathcal R_n(F)=
\begin{cases}
\{(1,1)\},&n=1,\\
\varnothing,&n=2,\\
\{(2,3),(3,2),(3,3)\},&n=3,\\
\{2,\ldots,n\}^2,&n\ge4.
\end{cases}}
$$

**定理 2（同时实现）。** 每个允许的 $(r,s)$ 都能用同一对实矩阵同时做到

$$
\begin{gathered}
\operatorname{rank}(AB)=\operatorname{rank}(A\circ B)=\min(r,s),\\
R(A)=\{BD:D\text{ 对角}\},\qquad
L(B)=\{DA:D\text{ 对角}\}.
\end{gathered}
$$

这里 $R(A)=\{X:AX=A\circ X\}$，$L(B)=\{Y:YB=Y\circ B\}$。对角元允许取零。换言之，固定 $A$ 后每列搭档只有一个方向，固定 $B$ 后每行搭档也只有一个方向。定理 2 是存在性加强，未断言每对给定的解都具有上述性质。

**直接推论。** 对每个 $n\ge3$，逐项非零的 $A$ 拥有可逆右搭档时的最小秩为

$$
\boxed{r_{\min}(n)=2.}
$$

要求该搭档逐项非零，答案不变。即使要求右搭档只差列缩放，答案也不变。此外，用[第 26 篇](partners.md)的记号，四阶起任给 $2\le r,s\le n$，都能使

$$
\operatorname{rank}A=r,\qquad r(A)=s,\qquad d(A)=n
$$

且存在逐项非零右搭档。这个结论说明列核的一维性与所能拼出的最大秩可以分开控制。

### 一个可以直接相乘的例子

$$
A=\begin{pmatrix}6&1&-4\\10&7&4\\5&1&-3\end{pmatrix},\qquad
B=\begin{pmatrix}4&2&4\\20&-30&-20\\5&-5&5\end{pmatrix}.
$$

$$
AB=A\circ B=\begin{pmatrix}24&2&-16\\200&-210&-80\\25&-5&-15\end{pmatrix}.
$$

$\det A=0$，左上二阶子式为 $32$，$\det B=-1200$。故三阶已有一侧秩二的逐项非零例子。

## 一个短证明　秩二门槛的显式解

如果只关心复数域上的存在性，可以先读这一节。下文长证明的作用是把存在性推进到实数域，并同时指定两个秩。

**差分矩阵的精确判据。** 取 $n\ge2$，$x_1,\ldots,x_n$ 互异，$y_1,\ldots,y_n$ 互异，两组不相交。记

$$
A_{ij}=x_i-y_j,\quad C_{ij}=\frac1{x_i-y_j},\quad
B=\left(I-\frac{\mathbf1\mathbf1^T}{n-1}\right)C,
$$

$$
X(z)=\prod_i(z-x_i),\quad Y(z)=\prod_j(z-y_j),\qquad
w_i=x_i+(n-1)y_i-\sum_k y_k.
$$

下列三条等价。

1. $A$ 的每一列位置都允许搭档的该列非零。
2. $AB=A\circ B$。
3. $Y(x_i)=w_iX'(x_i)$ 对所有 $i$ 成立。

一旦成立，$B$ 必可逆，且 $R(A)$ 只由 $B$ 的列缩放组成。这里还未断言 $B$ 逐项非零。

**证明。** 固定 $j$。右搭档的第 $j$ 列 $b$ 必须满足

$$
(x_i-y_j)b_i=x_i\sum_k b_k-\sum_k y_k b_k.
$$

由此 $b=s\mathbf1+tC_{\cdot j}$，其中 $s=\sum b_k$。非零解的 $t$ 不能为零，否则 $s=ns$。规范 $t=1$ 后必须有 $s=-\sum_i C_{ij}/(n-1)$，即上面的 $B$。剩下的常数项等式化为

$$
1+\sum_i\frac{w_i}{y_j-x_i}=0.
$$

对所有 $j$ 成立，等价于两个首一 $n$ 次多项式满足

$$
Y(z)=X(z)+\sum_i w_i\,\frac{X(z)}{z-x_i}.
$$

在 $z=x_i$ 比较即得第三条。反向两边之差次数至多 $n-1$，在所有 $x_i$ 处为零，故恒等。柯西矩阵 $C$ 可逆，因为列的线性组合通分后分子次数至多 $n-1$，若在所有 $x_i$ 消失，只能恒零。左乘的矩阵在常数方向上是 $-1/(n-1)$，在坐标和为零的子空间上是恒等，故 $B$ 可逆。

**等价的谱解释。** 令 $D_x=\operatorname{diag}(x)$，$D_y=\operatorname{diag}(y)$ 和 $G=I-\mathbf1\mathbf1^T/(n-1)$。由 $A\circ B=D_x B-BD_y$，搭档方程就是

$$
(D_x-A)B=BD_y,\qquad
G^{-1}(D_x-A)G=D_x-\mathbf1 w^T.
$$

第二式由 $G^{-1}=I-\mathbf1\mathbf1^T$ 直接得到。于是 $B=GC$ 是一个对角阵加秩一修正的特征向量矩阵经固定变换得到的。与一般谱配置问题相比，这里的修正向量 $w$ 已由 $x,y$ 决定，不能随意选。

**全阶复数构造。** 取 $n\ge3$。令 $x_i$ 遍历全部 $n$ 次单位根，取 $y_i=q x_i$，其中

$$
\boxed{ q^n+n(n-1)q+(n-1)=0,\qquad -1<q<0.}
$$

两端异号保证根存在。此时 $X(z)=z^n-1,\ Y(z)=z^n-q^n$，上面的条件统一变为 $1-q^n=n(1+(n-1)q)$，正好满足。$A$ 秩二。若 $B_{ij}=0$，利用 $\sum_i C_{ij}=n y_j^{n-1}/(1-y_j^n)$ 得

$$
n y_j^{n-1}x_i=(n-1)+y_j^n=-n(n-1)q.
$$

取绝对值得 $|q|^{n-2}=n-1$，矛盾。故搭档也逐项非零。这直接解决原稿的首问。

**四阶实数例。** 同一公式取 $t=\sqrt{1732/7}$，

$$
x=(t,1,-1,-t),\qquad y=(-t/2,-24,24,t/2).
$$

直接代回便满足上面的多项式恒等式，$B$ 逐项非零且 $\det B=-362678428/6495054395625$。这给出了不需要极限过程的实数例子。

## 2　低阶和必要条件

### 2.1　秩一的排除

设 $A=uv^T$ 逐项非零。由 $v^Tb_j=v_jb_{ij}$，每列 $b_j$ 都是常数向量，因此 $B$ 的秩至多一。当 $n>1$ 时，这已排除可逆右搭档。若 $B$ 还逐项非零，消去各列常数得到 $v_j=\sum_k v_k$ 对每个 $j$ 成立。于是所有 $v_j$ 相等，且 $(n-1)v_1=0$，在 $n>1$ 时矛盾。由

$$
(A,B)\longmapsto(B^T,A^T)
$$

保留重合关系，也排除了 $B$ 秩一。二阶更直接，$(1,1)$ 项强制 $a_{12}b_{21}=0$。一阶显然。

### 2.2　三阶的行列式恒等式

左乘可逆对角阵缩放 $A$ 各行，右乘可逆对角阵缩放 $B$ 各列，均保留重合关系、秩以及定理 2 的性质。把 $A_{12},A_{23},A_{31}$ 规范为一，写

$$
A=\begin{pmatrix}x&1&a\\b&y&1\\1&c&z\end{pmatrix},\qquad abc\ne0.
$$

由 $M_j=A-\operatorname{diag}(Ae_j)$ 奇异，
$$
ay+bz=abc+ab+b+1,\quad
bz+cx=abc+bc+c+1,\quad
cx+ay=abc+ca+a+1.
$$

这是关于 $ay,bz,cx$ 的可逆线性系统。记

$$
u=\frac{bc-b+c+1}{2},\quad v=\frac{ca-c+a+1}{2},\quad
w=\frac{ab-a+b+1}{2}.
$$

则 $x=(a+1)u/c,\ y=(b+1)v/a,\ z=(c+1)w/b$。每个 $M_j$ 的秩恰为二，因为含 $j$ 的二阶主子式为 $-a_{ij}a_{ji}\ne0$。代入可验一组列核代表为

$$
B=\begin{pmatrix}
(a-1)u&c&-ac\\
-ab&(b-1)v&a\\
b&-bc&(c-1)w
\end{pmatrix}.
$$

逐项非零保证 $a,b,c$ 都不等于 $\pm1$。展开两个三阶行列式，得到

$$
\boxed{
\frac{\det B}{(a-1)(b-1)(c-1)}
-\frac{abc\det A}{(a+1)(b+1)(c+1)}=abc.}
$$

为便于复算，令 $p_\pm=(a\pm1)(b\pm1)(c\pm1)$，则

$$
\begin{aligned}
abc\det A&=p_+uvw+abc[1+abc-(a+1)u-(b+1)v-(c+1)w],\\
\det B&=p_-uvw+abc[1-abc+(a-1)u+(b-1)v+(c-1)w].
\end{aligned}
$$

消去 $uvw$ 后代入 $u,v,w$ 即得上框。因此两张表不能同时奇异。第一节整数例及其转置交换实现 $(2,3),(3,2)$。取两张首行分别为 $(15,4,8),(5,4,-8)$、其余行依次右移一格的循环阵得到 $(3,3)$，行列式分别为 $2511,157$。这些例子里左右各核都恰一维，由同一个二阶主子式论证即可。至此三阶完全解决。

## 3　把任意阶归到带重数的方程

下设 $n\ge4$。借助转置交换，只需实现 $2\le r\le k\le n$ 时的 $(r,k)$。分成 $k$ 组，组大小为 $m_i\ge1$，$\sum_i m_i=n$。令 $U$ 为 $n\times k$ 的分组指示矩阵，每行恰有一个一，

$$
D=U^TU=\operatorname{diag}(m_1,\ldots,m_k),\qquad
A=UaU^T,\quad B=UbU^T.
$$

此处小写 $a,b$ 是 $k$ 阶矩阵。由于 $U$ 列满秩，

$$
AB=A\circ B\iff aDb=a\circ b,\qquad
\operatorname{rank}A=\operatorname{rank}a,\quad
\operatorname{rank}B=\operatorname{rank}b.
$$

要使定理 2 同时成立，只须构造逐项非零的 $a,b$，满足

$$
\begin{aligned}
aDb&=a\circ b,\qquad \operatorname{rank}a=r,\quad \det b\ne0,\\
\operatorname{rank}\big(aD-\operatorname{diag}(a_{\cdot j})\big)&=k-1\quad(\forall j),\\
\operatorname{rank}\big(Db-\operatorname{diag}(b_{i\cdot})\big)&=k-1\quad(\forall i).
\end{aligned}\tag{1}
$$

理由是固定大矩阵的一列求解时，等式左边在同一组内为常数，右边的系数在组内相同且非零，故未知列也在组内为常数。代回即为 (1) 的列方程。固定一行同理。最后 $\operatorname{rank}(AB)=\operatorname{rank}(aDb)=r$。

### 3.1　两组的显式解

取 $m_1=p=n-2,\ m_2=q=2$。在区间 $0<h<\min(p(q-1),q(p-1))$ 内取

$$
h=pq\left(p-\frac h{q-1}\right)\left(q-\frac h{p-1}\right)
$$

的一个实根。左右两边之差在两端异号。写 $u=p-h/(q-1),\ v=q-h/(p-1)$，令

$$
a=\begin{pmatrix}1&u\\v&1\end{pmatrix},\qquad
b=\begin{pmatrix}qu&qu\\1-p&u-p\end{pmatrix}.
$$

由 $pquv=(p-1)(q-v)=(q-1)(p-u)=h$ 得重合。$0<uv<1$，且若 $u=1$，后两式给出 $v=1$，矛盾。因此 $a,b$ 均可逆，逐项非零。两种核方程都有非零解且非对角项非零，自动恰一维。

## 4　三组及以上的秩二构造

这一节建立 (1) 的秩二情形。第 5 节只需在一个二阶主块之外作对角扰动，就能把左边的秩指定为 $2,\ldots,k$ 中任意一个数。

### 4.1　参数及小行列式

设 $3\le k\le n$，记 $p=k-1,\ M=n-1$。用

$$
(m_1,\ldots,m_k)=(n-k+1,1,\ldots,1).
$$

在本节 $\sum_{i\le p}m_i=M$，$m_p=m_k=1$。先取 $h_1,\ldots,h_{p-1}$ 为接近一的两两不同正实数，令

$$
h_p=-\sum_{i<p}m_i h_i,\qquad
\mu=\frac1M\sum_{i\le p}\frac{m_i}{h_i}.
$$

可使所有 $h_i$ 互异非零，且 $\mu\ne0,\ \mu\ne1/h_i$。事实上前 $p-1$ 项趋近一时，$h_p\to-(M-1)$，$\mu\to(M-2)/(M-1)\in(0,1)$。这里正是 $n\ge4$ 的用途。

固定充分小的 $\varepsilon>0$，设

$$
z_i=\varepsilon h_i,\quad y_i=1-z_i/M\quad(i\le p),
\qquad y_k=0,\qquad T=\sum_{i\le p}m_i y_i=M.
$$

于是 $z_i=T-My_i$，所有 $y_j$ 互异，$z_i\ne y_j$。令 $\nu_1=\cdots=\nu_p=1,\ \nu_k=v$。用 $x_1,\ldots,x_p,v$ 作待调的 $k$ 个变量，$t$ 为自由小参数。定义

$$
a_{ij}=
\begin{cases}
(x_i-y_j)\nu_j,&i\le p,\\
(1-t y_j)\nu_j,&i=k.
\end{cases}
\qquad
C_{ij}=
\begin{cases}
1/(x_i-y_j),&i\le p,\\
t/(1-t y_j),&i=k.
\end{cases}
\tag{2}
$$

基点取 $x_i=z_i,\ v=1,\ t=0$。在其邻域 $a$ 逐项非零且秩恰二。确实，所有行都由 $(\nu_j)$ 和 $(y_j\nu_j)$ 张成，基点处第 $1,k$ 行与第 $1,k$ 列交成的二阶块行列式为 $-y_1\ne0$。

记 $S=\sum_i m_i\nu_i=M+v$，$\Delta_j=\operatorname{diag}(a_{\cdot j})$。要使每列都有搭档，须解

$$
G_j=\nu_j^2\det(I-\Delta_j^{-1}aD)=0,\quad 1\le j\le k.
$$

由 (2)，

$$
(\Delta_j^{-1}aD)_{i\ell}
=\frac{m_\ell\nu_\ell}{\nu_j}
\big[1+(y_j-y_\ell)C_{ij}\big].
$$

因此它的像落在 $\mathbf1,C_{\cdot j}$ 张成的平面内。令 $P_j=\sum_i m_i\nu_i C_{ij}$，$Q_j=\sum_i m_i\nu_i(y_j-y_i)C_{ij}$。在该平面上，$\nu_j\Delta_j^{-1}aD$ 的矩阵为

$$
\begin{pmatrix}S&P_j\\ y_j S-T&Q_j\end{pmatrix}.
$$

注意 $y_k=0$，所以变动 $v$ 不改变 $T$。展开得到

$$
G_j=\nu_j(\nu_j-S)
-\sum_i m_i\nu_i
  \big[\nu_j y_j+(S-\nu_j)y_i-T\big]C_{ij}.
\tag{3}
$$

只要 $G_j=0$，由 $S-\nu_j\ne0$，该列解空间恰为一维。可取

$$
b_{\cdot j}=C_{\cdot j}+s_j\mathbf1,\qquad
s_j=-P_j/(S-\nu_j).
\tag{4}
$$

这也解释了新稿中纯柯西试探为何失败。一般的秩二方程还允许每列加一个常数，且这个常数由方程决定。

### 4.2　基点的左右核

在基点，(3) 中求和的前 $p$ 个括号均为 $y_j-z_i$，最后一个 $C_{kj}=0$，故 $G_j=-M+\sum_{i\le p}m_i=0$。记 $w=(m_1,\ldots,m_p,0)^T$，(4) 此时为

$$
b=\left(I-\frac{\mathbf1 w^T}{M}\right)C,\qquad w^Tb=0.
$$

$C$ 的前 $p$ 行是矩形柯西矩阵，行秩为 $p$。若有行相关，函数 $\sum_i c_i/(z_i-y)$ 的分子次数至多 $p-1$，却有 $k$ 个不同零点，故所有 $c_i=0$。$C$ 最后一行为零，列空间不含 $\mathbf1$。所以左边的投影并不降低 $C$ 的秩，$\operatorname{rank}b=p=k-1$。

还要核查逐项非零以及 (1) 中的左核条件。固定 $h$ 后令 $\varepsilon\to0$，对 $j\le p$ 有

$$
b_{ij}=-\varepsilon h_i+O(\varepsilon^2)\quad(i\le p),
\qquad b_{kj}=1+O(\varepsilon).
$$

这是将 $1/(z_i-y_j)$ 展开，减去前 $p$ 行的加权均值所得。末列恰为

$$
b_{ik}=\frac{1/h_i-\mu}{\varepsilon}\quad(i\le p),\qquad
b_{kk}=-\frac{\mu}{\varepsilon}.
$$

各项非零。对固定行 $i$，取 $Db-\operatorname{diag}(b_{i\cdot})$ 的前 $p$ 阶主块。若 $i\le p$，该块除以 $\varepsilon$ 后趋于

$$
h_i I_p-g\mathbf1_p^T,\qquad
g=(m_1h_1,\ldots,m_ph_p)^T.
$$

$\mathbf1_p^Tg=0$，故行列式为 $h_i^p\ne0$。若 $i=k$，该主块直接趋于 $-I_p$。又因 $aDb=a\circ b$ 给出了非零左核，所有左核都恰一维。上述非零子式在足够小的扰动下仍非零。

### 4.3　保持所有列方程的变动

现在检查 (3) 对 $x_1,\ldots,x_p,v$ 的雅可比。在基点有

$$
\begin{aligned}
\partial_{x_i}G_j&=-m_i/(z_i-y_j),\qquad
\partial_tG_j=T-y_j,\\
\partial_v G_j&=
\begin{cases}
-1-\displaystyle\sum_{i\le p}m_i y_i/(z_i-y_j),&j\le p,\\
-M,&j=k.
\end{cases}
\end{aligned}\tag{5}
$$

前 $p$ 列独立。为检验最后一列，作部分分式分解

$$
\frac{\prod_{i\le p}(X-z_i)}{\prod_{j\le k}(X-y_j)}
=\sum_{j\le k}\frac{\ell_j}{X-y_j},\qquad
\ell_j=\frac{\prod_{i\le p}(y_j-z_i)}
                 {\prod_{d\ne j}(y_j-y_d)}.
$$

在 $X=z_i$ 处代入，并比较无穷远处 $X^{-1},X^{-2}$ 两项，可得

$$
C\ell=0,\qquad
\sum_j\ell_j=1,\qquad
\sum_j\ell_j y_j=\sum_j y_j-\sum_{i\le p}z_i,\qquad
\ell_k=\frac{\prod_{i\le p} z_i}{\prod_{i\le p} y_i}=O(\varepsilon^p).
$$

$\ell^T$ 消掉雅可比的前 $p$ 列，而

$$
L=\ell^T\partial_v G
=-1+\ell_k\left(1-M+\sum_{i\le p}\frac{m_i y_i}{z_i}\right)
=-1+O(\varepsilon^{p-1})\ne0.
$$

故雅可比可逆。固定这样一个小 $\varepsilon$，由实隐函数定理，可唯一地在基点附近解出 $x_i(t),v(t)$，使全部 $G_j$ 保持为零。沿解曲线在 $t=0$ 求导，用 $\ell^T$ 消去 $x_i'(0)$ 得

$$
v'(0)=-\frac{T-\sum_j y_j+\sum_{i\le p}z_i}{L}=O(1).
\tag{6}
$$

估计对 $\varepsilon\to0$ 而言，阶数和重数固定。这里用到了有界性，不能只凭每个固定 $\varepsilon$ 下导数存在。

### 4.4　搭档的行列式确实离开零

在 $t=0$，$w^T b=0,\ b\ell=0$ 且 $\operatorname{rank}b=k-1$。只须证明

$$
w^T b'(0)\ell\ne0.
$$

因为此时经典伴随矩阵 $\operatorname{adj}(b)$ 是 $\ell w^T$ 的非零倍数，行列式导数正是上述数乘一个非零常数。

对所有小 $t$，由 (4) 得

$$
w^Tb_{\cdot j}=-v C_{kj}-(v-\nu_j)s_j.
$$

$C_{kj}(0)=0,\ C_{kj}'(0)=1$，且基点处 $\sum_j s_j\ell_j=0$。逐列求导后与 $\ell$ 配对，得到

$$
w^Tb'(0)\ell=-1+v'(0)s_k(0)\ell_k
=-1+O(\varepsilon^{p-1}).
$$

最后一步用到 $s_k(0)=-\mu/\varepsilon$ 和 (6)。因 $p\ge2$，可预先把 $\varepsilon$ 选到这项也非零。于是对充分小的 $t\ne0$，$b$ 可逆，逐项非零和两个方向的核维数均保持。至此 (1) 在 $r=2$ 时成立。

## 5　把左矩阵的秩精确提高到任意给定值

固定第 4 节得到的一个充分小的 $t\ne0$。对 $2\le r\le k$，把 (2) 改成

$$
a^{(\sigma)}=a+\sigma\sum_{i=2}^{r-1}E_{ii}.
$$

$r=2$ 时和为空。重新用 $a^{(\sigma)}$ 定义 $\Delta_j$ 和 $G_j=\nu_j^2\det(I-\Delta_j^{-1}a^{(\sigma)}D)$。现在无需假定 (3) 还能原样使用。由于 (5) 的雅可比在基点可逆，对所选小 $t$ 仍可逆。再用一次隐函数定理，调节 $x_1,\ldots,x_p,v$，即可让所有 $G_j$ 在小 $\sigma$ 下继续为零。

每个列核仍恰一维，因为原来存在非零的 $k-1$ 阶子式。固定一个非零分量作规范，沿参数连续取核向量，例如用同一非零子式回代。所得 $b^{(\sigma)}$ 仍可逆、逐项非零。左核也保留原有的非零子式，且由重合方程仍有非零解，所以维数恰一。

最后检查秩。即使 $x_i,v$ 已经改变，去掉显式扰动后的 $a$ 仍秩二，指标 $\{1,k\}$ 的主块仍可逆。把这个主块移到左上角，原矩阵的 Schur 补为零。扰动只加在另一个对角块上，故新 Schur 补恰为

$$
\sigma\,\operatorname{diag}(I_{r-2},0_{k-r}).
$$

$\sigma\ne0$ 时总秩恰为 $r$。结合分组提升和转置交换，定理 1、2 证毕。

### 还有多少自由度

上述构造还给出局部维数。对 $k\ge3$，在所得 $k$ 阶小矩阵 $a$ 附近，固定重数 $D$ 和秩 $r$，满足每列有解的矩阵形成局部光滑族，其实维数为

$$
\boxed{2kr-r^2-k.}
$$

秩恰为 $r$ 的矩阵在某个可逆 $r$ 阶子块附近可由该块和两侧矩形块自由指定，剩余块由 Schur 补确定，故局部维数为 $2kr-r^2$。保持 $\sigma$ 固定，改变 $x_i,v$ 的 $k$ 个方向始终留在秩 $r$ 层。沿它们，$k$ 个行列式约束的导数满秩，故再减 $k$。非零子式、逐项非零及可逆搭档的条件在此局部均保持。这个数是所构造的小矩阵族的局部维数，不是所有 $n$ 阶解的全局维数。

特别地，当 $k=n$，不需要重复任何行列。实秩二、有逐项非零可逆搭档的 $A$ 至少有一个维数为 $3n-4$ 的光滑局部族（$n\ge4$），模去独立行缩放后为 $2n-4$ 维。

## 6　核验和适用范围

- [精确核验脚本](../../checks/rank_spectrum.py) 从原行列式求导核对 (5)，独立对核方程求导核对第 4.4 节。它还验证三阶恒等式、四阶实数例和两组构造。
- [高精度构造脚本](../../coincidence/rank_pairs.py) 可按指定秩生成数值样本。例如运行 `python -m coincidence.rank_pairs 5 2 5`。输出给出舍入前的数值秩及重合残差。脚本取一组具体小参数作数值求解，高阶时可能病态。理论中每一阶按先 $\varepsilon$、再 $t$、最后 $\sigma$ 的次序选取充分小的参数，未给出通用步长。不要用打印后截断的矩阵来作精确判秩。
- 实数已经能实现全部允许秩组合。结论不涉及严格正矩阵、有限域、给定某一张 $A$ 的分类，也没有给出共同乘积所有可能的秩。
