"""Exact finite checks for core/blocks.md. No floating point or random samples."""
from itertools import product
from math import prod
from sympy import Matrix, Rational, diag, eye, ones, zeros


def pencil(H):
    n = H.rows
    L = zeros(n*n)
    for i, j in product(range(n), repeat=2):
        for k in range(n):
            L[n*i+j,n*k+i] += H[k,j]
        L[n*i+j,n*i+j] -= H[i,j]
    return L


def check_compression(x, labels, v):
    n, r, h = len(labels), len(x), len(v[0])
    U = Matrix([x[i]+[1] for i in labels])
    V = Matrix(v)
    H = U*V.T
    assert H.rank() == h and all(H)
    L = pencil(H)
    m = Matrix([labels.count(a) for a in range(r)])
    E = eye(r)-m*ones(1,r)/(n-1)
    K = zeros(r*(h-1))
    for a,b in product(range(r), repeat=2):
        if h == 1:
            continue
        eg = sum((E[a,labels[j]]*V[j,:h-1].T/H[labels.index(b),j]
                  for j in range(n)), zeros(h-1,1))
        i, j = a*(h-1), b*(h-1)
        K[i:i+h-1,j:j+h-1] = E[a,b]*eye(h-1)+(Matrix(x[a])-Matrix(x[b]))*eg.T
    assert L.det() == (-1)**(n*n)*(1-n)**h*prod(H)*K.det()
    assert n*n-L.rank() == K.rows-K.rank()


def check_two_classes():
    n = 5
    x = Matrix([1]+[Rational(n-1,n-2)]*(n-1))
    H = ones(n,1).row_join(Matrix.hstack(*[x]*(n-1)))
    L = pencil(H)
    assert L.rank() == n*n-1
    A = L.nullspace()[0].reshape(n,n)
    B = L.T.nullspace()[0].reshape(n,n)
    assert any(A*B-A.multiply_elementwise(B))


def check_displacement():
    x, y = [1,2,5,1,8,9], [-1,-2,-2,-4,-5,-6]
    n = len(x)
    X, Y = diag(*x), diag(*y)
    D = X-Y
    C = Matrix(n,n,lambda i,j: Rational(1,x[i]-y[j]))
    a, b = Matrix(range(3,3+n)), Matrix(range(2,2+n))
    e = ones(n,1)
    u, v = C*e, C.T*e
    R = C+a*e.T
    S = C+e*b.T
    F = R*S-R.multiply_elementwise(S)
    main = (e+X*a)*v.T+(u-a)*e.T-a*v.T*Y
    main += (X*u+(n-1)*X*a-e)*b.T-(u+(n-1)*a)*b.T*Y
    assert X*F-F*Y == main-C*D*C-C
    for h in (0,1,2):
        M = C*D**h*C
        assert X*M-M*Y == e*e.T*D**h*C+C*D**h*e*e.T-C*D**(h+1)*C


if __name__ == "__main__":
    check_compression([[]], [0]*4, [[k] for k in range(1,5)])
    check_compression([[1],[2],[5]], [0,1,1,0,2], [[1,j] for j in range(1,6)])
    check_compression([[1],[2],[3],[4]], [0,1,2,3],
                      [[1,2],[1,3],[1,5],[1,6]])
    check_compression([[1,2],[2,3],[1,4]], [0,1,0,2,1],
                      [[1,j,j*j] for j in range(1,6)])
    check_compression([[i,i*i,i**3] for i in range(1,5)], [0,1,2,3],
                      [[1,j,j*j,j**3] for j in range(1,5)])
    check_compression([[1],[Rational(4,3)]], [0,1,1,1,1],
                      [[0,1],[1,0],[1,0],[1,0],[1,0]])
    check_two_classes()
    check_displacement()
    print("PASS normalized dual compression, two classes and displacement")
