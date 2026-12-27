# 重合关系的全部线性对称性

[研究目录](../README.md) · D023 · [适用范围与复现](../reproducing.md) · [English](../../docs/algebra/symmetries.md)

接 [22 的初等重构](reconstruction.md)。本篇不指定单位，不要求两个输入共用坐标变换，并允许比例参数未知。

## 定理

记 $\Delta_\lambda(A,B)=AB-\lambda(A\circ B)$。在任意域 $K$ 上取 $n\ge3$，$\lambda,\mu\in K^\times$，$F,G$ 为 $M_n(K)$ 的可逆线性变换。若对所有 $A,B$ 都有

$$
\Delta_\lambda(A,B)=0\quad\Longrightarrow\quad
\Delta_\mu(F(A),G(B))=0,
$$

则 $\mu=\lambda$，且存在同一个置换矩阵 $P$ 和可逆对角阵 $D,E$ 使

$$
\boxed{F(A)=D P A P^T,\qquad G(B)=P B P^T E.}
$$

反之这些变换双向保持重合关系，因为变换后的偏差等于 $D P\Delta_\lambda(A,B)P^T E$。只要求变换可逆，输入 $A,B$ 可以任意奇异或稀疏。若容许交换两个输入槽，先复合 $(A,B)\mapsto(B^T,A^T)$ 即归入本定理。这里讨论分开作用于两个输入的变换，没有涵盖任意混合两槽的线性变换。

若 $F=G$，必须 $D=E=cI$。若还固定单位，则 $c=1$。$\lambda=0$ 时普通零乘积容许 $(A,B)\mapsto(AQ,Q^{-1}B)$ 中任意 $Q\in GL_n$，须另论。二阶例外见 [22](reconstruction.md)。

## 1　从零关系得到标量双线性形式空间

设 $x_i$ 是 $A$ 第 $i$ 行的转置，$y_j$ 是 $B$ 第 $j$ 列。则

$$
d^\lambda_{ij}=(\Delta_\lambda)_{ij}=x_i^T T^\lambda_{ij}y_j,\qquad
T^\lambda_{ij}=I-\lambda e_j e_i^T .
$$

此处 $e_i$ 表示标准列向量。记 $\mathcal S_\lambda$ 为所有在 $\Delta_\lambda=0$ 上消失的标量双线性形式组成的空间。则

$$
\mathcal S_\lambda=\bigoplus_{ij} K d^\lambda_{ij}.
$$

证明只需把 $A,B$ 分别限制到一行、一列。这时只有一个方程。若双线性形式 $f$ 在 $x^TTy=0$ 时消失，写 $f=x^TSy$，则对每个 $y$ 有 $Sy\in K Ty$，特别是 $\ker T\subseteq\ker S$。由 $Ty\mapsto Sy$ 在像空间上定义的线性变换保持每条直线且将每个向量送到其倍数，故为标量。把各行列块加起来即可，直和性由不同变量块得到。

因此沿 $(F,G)$ 拉回的 $\mathcal S_\mu$ 包含于 $\mathcal S_\lambda$。二者维数同为 $n^2$，拉回可逆，故等于。拉回保持每个标量双线性形式的秩，即相应 $n^2\times n^2$ 系数矩阵的秩。

## 2　秩至多 $n$ 的部分恢复行列

对系数表 $C=(c_{ij})$，$\sum c_{ij}d^\lambda_{ij}$ 的矩阵按输入的行、列分块为

$$
H_\lambda(C)=[c_{ij}T^\lambda_{ij}]_{i,j}.
$$

**引理。** $\operatorname{rank} H_\lambda(C)\le n$ 当且仅当 $C$ 支撑在一行或一列内，零表也包括在内。

充分性显然。若 $C$ 为对角表，两个非零块就给出秩至少 $2(n-1)>n$。否则取 $i\ne j$ 且 $c_{ij}\ne0$。枢轴块可逆，$(T^\lambda_{ij})^{-1}=I+\lambda e_je_i^T$。若总秩至多 $n$，则所有其余 Schur 补都为零。省略上标即

$$
c_{kl}T_{kl}
=\frac{c_{kj}c_{il}}{c_{ij}} T_{kj}T_{ij}^{-1}T_{il},
\qquad k\ne i,\ l\ne j.
$$

