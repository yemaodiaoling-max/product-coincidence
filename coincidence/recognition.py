"""Recognize weighted tables over exact scalars. See docs/core/recognition.md."""
from itertools import product
import sympy as s

def require(ok, why):
    if not ok:
        raise ValueError(why)

def unit(n, i):
    return s.eye(n)[:, i]

def normal(L, i, j):
    n = L.rows
    return s.eye(n)-L[i,j]*unit(n,j)*unit(n,i).T

def recognize(H):
    """Return L, F, G, C with F[i] H[i][j] G[j] = C[i,j] (I - L[i,j] E_ji).

    Use a square array of exact matrices of order n >= 3. Put all
    rank-(n-1) edges on the diagonal first. Vertex bases are recovered
    up to rescaling. ValueError means this normal-form test failed.
    """
    n=len(H)
    N=range(n)
    require(n>=3 and all(len(row)==n for row in H),"need square array n>=3")
    H=[[s.Matrix(z) for z in row] for row in H]
    require(all(z.shape==(n,n) and not z.atoms(s.Float) for row in H for z in row),
            "need exact square matrices")
    require(all(H[i][j].rank()==n-int(i==j) for i in N for j in N),"edge ranks")
    inv={(i,j): H[i][j].inv() for i in N for j in N if i!=j}
    q=[[None]*n for _ in N]
    p=[[None]*n for _ in N]
    for j in N:
        q[j][j]=H[j][j].nullspace()[0]
        for i in N:
            if i!=j:
                p[i][j]=H[i][j]*q[j][j]
    for j,i in product(N,repeat=2):
        if j!=i:
            k=next(t for t in N if t not in (i,j))
            q[j][i]=inv[k,j]*p[k][i]
    for i in N:
        # intersection of two recovered planes
        j,k=[t for t in N if t!=i][:2]
        plane=lambda t:s.Matrix.hstack(p[i][t],H[i][t]*q[t][i])
        U,V=plane(j),plane(k)
        require(U.rank()==V.rank()==2,"plane rank")
        ns=U.row_join(-V).nullspace()
        require(len(ns)==1,"plane intersection")
        p[i][i]=U*ns[0][:2,:]
    P=[s.Matrix.hstack(*row) for row in p]
    Q=[s.Matrix.hstack(*row) for row in q]
    require(all(z.det()!=0 for z in P+Q),"vertex basis")
    Pi=[z.inv() for z in P]
    D=[[Pi[i]*H[i][j]*Q[j] for j in N] for i in N]
    for i,j,k in product(N,repeat=3):
        require(bool(D[i][j][k,k])==(not (i==j==k)),"diagonal support")
    U=s.ones(n,n)
    V=s.ones(n,n)
    for k in range(1,n):
        edges={(i,j):D[i][j][k,k]/D[i][j][0,0] for i,j in product(N,repeat=2)
               if (i,j) not in [(0,0),(k,k)]}
        a,b={0:s.Integer(1)},{}
        for step in range(2*n):
            for (i,j),r in edges.items():
                if i in a: b.setdefault(j,r/a[i])
                if j in b: a.setdefault(i,r/b[j])
        require(len(a)==len(b)==n,"connected ratio graph")
        require(all(a[i]*b[j]==r for (i,j),r in edges.items()),"inconsistent diagonal ratios")
        for i in N: U[i,k],V[i,k]=a[i],b[i]
    left=[s.diag(*U.row(i)).inv()*Pi[i] for i in N]
    right=[Q[j]*s.diag(*V.row(j)).inv() for j in N]
    scales=s.ones(n,n)
    L=s.eye(n)
    for i,j in product(N,repeat=2):
        Z=left[i]*H[i][j]*right[j]
        scales[i,j]=Z[1,1] if i==j==0 else Z[0,0]
        Z=Z/scales[i,j]
        if i!=j:
            L[i,j]=-Z[j,i]
            require(L[i,j]!=0,"zero shear")
        require(Z==normal(L,i,j),"final normal form check")
    return L,left,right,scales

def gauge_equal(L,G):
    n=L.rows
    if any(not x for x in list(L)+list(G)): return False
    d=[L[i,0]/G[i,0] for i in range(n)]
    return all(L[i,j]==G[i,j]*d[i]/d[j] for i,j in product(range(n),repeat=2))
