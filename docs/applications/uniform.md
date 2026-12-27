# Distance of the common output from the uniform distribution

[Contents](../README.md) · D021 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/uniform.md)

This continues [15](convolution.md), [16](dice.md), and [17](inverse.md). All results below concern strictly positive real probabilities. No assessment of priority has been made.

## 1 The sharp lower bound for dice under modular addition

Let $n\ge2$, and let $p,q$ be the probability tables of two independent dice taking values in $\mathbb Z_n$. Suppose that modular addition and repeated rolling until a match, with the matching value reported, yield the same output distribution, that is,

$$
r=p*q=\lambda(p_iq_i)_{i=0}^{n-1},\qquad
\alpha=\sum_i p_iq_i=1/\lambda,\qquad u=\mathbf1/n.
$$

For independent, identically distributed rounds, $\lambda$ is the expected number of rounds until a match. For a fixed value of this parameter, how close to uniform can the common output be?

**Theorem 1** For every $\lambda\ge n$, we have

$$
\boxed{\min_{p,q}\|r-u\|_2=
\frac{1-n/\lambda}{\sqrt{n(n-1)}}.}
$$

Consequently, if the observed Euclidean distance of the output from the uniform distribution is at most $\delta<1/\sqrt{n(n-1)}$, then

$$
\lambda\le\frac n{1-\sqrt{n(n-1)}\,\delta}.
$$

Here $\delta$ refers to the deviation of the true distribution. If it is estimated from a sample, the sampling error must be controlled separately.

**Shortest proof.** Use the unnormalized discrete Fourier transform. Parseval's identity and the convolution formula give

$$
1-n\alpha =
-\sum_{k\ne0}\widehat p(k)\overline{\widehat q(k)}
\le\sum_{k\ne0}|\widehat r(k)|
\le\sqrt{n(n-1)}\,\|r-u\|_2.
$$

The first sum is real. For $\lambda\ge n$, see [16, Section 3](dice.md), or use the geometric mean argument in the next section. In the nonuniform case, equality holds if and only if every nonzero frequency satisfies

$$
\widehat p(k)\overline{\widehat q(k)}=-\frac{1-n/\lambda}{n-1}.
$$

**Equality is attainable for every parameter value.** Write $P(a)=(a,(1-a)/(n-1),\ldots,(1-a)/(n-1))$. Take $p=P(a),q=P(d)$, where $a,d$ are the two roots of the following quadratic.

$$
x^2-[1-(n-1)\alpha+n\alpha^2]x+\alpha^2=0
$$

If $0<\alpha<1/n$, the sum of the roots is less than $1$, and subtracting $2\alpha$ from their sum gives $(1-\alpha)(1-n\alpha)>0$. Hence there are two distinct positive roots, both less than $1$. Moreover,

$$
ad=\alpha^2,\qquad (1-a)(1-d)=(n-1)\alpha(1-\alpha).
$$

Thus the pointwise product is $\alpha P(\alpha)$. The convolution takes the value $\alpha$ at zero and is constant elsewhere, so $r=P(\alpha)$. Computing the norm directly gives equality. For $\alpha=1/n$, take two uniform dice. This completes the proof.

Both unordered solutions for five-sided dice in [17, Section 1](inverse.md) attain the same minimum. Thus even the additional requirement that the common output be as close to uniform as possible need not make the inverse problem uniquely solvable.

## 2 A matrix version via the SVD

Let $A,B$ be strictly positive real doubly stochastic matrices satisfying $AB=\lambda(A\circ B)$. Here every row and every column of each table is required to sum to one, a stronger condition than the general normalization in [15](convolution.md). Set

$$
U=\mathbf1\mathbf1^T/n,\quad X=A-U,\quad Y=B-U,\quad
Z=AB-U=XY,\quad \Delta=1-n/\lambda .
$$

At each entry of the equation, consider the $n$ ratios $a_{ik}b_{kj}/(a_{ij}b_{ij})$. Taken over all $i,j,k$, these ratios have arithmetic mean $\lambda/n$ and geometric mean $1$. In the equality case, all the ratios are $1$. Taking $k=i,j$ shows that each row of $A$ is constant and each column of $B$ is constant, so $A=B=U$. On the other hand, summing gives

$$
\boxed{\operatorname{tr}(X^TY)=\langle X,Y\rangle_F=n/\lambda-1=-\Delta.}
$$

**Theorem 2** If $A$ is normal, that is, $AA^T=A^TA$, then

$$
\boxed{\Delta\le\|AB-U\|_*
\le\sqrt{\operatorname{rank}(AB-U)}\,\|AB-U\|_F
\le\sqrt{n-1}\,\|AB-U\|_F.}
$$

Here $\|\cdot\|_*$ denotes the sum of the singular values. The conclusion also holds if only $B$ is assumed to be normal.

**Proof.** Since $X$ is normal, we have

$$
(X^TY)^T(X^TY)=Y^TXX^TY=Y^TX^TXY=Z^TZ .
$$

Thus $X^TY$ and $Z$ have exactly the same singular values. For any real square matrix $M=L\Sigma R^T$, we have $|\operatorname{tr}M|\le\sum_i\sigma_i(M)$ because the diagonal entries of $R^TL$ have absolute value at most one. Applying the Cauchy–Schwarz inequality to the nonzero singular values completes the estimate. If $B$ is normal, apply the same proof to $(B^T,A^T)$. This completes the proof.

