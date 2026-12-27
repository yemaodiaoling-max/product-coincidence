# 任意非零逐格权重的全阶分类

[研究目录](../README.md) · D114 · [适用范围与复现](../reproducing.md) · [English](../../docs/core/classification.md)

原方程已见 [Copenhaver、Hiller、Sciortino](https://scholarship.claremont.edu/jhm/vol16/iss1/4/)。本文的对象是两张矩阵同时变化时的复代数解集，逐格加权的假设见下文。已有工作的范围见[文献对照](../references.md)。

全文在 $\mathbb C$ 上。保留对角格，允许每个非对角格独立改变，包括特殊取值。

$$
\lambda_{ii}=1,\quad \lambda_{ij}\ne0,\qquad
H_{ij}=I-\lambda_{ij} e_je_i^T,\qquad
\Gamma(\lambda)=\{(A,B):AB=\lambda\circ A\circ B\}.
$$

**定理。** 对每一个这样的系数表，有下表。方向空间 $W$ 只允许非零的行 $a_i$ 和列 $b_j$，分别除去尺度。

| 阶数 | $W$ 的不可约分支 | 仿射解集的不可约分支数 |
|---|---|---|
| $3$ | 一个非对角元全非零族的闭包，六个同时三角族的闭包 | $21$ |
| $n\ge4$ | 一个，维数 $n(n-2)$ | $2^{n+1}-1$ |

两行的仿射解集都是纯 $n^2$ 维的约化完全交。除方向分支恢复尺度取闭包外，其余分支是 $B$ 的非零列集恰为任一真子集 $S$ 的解族的闭包，以及 $A$ 的非零行集的对偶版本。转置交换同时要把权重转置。$n\ge4$ 时可直接调用 [111](directions.md)，得到每个子图的结论。

这是**充分的系数条件**。也允许逐点换基及逐边乘非零数，即实际数据为 $c_{ij}P_i H_{ij}Q_j$，其中 $P_i,Q_j$ 可逆。给定这些矩阵就能直接验算。[识别算法](recognition.md) 讨论怎样从原始配对表认出这种形式。

证明采用双侧降阶。关键步骤是让分裂的三阶截面接回同一分支，排除共用小空间的情形，并在系数换元失秩时从另一侧补回条件。论证不依赖四阶计算机证书。

## 1　记号与三阶起点

写
$$
K_j(A)=A-\operatorname{diag}(\lambda_{ij}A_{ij})_{i},\qquad
N_i(B)=B-\operatorname{diag}(\lambda_{ij}B_{ij})_{j}.
$$
它们的行、列分别是 $a_iH_{ij}$、$H_{ij}b_j$。方程等价于 $K_j b_j=0$，也等价于 $a_i N_i=0$。当 $B$ 只保留一部分列时，$N_i$ 也只取这些列。记 $D_S$ 为指示对角阵。雅可比行相关矩阵 $\Lambda$ 满足
$$
N_i(B)\Lambda_{i*}^T=0,\qquad \Lambda_{*j}^T K_j(A)=0. \tag{1}
$$

### 1.1　三阶的行列式

把 [37](../global/order-three.md) 的计算带上系数。令
$$
A=\begin{pmatrix}x&a&b\\c&y&d\\e&f&z\end{pmatrix},
\quad u=ac,\quad v=be,\quad w=df,\quad H=bcf+ade.
$$
则 $F_j=\det K_j$ 为
$$
\begin{aligned}
F_1&=H-v(y-\lambda_{21}c)-u(z-\lambda_{31}e),\\
F_2&=H-w(x-\lambda_{12}a)-u(z-\lambda_{32}f),\\
F_3&=H-w(x-\lambda_{13}b)-v(y-\lambda_{23}d).
\end{aligned} \tag{2}
$$
先限 $A$ 无零行。若三个秩都至少二，令 $s$ 为行列式为零的个数，$t$ 为六个非对角元中零的个数，$l$ 为 $u,v,w$ 中非零个数。选定这 $s$ 个方程后，对 $x,y,z$ 的秩 $\rho$ 是 $-(\mathbf 1\mathbf 1^T-I)\operatorname{diag}(w,v,u)$ 对应行的秩。总维数至多 $9-t-\rho+s$。

* $t=0$ 时可直接以三个 $F_j$ 替换对角元。各 $K_j$ 秩至少二，因第 $j$ 行非零、该行第 $j$ 项为零、其余行第 $j$ 项非零。每个奇异位置的核是一条直线。因此每个给定的奇异集合给一个九维不可约族。全部奇异且各列取非零核向量时，每个核向量的另两个坐标都非零。故翻转把这个开族送到转置权重下对应的开族。
* $t>0,\ s\le2$ 时由 $\mathbf1\mathbf1^T-I$ 的任意二阶子式非零、$l\ge3-t$ 得 $t+\rho>s$（$s=t=1$ 时至少两列保留）。$s=3$ 时 $\rho=l$，只需查 $t+l=3$，即每对反向格至少留一格。
* $s=3$ 且 $t=1,2$，重标使 $a=0,c\ne0$。若 $b\ne0$，则
$$
0=F_1+F_2-F_3=b(cf+\lambda_{21}ce-\lambda_{23}de-\lambda_{13}df).
$$
在 $d,e,f$ 至多再置零一个的每层，至少一个单项式保留，故再降一维。若 $b=0$，则 $df\ne0$，$F_2=-dfx$ 迫使第一行零。
* $s=t=3$ 时三个方向成环就有 $H\ne0$。其余恰为六个全序。按该序上三角的 $A$ 可自由取，一般每个核一维且由回代给出上三角 $B$。靠近可逆对角阵，用 $b_{jj}=1$ 归一，有 $b_{ij}=-A_{ij}/A_{ii}+O(\|\operatorname{offdiag}A\|^2)$ 对 $i<j$ 成立，故一般严格上方项非零，翻转仍在这六族中。

### 1.2　秩一的全部可能

若 $K_1$ 秩不足二，因第 2、3 行的变换可逆，其秩为一。取其射影行方向 $L=(p,q,r)$，则 $A$ 三行是
$$
\xi e_1^T+\eta L,\qquad \beta(L+\lambda_{21}p e_2^T),\qquad
\gamma(L+\lambda_{31}p e_3^T),\qquad p\eta=0,\quad\beta\gamma\ne0 .
$$
$p\ne0$ 与 $p=0$ 各至多五维，且各自不可约。若只有一个秩一，总维数达到九还需 $F_2=F_3=0$。但两片上均有 $F_2=-df(x-\lambda_{12}a)$，一般非零。

若 $K_2$ 也秩一，$p\ne0$ 时第一行沿 $e_1^T$，迫使 $r=q=0$ 且 $\lambda_{31}p=0$。$p=0$ 时第二、三行给 $qr=0$。若 $r=0$，第一行的末坐标为零，不能与 $(0,q,-\lambda_{32}q)$ 平行。故 $q=0$，再得 $\xi=0$。此时 $A$ 仅第三列非零且三项全非零，$K_3$ 秩二，总维数至多 $3+2+2+1=8$。

有零行时各 $K_j$ 都奇异，可把零列在核内扰动成非零列再翻转。九个方程的每片至少九维，故上述清单完备。两端真标签各七片，加上七个满支撑方向族，得到 $21$。给定真列集的层本身不可约，因为在该层环境中仍每片至少九维，只有所列同标签分支可达到。行侧同理。一般点雅可比满秩可由 (2) 的独立对角坐标及核直线消元看出。三角族在可逆对角阵附近，三个 $F_j$ 对三个反向零格的微分以各对正向元乘非零常数为首项，系数矩阵是行列置换及缩放后的 $\mathbf1\mathbf1^T-I$，故一般可逆。这里可以先把三个正向元同取 $\varepsilon$，对角元取一。于是完全交泛约化，从而约化。

### 1.3　低阶主族的两个细节

三阶稠密族中，一般 $A,B$ 可逆，任一单行或单列投影支配。以 $A$ 为例，设 $P_1=H+v\lambda_{21}c+u\lambda_{31}e$，另两式类似，即 $P_i$ 为 (2) 的常数项。则
$$
2wx=P_2+P_3-P_1,\quad 2vy=P_1+P_3-P_2,\quad 2uz=P_1+P_2-P_3.
$$
固定其余五格，令 $a$ 趋于无穷。三个分子的首项系数分别含唯一的 $de$ 单项式，故一般 $x,y$ 一次增长，$z$ 趋于非零常数，行列式二次项非零。第一列在固定 $c,e$ 时可变 $x$。第一行在固定 $a,b$ 时可变 $c$，因 $2wx$ 中 $bcf$ 的系数为一。重标、翻转得其余。后文不假设这个族经过单位阵对。

## 2　从低阶取得的余维界

归纳设 $3$ 到 $m=n-1$ 阶的结论已证，包含所有主子表及其转置。对 $q\times\mu$ 的列阵 $C$，列标 $S\subseteq[q]$，$3\le q\le m$，在一个不可约族的一般点设 $D_i=\dim\ker N_i(C)$，这里都是**右核**。则
$$
\operatorname{codim}\{C\}\ \ge\ \sum_{i=1}^q D_i. \tag{3}
$$
因为补零列后配回全部左核向量，增加 $q(q-\mu)+\sum D_i$ 维。若取等，配回后的闭包是一整个低阶分支。

* 若 $S$ 真且 $C$ 无零列，取等时各 $D_i=0$。在该标签取 $b_j=e_j+t e_l$，$l\notin S$，避开 $t=0$ 和有限个 $1/\lambda_{lj}$ 即可验满列秩。
* 若 $S=[q]$ 且无零列，取等时各 $D_i\le1$。除三阶稠密族外，都含某个 $(D_R,I)$，三阶稠密族用 (2) 的翻转。所有这些族中 $C$ 一般可逆，每列作用任意指定的、对应对角系数非零的线性泛函后一般非零。对含 $(D_R,I)$ 的真行标签及 $q\ge4$ 满支撑族，单列方向支配。具体取
$$
 C=I+\nu e_j^T,\quad \nu_j=0,\qquad
 A=D_R(I+\omega e_j^T),\quad \omega_j=0,\quad
 \omega_i=-\nu_i/(1-\lambda_{ij}\nu_i)\ (i\ne j).
$$
三阶稠密族用 §1.3，三角族另行处理。真行标签上，缺失行 $i$ 的 $N_i(C)$ 一般可逆，否则能在该层上自由补一行，使维数增加一而超过 $q^2$。

**附加行估计。** 在 $C$ 第 $j$ 列的第 $j$ 项减 $\alpha_j w_j$，$\alpha_j\ne0$，再添行 $w$。给定 $C$，总秩至多 $r$ 的 $w$ 至多有 $r$ 个参数，因任取 $r+1$ 个坐标，对应子式最高项是其乘积乘非零数。若 $r<\mu$ 且 $s_j=\sum_l\rho_l C_{lj}$ 全非零，其中 $\rho_j=1/\alpha_j$ 对 $j\in S$，那么至多有 $r-1$ 个参数。将 $\rho$ 加权的上方行加到末行，得到 $s$。任取 $r$ 个坐标，再多取一列，带末行的子式最高项系数含该列的 $s_j$。

**先证本阶真标签。** 设 $n\notin S$，非零列写成 $C=\binom Gw$，$d_i=\dim\ker N_i(C)$，$D_i=\dim\ker N_i(G)$ 对 $i\le m$。由附加行估计与 (3)，
$$
\operatorname{codim}\{C\}\ge\operatorname{codim}\{G\}+d_n
\ge \sum_{i\le m}D_i+d_n\ge\sum_{i\le n}d_i.
$$
全取等时 $w$ 消掉全部 $\ker N_i(G)$，故 $G$ 不可能有零列。低阶取等族中 $\rho_l=1/\lambda_{nl}$ 的列加权和一般全非零（真列标签的 $G$ 此时自由）。若 $d_n>0$，附加行估计严格。若 $d_n=0$ 而某个 $D_i>0$，$w$ 也不能自由。故只在所有 $d_i=0$ 时取等。配回行向量后，非满秩层均不足 $n^2$ 维，满秩层为非空不可约底上的向量丛。每片至少 $n^2$ 维，故真标签已证。其对偶同理。

## 3　碰到任一自身坐标方向的分支唯一

在 $W$ 中固定 $[a_n]=[e_n^T]$，得到闭集 $\mathcal F$。采用代表
$$
 A=\begin{pmatrix}C&x\\0&1\end{pmatrix},\qquad
 B=\begin{pmatrix}D&y\\0&\beta\end{pmatrix},\qquad
 (C,D)\in\Gamma_m,\quad c_i y=(\lambda_{in} y_i-\beta)x_i. \tag{4}
$$
$D$ 无零列。令 $T$ 为 $C$ 的非零行集，$J=\{i:\lambda_{in}y_i=\beta\}\supseteq T^c$，$f=m^2-m$。

**大块清单。** 低阶解除去 $|T|+m$ 个尺度后至多 $m^2-|T|-m$ 维。$[y:\beta]$ 有 $m-|J|$ 维。$T^c$ 中 $x_i$ 可归一，$T\setminus J$ 中已定，$T\cap J$ 中自由却需 $c_i y=0$。若交集非空，至少一条是实质条件。对真标签、三角族以及 $m\ge4$ 时唯一的满支撑方向族，均可代 $C=D_T,D=I,\beta=1$，此时 $i\in T\cap J$ 给出 $c_i y=1/\lambda_{in}\ne0$，故方程确实降维。对三阶稠密族用 §1.3。故只有 $J=T^c$ 可有 $f$ 维。这时每个低阶分支配上相应的开参数集，给一个不可约大块的闭包 $\mathcal F_{T,\alpha}$。下标 $\alpha$ 仅在 $m=3,T=[m]$ 时需要，共七种。若 $y=0$，则 $x=0$，仅余 $W_m$，维数 $f-m$。

**逐行连接。** 取 $S=T\cup\{i\}$，$i\notin T$。在 $S$ 层的任一低阶分支取一般 $(C',D)$，把 $c_i'$ 换成零得到 $C$。取 $\beta=1$，使 $J=T^c$，以 (4) 定 $x_T$，其余 $x_k$ 任取非零。可同时要求
$$
D\text{ 可逆},\qquad c'_iy\ne0,\qquad N_i(D)D^{-1}y\ne0 .
$$
对含 $(D_S,I)$ 的分支在该点检验，注意 $m\ge3$ 可令 $y$ 至少两个坐标非零。三阶稠密族只会在 $S=[3]$ 出现，此时仅固定 $y_i$ 为非零值，其余一般，故同样成立。所得点 $p$ 在 $T$ 大块上，也在所选的 $S$ 大块上。确实令第 $i$ 行变为 $\varepsilon c_i'$，保持 $x_i$ 不变，由 (4) 解出 $y_i$ 并相应改变 $x_T$，当 $\varepsilon\to0$ 即回到 $p$。

检查 $p$ 光滑。写 (1) 的相关阵为 $\begin{pmatrix}\Pi&q\\r^T&s\end{pmatrix}$。前 $m$ 行条件给 $q$ 支撑在 $T^c$，末列条件给 $q^T(C-\operatorname{diag}(\lambda_{in}x_i))=0$，于是 $q=0$。$\Pi$ 满足低阶 $(C,D)$ 的 (1)。在 $S^c$ 行它为零，因对应的 $N_k(D)$ 一般可逆。把 $\Pi$ 的第 $i$ 行也置零就满足 $(C',D)$ 的 (1)，由低阶一般光滑性为零。只剩第 $i$ 行 $\pi^T$，$N_i(D)\pi=0$。前 $m$ 列条件和末行条件依次给 $r=-x_i\pi$ 及 $Dr+sy=0$。故 $x_i\pi=sD^{-1}y$，由开条件 $s=0,\pi=0$。全雅可比满秩，故两个大块落在同一分支且该点只在这一片。每个大块都有这样的相邻块，逐行删至空集把它们全部接在一起。

**排除只碰小块的分支。** 若一片 $Z$ 遇 $\mathcal F$，则 $\delta=\dim Z\ge n(n-2)=f+m-1>f$。写 $a_n=[u:\alpha]$，在 $\mathcal F$ 外记录 $[u]\in\mathbb P^{m-1}$，取图闭包。$\mathcal F$ 的原像非空，局部由 $u$ 的一个选定坐标为零切出（其余坐标由比例决定），维数 $\delta-1$。对角式 $uy=0$ 在极限上仍要求 $[u]y=0$，故
$$
\delta-1\le\max\{\dim(Z\cap\mathcal F)+m-2,\ f-m+m-1\}.
$$
因此 $Z$ 含有整个大块。上一步的光滑交点保证它只能是那一片 $W^0$。该片含 $(I,I)$，维数 $n(n-2)$。对每行、每列重做，因都经过 $(I,I)$，唯一性说明是同一片。

## 4　额外分支必须付出的余维

若还有一片，恢复尺度后记为 $Z$，$\dim Z\ge n^2$。以下总在不可约族的一般点计算，投影取闭包。设
$$
U_i=\ker_{\rm left}N_i(B),\quad V_j=\ker K_j(A),\quad
u_i=\dim U_i,\quad v_j=\dim V_j,\quad h=\min\{u_i,v_j\}\ge1 .
$$
固定一般 $A$，各 $b_j$ 在 $V_j$ 中独立一般，因在投影的一般开集上配回全部核向量得到含本片的不可约族。另一侧同理。因此
$$
\operatorname{codim}Z_B\le\sum_i u_i . \tag{5}
$$
单列锥 $Z_j$ 不含 $e_j$，因为方向投影是闭映射而 §3 已排除该方向。故 $Z_j$ 不支配，且 $H_{ij}$ 在 $V_j$ 上单射。$V_j$ 甚至不含任何 $e_l$。若 $l\ne j$ 且 $K_j e_l=0$，则 $Ae_l$ 平行于 $e_l$，所以 $K_l e_l=0$，矛盾。

用到一个选取事实。若 $N$ 个线性空间各至少 $\rho$ 维，从每个独立选取一般向量，秩为 $\rho<N$，则空间全相同且维数为 $\rho$。先留出一个指标，从其余选满 $\rho$ 个，留出的空间只能等于其张成。若有两空间不同，先取一个落在另一空间外的向量再补满，即矛盾。

令 $s=\min_i(u_i+v_i)$，则 $s\le n-1$。事实上令 $v=\min v_j$，按上法 $N_i$ 秩至少 $v$，故 $s\le n$。若 $s=n$，在 $v_i=v$ 处秩恰为 $v$，迫使所有 $H_{ij}V_j$ 相同，进而全部 $v_j=v$，每行都发生这种相同。可第 $i$ 行的共同空间因对角投影而第 $i$ 坐标为零，非对角变换保持该坐标，遂有 $V_j\subseteq\langle e_j\rangle$，矛盾。

### 4.1　删一列与纤维极限

任选一个编号重标为 $n$，置 $a=u_n,b=v_n$。删末列后 $C=\binom Gw$，$G$ 为 $m$ 阶，记
$$
M_i=N_i(G),\ W_i=\ker M_i,\ D_i=\dim W_i\quad(i\le m),\qquad
d_i=\dim\ker N_i(C)\quad(i\le n),\quad z=d_n,\quad r=m-z.
$$
$G$ 无零列，否则原列沿 $e_n$。$d_i\ge u_i-1$ 且 $d_i\le u_i$。$D_i-d_i$ 为零或一，前者称普通，恰指 $wW_i=0$，后者称例外。置
$$
\theta=\operatorname{codim}Z_G-\sum_{i\le m}D_i,\quad
\ell=\sum_{i\le m}(D_i-d_i),\quad
\phi=\dim Z_C-\dim Z_G,\quad e=r-\phi.
$$
则
$$
\theta,\ell,e\ge0,\qquad
\theta+\ell+e=\operatorname{codim}Z_C-\sum_{i\le n}d_i\le b. \tag{6}
$$
非负性由 (3) 和附加行估计。从 $(A,B)$ 投到 $(A,C)$ 时保留 $A$，删去的列属于 $V_n$，故一般纤维至多 $b$ 维，给定 $C$ 每行至多有 $1+d_i$ 维，得右端不等式。

令 $W_*=\sum_{i\text{ 普通}}W_i$。存在 $K\subseteq[m]$，记 $T=[m]\setminus K$，$p=\dim\operatorname{pr}_K W_*$，使
$$
 |K|\le r,\qquad p\le |K|-\phi\le e,\qquad |T|\le z+e-p . \tag{7}
$$
若 $|K|=r$，则
$$
G_{TT}\text{ 对角},\qquad
(\rho^T G)_T=0,\quad \rho_l=1/\lambda_{nl}. \tag{8}
$$

证明时固定一般 $G$。若 $\phi=0$ 取 $K=\varnothing$（$r\ge1$，因 $N_n(C)$ 的变换可逆且 $C\ne0$）。否则在一片最大纤维上选 $\phi$ 个代数独立坐标 $w_I$。像含开集，可沿一般直线 $w_I=\tau c$ 取 $\tau\to\infty$，取子列使各坐标在 $\mathbb P^1$ 收敛。$K\supseteq I$ 取发散坐标。$G-\operatorname{diag}(\lambda_{nj}w_j)$ 的 $K$ 主块逐行除以 $w_j$ 后趋于可逆对角阵，故 $|K|\le r$。若 $x\in W_*$ 且 $x_{K\setminus I}=0$，由 $wx=0$ 得 $cx_I=0$。对每种候选 $K$，这些 $x_I$ 构成预先固定的子空间。$c$ 可同时避开所有非零子空间的湮灭子，故出现的 $K$ 只能有 $x_I=0$。这证明 (7)。当 $|K|=r$ 时，把末行换成 $\rho^TG$，消去 $K$ 主块，剩下的块恒零。主块逆趋零，取极限得 (8)。候选有限，可取同一 $K$ 在稠密一批 $G$ 上出现，所需秩界和等式因而对一般点成立。

### 4.2　排除 $h=1$，包含 $n=4$

翻转、重标使 $b=1$，于是 $\theta+\ell+e\le1$。各列不支配还给出 $\operatorname{codim}Z_C\ge m$。

**若 $\theta=0$。** 首先处理低阶三角族。它有 $m=3$，一般 $D_i=1$ 且三个 $W_i$ 张满，由 $G=I$ 检验。$\ell=0$ 迫使 $w=0$，于是 $e=m$。若 $\ell=1$ 则 $e=0$，加权列和一般非零，附加行估计迫使 $z=0$，所以 $\phi=m$，一般 $w$ 不消掉任何 $W_i$，矛盾。

其他取等族由 §2 知 $G$ 的每列支配。因 $(G_{*j},w_j)$ 满足非零多项式，一般 $G$ 后 $w_j$ 只有有限种选择。所以 $\phi=0$，$1\le r=e\le1$。在 $m\ge4$ 时，$N_n(C)$ 的秩一条件余维 $m(m-1)$，但 (6) 给上界 $1+m+(m-1)=2m$，矛盾。$m=3$ 时需另证。秩一使 $G-\operatorname{diag}(\lambda_{nj}w_j)$ 与 $\rho^TG$ 叠成的矩阵秩一。三阶稠密族的六个非对角项自由，无法满足 $G_{12}G_{23}G_{31}=G_{13}G_{21}G_{32}$。真行标签则用 §2 的 $G=I+\nu e_j^T$，仅取一个 $\nu_i\ne0$，$k\notin\{i,j\}$。第 $i$ 行与加权和行在 $j,k$ 两列上的子式为 $\nu_i\rho_k\ne0$，也不可能。

**若 $\theta=1$。** 此时 $\ell=e=p=0$，$|K|=r,\ |T|=z$，有 (8) 且 $W_i\subseteq\mathbb C^T$。记 $R=G_{KT}$，$d'_j=G_{jj}=-\rho_j^{-1}\sum_{l\in K}\rho_l R_{lj}$。$R$ 无零列。若 $z>0$，所有 $W_i$ 都要满足 $Rx=0$，故 $D_i\le z-1$。对 $i\in K$ 更有
$$
E_i=\{j\in T:\lambda_{ij}R_{ij}=d'_j\},\qquad
D_i\le |E_i|-\mathbf1_{E_i\ne\varnothing}.
$$
(8) 先给 $z^2$ 条独立条件。再按 $R$ 的每列看 $E_i$ 的等式，系数是可逆对角加秩一。由于 $\rho_l$ 全非零，任何真行子集都独立（看遗漏的那一列），只有全取才可能少一条。设少一条的列数为 $b_0$，$t_0$ 是非空 $E_i$ 数。于是
$$
1=\theta\ge z^2+\sum_{i\in K}|E_i|-b_0-z(z-1)-\sum_{i\in K}|E_i|+t_0=z+t_0-b_0.
$$
若 $b_0=0$，则 $z\le1$。若 $b_0>0$，则 $t_0=|K|,\ b_0\le z$，只能 $|K|=1$。此时每个 $d'_j\ne0$，对 $i\in T$，$W_i$ 只能支撑在 $i$，又被 $R$ 消掉，所以 $D_i=0$。上界中可去掉 $z(z-1)$ 这一扣项，于是 $z\le1$。综上 $z=0$ 或 $1$，均有全部 $D_i=0$，故 $\operatorname{codim}Z_C=1+z\le2<m$，矛盾。

所以 $h\ge2$。由 $2h\le s\le n-1$，四阶已经证完。以下 $m\ge4$。任意删列时若 $\theta=0$，则 $1\le u_i-1\le d_i\le D_i\le1$，故 $w$ 消掉全部 $W_i$。低阶取等族含 $G=I$，各核一般张满，故 $w=0$，$G$ 一般可逆给 $z=0$，与 $z\ge h-1$ 矛盾。于是
$$
\theta\ge1,\qquad p\le e\le b-1-\ell . \tag{9}
$$

## 5　共用一个小空间的情形

不存在这样的 $T\subsetneq[n]$，使 $t=|T|\ge c$，$u_i=c$ 对 $i\in T$，且 $V_j=L$ 对 $j\in T$，$g=\dim L<t$，$L$ 在 $T$ 的坐标全零。

设反例存在。置 $J=T^c,\ j_0=|J|$，$S\subseteq J$ 为 $L$ 的实际支撑，$d=|S|\ge g+1\ge3$，因为 $L$ 不含坐标轴。按 $J,T$ 排序，
$$
B=\begin{pmatrix}Q&Y\\ M&0\end{pmatrix}.
$$
$Y$ 的列独立一般地取自 $L$，故张满 $L$。这也说明固定一般 $B$ 再变化 $A$ 时，$L$ 仍由 $Y$ 确定。记 $\delta_i=\dim\ker N_i(Q)$，$i\in J$。由 (3) 知 $Q$ 的余维至少 $\sum\delta_i$，允许 $Q$ 有零列。

对 $i\in S$，把 $a_i=(x,\zeta)$ 代入与 $T$ 配对的方程。因固定一般 $A$ 后各列可取遍 $L$，故 $xy=\lambda_{il}\zeta_l y_i$ 对每个 $l\in T,y\in L$ 成立。于是 $\lambda_{il}\zeta_l$ 与 $l$ 无关。由固定一般 $B$ 后的完整行纤维，这对整个 $U_i$ 成立。给定 $\zeta$，$x N_i(Q)=-\zeta M$ 的解至多 $\delta_i$ 维。故
$$
u_i\le\delta_i+1\ (i\in S),\qquad u_i\le\delta_i+t\ (i\in J\setminus S).
$$

对 $i\in T$ 置 $\rho_{il}=1/\lambda_{il}$（$l\in J$），若 $\rho_i^T L\ne0$ 置 $\epsilon_i=1$，否则为零。给定 $Q,L,Y$，$M$ 的第 $i$ 行 $\zeta$ 至多有 $j_0+t-c-\epsilon_i$ 个参数。只有 $t=c,\epsilon_i=1$ 需要证明。从 $N_i(B)$ 抽出 $J$ 行及第 $i$ 行并加权消去 $\zeta$ 得
$$
\operatorname{rank}\begin{pmatrix}
 Q-\operatorname{diag}(\lambda_{il}\zeta_l)&Y\\
 \rho_i^TQ&\rho_i^TY
\end{pmatrix}\le n-c=j_0.
$$
取前 $j_0$ 列与最后块中末项非零的一列，子式含非零最高项 $\prod_l\zeta_l$。

若至少一个 $\epsilon_i=0$，置 $\eta=1$，否则 $\eta=0$。选 $L$ 至多用 $g(d-g)-g\eta$ 维，因为一次非零线性泛函就使 $L$ 落在支撑空间的超平面里。再选 $Y$ 用 $gt$ 维。把 $Q,L,Y,M$ 的上界代入 (5)，得
$$
0\ge\operatorname{codim}Z_B-\sum u_i
\ge(d-g)(t-g-1)-g+g\eta+\sum_{i\in T}\epsilon_i\ge0.
$$
若全为一则末项合计至少 $t-g>0$。故只能所有 $\epsilon_i=0$，且上界全取等。此时 $t=c$，$M$ 必有完整的 $tj_0$ 个自由参数。但对任一 $i\in S$，$\delta_i=u_i-1\ge1$，且 $U_i$ 投到 $\zeta$ 的像恰是一条直线。因此
$$
(1/\lambda_{il})_{l\in T}M\in\operatorname{Row}N_i(Q).
$$
左侧随自由 $M$ 可取遍整个行空间环境，右侧余维至少一，矛盾。这里没有把不同权重下的若干行和当成同一行和。

## 6　两侧的核都必须等维

在达到 $s$ 的指标中取 $v$ 最小者作为 $n$。令 $c$ 为普通行的 $u_i$ 最大值，取达到它的 $i$。普通行存在，因为 $\ell\le b-1<m$。由 (7)(9)
$$
|T|\le s-1-\ell-p,\qquad
\kappa=\dim\ker N_i(B)[*,T]=\dim(W_i\cap\mathbb C^T)\ge c-1-p .
$$
这里 $wW_i=0$，且 $\dim\operatorname{pr}_K W_i\le p$。由秩与零度公式，在 $W_i$ 上要求 $K$ 坐标全部为零，至多损失 $p$ 维。普通的 $j\in T$ 满足 $\dim H_{ij}V_j=v_j\ge s-c$。

若 $\ell>0$ 且 $c\ge b$，则 $\kappa\ge\ell$，而秩至多 $s-c-\ell<s-c$。从 $T$ 中先取一个例外指标（若有），再逐个取普通指标。按维数每个普通指标都可使秩增一，因此 $\kappa$ 为零或至多 $\ell-1$，矛盾。

若 $\ell=0$ 且 $c\ge p+2$，则 $\kappa\ge1$，秩至多 $g=s-c$。每个空间至少 $g$ 维，故秩恰为 $g<|T|$，由选取事实，$H_{ij}V_j$ 都是同一 $g$ 维空间。因此 $j\in T$ 均有 $v_j=g,u_j=c$。对每个 $i\in T$ 重做，得 $H_{ij}V_j=L_i$ 对所有 $i,j\in T$ 成立。对角投影使 $L_i$ 第 $i$ 坐标为零，故 $j\ne i$ 时 $V_j$ 该坐标为零且 $V_j=L_i$。因 $g\ge h\ge2$，$|T|\ge3$，任选两个指标可用第三个比较，得所有 $V_j$ 相同且在 $T$ 上为零。由 $n$ 的选择，$g\ge b\ge p+1$，所以 $|T|=g+\kappa\ge g+c-1-p\ge c$，恰被 §5 排除。

于是普通的 $u_i\le b$，有例外时严格，无例外时更有 $u_i\le p+1$。在达到 $s$ 的指标上，记最小的 $v$ 为 $b_*$、最小的 $u$ 为 $a_*$，分别在 $n,n'$ 达到。对第二个指标翻转操作。两边例外数之和至多 $a_*+b_*-2\le s-2\le n-3$，故有 $i\ne n,n'$ 两侧都普通，满足
$$
 s\le u_i+v_i\le b_*+a_*\le s.
$$
于是两侧均无例外，全体达到 $s$ 的指标都取 $(u,v)=(a_*,b_*)$。而选出的 $i$ 同时有 $(u_i,v_i)=(b_*,a_*)$，故二者相等。其余指标同样取等。现在任意编号都能重做，结合 (6)(7)(9) 得
$$
u_i=v_i=h,\quad m\ge2h,\quad \ell=0,\quad p=e=h-1,\quad
\theta=1,\quad k:=|K|=r,\quad |T|=z\in\{h-1,h\}. \tag{10}
$$

## 7　权重使换元奇异时，另一组方程恰好补回

仍用 (8)，记 $R=G_{KT}$，$d'_j=-\rho_j^{-1}\sum_{l\in K}\rho_l R_{lj}$，$G_{TT}=\operatorname{diag}d'$。对 $j\in T$，一般 $A$ 的 $V_j$ 投到 $K$ 上单射。事实上 (8) 是列的线性恒等式，若 $K$ 坐标为零，则 $T$ 坐标也全零，只剩 $e_n$，已排除。各投影空间都有 $h$ 维，列可独立选取，$z\le h$，故 $R$ 满列秩。于是 $W_i$ 投到 $K$ 上单射（只看 $M_i$ 的 $K,T$ 块）。又 $D_i\ge h-1=p$，所有投影包含在同一个 $p$ 维空间，故
$$
D_i=p,\qquad\operatorname{pr}_K W_i=L_0,\qquad
\operatorname{codim} Z_G=m(h-1)+1. \tag{11}
$$

$L_0$ 不缺任何坐标。对 $j\in K$，由 §4.1 在稠密一批 $G$ 上 $w_j$ 无界。故 $G_{*j}$ 不支配，否则如 §4.2 一般只允许有限个 $w_j$。若 $L_0$ 缺第 $j$ 坐标，删掉 $G$ 第 $j$ 列，各右核维数仍为 $D_i>0$。由 (3) 的真标签严格性，保留列的余维至少 $1+\sum_iD_i$。被删列本身再损失至少一维，违背 (11)。

取 $l\in L_0$ 全支撑并归一某一项为一。每个 $W_i$ 中唯一地有 $(l,x_i)$，置 $Y=G_{KK}l$。从 $M_i(l,x_i)^T=0$ 取 $K$ 行及 $T$ 行，得
$$
 G_{ij}=\frac{Y_j+(Rx_i)_j}{\lambda_{ij}l_j}\quad(j\in K),\qquad
 G_{TK}l=0,\qquad (d'_j-\lambda_{ij}G_{ij})x_{ij}=0\quad(j\in T). \tag{12}
$$
中间式来自对每个 $i\in T$ 取第 $i$ 坐标，利用 $\lambda_{ii}=1$。至此所有行都可恢复。

对 $i\in K$，令 $E_i=\{j\in T:\lambda_{ij}R_{ij}=d'_j\}$。照 §4.2，逐列条件至多各少一条，记实际少掉的列数为 $b_0$。少掉的列必然全取，且 $d'_j\ne0$，否则 $R$ 有零列。此时对 $i\in T\setminus\{j\}$，(12) 强制 $x_{ij}=0$。所以有下表。

| 数据 | 自由参数上界 |
|---|---:|
| $R$，含已确定的 $d'$ | $kz-\sum_{i\in K}\vert E_i\vert +b_0$ |
| $x_i$，$i\in K$ | $\sum_{i\in K}\vert E_i\vert $ |
| $x_i$，$i\in T$ | $z^2-b_0(z-1)$ |
| $l$ | $k-1$ |
| $Y$ | $k-1$ |

最后一行也省了一个。任选 $i\in T$，把恢复式代进 $G_{iK}l=0$，得到 $\sum_{j\in K}(Y_j+(Rx_i)_j)/\lambda_{ij}=0$，对尚未选取的 $Y$ 确有一条非零线性条件。

这些数据能恢复 $G$，所以其余维下界减去 (11) 的余维至少为
$$
 (m-2)k-m(h-1)+1+b_0(z-2).
$$
当 $z\ge2$，因 $k\ge m-h$，下界至少 $(m-1)(m-2h)+1>0$。当 $z=1$，$h=2,k=m-1,b_0\le1$，下界至少 $m^2-4m+2\ge2$。两种都矛盾。至此没有额外分支，归纳完成。§3 的光滑点及真标签的一般满秩性给泛约化，也可直接由方向空间定理得到。$\square$

## 8　三阶例外到底依赖什么

给定全序，令 $A$ 为该序的一般上三角阵，每列 $B$ 由回代唯一确定方向。恢复全部尺度后有 $n(n+1)/2+n$ 个参数，与 $n^2$ 的差是
$$
 n^2-\big(n(n+1)/2+n\big)=n(n-3)/2.
$$
三阶恰好为零，四阶已差二。这个维数式解释六个全序为何在三阶能各自成片。§§3–7 另外证明升阶后没有别的族补上空缺。两件事缺一不可。若希望单从形状看出原系数的特殊性，关键在于 $H_{ii}$ 抹去自身坐标，而 $H_{ij}$ 只沿第 $j$ 轴剪切且保持第 $i$ 坐标。剪切量无需相等。

## 9　一、二阶的完整清单

二阶不能沿用这个预期维计数。设
$$
A=\begin{pmatrix}x&a\\b&y\end{pmatrix},\qquad B=\begin{pmatrix}u&c\\d&v\end{pmatrix}.
$$
四式为 $ad=bc=0$，$xc+av=\lambda_{12}ac$，$bu+yd=\lambda_{21}bd$。恰有四片。

| 方程 | 维数 |
|---|---:|
| $a=c=0,\ bu+yd=\lambda_{21}bd$ | 5 |
| $b=d=0,\ xc+av=\lambda_{12}ac$ | 5 |
| $A=0$ | 4 |
| $B=0$ | 4 |

前两式的剩余二次型均为秩四，故不可约。由 $ad=bc=0$ 分四种选零方式。除了前两种，若 $a=b=0$ 而 $c,d$ 均非零，则 $x=y=0$，否则已在前两片之一。若 $c=d=0$，同理。四片互不包含。方向空间只剩前两族，均为一维。二阶特别之处是维数已经超出预期，三阶则恰有预期维但满支撑仍分裂，四阶起满支撑才合成一片。一阶方程恒等，仿射为一个二维平面，方向为一个点。
