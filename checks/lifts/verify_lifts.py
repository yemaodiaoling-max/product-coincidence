"""SymPy checks for rank bounds and lifts. Run python -B -m checks.lifts.verify_lifts."""
from sympy import (Matrix, eye, zeros, ones, diag, symbols, gcd, gcd_list,
                   factor, discriminant, Rational, expand, sqrt)
from .chord_lifts import (F, iszero, join, chord, ordinary, affine_active,
                         polynomial_two, polynomial_one, scale_polynomial)
from .block_pencil import full, block
from .verify_block_pencil import SEED

t,s,z=symbols("t s z")


def check(X,Y,P,active=True):
    A,B=P
    n=X.rows
    assert A[:n,:n]==X and B[:n,:n]==Y and iszero(F(A,B))
    if active:
        for i in range(n,A.rows):
            for v in (A[i,:],B[:,i]):
                assert all(x.is_polynomial(t) for x in v)
                assert gcd_list(list(v),t).is_nonzero


def examples():
    # The absence of interior one-index lifts depends on the real parameters.
    R,L,Y0=[[1,4],[-1,1]],[[1,-1],[1,3]],[[0,1],[1,3]]
    a,x,b,y,d=block((R,L,Y0,Rational(-1,2),1,1,1))
    X,Y=a+t*x,b+t*y
    H=expand((X*Y)[:3,:3].det())
    assert d==Rational(684,4225) and d>Rational(1,9)
    assert H==46475*t**2/108-1300*t/9+Rational(32,3)
    assert H.subs(t,0)>0 and H.subs(t,Rational(1,6))<0 and H.subs(t,Rational(1,3))>0
    assert iszero(F(X,Y)-Rational(169,144)*(t**2-d)*eye(4)[:,3]*eye(4)[3,:])
    print("PASS: two interior one-index lifts for the perturbed real chart")

    a,x,b,y,d=full(SEED)
    X,Y=a+t*x,b+t*y
    E=Rational(2,3)*(t*t-d)
    u=eye(4)[:,3]
    assert iszero(F(X,Y)+E*u*u.T)
    H=(X*Y)[:3,:3].det()
    assert expand(18*H-6400*t*t+10560*t-4329)==0
    for sign in (-1,1):
        w=(66+sign*3*sqrt(3))/80
        assert expand(H.subs(t,w))==0 and w>sqrt(d)
    check(X,Y,polynomial_two(X,Y,u,E*u.T,t))
    for test in (1, t-sqrt(d),t+sqrt(d),E):
        try: polynomial_one(X,Y,u,u,E,test,t)
        except ValueError: pass
        else: raise AssertionError
    print("PASS: quadratic chart line, H and its two roots, active polynomial lift to 6")
    X=Matrix([[2+t,1],[0,1]])
    Y=Matrix([[1,t-2],[0,2]])
    u,v=eye(2)[:,0],eye(2)[:,1]
    for scale in (1,t,1-t,t*(1-t)):
        check(X,Y,polynomial_one(X,Y,u,v,t*(1-t),scale,t))
    print("PASS: H identically zero, four scale types, primitive added directions")
    X=Matrix([[2+2*t,t],[1-t,5-2*t]])
    Y=Matrix([[2*t-4,t],[1-t,-2*t-1]])
    f=t*(t-1)
    u=ones(2,1)
    assert iszero(F(X,Y)+f*ones(2))
    p=scale_polynomial(X,Y,u,u,f,s)/2
    assert expand(p-3*s**2-(4*t*t-6*t-7)*s+3*f)==0
    disc=discriminant(p,s)
    assert disc==16*t**4-48*t**3+16*t**2+48*t+49
    assert gcd(disc,disc.diff(t))==1
    check(X,Y,polynomial_two(X,Y,t*u,(t-1)*u.T,t))
    v=u.col_join(zeros(2,1))
    assert expand(scale_polynomial(diag(X,eye(2)),diag(Y,eye(2)),v,v,f,s)-2*p*s**2)==0
    print("PASS: pointwise but no rational section, squarefree quartic and order 4 padding")


def general():
    for n in range(2,8):
        A=ones(n)-eye(n)
        for r in range(1,n+1):
            B=diag(*([1]*r+[0]*(n-r)))
            X,Y,L,W=chord((A,zeros(n)),(zeros(n),B),t)
            assert L.cols==r
            check(X,Y,ordinary(X,Y,L,W),False)
            M,N=affine_active(X,Y,L,W)
            check(X,Y,(M,N))
            for j in range(r+1):
                m=n+2+j
                assert F(M[:m,:m],N[:m,:m]).subs(t,2).rank()==r-j
    print("PASS: every delta 1..n, n=2..7, ordinary and affine borders, nested ranks")


def jumps():
    for n in range(2,8):
        for r in range(n+1):
            X=ones(n)-eye(n)
            Y=diag(*([1]*r+[0]*(n-r)))
            u=Matrix([2**i for i in range(n)])
            w=Matrix([[3**i for i in range(n)]])
            p=Matrix([[5**i for i in range(n)]])
            q=Matrix([7**i for i in range(n)])
            a=join(X,u,p,zeros(1))
            b=join(Y,q,w,zeros(1))
            assert F(a,b).rank()==min(n+1,r+3)
    print("PASS: free-border upper bound attained for all ranks at orders 2..7")


def endpoint_blocks():
    A,B=Matrix([[2,0],[1,5]]),Matrix([[-4,0],[1,-1]])
    X,Y=Matrix([[4,1],[0,3]]),Matrix([[-2,1],[0,-3]])
    assert iszero(F(A,B)) and iszero(F(X,Y)) and F(X-A,Y-B).rank()==1
    B[1,1]=1
    assert iszero(F(A,B)) and F(X-A,Y-B)==-Matrix([[1,3],[1,1]])
    C=Matrix([[2,1,1],[0,1,1],[1,1,1]])
    D=Matrix([[-1,-1,-1],[1,1,1],[-1,0,0]])
    assert iszero(F(2*C,D)) and F(2*C-eye(3),D-eye(3)).det()==-5
    for r in range(1,7):
        e=ones(r,1)
        M=(-e).row_join(-e).row_join(eye(r)-e*e.T)
        N=zeros(1,r).col_join(-e.T).col_join(eye(r))
        assert M*N==eye(r)
        T=[1]+list(range(3,r+2))
        assert M[:,T].det() and N[T,:].det()
    print("PASS: active endpoint blocks, both tail bases")



def main():
    if not __debug__:raise RuntimeError("Assertions required")
    examples()
    general()
    jumps()
    endpoint_blocks()


if __name__=="__main__": main()