右端矩阵乘积的秩至少为 $n-2>0$。展开有

$$
T_{kj}T_{ij}^{-1}T_{il}
=I-\lambda e_j e_k^T-\lambda e_l e_i^T+\beta e_j e_i^T
$$

其中 $\beta$ 的值无关紧要。当 $k\ne l$，该乘积的 $(l,k)$ 元为零，而 $T_{kl}$ 在此为 $-\lambda$。当 $k=l$，乘积的 $(j,k)$ 元为 $-\lambda$，而 $T_{kk}$ 为对角阵。故两者不成比例，必有 $c_{kl}=0$ 且 $c_{kj}c_{il}=0$。这正说明支撑全在第 $i$ 行或全在第 $j$ 列。引理得证。

所有元素的秩都至多为 $n$ 的极大线性子空间恰为这 $2n$ 个行、列空间。事实上，若两个不同位置不同行也不同列，空间中不能有两张表分别在那里取非零值，否则其中一张或两者之和违反引理。因此全体支撑中的任意两个位置同行或同列，整个支撑只在一条线上。该论证也适用于有限域。

还能内在区分行、列。对一整个行空间，所有双线性形式的公共左根空间维数为 $n^2-n$，因为左输入对应的那一行必须为零。对一整个列空间，至少 $n-1$ 条左输入行必须为零，余下的一行须属于对角块的左核，故公共左根空间维数至多一。故拉回分别置换行空间与列空间。取交得

$$
d^\mu_{ij}(F(A),G(B))=c_{ij}d^\lambda_{\pi(i),\tau(j)}(A,B),\qquad c_{ij}\ne0.
$$

同时，行空间的公共左根空间和列空间的公共右根空间表明 $F(A)$ 的第 $i$ 行只依赖于 $A$ 的第 $\pi(i)$ 行，$G(B)$ 的第 $j$ 列只依赖于 $B$ 的第 $\tau(j)$ 列。

## 3　两套重编号必须相同

先同时重编号原来的行列，令 $\pi$ 为恒等，剩下列置换 $\sigma=\pi^{-1}\tau$。把对应的行变换的转置记为 $U_i$，列变换的逆记为 $W_j$。上一节的等式变为

$$
U_i T^\mu_{ij}=c_{ij} T^\lambda_{i,\sigma(j)} W_j. \tag{1}
$$

**第一步。** 对每个 $\ell$，所有 $i\ne\ell$ 都有 $U_i e_\ell\in K e_\ell$，并且每个 $W_j$ 都是对角阵。

固定不同的 $i,k$ 和 $\ell\notin\{i,k\}$，记 $u=U_i e_\ell,\ w=U_k e_\ell$。令 $s=\sigma(j)$，$v_s=W_j e_\ell$。则

$$
T^\lambda_{is}v_s=c_{ij}^{-1}u,\qquad T^\lambda_{ks}v_s=c_{kj}^{-1}w.
$$

两式相减落在 $K e_s$。若 $u,w$ 线性无关，每次相减都非零，于是 $\operatorname{span}(u,w)$ 包含所有 $e_s$，与 $n\ge3$ 矛盾。故 $u,w$ 共线。

若 $u$ 不平行 $e_s$，两式左端相等，于是 $(v_s)_i=(v_s)_k$。取 $s\notin\{i,k\}$，可得 $u_i=u_k$，唯有 $u$ 平行该 $e_s$ 时须另看，此时这两个分量本来就是零。若公共值非零，$u$ 不平行 $e_i$，再取 $s=i$ 得 $u_i=(1-\lambda)u_k$，与 $\lambda\ne0$ 矛盾。因此 $u_i=u_k=0$。

对每个 $k\notin\{i,\ell\}$ 重复，便有 $U_i e_\ell\in K e_\ell$。给定 $j,\ell$，取 $i$ 不同于 $\ell,\sigma(j)$，则 $T^\lambda_{i,\sigma(j)}$ 可逆且固定 $e_\ell$，故由 (1) 得 $W_j e_\ell\in K e_\ell$。

**第二步。** 设 $u_{i\ell}=(U_i)_{\ell\ell}$，$w_{j\ell}=(W_j)_{\ell\ell}$。对 $\ell\ne i$，

