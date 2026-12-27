# Recovering two dice from the output distribution

[Contents](../README.md) · D017 · [Verification](../reproducing.md) · [中文对照](../../docs-zh/applications/inverse.md)

[Morrison and Swinarski](https://arxiv.org/abs/1308.6816) study the extent to which the distribution of the ordinary sum determines the individual distributions of the dice. Here the distribution of the modular sum is known, and the conditional distribution of the common value given a match is also required to coincide with it. The inverse problem below uses both constraints.

Suppose that two independent $n$-sided dice have strictly positive distributions $p,q$ and labels in $\mathbb Z_n$. The two experiments yield the same distribution $r$,

$$
p*q=r,\qquad p_iq_i=\alpha r_i,\qquad \alpha=\sum_i p_i q_i.
$$

The first experiment records the sum of the two values modulo $n$. The second records the common value only when the dice match. Given only $r$, we seek to recover the probability tables of the two dice. The labels are fixed, and interchanging the dice gives the same unordered solution.

## 1 Exact Classification for Five-Sided Dice

**Theorem** For any $0<t<1/5$, let

$$
r=\left(t,\frac{1-t}4,\frac{1-t}4,\frac{1-t}4,\frac{1-t}4\right).
$$

There are exactly two unordered solutions. Both have match probability $t$, so for independent, identically distributed rounds even knowing the entire distribution of the number of rounds until a match does not distinguish them.

**First pair** Write $P(a)=(a,(1-a)/4,(1-a)/4,(1-a)/4,(1-a)/4)$. Take $p=P(a),q=P(d)$. To obtain $a,d$, solve

$$
X^2-(1-4t+5t^2)X+t^2=0
$$

and take both roots.

**Second pair** Take

$$
p=(t,b,c,c,b),\quad q=(t,c,b,b,c),\quad
b,c=\frac{1-t\pm\sqrt{(1-t)(1-5t)}}4 .
$$

For example, when $t=1/10$, the probabilities of the face labeled zero in the first pair are $(13\pm3\sqrt{17})/40$, and the probabilities of the nonzero faces in the second pair are $(9\pm3\sqrt5)/40$. The probability tables of the two pairs remain distinct even under arbitrary permutations of the face labels. Each table in the first pair has one value of multiplicity four, whereas each table in the second has two values of multiplicity two each.

### Proof

**Step 1. Show that the inputs are even functions.** Take the discrete Fourier transform $\widehat p(k)=\sum_jp_j e^{-2\pi i kj/5}$. At every nonzero frequency,

$$
\widehat p(k)\widehat q(k)=\widehat r(k)=(5t-1)/4<0.
$$

Thus $\widehat q(k)$ is a strictly negative real multiple of $\overline{\widehat p(k)}$. The product of the two imaginary parts $\Im\widehat p(k),\Im\widehat q(k)$ is nonnegative. Define $p^-_i=p_i-p_{-i}$ and $q^-_i=q_i-q_{-i}$. Parseval's identity gives

$$
\sum_i p^-_iq^-_i
=\frac45\sum_k \Im\widehat p(k)\,\Im\widehat q(k)\ge0.
$$

On the other hand, $q_i=\alpha r_i/p_i$ and $r_i=r_{-i}$, so

$$
p^-_i q^-_i=-\alpha r_i\frac{(p_i-p_{-i})^2}{p_i p_{-i}}\le0.
$$

Every term must vanish, so both $p,q$ are even functions. The same argument applies to arbitrary $n$ and any $r$ whose Fourier coefficients at all nonzero frequencies are negative real numbers.

**Step 2. Determine the match probability.** By evenness,

$$
t=(p*q)_0=\sum_i p_iq_{-i}=\alpha.
$$

Write $p=(a,b,c,c,b),q=(d,e,f,f,e)$ and let $k=t(1-t)/4$. The pointwise product condition gives

$$
ad=t^2,\qquad be=cf=k.
$$

**Step 3. Exhaust all solutions.** Subtracting the value of the convolution at label $2$ from its value at label $1$ and using $be=cf$ to cancel terms gives

$$
0=a(e-f)+d(b-c)=(b-c)\left(d-\frac{ak}{bc}\right).
$$

If $b=c$, then necessarily $e=f$. Normalization gives $b=(1-a)/4,e=(1-d)/4$, so $ad=t^2$ and $(1-a)(1-d)=4t(1-t)$, which yield the equation for the first pair. The sum of the roots minus $2t$ is $(1-t)(1-5t)>0$. The roots are distinct and positive, and their sum is less than one, so both are valid probabilities.

If $b\ne c$, then necessarily $d/a=k/(bc)$, whence $e=(d/a)c,f=(d/a)b$. Both tables sum to one, so $d/a=1$. Thus $a=d=t$, $b+c=(1-t)/2$, and $bc=k$, giving the second pair. The two numbers are positive and distinct.

Conversely, both pairs satisfy the pointwise condition. Their convolutions are even, take the value $t$ at zero, and have equal values at labels $1,2$. Since the values sum to one, each convolution is precisely the prescribed $r$. This exhausts all possibilities. $\square$

## 2 The Number of Solutions Near the Uniform Output for Arbitrary Order

Assume $n\ge2$. Let $u=(1/n,\ldots,1/n)$ and let $v$ be a real zero-sum vector such that $\widehat v(k)\ne0$ for $k=1,\ldots,n-1$. Consider

$$
r_\varepsilon=u+\varepsilon^2v,\qquad \varepsilon>0.
$$

**Theorem** For fixed $v$ and all sufficiently small $\varepsilon$, the number of unordered pairs of strictly positive partners is

$$
\boxed{
\begin{cases}
2^{(n-3)/2},& n\text{ odd},\\
2^{n/2-1},& n\text{ even and }\widehat v(n/2)<0,\\
0,& n\text{ even and }\widehat v(n/2)>0.
\end{cases}}
$$

For example, there are two pairs for five-sided dice and four for seven-sided dice. For six-sided dice, the two classes of directions yield four pairs and no pairs, respectively. Here the Fourier coefficient at every nonzero frequency must be nonzero, and the size of the neighborhood may depend on the direction. The five-sided result in Section 1 holds throughout the entire interval and thus has a wider range of validity than the local theorem.

### Proof

Write $q=\mathcal P(p)$ for the unique positive partner given by [16](dice.md). The partner map is real analytic on the interior of the probability simplex. Let $p=u+x$ and $q=u+y$, where $x,y$ have coordinate sum zero. Since

$$
p*q=u+x*y,\qquad
\frac{p\cdot q}{\sum_i p_iq_i}=u+x+y+O((\|x\|+\|y\|)^2),
$$

at $u$ we have $D\mathcal P=-I$ when restricted to the zero-sum space. Hence the first nonzero term in the expansion of the output map about the uniform distribution gives

$$
R(u+x)=u-x*x+O(\|x\|^3).
$$

**First exclude distant solutions.** Suppose that the outputs of a sequence of positive solutions converge to the uniform distribution. Pass to a subsequence along which the inputs converge to $p_0,q_0$ in the closed simplex. The limiting convolution is uniform, so the Fourier supports are disjoint at nonzero frequencies. By Parseval's identity, $\sum_i(p_0)_i(q_0)_i=1/n$. Passing to the limit in the pointwise equations shows that every product equals $1/n^2$, so the limiting inputs still lie in the interior. By the equality condition in [16, Section 3](dice.md), the only possibility is $p_0=q_0=u$.

**Next control the scale of the solutions.** If $x*x=0$, then $\widehat x(k)^2=0$ at every frequency, so $x=0$. By compactness of the unit sphere, there exists $c>0$ such that $\|x*x\|\ge c\|x\|^2$. The preceding expansion therefore forces every solution to satisfy $\|x\|=O(\varepsilon)$.

Set $x=\varepsilon w$ and divide $R(u+\varepsilon w)-u$ by $\varepsilon^2$. The resulting function extends analytically across $\varepsilon=0$, and the limiting equation is

$$
-\widehat w(k)^2=\widehat v(k)\qquad(1\le k<n),\qquad\widehat w(0)=0.
$$

Each pair of conjugate frequencies admits two choices. For even order, the frequency $k=n/2$ requires a real square root, so there are two choices only when $\widehat v(n/2)<0$. At every root, the linearization $h\mapsto-2w*h$ is invertible on the real zero-sum space because $\widehat w(k)$ is nonzero at every nonzero frequency.

By the implicit function theorem, each limiting root extends uniquely to a positive ordered solution. Boundedness rules out additional solutions. Otherwise, a sequence of additional solutions would have a subsequence converging to one of the simple roots already counted, contradicting local uniqueness. A nonuniform output precludes $p=q$, so dividing by two gives the number of unordered pairs. $\square$

## 3 The Least Additional Information Needed to Distinguish the Two Pairs

For the five-sided family in Section 1, it suffices to know whether the probability of the face labeled zero on the first die is exactly $t$. In the second pair, this probability is $t$ for both dice. If either root in the first pair were $t$, their product $t^2$ would force the other root to be $t$ as well, contradicting the distinctness of the roots.

Thus, in a model where probabilities are known exactly, one additional bit of information suffices to recover the unordered partner pair. Finite samples require a separate analysis of statistical error. We do not treat finitely many observations as providing an exactly known distribution.

## Observation Requirements for Inversion

The distributions must be strictly positive, the dice independent, and the labels fixed. The distribution of the modular sum must coincide with the conditional distribution of the common value given a match. If only the distribution of the modular sum is prescribed, the counts below do not apply. The result for the one-parameter family of five-sided dice covers the entire open interval. The result for arbitrary order applies only along a prescribed nondegenerate direction and sufficiently close to the uniform distribution.

The [independent verification](../../checks/inversion.py) checks the identities by polynomial reduction modulo the defining equations. The proof in the main text is still needed to establish that no solutions have been missed.
