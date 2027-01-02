"""Finite checks for 'Active lifts of chords ...'. Python 3 and SymPy.
This does not verify the analytic induction or certify novelty.
Run with python -B check_lifts.py (assertions enabled).
"""
from sympy import Matrix, diag, eye, ones, zeros, symbols, Poly, gcd, expand, factor

p = 17

def F(A,B):
    return A*B-A.multiply_elementwise(B)

def zero(m):
    return all(expand(x)==0 for x in m)

def kernel(M):
    assert M.det()%p==0
    N=M.adjugate()%p
    i=next(j for j in range(M.cols) if N[0,j])
    return N[:,i]*pow(int(N[0,i]),-1,p)%p

def bubble(A,B,u,v,s,t):
    # One mod-17 check of the local expansion for the first increase of order.
    # Freeze the old data to first order. The omitted corrections contribute
    # only in higher orders at the crossing. This is not a full order-five lift.
    c,d=eye(4)[:,1],eye(4)[:,0]
    assert (c.T*d)[0]==0
    def row(Y,y,T,k):
        return y.T*(Y*diag(*[j-k for j in T])).inv_mod(p)%p
    a,b=5,3
    du=((a-b)*row(A.T,u,s,b)*c)[0]%p
    dv=((b-a)*row(B,v,t,a)*d)[0]%p
    assert (du,dv)==(7,15)
    for X,Y,w,h,S,T,cc,dd,k,j,U,V,Q,expected in [
        (A,B,u,v,s,t,c,d,a,b,du,dv,5,4),
        (B.T,A.T,v,u,t,s,d,c,b,a,dv,du,9,8)]:
        M=diag(*[q-k for q in S])*X%p
        ell=row(Y,h,T,k)
        adj=(M-Q*diag(*w)).adjugate()%p
        assert (ell*adj*w)[0]%p==0 and (ell*adj*M*dd)[0]%p==expected
        assert (V-(j-k)*(ell*dd)[0])%p==0
        q=symbols('q')
        poly=Poly((ell*(M-q*diag(*w)).adjugate()*w)[0],q,modulus=p)
        assert poly.degree()==3 and poly.diff().eval(Q)!=0
        # Interpolate the polynomial numerator (degree at most 16).
        coeff=[]
        for e in range(p):
            X1=X.row_join(-e*X*dd).col_join((e*cc.T).row_join(Matrix([[1]])))%p
            Y1=Y.row_join(e*dd).col_join((-e*cc.T*Y).row_join(Matrix([[1]])))%p
            w1=w.col_join(Matrix([[e*U]]))
            h1=h.col_join(Matrix([[e*V]]))
            r=-k+e*U*Q
            L=diag(*[r+i for i in S+[k]])*X1-Q*diag(*w1)
            R=Y1*diag(*[r+i for i in T+[j]])
            coeff.append(int((h1.T*(R%p).adjugate()*(L%p).adjugate()*w1)[0])%p)
        # Integer entries before reduction have degree <= 2 in e except
        # h1,w1. det minors use at most two off-block factors per matrix.
        # Each adjugate minor has degree <= 6, total degree <= 14.
        coef=lambda j: -sum(y*pow(x,p-1-j,p) for x,y in enumerate(coeff))%p
        det=(diag(Y,1)*diag(*[i-k for i in T+[j]])).det()%p
        assert coeff[0]==0 and coef(1)==0 and coef(2)==(expected*U*det)%p
        print('PASS local crossing',k,Q,'first surviving normalized coefficient',expected)


