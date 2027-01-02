# Quadratic coordinates and two different lifting costs

**Working note · Construction** · [Lifting criterion](lifting.md) · [Quadratic coordinates](../../paper/coordinates.md) · [Implementation](../../checks/lifts/block_pencil.py) · [中文对照](../../docs-zh/notes/chord-chart.md)

Fix two distinct indices $p,q$ and write the others first in any order. For $n\ge4$ put $m=n-2$. Use $n^2$ input entries

$$
R\in\mathbb C^{m\times m},\quad L\in\mathbb C^{2\times m},\quad
Y\in\mathbb C^{m\times2},\quad \kappa,h,\ell,r\in\mathbb C.
$$

## 1. Simultaneous visible coordinates

The visible rows of the first matrix are $[X\ Y]$ and the visible columns of the second are $G=\binom RL$. Solve the independent row equations and form two bases on each side. Here $s,t=1,2$ label the last two indices and $e_s$ is a two-dimensional coordinate vector.

$$
Z_i=-L(R-\operatorname{diag}G_{i*})^{-1},\qquad X_{i*}=Y_{i*}Z_i\quad(i\le m),
$$
$$
P_s=\binom{Z_{m+s}^T}{I_2},\qquad Q_s=\binom{-(X-\operatorname{diag}Y_{*s})^{-1}Y}{I_2}.
$$

Compute $Z_i$ for all $n$ rows. The top equations read $X_{i*}(R-\operatorname{diag}G_{i*})=-Y_{i*}L$. The same equations and their transposes give the bases.

## 2. Four moving vectors

$$
\begin{pmatrix}M&N\\O&D\end{pmatrix}=(P_s^TQ_t-e_te_s^T)_{st},\qquad J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
$$
$$
U=(I_2+\kappa JM^T)^{-1},\quad V=I_2-U,\quad W=\ell JOV,\quad T=rJN^TU.
$$
$$
C=W^TDT,\quad (a,b,c)=(C_{22},C_{12}+C_{21},C_{11}),\quad\Delta=b^2-4ac.
$$

Stack the transposes of the last two rows of $A$ above the last two columns of $B$. Their constant and linear coefficients in $w$ are the two columns of

$$
\begin{pmatrix}P_1U\\P_2W\\Q_1V\\Q_2T\end{pmatrix}
h\begin{pmatrix}1&0\\-b/(2a)&1/(2a)\end{pmatrix}.
$$

Since $V=\kappa JM^TU$ and $J$ is alternating, three of the four remaining equations vanish. The last evaluates $C$ on $h(1,(w-b)/(2a))^T$. Hence

$$
F(A,B)=\frac{h^2}{4a}(w^2-\Delta)E_{qq}.
$$

Require all indicated inverses, nonzero visible directions, invertible pairings and $\kappa h\ell r a\Delta\ne0$. The generic two-completion result in Sections 3–4 of the linked preprint applies. For the inverse, write $x,u$ for the last two coordinates of the two new rows transposed and $y,v$ for those of the columns. Recover the scales and parameter from

$$
y=\kappa JM^Tx,\quad u=\ell JOy,\quad v=rJN^Tx,\quad h=(x+y)_1,\quad w=2a(x+y)_2/h+b .
$$

Visible indices have no preferred order. Exchanging and transposing the factors replaces the data by $(X^T,Y^T,L^T,-1/(\kappa\det M),h,r,\ell)$ on the common chart, by $JMJM^T=-\det(M)I$. The implementation also offers a piecewise choice by ordering diagonal entries and comparing opposite entries. Such comparisons are not rational on one irreducible input space. Indeed, the generic support of a nonzero rational rank-one residual is a rectangle. Under all simultaneous permutations both its index projections must be full. A single distinguished cell therefore cannot be selected equivariantly by one rational formula.

## 3. Two order-four checks

First take $(\kappa,h,\ell,r)=(-1,1,1,1)$ and

$$
R=\begin{pmatrix}1&4\\-1&1\end{pmatrix},\quad L=\begin{pmatrix}1&-1\\1&3\end{pmatrix},\quad Y=\begin{pmatrix}0&1\\1&3\end{pmatrix}.
$$
$$
F=-\tfrac23(w^2-171/400)E_{44},\qquad H=(6400w^2-10560w+4329)/18 .
$$

Both zeros of $H$ lie outside the real segment between the exact endpoints. Every interior point needs two extra indices for an active completion.

Now set $(\kappa,h,\ell,r)=(2,1,1,3)$ and $w=-10z-5/2$. Read the visible blocks directly from

$$
A=\begin{pmatrix}0&0&-1&-1\\1&1&-1&-2\\1-z&z-1&-z&-1\\-3z-3&-z-1&8-2z&9-z\end{pmatrix},
\quad B=\begin{pmatrix}1&1&3-z&7-4z\\1&-1&1-z&2-2z\\-1&-1&z+1&2z+1\\1&1&2-2z&6-6z\end{pmatrix}.
$$

Now $H=0$ identically. Put $\alpha=2z+3,\beta=5-5z$. The error $F=-\alpha\beta E_{44}$ is cancelled by the borders $\alpha e_4,\beta e_4^T$ in the upper right of the first matrix and lower left of the second. Append the complete new row and column

$$
(5z-15,0,5z+5,20,16-2z),\qquad(\alpha,0,-\alpha,\alpha,4z+5)^T .
$$

Direct multiplication gives an active line of order five, including both endpoints. The [symbolic check](../../checks/lifts/verify_scale_cover.py) verifies all entries before specializing the parameter.

## The real segment depends on the parameters

In the first example every interior point fails the active one-index test. Keep its visible blocks and change only $\kappa=-1/2$. Then

$$
\Delta=684/4225,\qquad H(w)=46475w^2/108-1300w/9+32/3 .
$$

The signs at $0,1/6,1/3$ are positive, negative, positive. All three lie between the exact endpoints. Two interior points therefore lift actively by one index even though the whole line cannot.
