"""Exact small checks for supported diagonal shifts. Python 3, SymPy 1.14.

Run python sparse.py with assertions enabled. Each instance is checked
independently of the counting proof. No coordinate has to separate roots.
"""
from collections import Counter
from itertools import permutations, product
import sympy as sp


def quotient(G, t, p, operators=False):
    """Standard monomials, then the trace form in that basis."""
    assert G.is_zero_dimensional
    heads = [g.LM(order=G.order).exponents for g in G.polys]
    basis = [(0,) * len(t)]
    for a in basis:  # breadth first, so parents precede their children
        for i in range(len(t)):
            b = tuple(v + (j == i) for j, v in enumerate(a))
            if b not in basis and not any(all(x >= y for x, y in zip(b, h)) for h in heads):
                basis.append(b)
    d = len(basis)
    mon = [sp.prod(x**r for x, r in zip(t, a)) for a in basis]

    def norm(M):
        return M.applyfunc(lambda x: x % p) if p else M

    def column(v):
        terms = G.reduce(v)[1].as_poly(*t).as_dict()
        return sp.Matrix([terms.get(a, 0) for a in basis])

    X = [sp.Matrix.hstack(*(column(v*x) for v in mon)) for x in t]
    M = {sp.S.One: sp.eye(d)}
    for b in mon[1:]:
        i = next(k for k, x in enumerate(t) if b.has(x))
        M[b] = norm(X[i]*M[b/t[i]])
    # tr(M_a M_b) is the dot product of flattened M_a and M_b^T.
    A = sp.Matrix.vstack(*(M[b].reshape(1, d*d) for b in mon))
    B = sp.Matrix.vstack(*(M[b].T.reshape(1, d*d) for b in mon))
    det = norm(A*B.T).det(method="domain-ge")
    det = det % p if p else det
    assert det != 0  # a nilpotent would lie in the trace radical
    return (d, det, X) if operators else (d, det)


def check(mask, p=None, show=False):
    C = sp.Matrix([[int(v) for v in row] for row in mask])
    n = C.rows
    P = sp.Matrix(n, n, list(sp.primerange(60))[:n*n])
    t = sp.symbols("t1:" + str(n+1))
    field = {"modulus": p} if p else {"domain": sp.QQ}
    f = [(P-sp.diag(*(P[i, j]+C[i, j]*t[i] for i in range(n)))).det(
        method="berkowitz").expand() for j in range(n)]
    G = sp.groebner(f, *t, order="grevlex", **field)
    d, det = quotient(G, t, p)
    per = sum(sp.prod(C[i, j] for i, j in enumerate(s)) for s in permutations(range(n)))
    assert d == per
    # Every exact infinity stratum. Use each equation's actual multidegree.
    for U in range(1, 1 << n):
        forms = list(f)
        for i in range(n):
            if U >> i & 1:
                forms = [g.diff(t[i]) if C[i, j] else g for j, g in enumerate(forms)]
        assert list(sp.groebner(forms, *t, order="grevlex", **field)) == [1]
    if show:
        print("/".join(mask), "degree =", d, "trace determinant =", det)
        if not p:
            print("Lex basis:", list(G.fglm("lex")))
    return d


if __name__ == "__main__":
    print("Exact over Q. The last coordinate below is constant for two distinct roots.")
    check(["110", "110", "001"], show=True)
    counts = Counter()
    for bits in product("01", repeat=6):
        it = iter(bits)
        rows = ["".join("1" if i == j else next(it) for j in range(3)) for i in range(3)]
        counts[check(rows)] += 1
    print("n = 3, number of masks by degree:", dict(sorted(counts.items())))
    print("Exact over F_1009. Counts refer to the algebraic closure.")
    for pattern in ("1111/0111/0011/0001", "1100/0110/0011/1001",
                    "1100/1100/0011/0011", "1110/1111/0111/1011",
                    "1011/1111/1111/1111", "1111/1111/1111/1111"):
        check(pattern.split("/"), p=1009, show=True)
