"""Exact checks for notes 24 and 25. Requires SymPy."""
import sympy as s
from itertools import product


def M(A, j):
    return A-s.diag(*A[:,j])


def dev(A, B):
    return A*B-A.multiply_elementwise(B)


def zero(A):
    return all(s.expand(x) == 0 or s.simplify(x)==0 for x in A)


def ordinary_example():
    A = s.Matrix([[15,4,8],[8,15,4],[4,8,15]])
    B = s.Matrix([[5,4,-8],[-8,5,4],[4,-8,5]])
    assert zero(dev(A,B)) and zero(dev(B,A)) and B.det() and A.det()
    assert all(M(A,j).rank()==2 for j in range(3))
    assert (A*B*A)[0,0]==997 and A[0,0]**2*B[0,0]==1125
    assert all(M(B,j).col_join(M(A*B,j)).rank()==3 for j in range(3))
    X, Y = B*s.diag(*s.symbols("x:3")), B*s.diag(*s.symbols("y:3"))
    Z = X*B.inv()*Y
    assert zero(Z-Y*B.inv()*X) and zero(dev(A,Z))
    assert zero(B.multiply_elementwise(Z)-X.multiply_elementwise(Y))
    print("exact 3x3 product, commutation, rank and no possible third factor: OK")


def golden_example():
    t = s.Symbol("t")
    for sign in (1,-1):
        r = (sign*s.sqrt(5)-1)/2
        u, q = 1-r, -1-r
        A = s.Matrix([[1,u,r,r],[u,1,r,r],[r,r,1,u],[r,r,u,1]])
        B = s.Matrix([[1,q,t,1-t],[q,1,1-t,t],[t,1-t,1,q],[1-t,t,q,1]])
        assert zero(dev(A,B)) and zero(dev(B,A))
        assert s.expand(A.det(method="berkowitz")-(1+u+2*r)*(1+u-2*r)*(1-u)**2)==0
        assert s.expand(B.det(method="berkowitz")-q*(2+q)*((1-q)**2-(2*t-1)**2))==0
        p,h = s.symbols("p h")
        assert zero(M(A,0)*s.Matrix([p,q*p,h,p-h]))
        for i in range(4):
            assert M(A,i).applyfunc(s.expand).rank()==2
        # Verify the closed formula for the (1,1) error of the entire family.
        B0 = B.subs(t,s.Rational(1,2))
        h = t-s.Rational(1,2)
        H = B.diff(t)
        assert zero(B0*H-(1-q)*H)
        Z = B0+2*h*H+h**2/(1-q)*H**2
        assert zero(B0*Z-B*B) and zero(B0*B-B*B0)
        assert s.simplify(dev(A,Z)[0,0]+2*r**2/(1-q)*h**2)==0
    print("both quadratic roots, parametric family, kernels, failure of square closure: OK")


def elimination():
    a,b,c,x = s.symbols("a b c x")
    def p(a,b,c):
        return 2*a/((a+b)*(a+c))
    def f(a,b,c):
        return 1-(a+b)*(x-p(a,b,c))-p(a,b,c)*(a+b)*(x-p(b,a,c))*(c-b)
    g = (3*a*a+a*(b+c)-b*c)*x-2*a
    assert s.cancel(f(a,b,c)-f(a,c,b)-(b-c)*g/((a+b)*(a+c)))==0
    assert s.factor(g-g.xreplace({a:b,b:a})-(a-b)*((3*(a+b)+2*c)*x-2))==0
    u = 2*b/(a+b)
    assert s.cancel(u**2-3*u+1-(a**2-4*a*b-b**2)/(a+b)**2)==0
    print("symbolic reduction to the quadratic equation: OK")


def finite():
    # All 2x2 inputs A over F2, and all invertible right partners B.
    def matmul(X,Y):
        a,b,c,d=X
        e,f,g,h=Y
        return ((a*e+b*g)%2,(a*f+b*h)%2,(c*e+d*g)%2,(c*f+d*h)%2)
    matrices = list(product((0,1),repeat=4))
    count=0
    for A in matrices:
        R = [X for X in matrices if matmul(A,X)==tuple(i*j for i,j in zip(A,X))]
        for B in R:
            a,b,c,d=B
            if (a*d-b*c)%2==0:
                continue
            count += 1
            S = [matmul((d,b,c,a),X) for X in R]
            closed = all(matmul(X,Y) in S for X in S for Y in S)
            assert closed==all(matmul(X,X) in S for X in S)
            assert (len(S)==4)==all(matmul(X,Y)==matmul(Y,X) for X in S for Y in S)
    print("2x2 F2 exhaustive tests of square closure and commutation:",count,"cases")


if __name__=="__main__":
    ordinary_example()
    golden_example()
    elimination()
    finite()
