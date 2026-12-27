"""Exact checks for notes 31 and 32. Requires SymPy. No numerical rank tests."""
from itertools import product
from sympy import (Matrix, Rational as R, symbols, diag, eye, ones, zeros, simplify,
                   factor, sqrt, binomial, expand, kronecker_product)


def dense(M):
    return all(simplify(x) != 0 for x in M)


def zero(M):
    return all(simplify(x) == 0 for x in M)


def check_pair(A, B, r, s):
    assert dense(A) and dense(B)
    assert zero(A*B - A.multiply_elementwise(B))
    assert (A.rank(), B.rank(), (A*B).rank()) == (r, s, min(r, s))
    n = A.rows
    for j in range(n):
        assert (A-diag(*A[:, j])).rank() == n-1
        assert (B-diag(*B[j, :])).rank() == n-1


def three():
    a, b, c = symbols('a b c', nonzero=True)
    u, v, w = (b*c-b+c+1)/2, (c*a-c+a+1)/2, (a*b-a+b+1)/2
    A = Matrix([[(a+1)*u/c,1,a],[b,(b+1)*v/a,1],[1,c,(c+1)*w/b]])
    B = Matrix([[(a-1)*u,c,-a*c],[-a*b,(b-1)*v,a],[b,-b*c,(c-1)*w]])
    assert zero(A*B-A.multiply_elementwise(B))
    X = Matrix(symbols("x y z"))
    H = A-diag(*A.diagonal())+diag(*X)
    F = Matrix([(H-diag(*H[:, j])).det() for j in range(3)])
    assert factor(F.jacobian(X).det()) != 0
    assert zero(F.subs(dict(zip(X, A.diagonal()))))
    diff = B.det()/((a-1)*(b-1)*(c-1))-a*b*c*A.det()/((a+1)*(b+1)*(c+1))
    assert factor(diff-a*b*c) == 0
    check_pair(Matrix([[6,1,-4],[10,7,4],[5,1,-3]]),
               Matrix([[4,2,4],[20,-30,-20],[5,-5,5]]), 2, 3)
    check_pair(Matrix([[15,4,8],[8,15,4],[4,8,15]]),
               Matrix([[5,4,-8],[-8,5,4],[4,-8,5]]), 3, 3)
    print("Order 3: symbolic normal form, determinant gap, integer examples OK")


def cauchy_four():
    t = sqrt(R(1732,7))
    x,y = [t,1,-1,-t],[-t/2,-24,24,t/2]
    A = Matrix(4,4,lambda i,j:x[i]-y[j])
    B = ((eye(4)-ones(4)/3)*A.applyfunc(lambda a:1/a)).applyfunc(simplify)
    check_pair(A,B,2,4)
    assert simplify(B.det()+R(362678428,6495054395625)) == 0
    for i in range(4):
        assert simplify(prod_rational(x[i]-u for u in y)
                        -(x[i]+3*y[i]-sum(y))*prod_rational(x[i]-x[j] for j in range(4) if j!=i)) == 0
    print("Order 4: exact adjusted Cauchy example OK")


def two_types():
    p, q, b, c = symbols('p q b c')
    D = diag(p, q)
    A = Matrix([[1,b],[c,1]])
    B = Matrix([[q*b,q*b],[1-p,b-p]])
    E = expand(A*D*B-A.multiply_elementwise(B))
    assert E[0,0] == E[0,1] == 0
    assert expand(E[1,0] - (p*q*b*c-(p-1)*(q-c))) == 0
    assert expand(E[1,1] - (p*q*b*c-(q-1)*(p-b))) == 0
    assert factor(B.det()-q*b*(b-1)) == 0
    for n in range(4, 10):
        u,v = n-2, 2
        L = u*v
        h1, h2 = u*(v-1), v*(u-1)
        # h = pq (p-h/(q-1)) (q-h/(p-1)), smaller quadratic root
        s = L*(h1+h2)+(u-1)*(v-1)
        h = (s-sqrt(s*s-4*L*L*h1*h2))/(2*L)
        pars = {p:u,q:v,b:u-h/(v-1),c:v-h/(u-1)}
        U = Matrix(n, 2, lambda i,j: int(int(int(i)>=u)==int(j)))
        check_pair(U*A.subs(pars)*U.T, U*B.subs(pars)*U.T, 2, 2)
    print("Two types: polynomial equations and orders 4..9 OK")


