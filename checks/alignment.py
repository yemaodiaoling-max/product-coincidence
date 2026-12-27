"""Exact certificate over Q. Run python -m checks.alignment > results108.json with SymPy 1.14.
No randomness. All constraints are checked algebraically. Decimal beam vectors are for display.
"""
import json
from itertools import product
from sympy import Matrix, symbols, eye, Poly, groebner, QQ, Rational, sqrt
X = symbols("x1:5")
x = X[0]
I = eye(4)
u, v, w = [-1,0,1,-1], [-1,-2,-2,-1], [3,-3,-2,-2]
US = [[[-1,2,-1,1],[-2,1,1,1]], [[1,1,2,-1],[1,-2,1,-1]], [[-2,0,2,1],[1,1,-2,0]]]
VS = [[[-2,-2,1],[2,1,-2],[-2,0,-1],[-2,1,2]],
      [[-1,2,-1],[2,-2,2],[-2,1,-1],[-1,2,1]],
      [[2,1,0],[2,0,1],[-1,-1,2],[-2,2,0]],
      [[0,1,2],[2,-1,0],[-1,0,2],[0,2,-2]]]
def channel(i,j):
    return I if i==j else I-I[:,j]*I[i,:]
def interval(f,lo,hi):
    # Rational interval enclosure by Horner's rule
    a=b=0
    for c in f.all_coeffs():
        ls = [a*lo,a*hi,b*lo,b*hi]
        a,b = min(ls)+c,max(ls)+c
    return a,b
def one(s,t,count):
    U=[Matrix([u,[s*i+t*j for i,j in zip(v,w)]])]+list(map(Matrix,US))
    V=list(map(Matrix,VS))
    assert all(h.rank()==2 for h in U) and all(h.rank()==3 for h in V)
    A=[Matrix([[1,z]])*h for z,h in zip(X,U)]
    L=[Matrix.vstack(*(A[i]*channel(i,j)*V[j] for i in range(4) if i!=j)) for j in range(4)]
    F=[l.det().expand() for l in L]
    # Saturation at infinity via 15 disjoint charts. Each F_j is multilinear, independent of x_j.
    for mask in range(1,16):
        f=F[:]
        free=[]
        for i,z in enumerate(X):
            if mask>>i&1:
                f=[g if j==i else g.coeff(z,1) for j,g in enumerate(f)]
            else:free.append(z)
        if free:assert list(groebner(f,*free,domain=QQ,order="grevlex"))==[1]
        else:assert any(g!=0 for g in f)
    G=groebner(F,*X[::-1],order="grevlex",domain=QQ).fglm("lex")
    assert len(G)==4
    p=Poly(G[-1],x,domain=QQ).clear_denoms(convert=True)[1].primitive()[1]
    assert p.degree()==9 and p.is_sqf and p.is_irreducible
    assert p.count_roots()==count
    factors={}
    if (s,t)==(2,-1):
        for q,pattern in [(5,[1,8]),(53,[9])]:
            pm=p.set_modulus(q)
            assert pm.degree()==9 and pm.is_sqf
            ff=pm.factor_list()[1]
            assert sorted(z.degree() for z,k in ff)==pattern
            factors[str(q)]=[[int(c) for c in z.all_coeffs()] for z,k in ff]
    subst={X[i]:(X[i]-G[3-i]).expand() for i in range(1,4)}
    assert all(f.free_symbols<={x} and f.as_poly(x).degree()<9 for f in subst.values())
    mod=p.set_domain(QQ)
    def red(f):return Poly(f,x,domain=QQ).rem(mod).as_expr()
    def form(f):return Poly(red(f),x,domain=QQ)
    a=[a.subs(subst) for a in A]
    b=[]
    for j in range(4):
        l=L[j].subs(subst)
        vec=l[0,:].cross(l[1,:]).T.applyfunc(red)
        assert any(vec)
        b.append((V[j]*vec).applyfunc(red))
    gains=[]
    for i in range(4):
        for j in range(4):
            val=red((a[i]*channel(i,j)*b[j])[0])
            if i!=j:assert val==0
            else:
                assert val!=0
                gains.append((form(val**2),form(a[i].dot(a[i])*b[j].dot(b[j]))))
    # Also certify that every endpoint distinguishes all nine solutions.
    for vec in a+b:
        base=next(y for y in vec if y!=0)
        inv=form(base).invert(mod)
        r=next(h for h in ((form(y)*inv).rem(mod) for y in vec) if h.degree()>0)
        powers=[form(1)]
        for _ in range(8): powers.append((powers[-1]*r).rem(mod))
        assert Matrix([[h.nth(k) for k in range(9)] for h in powers]).rank()==9
    records=[]
    for (lo,hi),mult in p.intervals(eps=Rational(1,10**100)):
        assert mult==1
        vals=[]
        for num,den in gains:
            n0,n1=interval(num,lo,hi)
            d0,d1=interval(den,lo,hi)
            assert d0>0 and n0>0
            vals.append((n0/d1,n1/d0))
        lower,upper=map(min,zip(*vals))
        assert upper-lower<Rational(1,10**18)
        z=(lo+hi)/2
        def norm(vec):
            vec=[f.subs(x,z).evalf(40) for f in vec]
            scale=sqrt(sum(f*f for f in vec))
            return [float((f/scale).evalf(19)) for f in vec]
        records.append(dict(x=float(z),g2=float(lower),gain2=[float(r[0]) for r in vals],
                            rx=[norm(h) for h in a],tx=[norm(h) for h in b],bounds=(lower,upper)))
    assert len(records)==count
    records.sort(key=lambda row:-row['bounds'][0])
    for i in range(1,count):assert records[i-1]['bounds'][0]>records[i]['bounds'][1]
    for rec in records:
        low,high=rec.pop('bounds')
        scale=10**15
        rec['enclosure_1e-15']=[int(low*scale),int(high*scale)+1]
    return dict(parameter=[s,t],real=count,eliminant=[int(z) for z in p.all_coeffs()],
                monic_modular_factors=factors,solutions=records)
if __name__=='__main__':
    assert Matrix([u,v,w]).rank()==3
    runs=[one(*args) for args in [(1,0,1),(3,-1,3),(0,1,5),(2,-1,7),(1,-1,9)]]
    print(json.dumps(dict(u=u,v=v,w=w,U234=US,V1234=VS,runs=runs),indent=2))
