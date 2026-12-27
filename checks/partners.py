"""Checks for 26 and 27. Uses exact binary arithmetic and SymPy, no random sampling."""
from itertools import product
import sympy as sp


def rank(cols):
    basis = {}
    for x in cols:
        while x:
            k = x.bit_length()
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return len(basis)


def binary(n):
    # Matrices are tuples of columns. A binary column is stored as an integer.
    zero = (0,)*n
    cols = range(1 << n)
    axes = tuple(1 << i for i in range(n))
    tables = list(product(cols, repeat=n))
    def apply(A, v):
        y = 0
        for i in range(n):
            if v & axes[i]:
                y ^= A[i]
        return y
    act = {A: tuple(apply(A,v) for v in cols) for A in tables}
    def mul(X,Y):
        return tuple(act[X][v] for v in Y)
    def hit(X,Y):
        return tuple(a & b for a,b in zip(X,Y))
    def ok(X):
        return all(x in k for k,x in zip(K,X))
    def support(vectors):
        s = 0
        for v in vectors:
            s |= v
        return s
    def irank(J):
        return rank(v for i in J for v in K[i])
    stats = dict(partners=0, invertible=0, scaled=0, square=0, bad=0, units=0, commuting_units=0)
    for A in tables:
        K = [frozenset(v for v in cols if act[A][v] == (A[j] & v)) for j in range(n)]
        R = list(product(*K))
        assert set(R) == {X for X in tables if mul(A,X)==hit(A,X)}
        J = [j for j in range(n) if len(K[j])>1]
        m = len(J)
        d = sum(rank(k) for k in K)
        r = max(map(rank,R))
        loss = max(len(I)-irank(I) for mask in cols
                   for I in [[j for j in J if axes[j]&mask]])
        assert r == m-loss
        assert (r==d) == (d==m==irank(J))
        unique_sum = sum(apply(X,(1<<n)-1)==0 for X in R)==1
        assert (d==n and r==n) == (m==n and unique_sum)
        stats["partners"] += d>0
        stats["invertible"] += r==n
        stats["scaled"] += d==n and r==n
        # Check the local dimension criterion for a unit by enumerating adapted bases.
        spaces = set(K[j] for j in J)
        local = (irank(J)==m and all(
            rank(V)-rank(v for W in spaces if W<V for v in W)==K.count(V)
            for V in spaces))
        found = any(rank(B)==m and all(
            rank(B[i] for i in J if K[i]<=K[j])==rank(K[j]) for j in J) for B in R)
        assert local == found
        stats["units"] += found and m!=0
        # Test all left and right factors via column bases, by bilinearity.
        basis = []
        for j,k in enumerate(K):
            u = []
            for v in k:
                if rank(u+[v])>len(u):
                    u.append(v)
                    basis.append(zero[:j]+(v,)+zero[j+1:])
        assert len(basis)==d
        L = [support(k) for k in K]
        assert all((K[i]<=K[j])==(((A[i]^A[j])&L[i])==0)
                   for i in range(n) for j in range(n))
        has_unit = has_commuting_unit = False
        for H in tables:
            squares = all(ok(mul(mul(X,H),X)) for X in R)
            pairs = all(ok(mul(mul(X,H),Y)) for X in basis for Y in basis)
            rule = all(not (act[H][v]&axes[i]) or K[i]<=K[j]
                       for j in J for i in range(n) for v in K[j])
            assert squares==pairs==rule, (A,H)
            if H==axes:
                stats["square"] += bool(d and squares)
            if not squares:
                stats["bad"] += 1
                assert any(sum(x!=0 for x in X)<=2 and not ok(mul(mul(X,H),X))
                           for X in R)
            elif not (has_unit and has_commuting_unit):
                # Independent search for a two-sided identity for this H.
                comm = all(mul(mul(X,H),Y)==mul(mul(Y,H),X) for X in basis for Y in basis)
                if comm or not has_unit:
                    for B in R:
                        BH,HB = mul(B,H),mul(H,B)
                        if all(mul(BH,X)==X and mul(X,HB)==X for X in basis):
                            has_unit = True
                            has_commuting_unit |= comm
                            break
        if d:
            assert has_unit == local and has_commuting_unit == (d==r)
            stats["commuting_units"] += has_commuting_unit
            assert (r==n and all(ok(mul(X,X)) for X in R)) == (A==hit(A,axes))
    print(f"F2 n={n}: {len(tables)} A, {len(tables)**2} (A,H) checks. {stats}")


def exact():
    t = sp.symbols("t")
    A = sp.Matrix([[6*(t+4)/5,t,4],[9,7*t-12,7],[2,-5,-(8*t+4)/(3*t)]])
    B = sp.Matrix([[7*(4-t)/3,7,-5],[4,(12-7*t)/(5*t),-2],[-t,-9,2*t+1]])
    assert (A*B-A.multiply_elementwise(B)).applyfunc(sp.cancel)==sp.zeros(3)
    assert sp.cancel(B.det()-14*(t-4)*(t-1)*(7*t+6)/(15*t))==0
    X,Y = A.subs(t,1),B.subs(t,1)
    assert X.det()==240 and Y.rank()==2 and Y*sp.Matrix([3,2,7])==sp.zeros(3,1)
    assert all((X-sp.diag(*X[:,j])).rank()==2 for j in range(3))
    assert all(x!=0 for x in list(X)+list(Y))
    assert (Y*sp.diag(3,2,7))*sp.ones(3,1)==sp.zeros(3,1)
    P = sp.Matrix([[3,1,1],[1,3,1],[1,1,1]])
    Q = sp.Matrix([[1,-1,0],[-1,1,0],[1,1,0]])
    H = sp.Matrix([[1,0,1],[-1,0,1],[0,0,0]])/2
    assert [3-(P-sp.diag(*P[:,j])).rank() for j in range(3)]==[1,1,0]
    assert P*Q==P.multiply_elementwise(Q) and H*Q==sp.diag(1,1,0)
    print("Rational family: AB=A o B. det(B)=",sp.factor(B.det()))
    print("At t=1: det(A)=240, all column nullities 1, rank(B)=2, 3b1+2b2+7b3=0")


if __name__ == "__main__":
    exact()
    for n in (2,3):
        binary(n)
