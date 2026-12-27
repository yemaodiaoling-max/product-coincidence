"""Exact n! x n! pencil for Paper 122, section 10. SymPy, suitable for small n.
The determinant tests the last variable. A simple eigenvalue determines
the other entries by the kernel evaluation vector in the monomial basis.
"""
from itertools import product
from math import factorial
import sympy as s

def pencil(P,lam=None,C=None):
    n=P.rows
    if lam is None: lam=s.ones(n)
    if C is None: C=s.ones(n)
    assert n>=2 and P.cols==n and C.shape==lam.shape==P.shape
    assert all(lam) and all(C) and all(lam[i,i]==1 for i in range(n))
    t=s.symbols("z0:"+str(n))
    basis=list(product(*(range(i+2) for i in range(n-1))))
    mult=list(product(*(range(i+1) for i in range(n-1))))
    loc={b:i for i,b in enumerate(basis)}
    N=factorial(n)
    A=s.zeros(N);B=s.zeros(N)
    for j in range(n):
        f=s.Poly((P-s.diag(*[lam[i,j]*P[i,j]+C[i,j]*t[i] for i in range(n)])).det(),*t)
        for u,a in enumerate(mult):
            row=j*len(mult)+u
            for ex,c in f.terms():
                k=loc[tuple(b+d for b,d in zip(a,ex[:-1]))]
                (A,B)[ex[-1]][row,k]+=c
    return A,B,t,basis

if __name__=="__main__":
    for P in [s.Matrix([[2,3,5],[7,11,13],[17,19,23]]),
              s.Matrix([[2,3,5,7],[11,13,17,19],[23,29,31,37],[41,43,47,53]])]:
        A,B,t,basis=pencil(P)
        assert B.det(method="domain-ge")!=0
        z=t[-1]
        h=s.Poly((-B.inv()*A).charpoly(z).as_expr(),z,domain=s.QQ)
        assert h.gcd(h.diff()).degree()==0 and h.degree()==factorial(P.rows)
        print("n =",P.rows,"matrix shape",A.shape,"degree",h.degree(),"real roots",len(s.intervals(h)))
        if P.rows==3:
            assert h==s.Poly(29*z**6+748*z**5+27487*z**4+106108*z**3+11622008*z**2+14887640*z+57460060,z).monic()
            print('Matched the independent Groebner basis polynomial')