def exact_base(n, k):
    """Differentiate the original k by k determinants, not the 2 by 2 reduction."""
    p, M = k-1, n-1
    weights = [n-k+1]+[1]*(k-1)
    top = Matrix(weights[:-1]+[0])
    D = diag(*weights)
    h = [1+R(i,100*M) for i in range(p-1)]
    h.append(-sum(weights[i]*h[i] for i in range(p-1)))
    z = [u/(20*M) for u in h]
    y = [1-u/M for u in z]+[0]
    A = Matrix(k,k,lambda i,j: z[i]-y[j] if i<p else 1)
    C = Matrix(k,k,lambda i,j: 1/(z[i]-y[j]) if i<p else 0)
    B = (eye(k)-ones(k,1)*top.T/M)*C
    assert dense(A) and dense(B) and A.rank() == 2
    assert B.rank() == p and A*D*B == A.multiply_elementwise(B)
    assert top.T*B == zeros(1,k)
    for i in range(k):
        assert (D*B-diag(*B[i,:]))[:p,:p].det() != 0
    ell = Matrix([prod_rational(y[j]-t for t in z) /
                  prod_rational(y[j]-y[i] for i in range(k) if i!=j) for j in range(k)])
    assert sum(ell) == 1 and C*ell == zeros(k,1)
    # Variation of the block matrix A with respect to x_i, v, t.
    parts = []
    for i in range(p):
        P = zeros(k,k)
        P[i,:] = ones(1,k)
        parts.append(P)
    V = zeros(k,k)
    V[:,p] = A[:,p]
    T = zeros(k,k)
    T[p,:] = -Matrix(y).T
    parts += [V,T]
    mats = [diag(*A[:,j])-A*D for j in range(k)]
    jac = zeros(k,k+1)
    for j,K in enumerate(mats):
        # Compute adj(K) from one cofactor and left and right null vectors.
        assert K.rank() == p
        left = K.T.nullspace()[0]
        row = next(i for i in range(k) if left[i] != 0)
        col = p
        cofactor = (-1)**(row+col)*K.minor_submatrix(row,col).det()
        adj = B[:,j]*left.T*(cofactor/(B[col,j]*left[row]))
        assert cofactor != 0 and K*adj == zeros(k,k)
        for d,E in enumerate(parts):
            jac[j,d] = (adj*(diag(*E[:,j])-E*D)).trace()/prod_rational(A[:,j])
            if d<p:
                expected = -weights[d]*C[d,j]
            elif d==p:
                expected = -M if j==p else -1-sum(weights[i]*y[i]*C[i,j] for i in range(p))
            else:
                expected = M-y[j]
            assert jac[j,d] == expected
    J = jac[:,:k]
    assert J.det() != 0
    tangent = -J.inv()*jac[:,k]
    L = (ell.T*J[:,p])[0]
    assert L == -1+ell[p]*(1-M+sum(weights[i]*y[i]/z[i] for i in range(p)))
    assert tangent[p] == -(M-sum(y)+sum(z))/L
    dA = sum((tangent[i]*parts[i] for i in range(k)), T)
    dB = zeros(k,k)
    for j,K in enumerate(mats):
        # Gauge: keep the last coordinate of each kernel vector fixed.
        rhs = -(diag(*dA[:,j])-dA*D)*B[:,j]
        dB[:,j] = K[:,:p].gauss_jordan_solve(rhs)[0].col_join(Matrix([0]))
        assert K*dB[:,j] == rhs
    cross = (top.T*dB*ell)[0]
    assert cross != 0 and cross == -1+tangent[p]*B[p,p]*ell[p]
    # First-order lifting really is compatible with the two products.
    assert dA*D*B+A*D*dB == dA.multiply_elementwise(B)+A.multiply_elementwise(dB)
    return cross


def prod_rational(xs):
    result = R(1)
    for x in xs:
        result *= x
    return result


def gold():
    r = (sqrt(5)-1)/2
    q = -1/r
    a = R(1,2)
    A = Matrix([[1,r*r,r,r],[r*r,1,r,r],[r,r,1,r*r],[r,r,r*r,1]])
    B = Matrix([[1,q,a,a],[q,1,a,a],[a,a,1,q],[a,a,q,1]])
    H = (A*B).applyfunc(simplify)
    assert zero(H-A.multiply_elementwise(B))
    assert all(simplify(X.det()) != 0 and dense(X) for X in [A,B,H])
    x = symbols('x')
    for j in range(4):
        S = (diag(*A[:,j]).inv()*A).applyfunc(simplify)
        assert (S-eye(4)).rank() == 2
        assert simplify(S.charpoly(x).as_expr()-(x-1)**2*(x**2-3*(1+r)*x+1)) == 0
        V = (diag(*H[:,j]).inv()*H).applyfunc(simplify)
        assert simplify(V.charpoly(x).as_expr()-(x-3-sqrt(5))*
                        (x**3-r*x**2+(r-2)*x-2)) == 0
    for d in range(1,8):
        assert sum(1 for t in product([-1,0,0,1],repeat=d) if sum(t)==0)==binomial(2*d,d)
    # In F_101, sqrt(5)=45. Direct modular ranks are a separate consistency check.
    from sympy.polys.matrices import DomainMatrix
    from sympy import GF
    # Use field operations on the defining formulas to avoid fractional conversion.
    rr = 22
    qq = (-pow(rr,-1,101)) % 101
    A0 = Matrix([[1,rr**2,rr,rr],[rr**2,1,rr,rr],[rr,rr,1,rr**2],[rr,rr,rr**2,1]])
    B0 = Matrix([[1,qq,51,51],[qq,1,51,51],[51,51,1,qq],[51,51,qq,1]])
    P, Q = eye(1), eye(1)
    for d in (1,2,3):
        P = kronecker_product(P,A0).applyfunc(lambda x:x%101)
        Q = kronecker_product(Q,B0).applyfunc(lambda x:x%101)
        H0 = (P*Q).applyfunc(lambda x:x%101)
        assert H0 == P.multiply_elementwise(Q).applyfunc(lambda x:x%101)
        for U, corank in [(P,binomial(2*d,d)),(H0,0)]:
            Z = U-diag(*U[:,0])
            assert Z.rows-DomainMatrix.from_Matrix(Z).convert_to(GF(101)).rank()==corank
    print("Golden family: characteristic polynomials, central binomial counts and modular tests OK")


if __name__ == '__main__':
    three()
    cauchy_four()
    two_types()
    checks = [(n,k) for n in range(4,10) for k in range(3,n+1)]
    for n,k in checks:
        exact_base(n,k)
    print("Exact base, Jacobians, kernel derivatives and transverse crossing:", len(checks), "cases OK")
    gold()
