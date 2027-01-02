"""Mod 17 certificate for the two limiting cubics and the four-dimensional witness.
Also checks the affine lift in the quadratic chart over Q exactly.
"""
from sympy import Matrix,diag,ones,Poly,symbols,gcd,eye,zeros,expand
from .verify_dense_chord import red,kernel,coefficients,EXAMPLE
from .chord_lifts import F,iszero
from .block_pencil import block


def check_chart():
    z=symbols("z")
    X=Matrix([[0,0,-1,-1],[1,1,-1,-2],[1-z,z-1,-z,-1],
              [-3*z-3,-z-1,8-2*z,9-z]])
    Y=Matrix([[1,1,3-z,7-4*z],[1,-1,1-z,2-2*z],
              [-1,-1,z+1,2*z+1],[1,1,2-2*z,6-6*z]])
    a,b=2*z+3,5-5*z
    assert iszero(F(X,Y)+a*b*eye(4)[:,3]*eye(4)[3,:])
    assert expand((X*Y)[:3,:3].det())==0
    A=X.row_join(a*eye(4)[:,3]).col_join(Matrix([[5*z-15,0,5*z+5,20,16-2*z]]))
    B=Y.col_join(b*eye(4)[3,:]).row_join(Matrix([a,0,-a,a,4*z+5]))
    assert iszero(F(A,B))
    for i in range(5):
        for v in (A[i,:], B[:,i]):
            assert Matrix.hstack(v.reshape(5,1).subs(z,0),v.reshape(5,1).diff(z)).rank()==2 or (v.diff(z).is_zero_matrix and not v.is_zero_matrix)
    data=Y[:2,:2],Y[2:,:2],X[:2,2:],2,1,1,3
    (A0,A1,B0,B1,d),info=block(data,details=True)
    w=2*info['a']*(1-2*z)+info['b']
    assert iszero(X-A0-w*A1) and iszero(Y-B0-w*B1)
    print("PASS: active chart inside the quadratic chart lifts affinely to 5, w =",w,"Delta =",d)


def main():
    if not __debug__:raise RuntimeError("Assertions required")
    check_chart()
    a,x,b,y,d=coefficients(EXAMPLE)
    A,B=[m.applyfunc(red) for m in (a+6*x,b+6*y)]
    L=Matrix.hstack(*[kernel(B-diag(*B[i,:])) for i in range(4)]).T
    K=Matrix.hstack(*[kernel((A-diag(*A[:,j])).T) for j in range(4)])
    s,t=[4,1,14,13],[15,2,10,12]
    Z=Matrix(4,4,lambda i,j:pow(s[i]-t[j],-1,17))
    v=kernel(L.multiply_elementwise(Z)%17)
    u=kernel(K.multiply_elementwise(Z).T%17)
    assert list(v)==[1,14,5,1] and list(u)==[1,10,16,5]
    h=ones(4,1)
    z,q=symbols('z q')
    C,D=diag(*s)*A,B*diag(*t)
    Aa=(A+z*C).adjugate()
    Bb=(B+z*D).adjugate()
    pol=[Poly(X[0],z,modulus=17) for X in [v.T*Bb*Aa*u,v.T*Bb*h,h.T*Aa*u]]
    assert [p.degree() for p in pol]==[4,3,3]
    assert all(gcd(pol[i],pol[j]).degree()==0 for i,j in [(0,1),(0,2),(1,2)])
    assert gcd(pol[0],pol[0].diff()).degree()==0 and pol[0].eval(0) and pol[0].eval(1)
    assert (L[0,0]*L[1,1]*K[0,1]*K[1,0]-L[0,1]*L[1,0]*K[0,0]*K[1,1])%17
    print("PASS: pairwise coprime at all finite z and no shared infinity",pol)
    for side in (0,1):
        for i in (0,1):
            A0,B0=A+i*C,B+i*D
            if side==0:A0=A0-q*diag(*u)
            else:B0=B0-q*diag(*v)
            H=Poly((v.T*B0.adjugate()*A0.adjugate()*u)[0],q,modulus=17)
            assert H.degree()==3
            roots=[j for j in range(17) if H.eval(j)==0]
            assert (not roots if i==0 else len(roots)==1 and H.diff().eval(roots[0])!=0)
            print("PASS: side",side,"z",i,H.as_expr(),roots)


if __name__=="__main__": main()
