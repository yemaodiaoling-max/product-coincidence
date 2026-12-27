"""Two missing row directions and two missing column directions in AB=A o B.
Exact SymPy demonstration. Input uses ZERO-based labels. No uniqueness claim at special data.
"""
import sympy as sp
def complete(A,B,rows,cols):
    n=A.rows
    if n<4 or A.shape!=B.shape or A.shape!=(n,n):raise ValueError('matrix sizes')
    i,k=rows
    j,l=cols
    if i==k or j==l or not set(rows+cols)<=set(range(n)):raise ValueError('labels')
    I=sp.eye(n)
    H=lambda a,b:I-I[:,b]*I[a,:]
    R=[r for r in range(n) if r not in rows]
    C=[c for c in range(n) if c not in cols]
    if any(not any(A[r,:]) for r in R) or any(not any(B[:,c]) for c in C):
        raise ValueError('visible directions must be nonzero')
    if any((A[r,:]*H(r,c)*B[:,c])[0]!=0 for r in R for c in C):
        raise ValueError('visible entries inconsistent')
    def basis(X):
        vec=X.nullspace()
        if len(vec)!=2:raise ValueError('external rank drop')
        return sp.Matrix.hstack(*vec)
    P={r:basis(sp.Matrix.vstack(*[(H(r,c)*B[:,c]).T for c in C])) for r in rows}
    Q={c:basis(sp.Matrix.vstack(*[A[r,:]*H(r,c) for r in R])) for c in cols}
    M=lambda r,c:P[r].T*H(r,c)*Q[c]
    J=sp.Matrix([[0,-1],[1,0]])
    maps=[J*M(i,j).T,J*M(k,j),J*M(k,l).T,J*M(i,l)]
    if not all(h.det() for h in maps):raise ValueError('singular transfer')
    T=maps[3]*maps[2]*maps[1]*maps[0]
    if sp.simplify(T.trace()**2-4*T.det())==0:raise ValueError('repeated eigenline or scalar cycle')
    answers=[]
    for _,_,vectors in T.eigenvects():
        a,b=A.copy(),B.copy()
        z=vectors[0]
        a[i,:]=(P[i]*z).T
        z=maps[0]*z
        b[:,j]=Q[j]*z
        z=maps[1]*z
        a[k,:]=(P[k]*z).T
        z=maps[2]*z
        b[:,l]=Q[l]*z
        for v in rows:
            a[v,:]=(a[v,:]/next(x for x in a[v,:] if x!=0)).applyfunc(sp.simplify)
        for v in cols:
            b[:,v]=(b[:,v]/next(x for x in b[:,v] if x!=0)).applyfunc(sp.simplify)
        assert (a*b-a.multiply_elementwise(b)).applyfunc(sp.simplify)==sp.zeros(n)
        answers.append((a,b))
    assert len(answers)==2
    return T,answers

if __name__=='__main__':
    A=sp.Matrix([[-1,-2,0,2],[0,-2,-1,-1],[0,0,0,0],[0,0,0,0]])
    B=sp.Matrix([[1,-4,0,0],[0,1,0,0],[0,-3,0,0],[0,3,0,0]])
    T,ans=complete(A,B,[2,3],[2,3])
    print("Transfer around the cycle:",T)
    for a,b in ans:
        print("A =",a,"B =",b,sep="\n")
