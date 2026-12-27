# 共享对角平移的完美匹配与单值群

[目录](../README.md) · [English](../../docs/core/coupled-shifts.md) · [论文与核验](../../paper/coupled-shifts/README.md)

给定复矩阵 $P$，寻找同时使所有下列行列式为零的 $t$。固定 $\lambda_{ii}=1$、$\lambda_{ij}\ne0$ 及 $c_{ii}\ne0$。

$$
\det(P-\operatorname{diag}_i(\lambda_{ij}P_{ij}+c_{ij}t_i))=0,\qquad j=1,\ldots,n.
$$

对一般 $P$，解数为掩码 $M$ 的永积。画边 $i\to j$ 当且仅当 $c_{ij}\ne0$。读取坐标集合 $J$，取能走到它的全部顶点集 $A$，包含集合自身。每组可实现读数都恰有 $\operatorname{per} M[A^c]$ 个候选解。该诱导子图没有非平凡有向环时可唯一恢复。详见论文推论 E。

## 依赖及比较

正文第 2 节用经典多齐次计数 [B, Mc]。第 3 至 5 节使用 [PC] 的分类，[CHS] 是无权问题的先例。第 6 至 9 节比较 [D, E] 的稀疏分解和群论，并借鉴 [ZFD] 命题 5 和 [K] 的集合覆盖。第 10 至 11 节比较多参数谱 [M, PG]、消元 [S, CK] 和逆特征值 [BS, RW]。各来源的具体用途见论文。

- [B](https://arxiv.org/pdf/cs/0405021) · G. Malajovich and K. Meer. *Computing Multi-Homogeneous Bézout Numbers is Hard*
- [BS](https://doi.org/10.1017/S0013091500006659) · P. J. Browne and B. D. Sleeman. *Inverse multiparameter eigenvalue problems for matrices III*
- [CHS](https://doi.org/10.5642/jhummath.LUKM2785) · K. Copenhaver, J. Hiller and C. Sciortino. *A Schur-fire Way to Make Matrix Products Coincide*
- [CK](https://arxiv.org/pdf/1511.05915) · C. Cardona and C. Kalousios. *Elimination and recursions in the scattering equations*
- [D](https://arxiv.org/abs/2001.04228) · T. Brysiewicz, J. I. Rodriguez, F. Sottile and T. Yahl. *Solving Decomposable Sparse Systems*
- [E](https://arxiv.org/abs/1812.07912) · A. Esterov and L. Lang. *Sparse polynomial equations and other enumerative problems whose Galois groups are wreath products*
- [K](https://doi.org/10.1007/978-1-4684-2001-2_9) · R. M. Karp. *Reducibility among Combinatorial Problems*
- [M](https://arxiv.org/abs/1806.10578) · [DOI](https://doi.org/10.1007/s00211-021-01215-6) · J. I. Rodriguez, J.-H. Du, Y. You and L.-H. Lim. *Fiber product homotopy method for multiparameter eigenvalue problems*
- [Mc](https://ftp.gwdg.de/pub/misc/EMIS/journals/BAG/vol.40/no.2/6.html) · A. McLennan. *The Maximum Number of Real Roots of a Multihomogeneous System of Polynomial Equations*
- [PC](https://github.com/yemaodiaoling-max/product-coincidence/tree/v1.2.0/paper) · [DOI](https://doi.org/10.5281/zenodo.25676730) · yemaodiaoling-max. *Ordinary–Hadamard product coincidence*
- [PG](https://arxiv.org/pdf/1708.06987) · A. Pons and S. Gutschmidt. *Multiparameter spectral analysis for aeroelastic instability problems*
- [RW](https://arxiv.org/pdf/math/0009163) · [DOI](https://doi.org/10.1137/S0895479800378192) · J. Rosenthal and X. Wang. *The Multiplicative Inverse Eigenvalue Problem over an Algebraically Closed Field*
- [S](https://doi.org/10.1006/jabr.1994.1007) · B. Sturmfels and A. V. Zelevinsky. *Multigraded resultants of Sylvester type*
- [ZFD](https://arxiv.org/pdf/2307.08923v3) · Y. Zhang, T. Fernando and M. Darouach. *Functional Observability, Structural Functional Observability and Optimal Sensor Placement*
