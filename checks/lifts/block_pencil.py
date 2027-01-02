"""Block coordinates for F(A,B)=AB-A o B. SymPy, zero-based indices.

block(data) is rational on an open set and has two distinguished labels (p,q).
full(Z) uses comparisons, is piecewise rational, and takes a single n x n matrix.
pack / unpack invert the comparison chart for a fixed ordered pair and side.
"""
from sympy import Matrix, eye, zeros, diag, cancel, sqrt, re, im, sympify
from .symmetric_pencil import J, F, nonzero


def block(data, giant=False, details=False):
    """Data=(R,L,Y,k,h,l,r) in local order [visible,p,q]. Return A0,A1,B0,B1,Delta.
    giant=True evaluates the single large affine block inverse literally.
    """
    R,L,Y,k,h,l,r=data
    R,L,Y=map(Matrix,(R,L,Y))
    k,h,l,r=map(nonzero,(k,h,l,r))
    m=R.rows
    n=m+2
    if m<2 or R.shape!=(m,m) or L.shape!=(2,m) or Y.shape!=(m,2):
        raise ValueError("expected R(m,m), L(2,m), Y(m,2), m >= 2")
    G=R.col_join(L)
    D=[R-diag(*G[i,:]) for i in range(n)]
    if giant:
        K=diag(*[d.row_join(zeros(m,2)).col_join(L.row_join(eye(2))) for d in D])
        E=Matrix.vstack(*([eye(m).col_join(zeros(2,m))]*n))
        S=zeros(m,n*n)
        for i in range(m): S[i,i*n+m:(i+1)*n]=Y[i,:]
        H=diag(K,*[K.row_join(E).col_join((-S).row_join(-diag(*Y[:,i]))) for i in range(2)])
        Inv=H.inv(method="DM")
        base=n*n
        Z=Inv[:base,:base]*E
        X=S*Z
        P=[Z[i*n+m:(i+1)*n,:].T.col_join(eye(2)) for i in (m,m+1)]
        ends=[base+(i+1)*(base+m) for i in range(2)]
        Q=[(-Inv[j-m:j,j-m:j]*Y).col_join(eye(2)) for j in ends]
    else:
        Z=[-L*d.inv() for d in D]
        X=Matrix.vstack(*[Y[i,:]*Z[i] for i in range(m)])
        P=[Z[i].T.col_join(eye(2)) for i in (m,m+1)]
        Q=[(-(X-diag(*Y[:,j])).inv()*Y).col_join(eye(2)) for j in range(2)]
    def edge(i,j):
        out=P[i].T*Q[j]-eye(2)[:,j]*eye(2)[i,:]
        nonzero(out.det())
        return out
    M,N,O,D=edge(0,0),edge(0,1),edge(1,0),edge(1,1)
    U=(eye(2)+k*J*M.T).inv()
    V=eye(2)-U
    W=l*J*O*V
    T=r*J*N.T*U
    C=W.T*D*T
    a,b,c=nonzero(C[1,1]),C[0,1]+C[1,0],C[0,0]
    delta=nonzero(b*b-4*a*c)
    Az=h*Matrix([[1,0],[-b/(2*a),1/(2*a)]])
    Ap,Aq,Bp,Bq=(P[0]*U*Az,P[1]*W*Az,Q[0]*V*Az,Q[1]*T*Az)
    A0=X.row_join(Y).col_join(Ap[:,0].T).col_join(Aq[:,0].T)
    B0=G.row_join(Bp[:,0]).row_join(Bq[:,0])
    A1=zeros(m,n).col_join(Ap[:,1].T).col_join(Aq[:,1].T)
    B1=zeros(n,m).row_join(Bp[:,1]).row_join(Bq[:,1])
    out=(A0,A1,B0,B1,delta)
    if details:
        return out,dict(X=X,M=M,a=a,b=b,c=c,gamma=h**2/(4*a))
    return out


def dual(data):
    R,L,Y,k,h,l,r=data
    _,t=block(data,details=True)
    return t['X'].T,Y.T,L.T,-1/(k*t['M'].det()),h,r,l


def transpose_out(res):
    A0,A1,B0,B1,d=res
    return B0.T,B1.T,A0.T,A1.T,d


