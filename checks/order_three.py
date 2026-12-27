"""复算《解空间的总图》。依赖 sympy；计数与秩都用精确的模素数运算，约半分钟。"""
import itertools, random
from collections import Counter
import sympy as sp

def rank(M, p):
    M = [r[:] for r in M]; n, m, r = len(M), len(M[0]), 0
    for c in range(m):
        k = next((i for i in range(r, n) if M[i][c] % p), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; iv = pow(M[r][c], -1, p)
        for i in range(r + 1, n):
            f = M[i][c]*iv % p
            if f: M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        r += 1
        if r == n: break
    return r

def M_(A, j, p):
    return [[(A[i][k] - (A[i][j] if i == k else 0)) % p for k in range(len(A))] for i in range(len(A))]

# 1. 有限域数点：|解集| = sum_A q^(各列核维数之和)；A 的非零行按倍数归并
def count(n, q):
    rows = [(0,)*n] + [r for r in itertools.product(range(q), repeat=n) if next((x for x in r if x), 0) == 1]
    t = 0
    for A in itertools.product(rows, repeat=n):
        t += (q - 1)**sum(any(r) for r in A)*q**sum(n - rank(M_(A, j, q), q) for j in range(n))
    return t
f2 = lambda q: 2*q**5 + 3*q**4 - 6*q**3 + 2*q**2
f3 = lambda q: 21*q**9+42*q**8-276*q**7+496*q**6-519*q**5+372*q**4-179*q**3+48*q**2-3*q-1
assert all(count(2, q) == f2(q) for q in (2, 3, 5, 7, 11))
assert all(count(3, q) == f3(q) for q in (3, 5))
print("数点：二阶 q=2,3,5,7,11；三阶 q=3,5 与公式一致（三阶 q 到 31 见正文）")

# 2. 边界块：随机点处雅可比满秩 n^2
P = 1000003; rnd = random.Random(1)
def kernel_vec(M):
    n = len(M[0]); K = sp.Matrix(M)
    M = [r[:] for r in M]; piv = []; r = 0
    for c in range(n):
        k = next((i for i in range(r, len(M)) if M[i][c] % P), None)
        if k is None: continue
        M[r], M[k] = M[k], M[r]; iv = pow(M[r][c], -1, P); M[r] = [x*iv % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f*y) % P for x, y in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    v = [0]*n
    for c in range(n):
        if c not in piv: v[c] = rnd.randrange(1, P)
    for i, c in enumerate(piv): v[c] = -sum(M[i][k]*v[k] for k in range(n) if k not in piv) % P
    return v
def jac_rank(A, B):
    n = len(A); J = []
    for i in range(n):
        for j in range(n):
            r = [0]*(2*n*n)
            for k in range(n): r[i*n + k] += B[k][j]; r[n*n + k*n + j] += A[i][k]
            r[i*n + j] -= B[i][j]; r[n*n + i*n + j] -= A[i][j]; J.append([x % P for x in r])
    return rank(J, P)
for n in (3, 4, 5):
    for k in range(n):
        A = [[rnd.randrange(1, P) if i < k else 0 for _ in range(n)] for i in range(n)]
        cols = [kernel_vec(M_(A, j, P)) for j in range(n)]
        B = [[cols[j][i] for j in range(n)] for i in range(n)]
        assert all((sum(A[i][k]*B[k][j] for k in range(n)) - A[i][j]*B[i][j]) % P == 0 for i in range(n) for j in range(n))
        assert jac_rank(A, B) == n*n
print("边界块：n=3,4,5 的每种零行数，随机点处雅可比满秩")

# 3. 四阶逐一检查零元模式
def patterns(n):
    big = Counter()
    for m in range(1 << n*n):
        A = [[rnd.randrange(1, P) if m >> (i*n + j) & 1 else 0 for j in range(n)] for i in range(n)]
        big[bin(m).count("1") + sum(n - rank(M_(A, j, P), P) for j in range(n))] += 1
    return max(big), big[max(big)]
assert patterns(2) == (5, 2) and patterns(3) == (9, 14) and patterns(4) == (16, 16)
print("零元模式：二、三、四阶的最大维数与个数为 (5,2)、(9,14)、(16,16)")

# 4. 三阶核心的坐标与翻转
a, b, c = sp.symbols("a b c")
def pair(a, b, c):
    u, v, w = (b*c - b + c + 1)/2, (c*a - c + a + 1)/2, (a*b - a + b + 1)/2
    return (sp.Matrix([[(a+1)*u/c, 1, a], [b, (b+1)*v/a, 1], [1, c, (c+1)*w/b]]),
            sp.Matrix([[(a-1)*u, c, -a*c], [-a*b, (b-1)*v, a], [b, -b*c, (c-1)*w]]))
A, B = pair(a, b, c); A2, _ = pair(-1/a, -1/b, -1/c); T = B.T
N = sp.diag(1/T[0, 1], 1/T[1, 2], 1/T[2, 0])*T
Z = sp.zeros(3)
assert (A*B - A.multiply_elementwise(B)).applyfunc(sp.simplify) == Z and (N - A2).applyfunc(sp.simplify) == Z
QA = sp.cancel(8*a*b*c*A.det()/((a+1)*(b+1)*(c+1))); QB = sp.cancel(8*B.det()/((a-1)*(b-1)*(c-1)))
assert sp.expand(QB - QA - 8*a*b*c) == 0
print("三阶核心：坐标公式、翻转 (a,b,c)->(-1/a,-1/b,-1/c)、Q_B - Q_A = 8abc  通过")
