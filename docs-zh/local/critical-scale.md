# 五阶例子的临界尺度与距离公式

[研究目录](../README.md) · D049 · [适用范围与复现](../reproducing.md) · [English](../../docs/local/critical-scale.md)

取实数或复数矩阵。令 $\mathcal M=M_5$，$\mathcal U$ 为对分块 $4+1$ 的上三角矩阵代数，即只要求第 5 行前 4 个位置为零。令
$$
\Gamma(\mathcal S)=\{(A,B)\in\mathcal S^2: AB=A\circ B\},\qquad
\mathcal S\in\{\mathcal M,\mathcal U\}.
$$
以两张矩阵的 Frobenius 范数平方之和作为距离平方。显式给定
$$
Z_\varepsilon=\begin{pmatrix}
0&1&0&-1&\varepsilon\\
1&0&1&0&\varepsilon\\
0&-1&0&1&0\\
1&0&1&0&0\\
0&0&0&0&0
\end{pmatrix}
=Z_0+\varepsilon K,\qquad K=E_{15}+E_{25},\quad\varepsilon\ge0.
$$
目标矩阵对和到两种解集的距离分别记为
$$
P(t,\varepsilon)=(I+tZ_\varepsilon,I-tZ_\varepsilon),\qquad
d_{\mathcal S}(t,\varepsilon)=\operatorname{dist}(P(t,\varepsilon),\Gamma(\mathcal S)).
$$
参数 $t$ 可正可负。两种解集均为闭集，最近点存在。以下不要求最近点唯一，也不假设它们构成光滑曲线。

## 1　主要结论

**限制在块上三角代数中。** 对有界的 $\varepsilon\ge0$，包括随 $t$ 变化的情形，
$$
\boxed{d_{\mathcal U}(t,\varepsilon)^2=8|t|^3+o(|t|^3).} \tag{1}
$$

**允许使用全部矩阵元。** 当 $\varepsilon=0$ 时，距离平方首项仍是 $8|t|^3$。任取固定的 $\varepsilon>0$，则
$$
\boxed{\lim_{t\to0}\frac{d_{\mathcal M}(t,\varepsilon)^2}{t^4}
=\varepsilon^4-2\varepsilon^3+2\varepsilon^2+6+\frac{16}{\varepsilon^2}.} \tag{2}
$$
此时任何经过 $(I,I)$ 且具有给定速度的二次可微解弧都必须使用原来禁止的回向位置，第一个矩阵的 $(5,1),(5,2)$ 两项分别为 $2t^2/\varepsilon+o(t^2)$ 与 $-2t^2/\varepsilon+o(t^2)$。

**两者之间的临界尺度。** 若 $\varepsilon/\sqrt{|t|}\to\kappa\in[0,\infty)$，则
$$
\boxed{
\lim_{t\to0}\frac{d_{\mathcal M}(t,\varepsilon)^2}{|t|^3}
=f(\kappa)=
\begin{cases}
8-\dfrac43\kappa^2,&0\le\kappa\le \dfrac32,\\[3pt]
4(r-\kappa)^2+\dfrac{16}{r^2},&\kappa\ge\dfrac32,
\end{cases}
\qquad r-\kappa=\frac4{r^3},\quad r\ge2
} \tag{3}
$$
其中 $r$ 只用于第二段。$f$ 及一阶导数连续，但在 $\kappa=3/2$ 不二次可微。第 4 节给出的最优修正中，$\kappa<3/2$ 时还需在前四个顶点内部补一对同色位置，$\kappa\ge3/2$ 时仅靠第 5 个顶点即可达到最优首项。

若 $\varepsilon\to0$ 且 $\varepsilon/\sqrt{|t|}\to\infty$，另有
$$
d_{\mathcal M}(t,\varepsilon)^2\sim 16t^4/\varepsilon^2 .\tag{4}
$$
这条等价式需要单独证明，因为固定参数的渐近式 (2) 本身不具有这种一致性。

## 2　局部消元和误差估计

下面给出独立证明。一般方法见 [45](obstruction.md)。

