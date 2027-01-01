# Coherent matching of Fourier networks in arbitrary vector dimension

[Research notes](index.md) · [Checks](../reproducing.md) · [中文对照](../../docs-zh/notes/matching.md)

[Identifying a Fourier table](fourier.md) concerns intensities. Matching asks whether one fixed choice of wiring and phases makes two amplitude maps proportional on every input. The two questions already differ for nine ports.

## 1. Which operation is being tested?

Let $U,V$ be flat unitary matrices of order $n$. Encode the basis labels by $Ee_j=e_j\otimes e_j$. A superposition becomes an entangled encoding. Run the networks in parallel and project coherently onto equal outputs, then decode. Compare this with the serial experiment.

$$
W=UV,\qquad E^*(U\otimes V)E=U\circ V=H/\sqrt n .
$$

This compression follows entry by entry. Related postselected operations are discussed by [Holmes et al.](https://arxiv.org/pdf/2112.12307). The success probability on a unit vector $\psi$ is $\|H\psi\|^2/n$. With a maximally entangled reference it is $1/n$, since $\|H\|_F^2=\|W\|_F^2=n$. For $n>1$ the coefficient-one equation fails by norms. With a common success factor, $UV=c(U\circ V)$ requires $|c|=\sqrt n$. For fixed phases Cauchy–Schwarz gives the exact test

$$
P=|\operatorname{tr}(W^*H)|^2/n^2,\qquad
\min_{|\lambda|=1}\|H-\lambda W\|_F^2/n=2(1-\sqrt P).
$$

Assume also that $W$ is flat. Put $F_{ij}=H_{ij}/W_{ij}$. Changing the intermediate basis by $U\mapsto UD,V\mapsto D^*V$ multiplies the ratio by $\bar d_i d_j$. Fix an anchor $a$ and set $d_j=\bar F_{aj}$. The corrected ratio is $F_{ai}F_{ij}\bar F_{aj}$, invariant under the initial rephasing. Matching holds precisely when all these products agree, equivalently when $F$ has rank one and constant diagonal. The shared intermediate index forces the same diagonal correction in both positions.

## 2. A parity theorem for the standard quadratic phase

Let $G=\mathbf F_p^d$ for an odd prime $p$, $n=p^d$, $\chi(t)=\exp(2\pi it/p)$ and $Q(k)=\chi(k^tk/2)$. Completing the square and using character orthogonality gives

$$
U_{xk}=\chi(-x^tk)/\sqrt n,\quad V_{kz}=Q(k)\chi(-k^tz)/\sqrt n,\quad
W_{xz}=g\overline{Q(x+z)}/\sqrt n,\quad g=n^{-1/2}\sum_kQ(k),\quad |g|=1 .
$$

**Theorem.** With independent outer permutations and a shared middle rephasing, a match exists exactly when

$$
2\mid d\qquad\text{or}\qquad p=3\qquad\text{or}\qquad p\equiv1\pmod3.
$$

Indeed, write $i=\alpha(x),j=\beta(z)$ for the outer labels. The [four-corner computation](fourier.md) uses only the nondegenerate pairing, so in every dimension rank one requires

$$
h^tl=h^t\Delta_l\beta(z)+\Delta_h\alpha(x)^tl .
$$

Vary each base point separately to force constant increments. Thus rank one is equivalent to $\alpha(x)=Ax+b,\ \beta(z)=Bz+d_0$ with invertible $A,B$ and $B=I-A^t$. The diagonal is $\bar g Q(Lk+\delta)$. Polarization and comparison at opposite inputs give

$$
L=I-A^{-1}-B^{-1},\qquad\delta=A^{-1}b+B^{-1}d_0,\qquad
L^tL=0,\quad L^t\delta=0 .
$$

**Construction.** Take zero translations. A root of $a^2-a+1=0$ gives $A=aI$. Such a root exists precisely for $p=3$ or $p\equiv1\bmod3$ by considering $-a$ as a cube root of unity. In even dimension take repeated two-dimensional blocks. Choose $r^2+s^2=-3$ by intersecting the squares with minus three minus the squares, both of size $(p+1)/2$. Then

$$
J=\begin{pmatrix}r&s\\s&-r\end{pmatrix},\qquad
A=(I+J)/2,\quad B=(I-J)/2,\quad A+B=AB=I,\quad L=0.
$$

**Necessity.** Suppose $p\equiv2\bmod3$, so $-3$ is nonsquare. One cannot assume $L=0$. For example over $\mathbf F_5$ in the isotropic basis $(1,2),(1,-2)$ the adjoint swaps diagonal entries. Taking $A=B=\operatorname{diag}(-1,2)$ gives $L=\operatorname{diag}(3,0)$ with $L^tL=0$, where transpose denotes the adjoint of the original pairing.

Put $T=\operatorname{im}L$, $H_0=T^\perp=\ker L^t$. Then $T\subseteq H_0$. Write $S=A^{-t}, K=2S-I$. Multiplication gives

$$
(S^t-I)L^t=-(S^tS-S+I).
$$

Thus $S^tSx=Sx-x$ on $H_0$. Symmetry and expansion give, for $x,y\in H_0$,

$$
\langle Kx,y\rangle=\langle x,Ky\rangle,\qquad
\langle Kx,Ky\rangle=-3\langle x,y\rangle .
$$

The image need not lie in $H_0$. If $E_0=\ker(K|_{H_0})$ is nonzero, the second equality puts $E_0$ in $T$, and the first puts $K(H_0)$ in $E_0^\perp$. On the nondegenerate space $E_0^\perp/E_0$ use the partial map $[x]\mapsto[Kx]$ with domain $H_0/E_0$. Both identities survive, and the orthogonal complement of the domain remains inside it. Repeat, losing $2\dim E_0$ dimensions each time, until the map is injective.

Write $D$ for the final dimension and reuse $T=H_0^\perp$, $r=\dim T$. Orthogonality and dimension give $K(H_0)=(KT)^\perp$. The nondegenerate quotients $H_0/T$ and $K(H_0)/KT$ have equal discriminant square classes. Indeed, pair any isotropic basis of either radical with dual vectors, then subtract half the Gram matrix of the dual vectors times the original basis from those vectors. The resulting hyperbolic pairs contribute $(-1)^r$ in either decomposition of the same ambient space. Yet the induced similarity scales the form by $-3$, so $(-3)^{D-2r}$ must be square. Thus $D$ and hence $d$ are even.

## 3. What a return experiment measures

For the [cycle modulo a prime square](fourier.md), existence requires $p=3$ or $p\equiv1\bmod3$. At $p=3$ both tables admit a match, though three two-input settings distinguish them. After rank-one anchor correction the new $H$ equals $\operatorname{diag}(\bar g Q(Lk+\delta))W$. For a basis input the conditional position probabilities match the serial ones. Apply $W^*$ coherently and test return to that input. Flatness gives

$$
P_{\rm ret}=\left|n^{-1}\sum_k Q(Lk+\delta)\right|^2 .
$$

At 25 ports the vector construction gives one. Every cyclic rank-one wiring under this correction gives $1/25$, since $L$ is a unit and the Gauss sum has modulus five. Joint success and return probabilities are $1/25$ and $1/625$. These predictions require coherent projection, decoding, inverse evolution and a common wiring for all inputs. A low return alone cannot diagnose an unknown device.

## 4. Experimental scope

[Direct optical characterization](https://arxiv.org/pdf/1210.6463) uses two-input interference. [Universal linear optics](https://arxiv.org/pdf/1505.01182), Fig. 3, studies Fourier and complex Hadamard interferometers. These establish context. The present two-table promise and coherent return protocol are theoretical. No experimental data are used. The coincidence equation supplies the matching question and the coupled phase constraint. The sharp query count relies on characters and a query graph, independently of the component classification.

For balanced full readout, let $M$ independent detection events per setting sample its ideal distribution. The probability of any wrong decision in the [star test](precision.md) is bounded by

$$
p\,2^{p^2}\exp(-M\rho_p^2/2).
$$

Indeed the probability of a positive deviation of at least $\rho_p/2$ on any given subset is at most $\exp(-M\rho_p^2/2)$ by [Hoeffding](https://doi.org/10.1080/01621459.1963.10500830). Maximize over subsets to obtain half the absolute error sum, then union bound over settings. For $p=5,M=22000$ this gives less than $0.0012$. This conservative estimate excludes phase drift, systematic errors and calibration costs.
