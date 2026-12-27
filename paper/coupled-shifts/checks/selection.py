"""Exact checks of the order-three path and coordinate selection in sections 4 and 9."""
from itertools import product, combinations, permutations
import sympy as sp

def verify_path():
    s, x, y, z = sp.symbols("s x y z")
    L = sp.Matrix(3, 3, lambda i,j: 1 if i == j else sp.Symbol(f"l{i}{j}"))
    P = sp.Matrix([[x,s,s**2/2],[s**2/2,y,s],[s,s**2/2,z]])
    for j in range(3):
        H = P-sp.diag(*(P[i,j]*L[i,j] for i in range(3)))
        expected = 2+s**3/4+sum(L[i,j]*P[i,j]-P[i,i] for i in range(3) if i != j)
        assert sp.expand(H.det()-s**3*expected/2) == 0
    print("Three path identities with symbolic weights passed.")

def ancestors(m, J):
    A = set(J)
    while True:
        new = A | {i for i, row in enumerate(m) if any(row[j] for j in A)}
        if A == new:
            return A
        A = new

def distinguishes(m, J):
    # Kahn's algorithm on the remaining vertices, ignoring loops.
    S = set(range(len(m)))-ancestors(m,J)
    while S:
        roots = {j for j in S if not any(m[i][j] for i in S if i != j)}
        if not roots:
            return False
        S -= roots
    return True

def subsets(n):
    for k in range(n+1):
        yield from combinations(range(n), k)

def tests():
    verify_path()
    checks = 0
    n = 4
    for bits in product((0,1),repeat=n*(n-1)):
        it = iter(bits)
        M = [[1 if i == j else next(it) for j in range(n)] for i in range(n)]
        for J in subsets(n):
            S = sorted(set(range(n))-ancestors(M,J))
            count = sum(all(M[i][j] for i,j in zip(S,p)) for p in permutations(S))
            assert distinguishes(M,J) == (count == 1)
            checks += 1
    print("Four vertices, mask and coordinate subset pairs:", checks)
    ground = set(range(3))
    tested = 0
    for family in product(list(map(set,subsets(3))),repeat=3):
        if set.union(*family) != ground:
            continue
        opt = next(len(J) for J in subsets(3) if set().union(*(family[j] for j in J)) == ground)
        M = [[int(i==j) for j in range(9)] for i in range(9)]
        for i in ground:
            M[2*i][2*i+1] = M[2*i+1][2*i] = 1
            for j in range(3):
                M[2*i][6+j] = int(i in family[j])
        assert next(len(J) for J in subsets(9) if distinguishes(M,J)) == opt
        tested += 1
    print("Cover instances on three elements and three labeled sets:", tested)

if __name__ == "__main__":
    tests()
