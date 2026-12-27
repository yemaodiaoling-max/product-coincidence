"""Exact audit. Run python -m checks.four_real. Requires only Python and SymPy.
No Groebner bases, numeric solvers, or modular factorization routines."""
from itertools import permutations, combinations
import sympy as s

x,y,z,t=s.symbols("x y z t")
samples = {
0: [[0,-5,-5,-3],[6,0,-6,-5],[1,-2,0,-2],[3,-6,4,0]],
2: [[0,-5,1,-5],[3,0,-2,-1],[5,6,0,1],[4,4,-1,0]],
4: [[0,3,-5,5],[2,0,4,-2],[1,6,0,1],[2,-4,-6,0]],
6: [[0,5,4,-5],[4,0,5,6],[5,3,0,-6],[5,-1,2,0]],
8: [[0,5,-4,-1],[-1,0,-6,-5],[-4,-5,0,4],[-4,5,3,0]]
}

def sign(p):
    return (-1)**sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))

def determinant(M):
    return s.expand(sum(sign(p)*s.prod(M[i][j] for i,j in enumerate(p))
                        for p in permutations(range(len(M)))))

def make(c):
    a=s.Matrix(c)+s.diag(x,y,z,t)
    return a, [a-s.diag(*a.col(i)) for i in range(4)]

def verify_infinity(c):
    P=s.Matrix(4,4,lambda i,j:c[i][j]*c[j][i])
    assert P.det()!=0 and all(P[i,j] for i,j in combinations(range(4),2))
    a,M=make(c)
    out=[]
    for i in range(4):
        U=[j for j in range(4) if j!=i]
        eqs=[determinant(M[j].extract(U,U).tolist()) for j in U]
        V=[a[j,j] for j in U]
        L,b=s.linear_eq_to_matrix(eqs,V)
        assert L.det()!=0
        val=determinant(M[i].tolist()).subs(dict(zip(V,L.inv()*b)))
        assert val!=0
        out.append(val)
    return P.det(),out

def sturm(p):
    seq=[p,p.diff()]
    while seq[-1].degree()>0:
        q=-seq[-2].rem(seq[-1])
        assert not q.is_zero
        seq.append(q)
    def var(direction):
        v=[s.sign(q.LC())*direction**q.degree() for q in seq]
        return sum(i!=j for i,j in zip(v,v[1:]))
    return var(-1),var(1)

def frobenius(p,prime):
    f=s.Poly(p.as_expr(),t,modulus=prime)
    assert f.degree()==8 and f.gcd(f.diff()).degree()==0
    T=s.Poly(t,t,modulus=prime)
    v=T
    degrees=[]
    for _ in range(8):
        base=v
        v=T.one
        e=prime
        while e:
            if e%2:
                v=(v*base).rem(f)
            base=(base*base).rem(f)
            e//=2
        degrees.append((v-T).gcd(f).degree())
    return degrees

def audit(k,c):
    d,vals=verify_infinity(c)
    A,M=make(c)
    f,g,h,l=F=[determinant(m.tolist()) for m in M]
    a,b=g.coeff(x),-g.subs(x,0)
    u,v=f.coeff(y),-f.subs(y,0)
    assert g==s.expand(a*x-b) and f==s.expand(u*y-v)
    H,K=[s.cancel(a*u*w.subs({x:b/a,y:v/u})).expand() for w in (h,l)]
    S=s.subresultants(K,H,z)
    assert [s.degree(w,z) for w in S]==[3,2,1,0]
    rhs=s.resultant(a,b,z)*s.resultant(u,v,z)
    rational=s.cancel(S[-1]/rhs)
    p=s.Poly(rational,t,domain=s.QQ).clear_denoms(convert=True)[1].primitive()[1]
    if p.LC()<0:
        p=-p
    assert p.degree()==8 and p.is_sqf and s.degree(rhs,t)==4
    lo,hi=sturm(p.set_domain(s.QQ))
    assert lo-hi==k
    if k==6:
        assert frobenius(p,23)==[0,0,0,0,0,0,0,8]
        assert frobenius(p,41)==[1,1,1,1,1,1,8,1]
        print("mod 23,41 OK. g =",p.all_coeffs())
    # Construct eight distinct roots. The projective bound excludes extra solutions.
    p=p.set_domain(s.QQ)
    def red(w):
        return s.Poly(w,t,domain=s.QQ).rem(p)
    def div(num,den):
        return (num*den.invert(p)).rem(p)
    Z=div(red(-S[-2].subs(z,0)),red(S[-2].coeff(z)))
    def at_Z(w):
        return (red(w.coeff(z))*Z+red(w.subs(z,0))).rem(p)
    X,Y=div(at_Z(b),at_Z(a)),div(at_Z(v),at_Z(u))
    root=(X,Y,Z,red(t))
    def ev(w):
        total=red(0)
        for degrees,coeff in s.Poly(w,x,y,z,t).terms():
            val=red(coeff)
            for i,e in enumerate(degrees):
                for _ in range(e):
                    val=(val*root[i]).rem(p)
            total+=val
        return total.rem(p)
    def unit(w):
        return w.gcd(p).degree()==0
    assert all(ev(w).is_zero for w in F)
    assert unit(ev(determinant(s.Matrix(F).jacobian([x,y,z,t]).tolist())))
    assert all(unit(ev(w)) for w in A) and unit(ev(determinant(A.tolist())))
    # Reconstruct column j normalized at entry j. Use Cramer's rule on the other rows.
    B=[]
    for j,m in enumerate(M):
        U=[i for i in range(4) if i!=j]
        sub=m.extract(U,U)
        den=ev(determinant(sub.tolist()))
        assert unit(den)
        col=[red(1) for _ in range(4)]
        for pos,i in enumerate(U):
            mat=sub.copy()
            mat[:,pos]=-m.extract(U,[j])
            col[i]=div(ev(determinant(mat.tolist())),den)
        assert all(unit(w) for w in col)
        for i in range(4):
            assert sum((ev(m[i,r])*col[r] for r in range(4)),red(0)).rem(p).is_zero
        B.append(col)
    db=sum((sign(perm)*s.prod(B[i][perm[i]] for i in range(4))
             for perm in permutations(range(4))),red(0)).rem(p)
    assert unit(db)
    print(f"real={k}  variations={lo},{hi}  detP={d}  F_i(y^i)={vals}")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O")
    for k,c in samples.items():
        audit(k,c)
    print("All five exact certificates passed.")
