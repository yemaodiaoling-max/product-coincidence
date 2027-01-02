"""Exact checks for the preprint. Use Python 3.10+ with SymPy, without -O."""
if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def sections():
    """Exact checks for the local note on linear sections. Python 3 + SymPy."""
    from sympy import Matrix, eye, ones, zeros, diag, symbols, simplify, kronecker_product as kron
    from itertools import combinations

    def phi(A, B):
        return A*B - A.multiply_elementwise(B)

    def variables(name, n):
        return Matrix(n, n, symbols(name+"0:"+str(n*n)))

    def lift(C, D):
        """Return V with VD=0 and V o D = CD or None if impossible."""
        k=C.rows
        from sympy import linsolve
        V=variables("v",k)
        sol=linsolve(list(V*D)+list(V.multiply_elementwise(D)-C*D), list(V))
        if not sol:return None
        return Matrix(k,k,next(iter(sol))).subs({x:0 for x in V})

    def check_split(C,D,V):
        k=C.rows
        K=C*D
        assert phi(C,D)==zeros(k) and K!=zeros(k)
        for W in [V,lift(C,D)]:
            assert W is not None
            U=C-W
            assert U*D==W.multiply_elementwise(D)==K
            assert W*D==U.multiply_elementwise(D)==zeros(k)
            n=2
            A,B,X=[variables(x,n) for x in "abx"]
            L=kron(U,A)+kron(W,B)
            R=kron(D,X)
            assert (phi(L,R)-kron(K,A*X-B.multiply_elementwise(X))).applyfunc(simplify)==zeros(k*n)
            assert L.subs(dict(zip(B,A)))==kron(C,A)

    C2=Matrix([[1,1],[0,0]])
    D2=Matrix([[0,1],[0,0]])
    check_split(C2,D2,D2)
    D3=Matrix([[0,1,-1],[-1,0,1],[1,-1,0]])
    C3=eye(3)+ones(3)
    check_split(C3,D3,ones(3))
    assert lift(eye(2),eye(2)) is None
    assert lift(eye(3),eye(3)) is None
    check_split(kron(C2,eye(2)),kron(D2,eye(2)),kron(D2,eye(2)))
    print("PASS symbolic split identities, inverse obstruction and doubling")

    # Check the proof witnesses for all column labels (including the full one).
    for n in range(2,6):
        count=0
        for m in range(n+1):
            for S in combinations(range(n),m):
                X=diag(*(int(i in S) for i in range(n)))
                Q=2*eye(n)-X
                L=kron(eye(3),eye(n))+kron(ones(3),Q)
                R=kron(D3,X)
                assert phi(L,R)==zeros(3*n)
                assert all(any(L.row(i)) for i in range(3*n))
                for j in range(3*n):
                    assert bool(any(R.col(j)))==(j%n in S)
                    assert ((L-diag(*L.col(j))).det(method="domain-ge")==0)==(j%n in S)
                count+=1
        print("PASS labelled witnesses in order",n,"count",count)

    u,v=symbols("u v")
    w=v/(v-1)
    x=u/(u-1)
    P=Matrix([[1,u],[w,1]])
    X=Matrix([[1,x],[v,1]])
    Z=diag(u*v,w*x)
    assert (phi(P,X)-Z).applyfunc(simplify)==zeros(2)
    assert (P*X-(P+Z).multiply_elementwise(X)).applyfunc(simplify)==zeros(2)
    print("PASS rational two-parameter section with restriction uv=0")

    # Full preimage of the old block section with a free lower right block.
    P,Q,X,Y=[variables(a,2) for a in "pqxy"]
    F=P.row_join(Q).col_join(zeros(2,4))
    G=zeros(4,2).row_join(X.col_join(Y))
    assert phi(F,G)==kron(D2,P*X+Q*Y-Q.multiply_elementwise(X))
    print("PASS old block corner and generalized equation")



