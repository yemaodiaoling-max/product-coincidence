"""Bihomogeneous Macaulay checks in the self-reciprocal class."""
from itertools import combinations, combinations_with_replacement, product


def basis(n):
    # The first n-1 vertices determine the others. The total sum
    # of the edges of this subgraph must vanish.
    W = []
    edges = list(combinations(range(n-1), 2))
    for a,b in edges[1:]:
        X = [[0]*n for _ in range(n)]
        X[a][b] = X[b][a] = 1
        X[0][1] = X[1][0] = -1
        for j in range(n-1):
            X[j][n-1] = X[n-1][j] = -sum(X[j])
        assert not any(map(sum, X))
        W.append(X)
    return W


def system(n):
    W = basis(n)
    r = len(W)
    for i,j in product(range(n-1),repeat=2):
        terms = []
        for a,b in product(range(r),repeat=2):
            X,Y = W[a],W[b]
            v = sum(x*y for x,y in zip(X[i],Y[j]))-X[i][j]*Y[j][i]
            if v:
                terms.append((a,b,v))
        yield terms


def monomials(r, degree):
    result = list(combinations_with_replacement(range(r),degree))
    lookup = {v:k for k,v in enumerate(result)}
    return len(result), [[lookup[tuple(sorted(V+(a,)))] for a in range(r)]
                         for V in combinations_with_replacement(range(r),degree-1)]

def test(n, u, v):
    r = len(basis(n))
    nr, rows = monomials(r,u)
    nc, cols = monomials(r,v)
    N = nr*nc
    # Eight-bit lanes over F7, one per target monomial. Multiplication
    # by a scalar and addition below cannot carry to the next lane.
    U = ((1<<(8*N))-1)//255
    low, high = U*7, U*248

    def reduce(x):
        # Each lane now lies in [0,42].
        x = (x&low)+((x&high)>>3)
        x = (x&low)+((x&high)>>3)
        x = (x&low)+((x&high)>>3)
        return x & ~((((x+U)&(8*U))>>3)*7)

    pivots = {}
    terms = list(system(n))
    for R,C in product(rows,cols):
        for equation in terms:
            value = sum((w%7)<<(8*(R[i]*nc+C[j])) for i,j,w in equation)
            while value:
                k = (value.bit_length()-1)//8
                a = value>>(8*k)
                if k in pivots:
                    value = reduce(value+(7-a)*pivots[k])
                else:
                    pivots[k] = reduce(value*pow(a,-1,7))
                    break
        if len(pivots)==N:
            break
    print("n",n,"degrees",u,v,"rank",len(pivots),"of",N)
    return len(pivots)==N


def boundary():
    from sympy import Matrix, eye, ones, zeros
    I = eye(6)
    a,b,c,d,e,f = (I[:,i] for i in range(6))
    def sym(x,y):
        return x*y.T+y*x.T
    X = sym(a-b,c-d)
    Y = sym(a+b-c-d,e-f)
    H = ones(6)+I
    for A in (X,Y):
        assert A != zeros(6)
        assert A.T*H == A.multiply_elementwise(H)
    assert X*Y == X.multiply_elementwise(Y) == zeros(6)
    print("verified six-label obstruction to smooth incidence")


def high_rank(n):
    from sympy import eye, ones, zeros, Rational, Matrix
    b=n-4
    a, c=b//2,b-b//2
    L=Rational(4,2*a)
    def sign(k,m):
        return Matrix([1]*k+[-1]*m)
    X = zeros(n)
    Y = zeros(n)
    for i,k,m,r in ((0,2,2,1),(4,a,c,L)):
        T=eye(k)-ones(k)/k
        if m>k:
            v=T[:,k-1]/2
            T=T[:,:k-1].row_join(v).row_join(v)
        X[i:i+k,i+k:i+k+m]=T
        X[i+k:i+k+m,i:i+k]=T.T
        S=sign(k,m)
        Y[i:i+k+m,i:i+k+m]=r*(eye(k+m)-S*S.T)
    R=-ones(4,b)/b if a==c else (-L*ones(4,a)/2).row_join(zeros(4,c))
    R+=sign(2,2)*Matrix([c]*a+[-a]*c).T/1000001
    Y[:4,4:]=R
    Y[4:,:4]=R.T
    assert X*Y==X.multiply_elementwise(Y)
    assert all(Y[i,j] for i,j in product(range(n),repeat=2) if i != j)
    assert X.to_DM().rank()==(X*Y).to_DM().rank()==n-4-n%2
    assert Y.to_DM().rank()==n-1
    for A in X,Y:
        H=ones(n)+eye(n)
        assert A.T*H==A.multiply_elementwise(H)
    print("verified high rank witness at", n)


if __name__=="__main__":
    boundary()
    assert test(4,2,1)
    assert test(5,2,2)
    for n in [8,9,10,15,41]:
        high_rank(n)
