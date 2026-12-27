"""AB = A ∘ B 的精确计算。需要 SymPy。下标从 0 开始，建议输入整数或有理数。

kernels(A)               固定 A 后各列的核基
diagonals(X,Y)           两边去掉对角线后的所有补法
recover(X,{j:b,...})     一列或两列的非对角方向恢复，返回 (A,B)
mixed(R,S,missing=(0,1)) 已知 A 的其余行和 B 的其余列，返回二次判别及代表解

不把秩退化、零输入或一般算法失效自动判为无解。引入的自由符号均为任意参数。
"""
from itertools import combinations

import sympy as sp


def _matrix(x):
    a = sp.Matrix(x)
    if a.has(sp.Float):
        raise ValueError("请使用精确数，例如 sp.Rational(1,3)，不要传入浮点数。")
    return a


def _square(x):
    a = _matrix(x)
    if a.rows != a.cols or not a.rows:
        raise ValueError("需要非空方阵")
    return a


def off(x):
    a = _square(x)
    return a - sp.diag(*a.diagonal())


def residual(a, b):
    a, b = _square(a), _square(b)
    return (a*b - a.multiply_elementwise(b)).applyfunc(sp.simplify)


def operator(a, j):
    return a - sp.diag(*a[:, j])


def kernels(a):
    """返回逐列的核基列表。第 j 个列表为空意味着 B 的第 j 列只能为零。"""
    a = _square(a)
    return [operator(a, j).nullspace() for j in range(a.cols)]


def diagonals(x, y):
    """返回 sympy 集合。元组顺序为 d_0,...,d_(n-1),e_0,...,e_(n-1)。"""
    x, y = off(x), off(y)
    if x.shape != y.shape:
        raise ValueError("两矩阵阶数不一致")
    n = x.rows
    d, e = [sp.Dummy("d"+str(i)) for i in range(n)], [sp.Dummy("e"+str(i)) for i in range(n)]
    r = residual(x + sp.diag(*d), y + sp.diag(*e))
    return sp.linsolve(list(r), *(d+e))


def _directions(x, data):
    answer = {}
    for j, values in data.items():
        if not (0 <= j < x.rows):
            raise IndexError(j)
        b = _matrix(values)
        if b.shape == (x.rows-1, 1):
            b = b.row_insert(j, sp.zeros(1, 1))
        elif b.shape == (x.rows, 1):
            b[j] = 0
        else:
            raise ValueError("每列用 n-1 个值，或 n 个值且忽略该列的对角项")
        if any(b[i] == 0 for i in range(x.rows) if i != j):
            raise ValueError("此方向恢复法要求所给的列没有非对角零元")
        z = x*b
        if sp.simplify(z[j]) != 0:
            raise ValueError("已知列违反对角方程")
        ratio = {i: x[i,j]/b[i] for i in range(x.rows) if i != j}
        h = {i: x[i,j]-z[i]/b[i] for i in ratio}
        answer[j] = b, ratio, h
    return answer


def recover(x, data):
    """一般数据下给定一列或两列非对角方向。列号映射至列向量，可略对角元。
    返回完整解，未给列用核基的首向量。特殊数据上失败时应改用原方程。"""
    x = off(x)
    n = x.rows
    if n < 3 or len(data) not in (1, 2):
        raise ValueError("需 n>=3，给一列或两列")
    given = _directions(x, data)
    j = next(iter(given))
    bj, r, h = given[j]
    d, known = [None]*n, {}
    if len(given) == 2:
        k = next(i for i in given if i != j)
        bk, v, g = given[k]
        rows = sorted(set(r) & set(v))
        for i, l in combinations(rows, 2):
            m = sp.Matrix([[r[i], -v[i]], [r[l], -v[l]]])
            if sp.simplify(m.det()) != 0:
                tj, tk = m.inv()*sp.Matrix([h[i]-g[i], h[l]-g[l]])
                break
        else:
            raise ValueError("这两列没有可逆的 2×2 子式，换列或使用单列法")
        d[j] = g[j]-v[j]*tk
        bk[k] = tk
        known[k] = bk
    else:
        t, z = sp.Dummy("t"), sp.Dummy("z")
        tmp = x + sp.diag(*(z if i == j else h[i]-r[i]*t for i in range(n)))
        pairs = []
        for i in r:
            f = sp.cancel(operator(tmp, i).det(method="berkowitz"))
            pairs.append((f.diff(z), f.subs(z, 0)))
        gcd = sp.Poly(0, t, extension=True)
        for (a,b), (c,e) in combinations(pairs, 2):
            gcd = gcd.gcd(sp.Poly(sp.expand(a*e-c*b), t, extension=True))
        if gcd.degree() != 1:
            raise ValueError("消元公因式不是一次，输入不相容或已超出一般恢复条件")
        tj = -gcd.nth(0)/gcd.nth(1)
        for a,b in pairs:
            coeff = sp.simplify(a.subs(t, tj))
            if coeff != 0:
                d[j] = sp.cancel(-b.subs(t,tj)/coeff)
                break
        if d[j] is None:
            raise ValueError("缺少决定剩余对角元的非零系数")
    for i in r:
        d[i] = sp.cancel(h[i]-r[i]*tj)
    bj[j] = tj
    known[j] = bj
    a = x + sp.diag(*d)
    columns = []
    for i in range(n):
        if i in known:
            columns.append(known[i])
        else:
            basis = operator(a, i).nullspace()
            if not basis:
                raise ValueError("其他列核为零，没有符合所给方向和无零列要求的搭档")
            columns.append(basis[0])
    b = sp.Matrix.hstack(*columns)
    if residual(a,b) != sp.zeros(n):
        raise ValueError("候选未通过原方程，所给数据不相容")
    return a, b


