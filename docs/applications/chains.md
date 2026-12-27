# Three-term coincidence chains and uniform output on finite groups

[Research contents](../README.md) · [Exact verification](../../checks/chains.py) · [中文对照](../../docs-zh/applications/chains.md)

## 1 Coincidence chains can extend to three steps over the complex numbers

**Theorem 1.** There exist two invertible complex matrices $A,B$ of order 4 with no zero entries such that

$$
AB=BA=A\circ B,\qquad ABA=-\,A\circ B\circ A .
$$

The matrices $\mathcal A=A\otimes A,\ \mathcal B=B\otimes B$ of order 16 then satisfy

$$
\mathcal A\mathcal B=\mathcal A\circ\mathcal B,\quad \mathcal B\mathcal A=\mathcal B\circ\mathcal A,\quad \mathcal A\mathcal B\mathcal A=\mathcal A\circ\mathcal B\circ\mathcal A,
$$

Thus $m_{\max}(16)\ge3$. **Conjecture 2a (for every $n\ge3$, one has $m_{\max}(n)=2$) is false over the complex numbers.** Taking further tensor powers yields three-step chains for every $n=16^d$.

In short, at order 4 the first two identities hold exactly, and in the third every entry differs by precisely a minus sign. Taking the tensor product of the pair with itself cancels the two minus signs.

### Construction

Let $a,b,c$ be the three roots of $3t^3-3t-2=0$, so that

$$
a+b+c=0,\qquad ab+bc+ca=-1,\qquad abc=\tfrac23 .
$$

Set $x=-\dfrac a{1+a},\ y=-\dfrac b{1+b},\ z=-\dfrac c{1+c}$ and take

$$A=\begin{pmatrix}1&a&b&c\\a&1&c&b\\b&c&1&a\\c&b&a&1\end{pmatrix},\qquad
B=\begin{pmatrix}1&x&y&z\\x&1&z&y\\y&z&1&x\\z&y&x&1\end{pmatrix}.$$

Numerically, $a\approx1.24001$, $b,c\approx-0.62001\pm0.39144\,i$, $x\approx-0.55357$, and $y,z\approx0.27679\mp1.31523\,i$.

### Proof

Matrices of this form are determined by their first row, and their products again have this form, so it suffices to compare the first rows. Moreover, since the construction is symmetric in $(a,x),(b,y),(c,z)$, it suffices to compare the first two entries.

**Three preliminary identities.**

1. By the definition of $x$, we have $a+x+ax=0$.
2. $bc=(ab+bc+ca)-a(b+c)=a^2-1$。
3. We have $\prod(1+a)=1+0-1+\frac23=\frac23$, so $1+a\ne0$ for each root. By 2, $\dfrac1{1+a}=\dfrac{a-1}{bc}=\dfrac32(a^2-a)$, whence $x=\frac32(a^2-a)-1$. Using $\sum a^2=2$ gives $x+y+z=0$. Finally, 1 gives $ax+by+cz=-\sum a-\sum x=0$.

**Step 1. $AB=A\circ B$.**

- Entry 1 is $1+(ax+by+cz)=1$.
- Entry 2 is $a+x+(bz+cy)$. Since $(b+c)(y+z)=ax$ and $by+cz=-ax$, we obtain $bz+cy=2ax$. The sum is therefore $(a+x+ax)+ax=ax$.

**Step 2.** The two matrices commute, so $BA=B\circ A$ follows automatically.

**Step 3. $ABA=-A\circ B\circ A$.** The first row of $AB$ is $(1,ax,by,cz)$. Multiply once more on the right by $A$.

- Entry 1 is $1+\sum a\cdot ax=1-\sum(a^2+ax)=1-2-0=-1$.
- Entry 2 is $a+ax+b\,(cz)+c\,(by)=a+ax+bc(y+z)=a+ax-(a^2-1)x=(a+x+ax)-a^2x=-a^2x$.

The corresponding entries of the right-hand side $-A\circ B\circ A$ are precisely $-1$ and $-a^2x$.

**Nondegeneracy.** Since $abc\ne0$, all of $a,b,c,x,y,z$ are nonzero. The eigenvalues of $A$ are $1+a+b+c=1$ and $1+2a,1+2b,1+2c$, so

$$
\det A=1+2\cdot0+4\cdot(-1)+8\cdot\tfrac23=\tfrac73 .
$$

The eigenvalues of $B$ are $1$ and $1+2x=\frac{1-a}{1+a}$ together with its two cyclic analogues. Thus $\det B=\dfrac{\prod(1-a)}{\prod(1+a)}=\dfrac{1-1-\frac23}{\frac23}=-1$.