在 $(I,I)$ 附近，可写 $A=D_A(I+X), B=(I+Y)D_B$，其中 $D_A,D_B$ 是各自的对角部分，$X,Y$ 对角为零。对角缩放保留方程。非对角条件为
$$
X+Y+\operatorname{off}(XY)-X\circ Y=0.
$$
这里 $\operatorname{off}$ 表示把对角元置零。对 $Y$ 的微分在原点为恒等，故有唯一解析解 $Y=Y(X)$。若 $X\in\mathcal U$，同样方程限制到 $\mathcal U$ 仍可唯一求解，故 $Y\in\mathcal U$。直接展开得
$$
\begin{aligned}
Y(X)&=-X+H(X)+O(\|X\|^3),& H(X)&=\operatorname{off}(X^2)-X\circ X,\\
F_i(X)&=(XY(X))_{ii}=-q_i(X)+T_i(X)+O(\|X\|^4),\\
q_i(X)&=\sum_{j\ne i}x_{ij}x_{ji},&
T_i(X)&=(X^3)_{ii}-\sum_{j\ne i}x_{ij}x_{ji}^2 .
\end{aligned}
$$
剩下恰好 $F(X)=0$ 五式。记
$$
P_Z W=dq_Z(W)=\sum_{i<j}(z_{ij}w_{ji}+z_{ji}w_{ij})(e_i+e_j).
$$
$e_i$ 为标准列向量。对所有 $\varepsilon$ 有
$$
q(Z_\varepsilon)=0,\qquad T(Z_\varepsilon)=(0,-2,0,-2,0)^T=:T.
$$
$P_{Z_0}$ 的像由四环上的 $e_i+e_j$ 张成，其左核由
$\sigma=(1,-1,1,-1,0)^T$ 和 $e_5$ 张成。任取四环中三条边，各选一个反向系数非零的变量，可得到该像的基。$\sigma^TT=4$。

**怎样把归一化计算换回原距离。** 以下 $\varepsilon$ 有界。假定候选解与目标的距离是 $O(\delta)$，其中 $t^2\le\delta=o(|t|)$。则两张对角矩阵都为 $I+O(\delta)$，且 $X=tZ_\varepsilon+R$，$R=O(\delta)$。两边相对目标的非对角误差分别为
$$
R+O(|t|\delta),\qquad -R+t^2H(Z_\varepsilon)+O(|t|\delta).
\tag{5}
$$
对角误差只会增加距离平方。反过来，构造上界时可以直接取 $D_A=D_B=I$。做下界只需考察距离与目标阶相比有界的序列，再取缩放后误差的收敛子列，因此不要求最近点随参数光滑。

## 3　固定正参数时怎样实现二阶最优补偿

取 $\varepsilon>0$ 固定，简写 $Z=Z_\varepsilon,\ H=H(Z),\ P=P_Z$。在 $X=tZ+t^2W$ 处，
$$
F(X)/t^3=T-PW+O(t).
$$
$P$ 满射。除原有四环的三个独立向量外，新增两列 $\varepsilon(e_1+e_5)$ 与 $\varepsilon(e_2+e_5)$ 在左核基 $\sigma,e_5$ 下给出可逆二阶矩阵。于是任何满足 $PW=T$ 的 $W$ 都能延拓成解析真解。只需将 $W$ 改成 $W+R_1$，限制 $R_1$ 到 $P$ 的一个可逆补空间，对解析延拓后的 $F/t^3$ 使用隐函数定理，得到 $R_1(0)=0$。

$PW=T$ 的第 5 行和前四行的交替和分别给出
$$
\varepsilon(w_{51}+w_{52})=0,\qquad
\varepsilon(w_{51}-w_{52})=4.
$$
因第 5 行的非对角初速度为零，恢复对角缩放不改变这两项的二次系数。因此必须有 $w_{51}=2/\varepsilon,\ w_{52}=-2/\varepsilon$。