def transverse():
    A=Matrix([[0,1,0,1],[15,0,1,3],[9,14,1,13],[2,0,2,15]])
    B=Matrix([[1,4,8,13],[16,1,13,0],[1,16,0,4],[1,3,4,13]])
    assert F(A,B)%p==zeros(4) and (A.det()%p,B.det()%p)==(4,12)
    # Jacobian of all 16 entries of F at the starting point.
    cols=[]
    for E in eye(16).columnspace():
        C=E.reshape(4,4)
        cols.extend([F(C,B).reshape(16,1),F(A,C).reshape(16,1)])
    from sympy.polys.matrices import DomainMatrix
    from sympy import GF
    assert DomainMatrix.from_Matrix(Matrix.hstack(*cols)).convert_to(GF(p)).rank()==16
    L=Matrix.hstack(*[kernel(B-diag(*B[i,:])) for i in range(4)]).T
    K=Matrix.hstack(*[kernel((A-diag(*A[:,j])).T) for j in range(4)])
    s,t=[4,1,14,13],[15,2,10,12]
    assert len(set(s+t))==8
    Z=Matrix(4,4,lambda i,j:pow(s[i]-t[j],-1,p))
    jac=[]
    for H in (L,K):
        M=H.multiply_elementwise(Z)%p
        N=M.adjugate()%p
        assert M.det()%p==0 and all(N)
        jac.append([-sum(N[j,i]*M[i,j]*Z[i,j] for j in range(4))%p for i in (0,1)])
    assert jac==[[8,12],[3,14]] and Matrix(jac).det()%p==8
    v=kernel(L.multiply_elementwise(Z)%p)
    u=kernel(K.multiply_elementwise(Z).T%p)
    assert list(v)==[1,14,5,1] and list(u)==[1,10,16,5]
    bubble(A,B,u,v,s,t)
    print("PASS Jacobians, kernel lines, weighted determinants")
    for side,(M,N,w,y) in enumerate([(A,B,u,v),(B.T,A.T,v,u)]):
        l=y.T*N.adjugate()
        E=(l*M.adjugate()).col_join(l*diag(*w).adjugate())%p
        assert E[:,:2].det()%p==[6,8][side]
    z,q=symbols('z q')
    C,D=diag(*s)*A,B*diag(*t)
    U,V=(A+z*C).adjugate(),(B+z*D).adjugate()
    h=ones(4,1)
    pol=[Poly(X[0],z,modulus=17) for X in [v.T*V*U*u,v.T*V*h,h.T*U*u]]
    assert [P.degree() for P in pol]==[4,3,3]
    assert all(gcd(pol[i],pol[j]).degree()==0 for i,j in [(0,1),(0,2),(1,2)])
    assert gcd(pol[0],pol[0].diff()).degree()==0 and pol[0].eval(0) and pol[0].eval(1)
    print("PASS nonparallel rows, coprimality, simple root", [P.as_expr() for P in pol])
    from sympy import discriminant
    discs=[]
    for side in (0,1):
        M,N=A+z*C,B+z*D
        if side==0:M=M-q*diag(*u)
        else:N=N-q*diag(*v)
        g=expand((v.T*N.adjugate()*M.adjugate()*u)[0])
        disc=Poly(discriminant(g,q),z,modulus=p)
        assert disc.degree()==18 and gcd(disc,disc.diff()).degree()==0
        assert gcd(disc,pol[0]).degree()==0
        assert gcd(Poly(g.coeff(q,1),z,modulus=p),pol[0]).degree()==0
        discs.append(disc)
        for i in (0,1):
            A0,B0=A+i*C,B+i*D
            if side==0:A0=A0-q*diag(*u)
            else:B0=B0-q*diag(*v)
            H=Poly((v.T*B0.adjugate()*A0.adjugate()*u)[0],q,modulus=17)
            assert H.degree()==3
            roots=[j for j in range(17) if H.eval(j)==0]
            assert (not roots if i==0 else roots==[[5],[4]][side] and H.diff().eval(roots[0])!=0)
            print("PASS side",side,"z",i,H.as_expr(),roots)

    assert gcd(*discs).degree()==0
    print("PASS two degree-18 discriminants, squarefree, disjoint, coprime to central test")

def examples():
    z=symbols("z")
    X=Matrix([[0,0,-1,-1],[1,1,-1,-2],[1-z,z-1,-z,-1],[-3*z-3,-z-1,8-2*z,9-z]])
    Y=Matrix([[1,1,3-z,7-4*z],[1,-1,1-z,2-2*z],[-1,-1,z+1,2*z+1],[1,1,2-2*z,6-6*z]])
    a,b=2*z+3,5-5*z
    assert zero(F(X,Y)+a*b*eye(4)[:,3]*eye(4)[3,:])
    assert expand((X*Y)[:3,:3].det())==0
    A=X.row_join(a*eye(4)[:,3]).col_join(Matrix([[5*z-15,0,5*z+5,20,16-2*z]]))
    B=Y.col_join(b*eye(4)[3,:]).row_join(Matrix([a,0,-a,a,4*z+5]))
    assert zero(F(A,B))
    for i in range(5):
        for v in (A[i,:], B[:,i]):
            assert Matrix.hstack(v.reshape(5,1).subs(z,0),v.reshape(5,1).diff(z)).rank()==2 or (v.diff(z).is_zero_matrix and not v.is_zero_matrix)
    X=Matrix([[1,1,0,1],[-1,-1,-1,2],[z+7,2*z+10,8,6*z+14],[-z-3,-3*z-5,z-1,-8*z-8]])
    Y=Matrix([[1,0,4*z+4,4*z],[1,1,-5*z-7,-z-1],[-3,-2,2-2*z,z+5],[-1,-1,z+3,z+1]])
    assert zero(F(X,Y)-2*(z*z-13)*eye(4)[:,2]*eye(4)[3,:])
    assert expand((X*Y)[[0,1,3],:3].det()+16*(z+1)*(z+2))==0
    assert factor((X-diag(*X[:,3])).det())== -4*(z*z-13) or expand((X-diag(*X[:,3])).det()+4*(z*z-13))==0
    print("PASS two single-cell lines and the purity witness")

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions required")
    transverse()
    examples()


def supplements():
    A=Matrix([[1,0,0,0],[-2,1,1,1],[2,0,1,0],[0,0,0,1]])
    B=Matrix([[1,0,0,0],[0,1,1,1],[2,0,0,0],[0,0,0,0]])
    C=A+eye(4)[:,0]*eye(4)[2,:]
    D=B*diag(0,1,1,1)
    assert zero(F(A,B)) and zero(F(C,D))
    assert (C-diag(*C[:,0])).det()==-6 and F(C-A,D-B)==-2*eye(4)[:,0]*eye(4)[0,:]
    t=symbols('t')
    X=Matrix([[t,1,0],[0,t+2,1],[0,0,1]])
    Y=Matrix([[1,1,1],[0,1-t,-t],[0,0,1]])
    f=t*t+t-1
    assert zero(F(X,Y)+f*eye(3)[:,1]*eye(3)[2,:])
    W=X.row_join(eye(3)[:,1]).col_join(Matrix([[0,0,f,f-1]]))
    V=Y.col_join(f*eye(3)[2,:]).row_join(Matrix([1,-t,0,t*t+t]))
    assert zero(F(W,V))
    assert gcd(Poly(f,t),Poly(t*(t+2),t)).degree()==0
    print("PASS integral pure endpoints and polynomial versus affine example")

if __name__=="__main__":supplements()