def paired_realization():
    """Exact examples for the paired realization in Sections 7 and 8."""
    from itertools import product
    from sympy import Matrix, eye, zeros, diag, symbols, factor, kronecker_product, Rational, I, sqrt, simplify
    from sympy.solvers.solveset import linsolve

    def extension(C, D):
        k=C.rows
        V=Matrix(k,k,symbols('v:'+str(k*k)))
        eq=list(V*D)+list(V.multiply_elementwise(D)-C*D)
        return bool(linsolve(eq, list(V)))

    def check_pair(q):
        k=len(q)+2
        e=eye(k)
        C=e.copy()
        C[0,k-1]=C[k-1,0]=1
        C[1:k-1,0]=C[1:k-1,k-1]=Matrix(q)
        D0=e[:,1]*e[:,1].T
        D1=(e[:,0]+e[:,1]-e[:,k-1])*e[:,1].T
        for D,ok in [(D0,False),(D1,True)]:
            assert C*D==C.multiply_elementwise(D)==D0
            assert extension(C,D)==ok
        x=symbols('x')
        N=diag(*C[:,0]).inv()*C
        expr=x*(x-2)
        for a in q:expr*=x-Rational(1,a)
        assert factor(N.charpoly(x).as_expr()-expr)==0
        for j in range(1,k-1):
            v=e[:,0]-e[:,k-1]
            assert C*v==diag(*C[:,j])*v==zeros(k,1)
        if k==3:
            # Direct determinants on a principal input, for words of length one and two.
            A=eye(4)+Matrix.ones(4)
            for m in [1,2]:
                M=A
                for _ in range(m):M=kronecker_product(M,C)
                passed=all((M-diag(*M[:,j])).det(method='domain-ge')==0 for j in range(k**m))
                assert passed==any(2**a==q[0]**(m-a) for a in range(m+1))

    for q in [[1],[2],[3],[4],[5],[2,4],[8,64],[4,8,32]]:
        check_pair(q)
    for z,w in [(-1,(-1+sqrt(3)*I)/2),(I,(-1+sqrt(3)*I)/2)]:
        C=Matrix([[1,0,z-1],[1/w,1,0],[1,0,z-1]])
        D=diag(0,1,0)
        assert C*D==C.multiply_elementwise(D)==D
        x=symbols('x')
        assert simplify((diag(*C[:,0]).inv()*C).charpoly(x).as_expr()-x*(x-z)*(x-w))==0
    print("PASS paired extensions, integer schedules, tensor determinants and coprime complex generators")

    # Coefficient comparisons for both exceptions in Section 3a.
    def unit(n,i,j):
        return eye(n)[:,i]*eye(n)[j,:]
    def phi(A,B):
        return A*B-A.multiply_elementwise(B)
    C=Matrix([[1,0],[1,0]])
    D=Matrix([[1,0],[1,1]])
    assert C*D==C and not extension(C,D)
    for n in [2,3,4]:
        X=Matrix(n,n,symbols('x:'+str(n*n)))
        P=Matrix(n,n,symbols('p:'+str(n*n)))
        t=symbols('t')
        Q=P+t*(Matrix.ones(n)-eye(n))
        A=kronecker_product(P-t*eye(n),C)
        B=kronecker_product(X,D)+t*kronecker_product(eye(n),unit(2,1,1))
        assert (phi(A,B)-kronecker_product(P*X-Q.multiply_elementwise(X),C)).applyfunc(lambda x:x.expand())==zeros(2*n)
    C=Matrix([[0,1,0,0],[0,0,1,0],[0,0,1,0],[0,0,1,0]])
    D=Matrix([[0,1,1,0],[0,1,0,0],[0,0,0,0],[1,0,0,1]])
    assert C*D==unit(4,0,1) and phi(C,D)==zeros(4) and not extension(C,D)
    Y,T,U=unit(4,0,1)-unit(4,0,0),-unit(4,0,2),unit(4,2,2)
    assert Matrix.hstack(*(x.reshape(16,1) for x in [C,T,U])).rank()==3
    for a,b in product(range(2),repeat=2):
        Z=unit(2,a,b)
        R=zeros(8)
        for i,j in [(0,1),(1,0)]:
            R+=kronecker_product(unit(2,i,i),Z[i,i]*(Y+T)-Z[i,j]*C)
            R+=kronecker_product(unit(2,i,j),Z[i,i]*T+Z[i,j]*U)
        for h,l in product(range(2),repeat=2):
            X=unit(2,h,l)
            assert phi(R,kronecker_product(X,D))==-kronecker_product(Z.multiply_elementwise(X),C*D)
    print("PASS single-direction exception and 16 mixed coefficients for order two")



