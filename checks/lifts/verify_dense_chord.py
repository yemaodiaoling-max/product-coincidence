"""Reproduce the transverse order-four witness for the lifting notes. Requires SymPy."""
from sympy import Matrix, diag, zeros
from .symmetric_pencil import coefficients, F
from .verify_symmetric_pencil import EXAMPLE

p = 17


def red(z):
    u, v = z.as_numer_denom()
    return u * pow(int(v), -1, p) % p


def kernel(m):
    assert m.det() % p == 0
    adj = m.adjugate() % p
    i = next(i for i in range(4) if adj[0,i])
    result = adj[:,i] * pow(int(adj[0,i]), -1, p) % p
    assert (m * result) % p == zeros(4,1)
    return result


def main():
    if not __debug__: raise RuntimeError("Assertions required")
    a,x,b,y,d = coefficients(EXAMPLE)
    w = 6
    A,B = [m.applyfunc(red) for m in (a+w*x,b+w*y)]
    assert red(d-w*w) == 0 and 2*w % p != 0
    assert (A.det()%p,B.det()%p) == (4,12) and F(A,B)%p == zeros(4)
    L = Matrix.hstack(*[kernel(B-diag(*B[i,:])) for i in range(4)]).T
    K = Matrix.hstack(*[kernel((A-diag(*A[:,j])).T) for j in range(4)])
    assert L == Matrix([[1,11,0,11],[1,0,4,0],[1,5,15,1],[1,0,4,8]])
    assert K == Matrix([[1,1,1,1],[0,4,9,13],[6,6,3,10],[7,3,4,11]])
    s,t = [4,1,14,13],[15,2,10,12]
    assert len(set(s+t)) == 8
    Z = Matrix(4,4,lambda i,j:pow(s[i]-t[j],-1,p))
    rows = []
    for H in [L,K]:
        C = H.multiply_elementwise(Z)%p
        adj = C.adjugate()%p
        assert C.det()%p == 0 and all(adj)
        rows.append([-sum(adj[j,i]*C[i,j]*Z[i,j] for j in range(4))%p
                     for i in (0,1)])
    assert rows == [[8,12],[3,14]] and Matrix(rows).det()%p == 8
    print("PASS: Transverse witness mod 17, both coranks one, all cofactors nonzero, Jacobian",rows)

if __name__ == "__main__":
    main()
