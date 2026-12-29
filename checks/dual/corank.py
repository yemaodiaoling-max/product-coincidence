"""Rational checks for the extremal family in core/corank.md."""
from itertools import product
from sympy import Matrix, diag, eye, ones, zeros
from sympy.polys.matrices import DomainMatrix
from blocks import pencil


def exact_rank(M):
    return DomainMatrix.from_Matrix(M).rank()


def check_hessian(n, expected):
    N, H = n*n, ones(n)+eye(n)
    e = eye(n)
    u, v = e[:,0]-e[:,1], e[:,2]-e[:,3]
    w, z = e[:,0]+e[:,1]-e[:,2]-e[:,3], e[:,4]-e[:,5]
    A, B = u*v.T+v*u.T, w*z.T+z*w.T
    L = pencil(H)
    K = Matrix.hstack(*L.nullspace())
    assert not any(L.T*K)
    s = K.cols

    def F(X, Y):
        return (X*Y-X.multiply_elementwise(Y)).reshape(N,1)

    assert not any(F(A,B))
    assert not any(L*A.reshape(N,1)) and not any(L.T*B.reshape(N,1))
    basis = [eye(N)[:,j].reshape(n,n) for j in range(N)]
    M = Matrix.hstack(*(F(R,B) for R in basis))
    P = Matrix.hstack(*(F(A,R) for R in basis))
    d = exact_rank((M*K).row_join(P*K))
    T = Matrix.vstack(Matrix.hstack(zeros(N), L.T, M.T),
                      Matrix.hstack(L, zeros(N), P.T),
                      Matrix.hstack(M, P, zeros(N)))
    rho = exact_rank(T)
    assert (s, d, rho) == expected
    assert rho == 2*(N-s+d)
    print(f"PASS n={n}, corank={s}, mixed image={d}, Hessian rank={rho}")


def check_order(n):
    N, s = n*n, n*(n-3)//2
    H0 = ones(n)+eye(n)
    L = pencil(H0)
    basis = L.nullspace()
    assert len(basis) == s and L.T*Matrix.hstack(*basis) == zeros(N, s)
    V = [x.reshape(n, n) for x in basis]
    R = Matrix.vstack(*[(A*B-A.multiply_elementwise(B)).reshape(1, N)
                        for A, B in product(V, repeat=2)])
    assert exact_rank(R) == (n-1)**2

    def compression(Z):
        return (R * Z.reshape(N, 1)).reshape(s, s)

    assert exact_rank(compression(eye(n))) == s
    for i in range(n):
        D = diag(*[int(i == j) for j in range(n)])
        assert not any(compression(D*H0))
        assert not any(compression(H0*D))
    for i, j in [(0, 0), (0, 1)]:
        Z = zeros(n)
        Z[i, j] = 1
        r = exact_rank(compression(Z))
        assert r >= n-5
        assert N-exact_rank(pencil(H0+Z)) <= s-(n-6)
        # The first-order jet matrix represents multiplication by L(H0+tZ).
        jet = L.row_join(zeros(N)).col_join(pencil(Z).row_join(L))
        assert 2*N-exact_rank(jet) == 2*s-r
    print(f"PASS n={n}, corank={s}, compression space={(n-1)**2}")


if __name__ == "__main__":
    for order in (7, 8):
        check_order(order)
    for order, expected in ((6, (9,15,84)), (7, (14,19,108)), (8, (20,23,134))):
        check_hessian(order, expected)
