"""Exact spot checks for notes 33 and 34, not verification of a universal quantifier."""
from random import Random
from itertools import product
from sympy import Matrix, eye, zeros, ones, diag, Poly, symbols


def defect(A,B):
    return A*B-A.multiply_elementwise(B)


def small_counterexample():
    a,u,v,d,h,c,b,l = symbols("a u v d h c b l")
    A = Matrix([[a,u],[v,d]])
    B = Matrix([[h,c],[b,l]])
    D = defect(A,B)
    E = D.copy()
    E[0,0], E[1,1] = u*c,v*b
    assert (D.det()-E.det()).expand() == 0
    ex = {a:0,u:1,v:0,d:0,h:0,c:1,b:0,l:1}
    assert D.subs(ex).rank() == 0 and E.subs(ex).rank() == 1


def slices(n):
    t = symbols('t')
    J = ones(n)
    A = 2*J-eye(n)
    B = (2*J+eye(n))/(4*(n-1))
    assert A.det() != 0 and B.det() != 0 and defect(A,B) == J
    assert all((A-diag(*A[:,j])).det()!=0 for j in range(n))
    rng = Random(3100+n)
    # The slope J is the same for all data.
    for _ in range(12):
        X = Matrix(n,n,lambda i,j: rng.randint(-40,40))
        Y = X+t*J
        f = Poly(1,t)
        for j in range(n):
            f *= Poly((Y-diag(*Y[:,j])).det(method='domain-ge'),t)
        if f.degree()==n*n and f.gcd(f.diff()).degree()==0 and f.eval(0)!=0:
            break
    else:
        raise AssertionError(n)
    return f.degree()


def quaternion_group():
    # Basis 1,i,j,k with sign. Test centrality on every basis element.
    G = list(product((-1,1),range(4)))

    def mul(x,y):
        a,i=x
        b,j=y
        if i*j==0:
            return a*b,i+j
        if i==j:
            return -a*b,0
        return (a*b if (i,j) in [(1,2),(2,3),(3,1)] else -a*b),6-i-j

    def inv(x):
        a,i=x
        return (-a if i else a),i

    for x,y in product(G,repeat=2):
        assert sorted([mul(x,y),mul(inv(x),y)])==sorted([mul(y,x),mul(y,inv(x))])
    assert all(mul(mul(x,y),z)==mul(x,mul(y,z)) for x,y,z in product(G,repeat=3))


if __name__ == '__main__':
    small_counterexample()
    print("n=2: identical determinant, different zero loci OK")
    for n in range(3,9):
        print("n=%d: invertible dense example, defect J; squarefree pencil degree %d OK" % (n,slices(n)))
    quaternion_group()
    print("Q8: every g+g^-1 is central in the real group algebra OK")
