"""Two-sided coordinates for AB = A o B. All indices inside the code start at 0.
Input Z=(rows,(k,h,l,r)); rows[i]=(u,v,sigma) with len(u)=len(v)=n-i-1.
Use SymPy exact numbers. Return (A0,A1,B0,B1,Delta) with F=h^2/(4a)*(w*w-Delta)*E_nn.
"""
from sympy import Matrix, eye, zeros, diag, sympify, cancel, sqrt, Rational

J=Matrix([[0,-1],[1,0]])


def F(A,B):
    return A*B-A.multiply_elementwise(B)


def nonzero(x):
    x=cancel(x)
    if x==0: raise ValueError("Outside this chart: zero pivot, scale or discriminant")
    return x


def frame(n,i,opposite):
    """Solve all external constraints using trailing coordinates as free entries."""
    k=len(opposite)
    if not k:return eye(n)
    R=Matrix.vstack(*[(v-eye(n)[:,j]*v[i]).T for j,v in enumerate(opposite)])
    return (-(R[:,:k].inv()*R[:,k:])).col_join(eye(n-k))


def edge(P,Q,i,j):
    return P.T*Q-P[j,:].T*Q[i,:]


def visible(rows):
    n=len(rows)+2
    if n<4: raise ValueError("n >= 4 required")
    A,B,flipped=[],[],[]
    for i,(u,v,sigma) in enumerate(rows):
        if len(u)!=n-i-1 or len(v)!=n-i-1: raise ValueError("wrong input size")
        u,v=Matrix(u),Matrix(v)
        P,Q=frame(n,i,B),frame(n,i,A)
        M=edge(P,Q,i,i)
        d=nonzero(M[-1,-1])
        a=(u.T*M[:-1,-1])[0]
        b=(M[-1,:-1]*v)[0]
        c=(u.T*M[:-1,:-1]*v)[0]
        sigma=nonzero(sympify(sigma))
        tau=nonzero((a*b-d*c)/sigma)
        x=(sigma-a)/d
        y=(tau-b)/d
        A.append(P*u.col_join(Matrix([x])))
        B.append(Q*v.col_join(Matrix([y])))
        flipped.append((list(v),list(u),tau))
    return A,B,flipped


def blocks(A,B):
    n=len(A)+2
    i,j=n-2,n-1
    P,R=frame(n,i,B),frame(n,j,B)
    Q,S=frame(n,i,A),frame(n,j,A)
    M,N,O,D=edge(P,Q,i,i),edge(P,S,i,j),edge(R,Q,j,i),edge(R,S,j,j)
    for H in [M,N,O,D]:nonzero(H.det())
    return P,R,Q,S,M,N,O,D


def swap(Z):
    rows,(k,h,l,r)=Z
    A,B,flipped=visible(rows)
    M=blocks(A,B)[4]
    return flipped,(-1/(nonzero(k)*M.det()),h,r,l)


def coefficients(Z,trace=False):
    rows,scales=Z
    k,h,l,r=map(nonzero,scales)
    A,B,_=visible(rows)
    P,R,Q,S,M,N,O,D=blocks(A,B)
    U=(eye(2)+k*J*M.T).inv()
    V=eye(2)-U
    W=l*J*O*V
    T=r*J*N.T*U
    C=W.T*D*T
    a,b,c=nonzero(C[1,1]),C[0,1]+C[1,0],C[0,0]
    disc=nonzero(b*b-4*a*c)
    z0=Matrix([h,-h*b/(2*a)])
    z1=Matrix([0,h/(2*a)])
    # The raw line has residual h^2/(4a)*(w^2-disc).
    A0=Matrix.hstack(*A,P*U*z0,R*W*z0).T
    B0=Matrix.hstack(*B,Q*V*z0,S*T*z0)
    A1=zeros(len(A)+2,len(A)).row_join(Matrix.hstack(P*U*z1,R*W*z1)).T
    B1=zeros(len(B)+2,len(B)).row_join(Matrix.hstack(Q*V*z1,S*T*z1))
    result=A0,A1,B0,B1,disc
    if trace:return result,dict(M=M,N=N,O=O,D=D,U=U,V=V,W=W,T=T,a=a,b=b,c=c,h=h)
    return result


def recover(A,B):
    """Inverse coordinates for an exact point or any point of the parameter line."""
    n=A.rows
    left=[A[i,:].T for i in range(n-2)]
    right=[B[:,i] for i in range(n-2)]
    rows=[]
    for i in range(n-2):
        P,Q=frame(n,i,right[:i]),frame(n,i,left[:i])
        M=edge(P,Q,i,i)
        x,y=left[i][i:,:],right[i][i:,:]
        rows.append((list(x)[:-1],list(y)[:-1],nonzero((x.T*M)[-1])))
    P,R,Q,S,M,N,O,D=blocks(left,right)
    x,u=A[-2,-2:].T,A[-1,-2:].T
    y,v=B[-2:,-2],B[-2:,-1]
    def ratio(t,s):
        j=0 if s[0]!=0 else 1
        val=nonzero(cancel(t[j]/nonzero(s[j])))
        if any(cancel(e)!=0 for e in (t-val*s)): raise ValueError("not on the indicated path")
        return val
    k=ratio(y,J*M.T*x)
    l=ratio(u,J*O*y)
    r=ratio(v,J*N.T*x)
    h=nonzero((x+y)[0])
    Z=rows,(k,h,l,r)
    _,p=coefficients(Z,True)
    w=cancel(2*p['a']*(x+y)[1]/h+p['b'])
    return Z,w


def solutions(Z):
    A0,A1,B0,B1,d=coefficients(Z)
    return [(A0+w*A1,B0+w*B1) for w in (sqrt(d),-sqrt(d))]
