"""Run with python -m checks.derangements. Python 3 + SymPy. All arithmetic is exact."""
from itertools import combinations, permutations, product
from math import comb, factorial
from random import Random
import sympy as s

CASES = {
    0: [-5,-5,-3, 6,-6,-5, 1,-2,-2, 3,-6,4],
    2: [-5,1,-5, 3,-2,-1, 5,6,1, 4,4,-1],
    4: [3,-5,5, 2,4,-2, 1,6,1, 2,-4,-6],
    6: [5,4,-5, 4,5,6, 5,3,-6, 5,-1,2],
    8: [5,-4,-1, -1,-6,-5, -4,-5,4, -4,5,3],
}

def rook(k, t):
    return sum((-1)**i * comb(t, i) * factorial(k-i) for i in range(t+1))

def make(n, data, I, fixed):
    it = iter(data)
    x = s.symbols("x1:"+str(n+1))
    A = s.Matrix(n,n,lambda i,j: next(it) if i != j else
                 (x[i] if i in I else fixed[i]))
    return A, tuple(x[i] for i in I)

def M(A,j):
    return A - s.diag(*A[:,j])

def det(A):
    return A.det(method="domain-ge").expand()

def check_slice(A,X,J):
    n,k = A.rows,len(X)
    overlap = sum(A[j,j] in X for j in J)
    count = rook(k,overlap) - int(k==n)
    F = [det(M(A,j)) for j in J]
    gb = s.groebner(F,*X,order="lex",domain=s.QQ)
    if count == 0:
        assert list(gb)==[1]
        return
    assert [q.LM().exponents for q in gb.polys] == [
        tuple(int(i==h) for h in range(k)) for i in range(k-1)
    ]+[(0,)*(k-1)+(count,)]
    T=X[-1]
    p=s.Poly(gb[-1],T,domain=s.QQ)
    assert p.is_monic and p.is_sqf
    def red(f):
        return s.Poly(f,T,domain=s.QQ).rem(p)
    roots=[red(x-gb[i]) for i,x in enumerate(X[:-1])]+[red(T)]
    def ev(f):
        out=red(0)
        for powers,coeff in s.Poly(f,*X,domain=s.QQ).terms():
            row=red(coeff)
            for v,h in zip(roots,powers):
                for _ in range(h):
                    row=(row*v).rem(p)
            out+=row
        return out.rem(p)
    assert all(ev(f).is_zero for f in F)
    jac=ev(det(s.Matrix(F).jacobian(X)))
    assert jac.gcd(p).degree()==0
    for i in range(n):
        if i not in J:
            assert ev(det(M(A,i))).gcd(p).degree()==0
    if k!=n:
        return p
    P=A.multiply_elementwise(A.T)
    for i in range(n):
        P[i,i]=0
    assert P.det()!=0
    # All 16 multilinear monomials in four variables.
    weight=(p.diff()*jac.invert(p)).rem(p)
    for powers in product(range(n-2),repeat=n):
        f=s.prod(x**a for x,a in zip(X,powers))
        trace=(weight*ev(f)).rem(p).nth(count-1)
        assert trace==(-1/P.det() if min(powers)==n-3 else 0)
    assert all(v.gcd(p).degree()==0 for v in roots)
    assert ev(det(A)).gcd(p).degree()==0
    B=[]
    for j in J:
        K=M(A,j).adjugate()
        # Choose a kernel generator valid simultaneously at every root.
        for h in range(n):
            b=[ev(v) for v in K.col(h)]
            if all(v.gcd(p).degree()==0 for v in b):
                B.append(b)
                break
        else:
            raise AssertionError("No common nonvanishing adjugate column")
    db=red(0)
    for perm in permutations(range(n)):
        inv=sum(perm[i]>perm[j] for i,j in combinations(range(n),2))
        term=red((-1)**inv)
        for col,row in enumerate(perm):
            term=(term*B[col][row]).rem(p)
        db+=term
    assert db.gcd(p).degree()==0
    # Direct exclusion of all mixed boundary strata.
    for size in range(1,n):
        for U in combinations(range(n),size):
            V=tuple(X[i] for i in U)
            eq=[]
            for j in J:
                L=sorted(set(U)|{j})
                eq.append(det(M(A,j).extract(L,L)))
            assert list(s.groebner(eq,*V,domain=s.QQ))==[1]
    return p

def cycles(p,prime):
    f=s.Poly(p.as_expr(),p.gen,modulus=prime)
    assert f.degree()==8 and f.is_sqf
    return sorted(g.degree() for g,e in f.factor_list()[1])

def main():
    if not __debug__:
        raise RuntimeError("Run Python without -O")
    for k,data in CASES.items():
        I=tuple(range(4))
        A,X=make(4,data,I,None)
        p=check_slice(A,X,I)
        g=p.clear_denoms(convert=True)[1].primitive()[1]
        intervals=g.intervals()
        assert len(intervals)==k and all(e==1 for _,e in intervals)
        print("real =",k,"   coefficients in descending order:",g.all_coeffs())
        if k==6:
            assert cycles(g,23)==[8]
            assert cycles(g,41)==[1,7]
            print("mod 23: [8], mod 41: [1,7]")
    for n,k in [(3,1),(4,2),(6,3),(5,4)]:
        rng=Random(500+n)
        data=rng.sample(range(1,98),n*(n-1))
        fixed=rng.sample(range(101,199),n)
        I=tuple(range(k))
        A,X=make(n,data,I,fixed)
        for t in range(max(0,2*k-n),k+1):
            J=tuple(range(t))+tuple(range(k,2*k-t))
            p=check_slice(A,X,J)
            print("n,k,t =",n,k,t,"  solutions =",0 if p is None else p.degree())
    print("All checks passed.")

if __name__=="__main__":
    main()