由 (5) 取 $\delta=t^2$，并用上面的可延拓性，距离平方除 $t^4$ 的极限恰为
$$
\min_{PW=T}\{\|W\|_F^2+\|H-W\|_F^2\}
=\tfrac12\|H\|_F^2+2\min_{PR=T-PH/2}\|R\|_F^2.
$$
确切地，任意最近解序列的 $(X-tZ)/t^2$ 有界，任一极限点满足 $PW=T$，故右边也给下界。

$H$ 的左上四阶块只有八个四环位置取 $-1$，其余为零。末行全零，末列为 $(\varepsilon-\varepsilon^2,\varepsilon-\varepsilon^2,-\varepsilon,\varepsilon,0)^T$。故
$$
\tfrac12\|H\|_F^2=4+2\varepsilon^2-2\varepsilon^3+\varepsilon^4,\qquad
T-PH/2=(1,-1,1,-1,0)^T.
$$
$R$ 的两个回向位置仍为 $\pm2/\varepsilon$，贡献 $8/\varepsilon^2$。其余所需右端在前四个坐标为 $b=(-1,1,1,-1)^T$。设 $P_4$ 为四环对应的线性映射，$P_4P_4^*$ 等于边权均为 2 的无符号图拉普拉斯矩阵，即对四条边求和 $2(e_i+e_j)(e_i+e_j)^T$。直接计算 $P_4P_4^*b=4b$。故 $P_4^*b/4$ 是最小范数解，范数平方为 $1$。其他位置取零。合并得 (2)。

## 4　当 $\varepsilon$ 与 $\sqrt{|t|}$ 同阶

先固定 $\kappa\ge0$，取 $\rho=\sqrt{|t|}$，$\eta=\operatorname{sgn}t$，$\varepsilon=\kappa\rho$，故 $t=\eta\rho^2$。记 $P_0=P_{Z_0}$。

### 4.1　下界只剩一个实变量

考虑达到 $O(\rho^3)$ 距离的候选解。在一条子列上写
$$
X=t(Z_0+\rho B_\rho),\qquad B_\rho\longrightarrow B_* .
$$
这里 $B_\rho,B_*$ 仅是增量系数，不是矩阵对的第二张。代入 $F=0$ 并除以 $\rho^4$ 得
$$
0=-\rho P_0B_\rho-\rho^2q(B_\rho)+\eta\rho^2T+O(\rho^3).
$$
先取一阶极限，再分别左乘 $\sigma^T,e_5^T$ 取二阶极限，得到
$$
P_0B_*=0,\qquad \sigma^Tq(B_*)=4\eta,\qquad q_5(B_*)=0. \tag{6}
$$
由 (5) 可知距离平方除以 $\rho^6$ 的下极限至少是 $2\|B_*-\kappa K\|_F^2$，其中子列可先选择为实现下极限者。

记 $x_i=(B_*)_{i5}$、$y_i=(B_*)_{5i}$，$a=(B_*)_{13}(B_*)_{31}$，$b=(B_*)_{24}(B_*)_{42}$。由 (6) 有
$$
u=x_1y_1+x_3y_3=-(x_2y_2+x_4y_4),\qquad a-b=2\eta-u .
$$
内部两对位置的范数平方至少为 $2|a|+2|b|\ge2|2\eta-u|$。

令 $v=|u|$。对顶点组 $\{1,3\}$，令 $r_+=\|(x_1,x_3)\|_2$。因
$|x_1y_1+x_3y_3|\le r_+\|(y_1,y_3)\|_2$，该组去往和返回第 5 点的误差平方至少为
$$
(r_+-\kappa)^2+v^2/r_+^2.
$$
另一组 $\{2,4\}$ 给出相同下界形式，变量为 $r_-$。这两组可分别取相同的最小值。因此
$$
\|B_*-\kappa K\|_F^2
\ge\min_{r,v\ge0}\left\{2|2-v|+2(r-\kappa)^2+\frac{2v^2}{r^2}\right\}.
\tag{7}
$$
约定 $r=0$ 时只有 $v=0$ 允许，此时分式记为零。以上只用模长与三角不等式，复数修正也不能把这个界降低。