The circulant matrices $A_{ij}=p_{i-j}, B_{ij}=q_{i-j}$ are automatically normal, and $AB$ is the circulant matrix associated with $r$, so $\|Z\|_F=\sqrt n\|r-u\|_2$. This gives another proof of the lower bound in Theorem 1 and shows that the final constant in Theorem 2 cannot be decreased. Convolution matrices on arbitrary finite abelian groups are also normal, so the same argument applies.

**The role of the left and right singular subspaces.** Write the compact SVDs as $X=L_X\Sigma_XR_X^T$ and $Y=L_Y\Sigma_YR_Y^T$. Then

$$
AB=U\iff R_X^TL_Y=0.
$$

In other words, the row space of $X$ is orthogonal to the column space of $Y$. If the row and column spaces of $X$ coincide, then necessarily $X^TY=0$, forcing $\Delta=0$. Thus, for rigidity at exact uniformity alone, normality can be weakened to equality of the row and column spaces. The same argument applies to $Y$.

There is also a quantitative version. Set $P=R_XR_X^T$. If $AB=U$ and $\lambda>n$, then $PY=0$, whence

$$
\|(I-P)X\|_F\ge\frac{1-n/\lambda}{\|Y\|_F}.
$$

This measures how much of the column vectors of $X$ must lie outside its own row space.

## 3 A counterexample with six-sided dice and a family of generalizations

Label the six faces with the six permutations in $S_3$. Draw $g,h$ independently. The first game records $gh$ (applying $h$ first). The second waits until $g=h$ and records the common permutation. Each entry in the following table gives the probability of **a single permutation**. Each column represents two permutations.

| $g(1)$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| $p(g)$ | $3/22$ | $6/22$ | $2/22$ |
| $q(g)$ | $2/12$ | $1/12$ | $3/12$ |

The pointwise product is identically $1/44$, so $\lambda=22/3>6$. Given $g(1)=i$, the two possible values of $g$ are equally likely. For fixed $k$, if $k(1)=i$, then $q(g^{-1}k)=2/12$. Otherwise, its conditional mean is $(1/12+3/12)/2=1/6$. Hence

$$
(p*q)(k)=\mathbb E_{g\sim p}q(g^{-1}k)=1/6.
$$

Both games yield uniform output. In the reverse order, $q*p$ takes the respective values $1/6,23/132,7/44$ on the three classes and is no longer uniform. What changes here is the rule of operation. The conclusion for addition modulo six remains unchanged.

**Theorem 3** If a finite group $G$ has a nonnormal subgroup $H$, then for every $\lambda>|G|$ there exist strictly positive nonuniform distributions $p,q$ satisfying $p*q=\lambda p\cdot q=u$, where $\cdot$ denotes the pointwise product.

**Proof.** Let $N=|G|$ and choose $a$ so that $HaH$ contains at least two distinct left cosets $xH$. Such an $a$ exists, since otherwise $HaH=aH$ for every double coset would imply that $H$ is normal. On two of these cosets $xH$, set $b=1+t,1-t$, respectively, and take the value $1$ elsewhere, with $0<t<1$. Then

$$
b(gh)=b(g)\quad(h\in H),\qquad
\frac1{|H|}\sum_{h\in H}b(h^{-1}k)=1\quad(k\in G).
$$

The second identity holds because $H$ acts transitively on the cosets $xH$ contained in each double coset, so each coset receives equal weight in the average. Set

$$
q(g)=b(g)/N,\quad p(g)=1/(\lambda b(g)),\quad
\lambda=\sum_g b(g)^{-1}=N+\frac{2|H|t^2}{1-t^2}.
$$

Both distributions are normalized, and $\lambda p(g)q(g)=1/N$. In the convolution sum, replace $g$ by $gh$ and average over $h\in H$. The first factor remains unchanged, and the second averages to $1/N$. This proves $p*q=u$. The parameter ranges over the entire required interval. This completes the proof.

Taking $A_{ij}=p(ij^{-1}), B_{ij}=q(ij^{-1})$ gives a counterexample to Theorem 2 with the normality assumption removed. The sufficient condition above does not give a complete classification of finite groups. The related classical problem of [square roots of the uniform distribution studied by Diaconis and Shahshahani](https://statistics.stanford.edu/technical-reports/square-roots-uniform-distribution-compact-groups) concerns $p*p=u$. Here we allow two different probability tables while also requiring $p(g)q(g)$ to be constant.

## 4 Suggestions for the original coincidence spectrum

For $AB=\lambda(A\circ B)$, it is the column operator $M_j=A-\lambda\operatorname{diag}(Ae_j)$ that acts directly on the partner column. If $\ker M_j$ is one-dimensional and the smallest positive singular value is $\gamma_j$, then for any candidate column $b$,

$$
\operatorname{dist}_2(b,\ker M_j)\le \frac{\|M_jb\|_2}{\gamma_j}.
$$

To prove this, expand $b$ in the right singular vectors. Once the kernel line is under control, imposing $b_j=1$ also requires checking that component $j$ of a unit vector spanning the kernel is bounded away from zero. This estimate controls only the column residual for a given $A$. It cannot be interpreted directly as the distance from $A$ to the nearest matrix satisfying all the column equations simultaneously.

The accompanying program checks/uniform.py uses rational arithmetic to verify the equality formulas in Theorem 1 and both multiplication orders in the six-sided counterexample.
