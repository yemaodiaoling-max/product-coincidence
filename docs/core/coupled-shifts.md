# Perfect matchings and monodromy of coupled diagonal shifts

[Contents](../README.md) · [中文对照](../../docs-zh/core/coupled-shifts.md) · [Paper and checks](../../paper/coupled-shifts/README.md)

For a complex matrix $P$ find $t$ making the following determinants vanish simultaneously. Fix $\lambda_{ii}=1$, $\lambda_{ij}\ne0$ and $c_{ii}\ne0$.

$$
\det(P-\operatorname{diag}_i(\lambda_{ij}P_{ij}+c_{ij}t_i))=0,\qquad j=1,\ldots,n.
$$

For general $P$ the number of solutions is the permanent of the mask $M$. Draw an arrow $i\to j$ exactly when $c_{ij}\ne0$. Read the coordinates in $J$ and let $A$ contain all vertices reaching that set, including its members. Each realizable reading has exactly $\operatorname{per} M[A^c]$ possible solutions. Recovery is unique when the complementary induced graph has no nontrivial directed cycle. See Corollary E.

## Dependencies and comparisons

Section 2 uses classical multihomogeneous counting [B, Mc]. Sections 3–5 use the classification [PC], with [CHS] as a precedent for the unweighted problem. Sections 6–9 compare sparse decomposition and groups [D, E] and adapt the Set Cover construction [ZFD, Proposition 5] from [K]. Sections 10–11 compare multiparameter methods [M, PG], elimination [S, CK] and inverse spectral problems [BS, RW]. See the paper for precise attributions.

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