固定 $r$ 时不必取 $v>2$，最优值为 $v=\min(r^2/2,2)$。故 (7) 右端是下式最小值
$$
G(r)=
\begin{cases}
4-r^2/2+2(r-\kappa)^2,&0\le r\le 2,\\[2pt]
2(r-\kappa)^2+8/r^2,&r\ge2.
\end{cases}
$$
两段在 $2$ 处一阶相接且各自严格凸，所以全局最优点唯一。$\kappa\le3/2$ 时 $r=4\kappa/3$。$\kappa\ge3/2$ 时 $r-\kappa=4/r^3$，其在 $[2,\infty)$ 上的根唯一。代回 $2G(r)$ 得到 (3) 的下界。

### 4.2　这个下界有精确解达到首项

取上面最优的 $r,v$，令
$$
B_*=r(E_{15}+E_{25})
+\eta\,\frac{v}{r}(E_{51}-E_{52})
+\sqrt{2-v}(E_{13}+\eta E_{31}).
\tag{8}
$$
$r=0$ 时把 $v/r$ 解释为零。直接核对 (6) 成立，且 $\|B_*-\kappa K\|_F^2=G(r)$。还须证明有真解带着这个首项。

当 $r>0$，把 (8) 的 $E_{51},E_{52}$ 系数当成两个独立变量，记变化后的矩阵为 $B'$。令 $W$ 仅在四环上选定的三条树边各有一个自由变量，取
$$
X=t(Z_0+\rho B'+\rho^2 W).
$$
由于 $P_0B'\equiv0$，式 $F(X)/\rho^6$ 在零点解析，其值为
$$
\eta T-q(B')-P_0W .
$$
$B'=B_*$ 时，(6) 保证可由树边唯一解出 $W$。两个可调回向变量对 $q(B')$ 的微分列是 $r(e_1+e_5)$、$r(e_2+e_5)$，经 $\sigma^T,e_5^T$ 投影后的行列式为 $2r^2\ne0$。连同三个树边变量，五个方程的微分可逆。隐函数定理给出关于 $\rho$ 的解析选择，因而得到真实矩阵对，达到 (3) 首项。

当 $r=0$，必有 $\kappa=0$。此时只做左上四阶块。把 (8) 中 $E_{31}$ 的系数当成变量，保留 $E_{13}$ 系数 $\sqrt2$。其投影后的微分为 $2\sqrt2\ne0$，与三个树边变量一起可逆。左上四阶方程同样可解析求解，其余补单位块即可。这同时证明 $\varepsilon=0$ 的结论。

对 $\varepsilon/\sqrt{|t|}\to\kappa$ 而不要求精确相等时，两目标之差的范数为 $2|t||\varepsilon-\kappa\sqrt{|t|}|=o(|t|^{3/2})$。到闭集的距离是 1-Lipschitz 的，所以同一首项仍成立。

### 4.3　阈值处的正则性

在 $\kappa=3/2$，两段函数值都为 $5$，导数都为 $-4$。第二段求导时利用 $r-\kappa=4/r^3$，得
$$
f'(\kappa)=-8(r-\kappa),\qquad r'(\kappa)=\frac1{1+12/r^4}.
$$
于是阈值处的左、右二阶导数分别为 $-8/3$ 与 $24/7$。这里是最小距离首项作为参数函数的正则性，不能与固定方向上解弧关于 $t$ 的正则性混同。

在最优式 (8) 中，$\kappa$ 到达 $3/2$ 时 $v$ 恰好达到 $2$，内部两项的系数同时降为零。若 $\kappa<3/2$，由 (7) 中最优 $r,v$ 的唯一性，任何达到最优首项的极限系数都满足 $|a-b|\ge 2-v>0$，所以内部同色位置确实不能全部省掉。

## 5　块上三角代数中的距离

若两张矩阵都保持块上三角，左上四阶块必须单独满足精确等式。这一块的直线方向就是 $Z_0$ 的左上四阶块。其最小距离平方首项为 $8|t|^3$，由第 4 节的 $\kappa=0$ 上界（直接在四阶块构造）和下界（四阶解扩充单位块即五阶解）可知。故 (1) 的下界对任意 $\varepsilon$ 成立。

反过来，取第 4 节构造的归一化四阶精确解 $(A_4,B_4)$。上三角右上列令 $x=t\varepsilon w$，其中 $w=(1,1,0,0)^T$。取
$$
A=\begin{pmatrix}A_4&x\\0&1\end{pmatrix},
\quad B=\begin{pmatrix}B_4&y\\0&1\end{pmatrix},
\qquad y=-(A_4-\operatorname{diag}x)^{-1}x .
$$
$\operatorname{diag}x$ 表示以 $x$ 为对角线的矩阵。由于 $A_4=I+O(|t|)$，有界 $\varepsilon$ 下该逆矩阵存在且 $y=-t\varepsilon w+O(t^2)$ 一致成立。此式恰是右上列的全部方程。新增的距离平方为 $O(t^4)$，证明 (1)。

## 6　从临界尺度到固定参数之间

假设 $\varepsilon\to0$ 且 $|t|/\varepsilon^2\to0$。记 $\lambda=t/\varepsilon$，所以 $\lambda\to0$。

**上界。** 取 $V=uE_{51}+vE_{52}$，$W$ 仍由三条树边组成。置
$$
X=tL,\qquad L=Z_\varepsilon+tW+\lambda V,\qquad t=\varepsilon\lambda.
$$
因为 $q(V)=0$，且 $V$ 与 $W$ 没有反向共用的边，精确展开为
$$
q(L)=t\big(P_0W+u(e_1+e_5)+v(e_2+e_5)\big)+t^2q(W).
$$
因此作为两个独立参数 $\varepsilon,\lambda$ 的函数，$F(tL)/t^3$ 在 $(0,0)$ 有解析延拓。其值为
$$
T-P_0W-u(e_1+e_5)-v(e_2+e_5).
$$
关于三个树边参数和 $u,v$ 的微分可逆。解得 $u\to2,\ v\to-2$，$W$ 有界。由隐函数定理，这些首项来自真正的解。归一化修正为
$$
X-tZ_\varepsilon=\frac{t^2}{\varepsilon}(2E_{51}-2E_{52}+o(1)).
$$
用 (5) 且 $t^2=o(t^2/\varepsilon)$，两张矩阵合计距离平方至多为 $(16+o(1))t^4/\varepsilon^2$。

**下界。** 取任意最近点，按上界及 (5) 写 $X=t(Z_\varepsilon+R)$，$R=O(|t|/\varepsilon)$。从 $F(X)=0$ 得
$$
P_{Z_\varepsilon}R/t+q(R)/t=T+o(1).
$$
关键正是 $\|q(R)/t\|=O(|t|/\varepsilon^2)=o(1)$。分别左乘 $\sigma^T,e_5^T$，得
$$
\frac{\varepsilon}{t}R_{51}\to 2,\qquad
\frac{\varepsilon}{t}R_{52}\to-2 .
$$
仅这两个位置已经要求第一张矩阵付出至少 $(8+o(1))t^4/\varepsilon^2$ 的平方误差，第二张由 (5) 付出相同下界。故 (4) 成立。

## 7　解释和边界

[48 的共同代数](motion-algebra.md) 比较哪些方向可在指定代数内部实现。这里把同一选择变成最近距离。任意固定的正 $\varepsilon$ 都让完整矩阵空间允许 $O(t^2)$ 的修正，而块上三角约束保留 $|t|^{3/2}$ 的代价。当新增两项随 $t$ 一起变小时，(3) 精确算出了两种补偿方式如何切换。

本文取的是同向、等强度的两个新增位置和固定的矩阵对 Frobenius 度量。阈值 $3/2$ 与系数 $8,16$ 均针对这组数据，不主张它们是所有五阶方向的常数。以上是本项目的推导，尚无独立发表优先权认定。
