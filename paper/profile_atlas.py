"""Exact rational examples for the complex strata. All public indices are 1-based."""
from sympy import Matrix, diag, ones, zeros, eye

def _nu(M):
    return Matrix([(-1)**k*M[:,[i for i in range(M.cols) if i!=k]].det() for k in range(M.cols)])

def _weights(n,weights):
    W=ones(n) if weights is None else Matrix(weights)
    if W.shape!=(n,n) or any(W[i,i]!=1 for i in range(n)) or any(not v.is_Rational or not v for v in W):
        raise ValueError("Use rational nonzero weights with diagonal 1.")
    return W

def profile(A,B,deleted=(),weights=None):
    """Return the profile in compressed form. Rational inputs, geometry over C."""
    A,B=Matrix(A),Matrix(B)
    n=A.rows
    N=set(range(n))
    if n<4 or A.shape!=B.shape or A.cols!=n or any(not x.is_Rational for M in (A,B) for x in M):
        raise ValueError("Use two rational square matrices of equal order >= 4.")
    D={(i-1,j-1) for i,j in deleted}
    if any(i not in N or j not in N for i,j in D): raise ValueError("Bad deleted cell.")
    W=_weights(n,weights)
    diff=A*B-W.multiply_elementwise(A.multiply_elementwise(B))
    if any(diff[i,j] for i in N for j in N if (i,j) not in D): raise ValueError("Not a solution.")
    I={i for i in N-{u for u,_ in D} if A[i,:]==zeros(1,n)}
    J={j for j in N-{v for _,v in D} if B[:,j]==zeros(n,1)}
    def K(A,W,j):
        return A-diag(*[W[k,j]*A[k,j] for k in range(n)])
    def mixed(A,B,W,i,J):
        cols=[]
        for j in range(n):
            d=_nu(K(A,W,j)[[k for k in range(n) if k!=i],:]) if j in J else B[:,j]
            H=eye(n)
            H[j,i]-=W[i,j]
            cols.append(H*d)
        return Matrix.hstack(*cols).det()==0
    p,q=len(I),len(J)
    F=set()
    if not p:
        F={j for j in J if K(A,W,j).det()!=0}
        main=not F
    elif not q:
        F={i for i in I if K(B.T,W.T,i).det()!=0}
        main=not F
    elif p==1: main=mixed(A,B,W,min(I),J)
    elif q==1: main=mixed(B.T,A.T,W.T,min(J),I)
    else: main=True
    if main: kind,a,b="M",p,q
    elif F: kind,a,b=("D_X" if q else "D_Y"),0,p+q-len(F)
    else: kind,a,b="B",0,max(p,q)
    ids=lambda S:sorted(i+1 for i in S)
    codim=max(a+b,a*b)
    return dict(kind=kind,I=ids(I),J=ids(J),F=ids(F),count=2**a+2**b-1,
                codimension=codim,dimension=n*n+len(D)-codim,
                model="quadratic projection" if main and min(p,q)<=1 and not D else "rational")

def single_deletion(columns,cell,scales,weights=None):
    """Section 9. Supply n x (n-1) visible columns, one missing cell and n+1 scales."""
    B=Matrix(columns)
    n=B.rows
    i0,j0=(v-1 for v in cell)
    W=_weights(n,weights)
    if n<4 or B.cols!=n-1 or len(scales)!=n+1 or min(i0,j0)<0 or max(i0,j0)>=n:
        raise ValueError("Invalid sizes or cell.")
    if any(not x.is_Rational for x in list(B)+list(Matrix(scales))) or any(not x for x in scales):
        raise ValueError("Rational data and nonzero scales required.")
    B=B.col_insert(j0,zeros(n,1))
    def H(i,j):
        H=eye(n)
        H[j,i]-=W[i,j]
        return H
    A=zeros(n)
    for i in range(n):
        A[i,:]=scales[i]*_nu(Matrix.vstack(*[(H(i,j)*B[:,j]).T for j in range(n) if j!=j0])).T
    B[:,j0]=scales[-1]*_nu(Matrix.vstack(*[A[i,:]*H(i,j0) for i in range(n) if i!=i0]))
    if any(A[i,:]==zeros(1,n) or B[:,i]==zeros(n,1) for i in range(n)):
        raise ValueError("Outside this chart. Change the visible columns.")
    return A,B

if __name__=="__main__":
    print(profile(diag(0,1,1,1),diag(0,0,1,1)))
    print(profile([[0]*4,[1,0,1,0],[0,0,0,1],[0,1,0,0]],
                  [[0,0,-1,-1],[0]*4,[0,0,1,1],[0,0,0,1]]))
