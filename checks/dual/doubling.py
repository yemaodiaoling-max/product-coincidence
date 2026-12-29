"""Exact modular witnesses for the doubling construction. Run with NumPy and SymPy."""
import numpy as np
from sympy import Matrix

MOD = 1009
P_STAR = np.array([[3, 2, 1, 1], [2, 3, 1, 1],
                   [1, 1, 3, 2], [1, 1, 2, 3]], dtype=np.int64)


def operator(H):
    """Row-major matrix of A -> A.T @ H - A*H."""
    n = len(H)
    L = -np.diag(H.ravel())
    for i in range(n):
        L[i*n:(i+1)*n, i::n] += H.T
    return L


def solve(M, B):
    """Exact elimination over F_MOD. Reject any singular square matrix."""
    n = len(M)
    work = np.column_stack((M, B)) % MOD
    for j in range(n):
        candidates = np.flatnonzero(work[j:, j])
        assert candidates.size, ("singular", n, j)
        k = j + candidates[0]
        if j != k:
            work[[j,k]] = work[[k,j]]
        work[j,j:] = work[j,j:]*pow(int(work[j,j]), -1, MOD) % MOD
        rows = np.flatnonzero(work[:, j])
        rows = rows[rows != j]
        work[rows, j:] = (work[rows, j:]
                           - work[rows,j,None]*work[j,j:]) % MOD
    result = work[:, n:]
    assert not np.any((M @ result - B) % MOD)
    return result


def doubled(r, extra):
    # A common off-block coupling. Optional single-coordinate border for Q.
    p, q = 4*r, 4*r+extra
    P = np.full((p,p), 5, dtype=np.int64)
    for i in range(0,p,4):
        P[i:i+4,i:i+4] = P_STAR
    Q = np.full((q,q), 7, dtype=np.int64)
    Q[p:, p:] = 1
    Q[:p,:p] = P
    R = 1 + np.eye(q,p,dtype=np.int64)
    H = np.block([[P, np.full((p,q), 2, dtype=np.int64)], [R,Q]])
    n = p+q
    right, left = [], []
    for i in range(0,p,4):
        u = np.zeros(n,dtype=np.int64)
        v = np.zeros_like(u)
        u[i:i+2] = v[i+2:i+4] = [1,-1]
        A = np.outer(u,v) + np.outer(v,u)
        right.append(A)
        left.append(np.roll(A, (p,p), axis=(0,1)))
    return H, right, left


def verify(H, right, left):
    n, r = len(H), len(right)
    L = operator(H)
    U = np.stack([A.ravel() for A in right], axis=1)
    W = np.stack([B.ravel() for B in left], axis=1)
    assert np.all(H % MOD)
    assert not np.any(L @ U) and not np.any(L.T @ W)
    # The first compression vanishes for every direction over the integers.
    for A in right:
        for B in left:
            assert not np.any(A @ B - A*B)
    # Nonsingularity of the bordered matrix proves that the listed kernels
    # are full. The solve computes a first correction along H + t*I.
    K = np.block([[L,W], [U.T, np.zeros((r,r), dtype=np.int64)]])
    D = operator(np.eye(n, dtype=np.int64))
    rhs = np.vstack((-D @ U, np.zeros((r,r), dtype=np.int64)))
    sol = solve(K, rhs)
    assert not np.any(sol[n*n:])
    second = W.T @ (D @ sol[:n*n]) % MOD
    det = int(Matrix(second).det()) % MOD
    assert det != 0
    print(f"n={n}, corank={r}, first=0, det(second)={det} mod {MOD}")


if __name__ == "__main__":
    M = Matrix(operator(P_STAR))
    # The entry (1,3) has zero-based row-major index 2.
    cofactor = M.minor_submatrix(2,2).det()
    assert cofactor == 14580 and M.det() == 0
    print("P_star cofactor", cofactor)
    for r in (1,2,3):
        for extra in (0,1):
            verify(*doubled(r, extra))
