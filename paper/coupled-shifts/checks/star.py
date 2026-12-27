"""Check the family with m independent binary choices and one dependent pair.

Python 3 with SymPy 1.14. Run python star.py with assertions enabled.
The determinant checks are polynomial identities for the indicated sizes.
The general continuation argument is in the paper.
"""
from itertools import product
import sympy as sp


def check(m):
    u = sp.symbols("u0:" + str(m))
    v = sp.symbols("v0:" + str(m))
    e, t, w, x, D = sp.symbols("e t w x D")
    weights = [2**i for i in range(m)]
    n = 2*m + 2
    P = sp.diag(*([sp.Matrix([[2, 1], [1, 2]])]*m + [sp.Matrix([[e, 1], [1, 0]])]))
    C = sp.diag(*([sp.ones(2)]*(m + 1)))
    for i, a in enumerate(weights):
        C[2*i, 2*m] = P[2*i, 2*m] = 1
        P[2*m, 2*i] = a
    z = [y for pair in zip(u, v) for y in pair] + [t, w]

    def F(j):
        diag = sp.diag(*(P[k, j] + C[k, j]*z[k] for k in range(n)))
        return (P - diag).det(method="domain-ge")

    for i in range(m):
        a = F(2*i)/3**(m-1)
        b = F(2*i+1)/3**(m-1)
        assert sp.expand(a - (u[i]*(1-v[i])+1)) == 0
        assert sp.expand(b - ((1-u[i])*v[i]+1)) == 0
        assert sp.expand(a-b - (u[i]-v[i])) == 0
        assert sp.expand(a.subs(v[i], u[i]) + u[i]**2-u[i]-1) == 0

    # Check both signs and both Schur factors before imposing u_i^2 = u_i + 1.
    den = [1-2*s for s in u]
    Z = sum(2*a/b for a, b in zip(weights, den))
    W = sp.Rational(2, 3)*sum(weights)
    assert sp.cancel(F(2*m)/sp.prod(den) - ((t+Z)*(1+w)-1)) == 0
    assert sp.expand(F(2*m+1)/3**m - ((t-e+1+W)*w-1)) == 0
    # x = t+Z, D = e-1-W+Z, so the second factor is x-D.
    assert sp.expand((t+Z)-(e-1-W+Z) - (t-e+1+W)) == 0
    q = x**2 - D*x + D
    assert sp.cancel(x*((x-D)*(1/x-1)-1) + q) == 0
    assert sp.expand(sp.discriminant(q, x) - D*(D-4)) == 0
    assert sp.expand(q.subs(D, 4) - (x-2)**2) == 0

    # At s_i=(1+sign_i*sqrt(5))/2 the coefficient Z is k/sqrt(5).
    # A branch value e is recorded exactly as (a,b) for a+b/sqrt(5).
    values = set()
    for signs in product((-1, 1), repeat=m):
        k = -2*sum(a*b for a, b in zip(weights, signs))
        roots = dict(zip(u, [(1+j*sp.sqrt(5))/2 for j in signs]))
        assert sp.simplify(Z.subs(roots)-k/sp.sqrt(5)) == 0
        for d in (0, 4):
            values.add((1+W+d, -k))
    assert len(values) == 2**(m+1)
    print(f"m={m}, order={n}, {n} determinant identities, "
          f"{len(values)} distinct discriminant values, {2**m} isolated D=4 collisions")


if __name__ == "__main__":
    for m in range(1, 5):
        check(m)
