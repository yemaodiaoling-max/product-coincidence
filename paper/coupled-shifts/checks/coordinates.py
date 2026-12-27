"""Compare Jordan-free coordinate multiplicities to predecessor sets over Q."""
import itertools
import sympy as sp
import sparse

def per(M, J):
    J=sorted(J)
    return sum(sp.prod(M[i,j] for i,j in zip(perm,J)) for perm in itertools.permutations(J))

def check(bits, weighted=False):
    n=3
    it=iter(bits)
    M=sp.Matrix([[1 if i==j else next(it) for j in range(n)] for i in range(n)])
    P=sp.Matrix(n,n,[2,3,5,7,11,13,17,19,23])
    t=sp.symbols('t1:4')
    lam=sp.Matrix(n,n,lambda i,j:1 if i==j or not weighted else 1+i+3*j)
    C=sp.Matrix(n,n,lambda i,j:M[i,j]*(2*i+j+1 if weighted else 1))
    f=[(P-sp.diag(*(lam[i,j]*P[i,j]+C[i,j]*t[i] for i in range(n)))).det().expand() for j in range(n)]
    G=sp.groebner(f,*t,order='grevlex',domain=sp.QQ)
    d,det,X=sparse.quotient(G,t,None,operators=True)
    assert d==per(M,range(n)) and det!=0
    for j,x in enumerate(X):
        A={j}
        for _ in range(n):
            A|={i for i in range(n) if any(M[i,k] for k in A)}
        p=sp.Poly(x.charpoly().as_expr())
        q=p.sqf_part().monic()
        assert q.degree()==per(M,A)
        assert q**per(M,set(range(n))-A)==p.monic()
        # t_i is constant on the fibers of t_j exactly when it is a polynomial in t_j.
        powers=sp.Matrix.hstack(*[(x**k).reshape(d*d,1) for k in range(q.degree())])
        for i in A:
            assert powers.row_join(X[i].reshape(d*d,1)).rank()==q.degree()
    return n

if __name__=='__main__':
    for w in (False,True):
        total=sum(check(bits,w) for bits in itertools.product((0,1),repeat=6))
        print('Weighted:', w, 'masks: 64, coordinate polynomials:',total)