def entry():
    """Exact checks for First entry. Python 3.10+ and SymPy. Run with assertions."""
    from math import isqrt, comb
    from itertools import product
    from fractions import Fraction as F
    from sympy import Matrix, diag, zeros, eye, ones, symbols, expand, factor, Rational as Q, kronecker_product as kron

    z,x,t=symbols("z x t")
    def check(U,V):
        assert (U*V-U.multiply_elementwise(V)).applyfunc(expand)==zeros(U.rows)
    def col(U,j):
        return diag(*U.col(j))
    def permits(U):
        return {i for i in range(U.rows) if (U-col(U,i)).det()==0}
    def regular(U):
        return [factor((U-z*col(U,i)).det()) for i in range(U.rows)]
    def active(U):
        return all(any(w for w in r) for r in U.tolist())

    C=Matrix([[65,36,24],[24,65,36],[36,24,65]])
    D=Matrix([[-13,36,-24],[-24,-13,36],[36,-24,-13]])
    check(C,D)
    assert (C.det(),D.det())==(166625,-3061)
    f=11232*z**2-50700*z+33325
    for j in range(3):
        assert expand((col(C,j).inv()*C).charpoly(z).as_expr()*11232-(z-1)*f)==0
    disc=50700**2-4*11232*33325
    assert isqrt(disc)**2!=disc==60**2*13*17*19*71
    assert all(f.subs(z,c)*v>0 for c,v in [(Q(79,100),1),(Q(81,100),-1),(Q(37,10),-1),(Q(38,10),1)])
    assert Q(33325,11232)>Q(296,100)
    print("PASS exact three-port factor, spectra, discriminant and isolating intervals")
    A=ones(4)+diag((3-x)/2,x,x,x)
    B=Matrix([[0,-2,-2,-2],[0,1-x,1,1],[0,1,1-x,1],[0,1,1,1-x]])
    check(A,B)
    R=Matrix([[1,6/(5-x)],[1,3+x]])
    N=col(A,0).inv()*A
    assert factor((z*eye(4)-N).det()-(z-x)**2*(z*eye(2)-R).det())==0
    assert (N-x*eye(4)).rank()==2
    assert factor((B.T*B).charpoly(z).as_expr()-z*(z-x**2)**2*(z-21+6*x-x**2))==0
    for w in (0,2):
        assert (R.det()-Q(2,5)*R.trace()).subs(x,w)>0
    print("PASS symbolic input and the two complementary roots")
    # Arithmetic in Q(lambda), lambda^2 = u lambda - v.
    u,v=F(50700,11232),F(33325,11232)
    def mul(a,b):
        return a[0]*b[0]-v*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+u*a[1]*b[1]
    def positive(a):
        # a[0] + a[1] lambda = b + c sqrt(discriminant)
        b=a[0]+a[1]*u/2
        c=a[1]/22464
        if c>=0:
            return b>0 or c*c*disc>b*b
        return b>0 and b*b>c*c*disc
    def ge(a,b):
        return a==b or positive((a[0]-b[0],a[1]-b[1]))
    one=(F(1),F(0))
    lam=(F(0),F(1))
    mu=(u,F(-1))
    assert mul(lam,mu)==(v,F(0))
    def powers(a):
        out=[one]
        for j in range(120): out.append(mul(out[-1],a))
        return out
    lp,mp=powers(lam),powers(mu)
    steps=[]
    for d in range(1,121):
        # First a with lambda^a mu^(d-a)>5/3. Exact field comparisons.
        a=next(i for i in range(d+1) if positive((mul(lp[i],mp[d-i])[0]-F(5,3),mul(lp[i],mp[d-i])[1])))
        b=d-a
        xv=mul(lp[b],mp[a])
        xv=tuple(w/(v**d) for w in xv)
        assert mul(xv,mul(lp[a],mp[b]))==one
        assert positive((xv[0]-F(1,8),xv[1])) and positive((F(3,5)-xv[0],-xv[1]))
        assert positive((F(2)-xv[0]-u*xv[1],xv[1]))
        steps.append((a,b))
    print("PASS exact choice of exponents and both embeddings for delays 1 through 120")
    # Check a large lifted equation directly modulo a split prime. This is a
    # regression check only: reduction can create extra resonances.
    def rank_mod(X,p):
        X=[[int(t)%p for t in row] for row in X.tolist()]
        k=0
        for j in range(len(X[0])):
            i=next((i for i in range(k,len(X)) if X[i][j]),None)
            if i is None:continue
            X[k],X[i]=X[i],X[k]
            inv=pow(X[k][j],-1,p)
            w=[(y*inv)%p for y in X[k][j:]]
            for i in range(k+1,len(X)):
                b=X[i][j]
                if b:X[i][j:]=[(y-b*a)%p for y,a in zip(X[i][j:],w)]
            k+=1
        return k

    def findprime():
        from sympy import primerange
        for p in primerange(101,2000):
            if (11232*33325*3061*disc)%p==0:continue
            roots=[z for z in range(p) if (11232*z*z-50700*z+33325)%p==0]
            if len(roots)!=2:continue
            L,M=roots
            if len({pow(L,i,p)*pow(M,j,p)%p for i in range(5) for j in range(5-i)})!=15:continue
            for a,b in steps[:4]:
                w=pow(L,-a,p)*pow(M,-b,p)%p
                if w in (0,1,5): break
                def bad(i,j):
                    y=pow(L,-i,p)*pow(M,-j,p)%p
                    return ((1-y)*(3+w-y)*(5-w)-6)%p==0
                if any(bad(i,j) for i in range(5) for j in range(5-i)):break
            else:return p,L,M
    p,L,M=findprime()
    print("Split prime and roots",p,L,M)
    for d,(a,b) in enumerate(steps[:4],1):
        w=pow(L,-a,p)*pow(M,-b,p)%p
        X=ones(4)+diag((3-w)*pow(2,-1,p)%p,w,w,w)
        dims=[]
        for m in range(5):
            if m:X=kron(X,C).applyfunc(lambda y:y%p)
            k=X.rows-rank_mod(X-col(X,0),p)
            assert k==(2*comb(m,d)*comb(d,a) if m>=d else 0)
            dims.append(k)
        print("First entry",d,"missing column nullities",dims)

    U=Matrix([[0,0,0,1]]*2+[[0,0,1,0]]*2)
    V=Matrix([[t,0,1,1],[1-t,1,0,1],[0,0,0,0],[0,0,0,1]])
    check(U,V)
    assert U*V==U*V.subs(t,0)!=zeros(4)
    assert regular(U)==[0]*4 and regular(V.T)==[-t*z*(z-1)**2,0,0,0]
    for Z in [U,V.subs(t,1).T]:
        assert active(Z)
        for j in range(4):
            # A tensor square has a common kernel in each pencil.
            v0=Z.nullspace()[0]
            w0=col(Z,j).nullspace()[0]
            for i in range(4):
                assert Z*v0==zeros(4,1) and col(Z,j)*w0==zeros(4,1)
                assert kron(Z,Z)*kron(v0,w0)==zeros(16,1)
                assert kron(col(Z,i),col(Z,j))*kron(v0,w0)==zeros(16,1)
    for Y,Z in [
        (Matrix([[0,1,-1],[1,0,-1],[1,-1,0]]),ones(3)+eye(3)),
        (Matrix([[0,0,1],[0,0,1],[1,-1,0]]),Matrix([[1,1,1],[1,1,1],[0,0,1]])),
        (Matrix([[0,1,0],[0,1,0],[1,0,0]]),Matrix([[1,0,0],[0,0,0],[1,1,1]]))]:
        check(Y,Z)
        assert regular(Y)==[0]*3 and all((Y-col(Y,j)).rank()==2 for j in range(3))
        assert any(all(row) for row in Z.tolist())
    print("PASS all three normal forms and the universal family")