The tensor product is compatible with both multiplications, and $(-1)\cdot(-1)=1$. This proves the theorem. $\blacksquare$

### The full family and the underlying method

If we relax the conditions to $AB=\lambda A\circ B$ and $ABA=-\lambda^2A\circ B\circ A$, solutions of the same form exist for generic $\lambda$. The parameters $a,b,c$ satisfy

$$
a+b+c=\lambda-1,\quad ab+bc+ca=-1,\quad abc=\frac{\lambda^2-\lambda+2}{\lambda+2},\qquad x=\frac\lambda{1+a}-1 .
$$

Write $S=\lambda-1$ and define $y,z$ by cyclic permutation. Clearing denominators gives $\sum x=S$. We also have $ax=S-a-x$, $\sum ax=S$ and $bc=a^2-Sa-1$. Substitution gives the first product identity. The corresponding off-diagonal entry of $(A\circ B)A$ is $(1+bc)(S-x)=-\lambda a^2x$, and the diagonal entry is $1+\sum a^2x=-\lambda$. Require the matrices at both $\lambda$ and $1/\lambda$ to be defined, invertible and entrywise nonzero. These open conditions hold at $\lambda=1$. Taking the tensor product gives a family of exact three-step chains of order 16. Fixing a diagonal position of the second factor recovers the first factor, so the family is nonconstant.

**A reusable method. Proportionality constants multiply under tensor products.** Rather than solving the overdetermined system in which all constants are 1 directly, first seek chains with proportionality constants on small groups and then combine them so that the constants cancel.

### Open questions

- **The real case remains open.** After multiplying the monic cubic by $\lambda+2$, its discriminant is $-4\lambda^2(\lambda+2)^2(\lambda^4-2\lambda^3+11\lambda^2-8\lambda+16)$, where the quartic factor is $(\lambda^2-\lambda+4)^2+2\lambda^2>0$. Thus the cubic does not have three real roots for any nondegenerate real $\lambda$. Numerical solutions for real three-step chains with proportionality constants have been found on $C_3,C_4,C_5$, but we have not yet succeeded in combining the constants to obtain 1.
- **Four-step chains.** Roughly 2500 to 3000 randomized searches on each of $C_2,C_3,C_4,C_2^2,C_5,S_3$ failed to produce a single nondegenerate four-step chain with proportionality constants. This is not a proof of nonexistence.
- The smallest order admitting a three-step chain is unknown. All that is known is that it lies between 5 and 16 ($n\le4$ is ruled out by [24](../algebra/products.md) and [25](../algebra/golden-ratio.md)).

---

## 2 A complete classification of uniform output

Write $u\equiv1/|G|$ and denote the pointwise product by $\cdot$.

**Theorem 2.** Let $G$ be a finite group. There exist strictly positive **nonuniform** distributions $p,q$ such that $p*q=\lambda(p\cdot q)=u$ if and only if $G$ **is neither abelian nor isomorphic to $Q_8\times C_2^a$ ($a\ge0$)**.

The earlier results settled all the cases of nonexistence and established existence whenever the group has a nonnormal subgroup. **The groups left untreated were precisely $Q_8\times C_2^a\times O$, where $O$ is a nontrivial abelian group of odd order**. All their subgroups are normal, yet they fail the condition that every conjugate of an element belong to $\{g,g^{-1}\}$. The smallest such group is $Q_8\times C_3$, of order 24, and it does admit a solution.

### An explicit solution for 24-sided dice

Choose any $0<|r|<1$. On $Q_8\times C_3$, set $p=1+f$, with $f(\pm1,\cdot)=0$. The remaining values are given in the following table (negating the quaternionic argument negates the value).

| | $t^0$ | $t^1$ | $t^2$ |
|---|---:|---:|---:|
| $i$ | $r$ | $-r/2$ | $-r/2$ |
| $j$ | $-r/2$ | $-r/2$ | $r$ |
| $k$ | $-r/2$ | $r$ | $-r/2$ |

Put $q=1/p$. We calculate with unnormalized weights and normalize the two functions separately at the end. Then both $p*q$ and $p\cdot q$ are constant. Taking $r=1/2$ gives rational probabilities throughout and $\lambda=134/5>24$.

