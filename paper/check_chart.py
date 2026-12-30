"""Exact checks for Quadratic coordinates. Python 3 and SymPy >= 1.12."""
from sympy import Matrix, eye, ones, diag, symbols, sqrt, cancel, factor, Poly
from random import Random

def clean(A):
    return A.applyfunc(cancel)

def chart(C,U,V):
    I=eye(2)
    X=Matrix.vstack(*[-U[i,:]*V*(C-diag(*C[i,:])).inv() for i in range(C.rows)])
    P=[-V*(C-diag(*v)).inv() for v in [V[0,:],V[1,:]]]
    D=[X-diag(*U[:,s]) for s in range(2)]
    Q=[clean(-d.inv()*U) for d in D]
    M={(r,s):clean(I+P[r]*Q[s]-I[:,s]*I[r,:]) for r in range(2) for s in range(2)}
    J=Matrix([[0,-1],[1,0]])
    L=[J*M[0,0].T,J*M[1,0],J*M[1,1].T,J*M[0,1]]
    G=[clean(D[0].det()*L[1]*L[0]),clean(D[1].det()*L[3]*L[2])]
    T=clean(L[3]*L[2]*L[1]*L[0])
    Delta=cancel(T.trace()**2-4*T.det())
    assert all(cancel(l.det())!=0 for l in L) and Delta!=0
    return X,P,Q,L,G,T,Delta

def solve(Z):
    C,U,V=Z[:-2,:-2],Z[:-2,-2:],Z[-2:,:-2]
    X,P,Q,L,G,T,Delta=chart(C,U,V)
    out=[]
    for w in [sqrt(Delta),-sqrt(Delta)]:
        v=Matrix([1,cancel((w+T.trace()-2*T[0,0])/(2*T[0,1]))])
        vs=[v]
        for l in L[:3]:
            vs.append(clean(l*vs[-1]))
        x,y=[],[]
        for r in range(2):
            for j,arr in enumerate([x,y]):
                z=vs[2*r+j]
                arr.append(clean(z*Z[r-2,j-2]/z[r]))
        A=Matrix.vstack(X.row_join(U),*[(a.T*P[i]).row_join(a.T) for i,a in enumerate(x)])
        B=C.col_join(V).row_join(Matrix.hstack(*[(Q[j]*b).col_join(b) for j,b in enumerate(y)]))
        A,B=clean(A),clean(B)
        assert clean(A*B-A.multiply_elementwise(B)).is_zero_matrix
        assert B[:,:-2]==Z[:,:-2] and A[:-2,-2:]==U
        assert all(A[i-2,i-2]==Z[i-2,-2] and B[i-2,i-2]==Z[i-2,-1] for i in range(2))
        out.append((A,B))
    for i in range(2):
        assert clean(out[0][i]-out[1][i]).rank()==2
    return out

def witness(t):
    return Matrix([[0,1],[1,0]]),Matrix([[1,t],[1,1]]),2*eye(2)

if __name__=="__main__":
    t,r=symbols('t r')
    X,P,Q,L,G,T,Delta=chart(*witness(t))
    print("G =",G)
    D=G[1]*G[0]
    f=(-1+10*t+10*t*t)**2-3*t*(t+2)
    assert cancel(D.trace()**2-4*D.det()-36**2*f)==0
    print("d_22 =",factor((X-diag(t,1)).det()*L[2].det()))
    for p,count in [(7,13),(11,16)]:
        g=Poly(f,t,modulus=p)
        assert g.is_sqf and 2+sum((y*y-g.eval(x))%p==0 for y in range(p) for x in range(p))==count
    s=-(4+11*r)/3
    q=(1+s)/7
    A=Matrix([[-4,-2,1,1],[-2,-4,1,1],[-2*r,-2-4*r,1,r],[-2-4*r,-2*r,r,1]])
    B=Matrix([[0,1,q,q],[1,0,q,q],[2,0,1,s],[0,2,s,1]])
    print("residual =",clean(21*(A*B-A.multiply_elementwise(B))/(2-11*r*r)))
    C,U,V=witness(1)
    Z=C.row_join(U).col_join(V.row_join(ones(2)))
    for sign,(a,b) in zip([1,-1],solve(Z)):
        assert clean(a-A.subs(r,sign*sqrt(22)/11)).is_zero_matrix
        assert clean(b-B.subs(r,sign*sqrt(22)/11)).is_zero_matrix
    rng=Random(174)
    for n in range(4,9):
        solve(Matrix(n,n,[rng.randrange(1,60) for _ in range(n*n)]))
        print("both completions verified, n =",n)