def spectra():
    """Exact supplementary checks. Python 3.10+ with SymPy, assertions enabled."""
    from sympy import (Matrix, diag, zeros, eye, ones, symbols, factor,
                       Rational as Q, I, simplify, prod, Poly, gcd)
    from itertools import combinations_with_replacement, product

    def K(A,j):
        return A-diag(*A.col(j))

    def verify(A,B):
        assert all(simplify(v)==0 for v in A*B-A.multiply_elementwise(B))

    z=symbols("z")
    W=5*eye(4)+ones(4,1)*Matrix([[1,2,3,4]])
    polys=[]
    for j in range(4):
        a=j+1
        polynomial=(diag(*W.col(j)).inv()*W).charpoly(z).as_expr()
        quad=Poly(a*(5+a)*z**2-15*(5+a)*z+75,z)
        assert factor(polynomial-(z-Q(5,a))**2*quad.monic().as_expr())==0
        assert polynomial.subs(z,1)!=0 and quad.is_irreducible
        assert all(gcd(polynomial,f)==1 for f in polys)
        polys.append(polynomial)
    print("PASS four disjoint spectra of the rational order-four probes")

    A=ones(4); A[3,:]=zeros(1,4)
    B=Matrix([-1,-1,-1,2])*Matrix([[1,1,1,0]])
    verify(A,B)
    r=K(B.T,3).nullspace()
    c=K(A,3).nullspace()
    assert len(r)==len(c)==1
    assert (r[0].dot(c[0])-r[0][3]*c[0][3])/(r[0][3]*c[0][3])==-Q(3,5)
    print("PASS two-sided obstruction at time zero")

    # The spectral realization lemma, r=5. Remainder block avoids all
    # nonzero rationals by an irreducible quadratic in this instance.
    # Two conjugate pairs of modes are assigned 1/2 and 1/3.
    from sympy import sqrt
    r=5
    for t in [7,13]:
        def entry(i,j):
            m=(i-j)%r
            if not m:return t+Q(1,3)
            return t-Q(1,12)+(1 if m in (1,4) else -1)*sqrt(5)/60
        F=Matrix(r,r,entry)
        assert simplify(F.charpoly(z).as_expr()-(z-r*t)*(z-Q(1,2))**2*(z-Q(1,3))**2)==0
        v=(K(F,0).inv()*ones(r,1)).applyfunc(simplify)
        s=simplify(1/(1+sum(v)))
        A=Matrix([[1]+[s]*r]).col_join(ones(r,1).row_join(F))
        B=zeros(r+1,r+1)
        for j in range(r):
            B[0,j+1]=-1
            for i in range(r):B[i+1,j+1]=v[(i-j)%r]
        verify(A,B)
        assert all(A) and all(B[:,1:]) and A.det()!=0
        block=Poly((z-1)*(z-r*t)-r*s,z)
        assert block.is_irreducible and block.domain.is_QQ
        assert simplify(A.charpoly(z).as_expr()-block.as_expr()*(z-Q(1,2))**2*(z-Q(1,3))**2)==0
    print("PASS Fourier realization of targets 2 and 3 in order six")

    # Validate the finite-word step using addition in Z/6Z.
    def times(S,T):
        return frozenset((x+y)%6 for x,y in product(S,T))

    def monoid(S):
        M=frozenset([0])
        while times(M,S)!=M:M=times(M,S)
        return M

    alphabet=[frozenset([0]+[j+1 for j in range(5) if m>>j&1]) for m in range(32)]
    families=0
    for spec in combinations_with_replacement(alphabet,2):
        Ms=list(map(monoid,spec))
        layer={frozenset([0])}
        for d in range(1,8):
            bad=[V for V in layer if not any(M<=V for M in Ms)]
            if not bad:break
            V=min(bad,key=len)
            layer={times(U,S) for U,S in product(layer,spec)}
            assert all(W-V for W in layer)
        else:raise AssertionError(spec)
        families+=1
    print("PASS finite-word sharpness for",families,"abstract pairs over Z/6Z")

    A=Matrix([[1,I],[I,1]])
    for j in range(2):
        assert (diag(*A.col(j)).inv()*A)**3==(2+2*I)*eye(2)
    print("PASS projective period three without positive limiting density")


if __name__ == "__main__":
    sections()
    paired_realization()
    entry()
    spectra()