**Proof.** Write $\omega=e^{2\pi i/3}$. In the component containing $f$ (odd under $-1$ and with $C_3$-frequencies $\pm1$), the group algebra is isomorphic to $\mathbb H\otimes\mathbb C\cong M_2(\mathbb C)$, where the cyclic generator acts by the inverse root of unity. Throughout, divide these block coordinates by the cyclic order. This rescaling preserves the zero-product test. In this convention $f$ corresponds to $r\alpha$, where $\alpha=i+\omega j+\omega^2k$.

The cyclic permutation $i\to j\to k\to i$ combined with a shift of the exponent by minus one in $C_3$ leaves $f$ invariant and hence also leaves $q=1/(1+f)$ invariant. Thus the coordinates of $q$ in this component also cycle in the pattern $1,\omega,\omega^2$. Moreover, since $q$ is constant at $\pm1$, its quaternionic scalar component vanishes, so its projection is a complex multiple of $\alpha$. Now

$$
\alpha^2=-(1+\omega^2+\omega^4)=0 .
$$

The product of $f$ with every other component of $q$ vanishes. Hence $f*q=0$ and $p*q=(1+f)*q=\sum q$ is constant. $\blacksquare$

### The general case

- **Nonexistence** holds for abelian groups and $Q_8\times C_2^a$. See [the proof in 34](quaternion.md).
- **Existence in the presence of a nonnormal subgroup** follows from [21, Theorem 3](uniform.md).
- **Existence in the remaining cases.** Every nonabelian finite group all of whose subgroups are normal is of the form $Q_8\times C_2^a\times O$, where $O$ is abelian of odd order. See [Dedekind’s classification for finite groups](https://doi.org/10.1007/BF01447922). If $O\ne1$, it has a quotient $Q_8\times C_\ell$, where $\ell$ is an odd prime. Pulling back a solution on the quotient along the quotient map and normalizing again gives a solution. An explicit solution for $\ell=3$ has already been given.

**$\ell\ge5$.** Again take $f$ supported only in the component with frequencies $\pm1$. Set $f(\pm u,t^k)=\pm r\operatorname{Re}(\alpha_u\zeta^k)$, where $\zeta=e^{2\pi i/\ell}$ and $\alpha=\alpha_0+\alpha_1i+\alpha_2j+\alpha_3k$. As before, it suffices to have $\alpha\beta=0$, where $\beta$ is the coordinate of $1/(1+f)$ in this component. Since $\ell$ is odd, cubing produces no additional terms at frequencies $\pm1$. Expanding gives

$$
\beta=-r\big(\alpha+\tfrac34r^2c+O(r^4)\big),\qquad c_u=|\alpha_u|^2\alpha_u .
$$

Set $\alpha_0=r^2s$ and impose the constraint $\sum\alpha_u^2=0$. Then $\alpha^2=2\alpha_0\alpha$, and

$$
\alpha\beta=-r^3\big[2s\alpha+\tfrac34\alpha c+O(r^2)\big]\in\alpha\,\mathbb H_{\mathbb C},
$$

The bracket vanishes at $r=0,\ s=0,\ (\alpha_1,\alpha_2,\alpha_3)=(1,\omega,\omega^2)$. Take complex parameters $s,\varepsilon$ and set $\alpha_1=1$, $\alpha_2^2=\omega^2(1+\varepsilon)$ and $\alpha_3^2=\omega(1-\omega\varepsilon)-r^4s^2$. Local square roots through the base point enforce the quadratic constraint. Here $\alpha$ is a nonzero matrix of rank one, so its right ideal has complex dimension two. Projection to the scalar and $i$ coordinates is an isomorphism on this ideal at the base point, as one sees on $\alpha,\alpha i$, and remains so nearby. The differential of the bracket in $s$ is $2\alpha\,ds$. The differential of the scalar coordinate in $\varepsilon$ is $-3(\omega^2-1)\,d\bar\varepsilon/8$. Thus the real Jacobian has rank four. The real implicit function theorem gives solutions for all sufficiently small $r>0$. $\blacksquare$

Numerically, the residuals of the solutions on $Q_8\times C_5$ and $Q_8\times C_7$ are both of order $10^{-15}$.

### Relation to earlier theorems (important)

[Diaconis and Shahshahani (1986)](https://www.ams.org/journals/proc/1986-098-02/S0002-9939-1986-0854044-9) obtained **exactly the same dividing line** for $p*p=u$. Only abelian groups and $Q_8\times C_2^a$ have no nontrivial square roots of the uniform distribution (see also [arXiv:1012.2004](https://arxiv.org/abs/1012.2004), Theorem 2.7, for the statement). Thus **the dividing line itself is not new**. The additional result here is that the dividing line remains unchanged when the two probability tables are allowed to differ but their pointwise product is also required to be constant.

---
