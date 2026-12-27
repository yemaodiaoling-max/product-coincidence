"""Exact simultaneous-singularity examples. Requires SymPy 1.14."""
import sympy as sp
from math import factorial
import itertools

def certificate(P,modulus=None,weighted=False):
    n=P.rows
    t=sp.symbols("z0:"+str(n))
    def c(i,j): return (2*i+j+1) if weighted else 1
    def lam(i,j): return (1 if not weighted or i==j else i+3*j+1)
    f=[(P-sp.diag(*[lam(i,j)*P[i,j]+c(i,j)*t[i] for i in range(n)])).det().expand() for j in range(n)]
    opts={"modulus":modulus} if modulus else {"domain":sp.QQ}
    G=sp.groebner(f,*t,order="grevlex",**opts)
    assert G.is_zero_dimensional
    H=G.fglm("lex")
    d=factorial(n)
    h=sp.Poly(H[-1],t[-1],**opts)
    assert h.degree()==d and h.gcd(h.diff()).degree()==0
    assert len(H)==n
    for p,i in zip(list(H)[:-1],range(n-1)):
        assert sp.expand(p-t[i]).free_symbols<={t[-1]}
    print('P =',P.tolist(),'weighted:',weighted,'field:',modulus or 'Q')
    print('Shape basis, univariate square-free degree',h.degree())
    if not modulus:
        print('Last variable polynomial:',h.clear_denoms(convert=True)[1].primitive()[1].as_expr())
        print('Real tuples:',len(sp.intervals(h)))

def check_start(n):
    solutions=set()
    for p in itertools.permutations(range(n)):
        zs=tuple(0 if j==i else j+2 for i,j in enumerate(p))
        for j in range(n):
            zeros=[i for i,v in enumerate(zs) if v==(0 if i==j else j+2)]
            assert zeros==[p.index(j)]
        solutions.add(zs)
    assert len(solutions)==factorial(n)
    print('Start system at n =',n,':',len(solutions),'simple permutations')

if __name__=='__main__':
    P=sp.Matrix([[2,3,5],[7,11,13],[17,19,23]])
    certificate(P)
    certificate(P,weighted=True)
    P=sp.Matrix([[2,3,5,7],[11,13,17,19],[23,29,31,37],[41,43,47,53]])
    certificate(P,1009)
    check_start(7)