def mixed(R, S, missing=(0, 1), real=False):
    """R 是已知 n-2 行，S 是已知 n-2 列，按原指标升序给出。
    返回字典。标量情形返回带齐次参数 u,v 的解，二者不同时为零。
    本方法只计所有待补行、列均非零的解，按独立缩放取代表。
    """
    R, S = _matrix(R), _matrix(S)
    n = R.cols
    if R.shape != (n-2,n) or S.shape != (n,n-2) or n < 3:
        raise ValueError("R,S 的形状须为 (n-2,n),(n,n-2)")
    if len(missing) != 2 or len(set(missing)) != 2 or any(i not in range(n) for i in missing):
        raise ValueError("missing 应为不同的两个指标")
    if real and not all(a.is_real is True for a in [*R, *S]):
        raise ValueError("只对实输入使用 real=True")
    K = [k for k in range(n) if k not in missing]
    E = sp.eye(n)
    if (R*S-R[:, K].multiply_elementwise(S[K, :])).applyfunc(sp.simplify) != sp.zeros(n-2):
        raise ValueError("已知行列不相容")
    left, right = [], []
    def basis(M):
        cols = M.nullspace()
        if len(cols) != 2:
            raise ValueError("待补向量的空间维数超过二，需要回到双线性方程")
        return sp.Matrix.hstack(*cols)
    for i in missing:
        left.append(basis((S-E[:, K]*sp.diag(*S[i,:])).T))
        right.append(basis(R-sp.diag(*R[:,i])*E[K,:]))
    J = sp.Matrix([[0,-1],[1,0]])
    L = []
    for a,i in enumerate(missing):
        for b,j in enumerate(missing):
            Q = left[a].T*(E-E[:,j]*E[:,i].T)*right[b]
            if sp.simplify(Q.det()) == 0:
                raise ValueError("有二维配对奇异，需要回到双线性方程")
            L.append(J*Q.T)
    a,b,c,d = L
    T = (b.adjugate()*d*c.adjugate()*a).applyfunc(sp.simplify)
    disc = sp.factor(T.trace()**2-4*T.det())
    out = {"T":T, "discriminant":disc, "solutions":[], "family":False}
    if real:
        if disc.is_negative:
            return out
        if disc.is_nonnegative is not True:
            raise ValueError("无法判断实判别式符号")
    if T == sp.eye(2)*T[0,0]:
        out["family"] = True
        directions = [sp.Matrix([sp.Dummy("u"), sp.Dummy("v")])]
    else:
        directions = [space[0] for _, _, space in T.eigenvects()]
    for u in directions:
        u2 = c.adjugate()*a*u
        A, B = sp.zeros(n), sp.zeros(n)
        for t, k in enumerate(K):
            A[k,:], B[:,k] = R[t,:], S[:,t]
        for k,i in enumerate(missing):
            A[i,:] = (left[k]*(u,u2)[k]).T
            B[:,i] = right[k]*(a,b)[k]*u
        if residual(A,B) != sp.zeros(n):
            raise ArithmeticError("未能精确化简，请直接复核候选")
        out["solutions"].append((A,B))
    return out
