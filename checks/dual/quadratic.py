"""Second compression on matched reciprocal blocks, including odd sizes."""
import numpy as np
from doubling import MOD, operator, solve


def check(m,delta):
    b=m//2
    a=m-b
    p=m+delta
    n=m+p
    E=np.eye(p,m,dtype=np.int64)
    O=np.zeros((p,m),dtype=np.int64)
    Q=np.diag([2]*a+[(MOD+1)//2]*b)+1
    P=np.full((p,p),3,dtype=np.int64)
    P[-1,-1]=1
    P[:m,:m]=Q
    R=np.ones((m,p),dtype=np.int64)
    R[:,:m]=Q
    H=np.block([[P,O],[R,Q]])
    T=np.block([[O@O.T,O+1],[O.T,O.T@O]])
    Z=np.block([[E@E.T,E],[O.T,E.T@E]])
    right=[]
    left=[]
    contrasts=[]
    for i in range(a-1):
        for j in range(b-1):
            c=np.zeros((a,b),dtype=np.int64)
            c[i,j]=c[-1,-1]=1
            c[i,-1]=c[-1,j]=-1
            contrasts.append(c.ravel())
            A=np.zeros((m,m),dtype=np.int64)
            A[:a,a:]=c
            A[a:,:a]=2*c.T
            U=np.zeros((n,n),dtype=np.int64)
            V=np.zeros_like(U)
            U[:m,:m]=V[p:,p:]=A
            right += [U,V]
    right=right[::2]+right[1::2]
    left=[A.T for A in right]
    r=len(contrasts)
    gram=np.array(contrasts)@np.array(contrasts).T
    U=np.array(right).reshape(2*r,-1).T
    W=np.array(left).reshape(2*r,-1).T
    L=operator(H)
    K=np.block([[L,W],[U.T,np.zeros((2*r,2*r),dtype=np.int64)]])
    inv=solve(K,np.eye(len(K),dtype=np.int64))
    X0=inv[:,n*n:]@(U.T@U)%MOD
    def step(D,X):
        return -(inv[:,:n*n]@(operator(D)@X[:n*n]%MOD))%MOD
    G=step(T,X0)
    A1=step(Z,X0)
    A2=step(Z,A1)
    assert not np.any(A1[n*n:])
    assert not np.any(((W.T@W)@G[n*n:])[:r,r:]%MOD - 4*gram%MOD)
    assert not np.any(((W.T@W)@A2[n*n:])[r:,:r]%MOD - 4*gram%MOD)
    # At tau=2 certify the full kernels and a unit second compression.
    H2=H+2*T
    D=operator(np.eye(n,dtype=np.int64))
    L2=operator(H2)
    assert np.all(H2%MOD)
    solve(H2,np.eye(n,dtype=np.int64))
    assert not np.any(L2@U[:,:r]%MOD) and not np.any(L2.T@W[:,r:]%MOD)
    K2=np.block([[L2,W[:,r:]],[U[:,:r].T,np.zeros((r,r),dtype=np.int64)]])
    X=solve(K2,np.vstack([-D@U[:,:r],np.zeros((r,r),dtype=np.int64)]))
    assert not np.any(X[n*n:])
    solve(W[:,r:].T@D@X[:n*n],np.eye(r,dtype=np.int64))
    print(f"PASS n={n} corank={r} order={2*r} G=N=-4 Gram at z=1")


if __name__=="__main__":
    for n in range(8,19):
        check(*divmod(n,2))