def order(n,p,q):
    if n<4 or len({p,q})!=2 or {p,q}-set(range(n)):
        raise ValueError("two distinct indices required")
    return [i for i in range(n) if i not in (p,q)]+[p,q]


def restore(X,indices):
    inv=[indices.index(i) for i in range(len(indices))]
    return X.extract(inv,inv)


def sign(x):
    """Additive lexicographic order on exact complex numbers."""
    for part in (re(x),im(x)):
        if part.is_positive:return 1
        if part.is_negative:return -1
        if not part.is_zero:raise ValueError("comparison needs explicit ordered values")
    return 0


def sorted_diagonal(Z):
    from functools import cmp_to_key
    return sorted(range(Z.rows),key=cmp_to_key(lambda i,j:sign(Z[i,i]-Z[j,j])))


def unpack(Z):
    Z=Matrix(Z)
    n=Z.rows
    if n<4 or Z.cols!=n:raise ValueError("square input of order >=4 required")
    ids=sorted_diagonal(Z)
    t,p,q=ids[-3:]
    d,e=Z[q,q]-Z[p,p],Z[p,p]-Z[t,t]
    side=sign(Z[p,q]-Z[q,p])
    if 0 in (sign(d),sign(e),side):raise ValueError("ambiguous labels or orientation")
    I=order(n,p,q)
    G=(Z if side>0 else Z.T).extract(I,I)
    f=G[-2,-1]-G[-1,-2]
    h=G[-2,-1]+G[-1,-2]
    j=sum(sign(d-i*e)>0 for i in range(1,8))
    x=nonzero(d-j*e)
    y=nonzero((j+1)*e-d if j<7 else e)
    if any(sign(v)<=0 for v in (x,y,f)):raise ValueError("boundary of sign sectors")
    k,l,r=[(-v if j&(1<<i) else v) for i,v in enumerate((x,y,f))]
    data=G[:-2,:-2],G[-2:,:-2],G[:-2,-2:],k,h,l,r
    return data,p,q,side


def pack(data,p,q,side=1):
    if side not in (-1,1):raise ValueError("side must be plus or minus one")
    R,L,Y,k,h,l,r=data
    R,L,Y=map(Matrix,(R,L,Y))
    k,h,l,r=map(nonzero,(k,h,l,r))
    vals=[k,l,r]
    j=sum(1<<i for i,v in enumerate(vals) if sign(v)<0)
    x,y,f=[v*sign(v) for v in vals]
    d,e=(((j+1)*x+j*y,x+y) if j<7 else (x+7*y,y))
    t=sorted_diagonal(R)[-1]
    u=R[t,t]+e
    H=Matrix([[u,(h+f)/2],[(h-f)/2,u+d]])
    G=R.row_join(Y).col_join(L.row_join(H))
    return restore(G if side>0 else G.T,order(G.rows,p,q))


def full(Z,giant=False,details=False):
    data,p,q,side=unpack(Z)
    out,t=block(data,giant=giant,details=True)
    if side<0:out=transpose_out(out)
    I=order(data[0].rows+2,p,q)
    res=tuple(restore(X,I) for X in out[:4])+(out[4],)
    if details:return res,dict(p=p,q=q,side=side,gamma=t['gamma'])
    return res


def read_chart(A,B,p,q,side=1):
    """Recover the free table and w on the chosen sheet. Input must be a valid point."""
    from .symmetric_pencil import blocks
    I=order(A.rows,p,q)
    X,Y=A.extract(I,I),B.extract(I,I)
    if side<0:X,Y=Y.T,X.T
    m=A.rows-2
    left=[X[i,:].T for i in range(m)]
    right=[Y[:,i] for i in range(m)]
    _,_,_,_,M,N,O,_=blocks(left,right)
    x,u=X[-2,-2:].T,X[-1,-2:].T
    y,v=Y[-2:,-2],Y[-2:,-1]
    def ratio(a,b):
        i=0 if b[0]!=0 else 1
        return nonzero(cancel(a[i]/nonzero(b[i])))
    k,l,r=ratio(y,J*M.T*x),ratio(u,J*O*y),ratio(v,J*N.T*x)
    h=nonzero((x+y)[0])
    data=Y[:m,:m],Y[m:,:m],X[:m,m:],k,h,l,r
    _,info=block(data,details=True)
    w=cancel(2*info['a']*(x+y)[1]/h+info['b'])
    return pack(data,p,q,side),w