$$
u_{i\ell}=c_{ij}w_{j\ell}.
$$

任意两行 $i,k$ 取第三个 $\ell$，就得到 $c_{ij}/c_{kj}$ 与 $j$ 无关。故 $c_{ij}=a_i b_j$。把 $U_i$ 除以 $a_i$，把 $W_j$ 乘以 $b_j$，即可把 (1) 中的 $c_{ij}$ 归一为一。此时全部 $W_j$ 是同一个可逆对角阵 $D_0=\operatorname{diag}(d)$，且 $\ell\ne i$ 时 $U_i e_\ell=d_\ell e_\ell$。

**第三步。** 取两列 $j\ne l$，选 $i\notin\{j,l\}$。把归一后的 (1) 分别作用于 $e_i$ 再相减，得到

$$
\mu(d_j e_j-d_l e_l)=
\lambda d_i(e_{\sigma(j)}-e_{\sigma(l)}).
$$

左右支撑相同，所以 $\sigma$ 固定每个无序二元子集。$n\ge3$ 时必为恒等。于是 $d_j=d_l$ 对所有列成立，继而 $\mu=\lambda$。此时 $D_0$ 是标量阵，(1) 取 $j\ne i$ 即得每个归一后的 $U_i=D_0$。恢复两侧的倍数以及初始的共同置换即得定理。$\square$

## 4　进一步允许每格有不同的系数

把 $\lambda$ 换成逐项非零的权重表 $L$，设 $L_{ii}=1$。同样令 $M$ 逐项非零且 $M_{ii}=1$。则

$$
AB=L\circ A\circ B\quad\Longrightarrow\quad
F(A)G(B)=M\circ F(A)\circ G(B)
$$

对所有输入成立，当且仅当有可逆对角阵 $D,E,S$ 和置换阵 $P$，使

$$
F(A)=D P A P^T S,\qquad G(B)=S^{-1}P B P^T E,\qquad
M=S(P L P^T)S^{-1}.
$$

**证明。** 第 1、2 节不变，枢轴证明里两项 $-\lambda$ 分别换成相应位置的非零权重的相反数即可。第 3 节第一步得到 $u,w$ 共线后，直接取 $s=i$，$T^L_{ii}$ 的第 $i$ 行为零，故 $u_i=0$。取 $s=k$ 得 $w_k=0$，从而 $u_k=0$。第二步照旧。设 $\widetilde L=PLP^T$，第三步变为

$$
M_{ij} d_j e_j-M_{il}d_l e_l=
d_i(\widetilde L_{i,\sigma(j)}e_{\sigma(j)}-\widetilde L_{i,\sigma(l)}e_{\sigma(l)}).
$$

故 $\sigma$ 恒等，$M_{ij}=d_i\widetilde L_{ij}/d_j$。由 (1) 的加权形式取任一 $j\ne i$ 得 $U_i e_i=d_i e_i$。所以归一后的 $U_i=W_j=S=D_0$。反向直接代入。

**可计算的分类。** 共同重编号之后，记 $r_{ij}=M_{ij}/\widetilde L_{ij}$。两套关系线性等价当且仅当

$$
r_{ij}r_{ji}=1,\qquad r_{ij}r_{jk}r_{ki}=1
$$

对不同指标都成立。必要性由比值相消得到。充分性取 $d_1=1,\ d_i=r_{i1}$，便有 $r_{ij}=d_i/d_j$。所以只看二环和三环的权重乘积即可，不用枚举长环。

## 5　文献位置与核验

从零集恢复双线性形式的张成空间，属于零积决定问题的思路。可对照 [Zero product determined matrix algebras](https://www.sciencedirect.com/science/article/pii/S0024379507005289)。第 1 节只做了这一步。第 2、3 节还需恢复行列与参数。关于原等式本身可对照 [A Schur-fire Way to Make Matrix Products Coincide](https://scholarship.claremont.edu/jhm/vol16/iss1/4/)。这里没有把检索未见同一定理当成首创证明。

配套程序 checks/reconstruction.py 逐一检验三阶二元域的 512 张系数表，以及三阶三元域在 $\lambda=1,2$ 下各 19683 张系数表的秩判据。这些是有限例子，不能替代一般证明。
