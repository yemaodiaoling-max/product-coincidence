# Uniform output on the quaternion group

[Research contents](../README.md) · [中文对照](../../docs-zh/applications/quaternion.md)

Let $G$ be a finite group in which, for every element $g$, all its conjugates belong to $\{g,g^{-1}\}$. The group $Q_8$ satisfies this condition, as does $Q_8\times(C_2)^a$. Let $N=|G|$, let $u(g)=1/N$, and let $p,q$ be strictly positive probability distributions. Then

$$
p*q=\lambda(p\cdot q)=u\quad\Longrightarrow\quad p=q=u,\quad\lambda=N.
$$

**Proof.** In the real group algebra, write $\check f(g)=f(g^{-1})$. By the conjugacy condition, $f+\check f$ is central because it is constant on each conjugacy class. Consequently, $f$ commutes with $\check f$. The transpose of the left convolution operator $C_f$ is $C_{\check f}$, so $C_f$ is normal.

Set $x=p-u,y=q-u$. Then $C_x y=0$. By normality, $\|C_x^T y\|=\|C_x y\|=0$. Evaluating at the identity gives

$$
0=\sum_{g\in G}x(g)y(g)=\sum_g p(g)q(g)-1/N.
$$

Since $p(g)q(g)$ is constant, we have $p(g)q(g)=1/N^2$. Thus $\sum_g\sqrt{p(g)q(g)}=1$. Equality in the Cauchy–Schwarz inequality forces $p=q$, and the constancy of the Hadamard product then gives $p=q=u$. This completes the proof.

For examples and counterexamples on general finite groups, see [Classification of uniform output](chains.md).
