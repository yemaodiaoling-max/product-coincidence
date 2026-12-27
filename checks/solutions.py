"""配套 35—39。运行 python -m checks.solutions。精确检查样本，不以样本代替证明。"""
from itertools import product, combinations
from sympy import (Matrix as M, eye, zeros, ones, diag, symbols, prod, expand,
                   discriminant, Rational as Q, cancel, factor, sqrt, EmptySet)
from coincidence.core import kernels, residual, off, operator, mixed, recover, diagonals


def monodromy():
    x, y, t = symbols('x y t')
    a = M([[x,1,1],[1,4-x,1],[1,1,4-x]])
    assert all(expand(operator(a,j).det()) == 0 for j in (1,2))
    r, q = M([[1,2,3]]), M([1,2,t])
    s = diag(*r)*q
    g = diag(*s)*(ones(3)-eye(3)).inv()*s
    G = expand((r*a.adjugate()*q)[0])
    h = expand(sum(g[i]*prod(y-r[k] for k in range(3) if k != i) for i in range(3)))
    assert discriminant(G,x) == 73*t**2+102*t+33
    assert expand(discriminant(h,y)-Q(9,4)*(t-1)*(3*t-1)*(3*t**2-20*t+49)) == 0
    D = [1,0]
    for n in range(2,20):
        D.append((n-1)*(D[n-1]+D[n-2]))
        if n >= 4:
            N = n-1
            assert N*(D[N]+D[N-1]-1)+N-1 == D[n]-1

    # 36 §4.2 用实际行列式代入到二阶验证两个非零偏导
    C = M([[0,1,2],[3,0,1],[1,4,0]])
    P = C.multiply_elementwise(C.T)
    V = P.inv()
    s = P*M([0,1,2])
    q = diag(*r).inv()*s
    v = V[:,0]
    assert (V*s)[0] == 0
    def f(u):
        A = C + diag(*(1/z for z in u))
        return M([cancel(operator(A,i).det()*prod(u[k] for k in range(3) if k != i))
                  for i in range(3)])
    b = V*f(-t*v).applyfunc(lambda z:z.coeff(t,2))
    u = -t*v + b*t*t
    assert all(expand(e).coeff(t,2)==0 for e in f(u))
    U = diag(*u)
    Ghat = -(r*(eye(3)+U*C).adjugate()*U*q)[0]
    beta = expand(Ghat).coeff(t,2)
    gamma = sum(s[i]*(V*s)[i]/(r[0]-r[i]) for i in (1,2))/s[0]
    assert (beta,gamma)==(Q(44,9),Q(-12,7))
    print("36: discriminants, degree counts and local partial derivatives OK", beta, gamma)


def field_counts(q):
    # 仅用于 q 为素数。用三阶行列式与所有二阶子式独立计算秩。
    def deficiency(b):
        A,B,C,D,E,F,G,H,I=b
        if (A*(E*I-F*H)-B*(D*I-F*G)+C*(D*H-E*G)) % q:
            return 0
        for i,j in ((0,3),(0,6),(3,6)):
            for k,l in ((0,1),(0,2),(1,2)):
                if (b[i+k]*b[j+l]-b[i+l]*b[j+k]) % q:
                    return 1
        return 2 if any(b) else 3
    counts = [0]*9
    for a in product(range(q),repeat=9):
        dims = []
        for j in range(3):
            b = list(a)
            for i in range(3):
                b[4*i] = (b[4*i]-a[3*i+j]) % q
            dims.append(deficiency(b))
        d,e,f = dims
        row = (d>=1,min(d,e)>=1,min(d,e,f)>=1,d>=2,d>=2 and e>=1,
               d>=2 and min(e,f)>=1,min(d,e)>=2,min(d,e,f)>=2,q**sum(dims))
        counts = [a+b for a,b in zip(counts,row)]
    return counts


def counts():
    q = symbols('q')
    l = q-1
    P = (21*q**9+42*q**8-276*q**7+496*q**6-519*q**5+372*q**4
         -179*q**3+48*q**2-3*q-1)
    H = q**3*((2*l+1)**3-2*l**3)
    N1 = q**8+l*(2*l+1)**2*q**4-2*l**3*q**4
    N12 = (q*(l**6+3*l**4*(2*l+1))+
           q**2*l**2*(q**2+l+2*((2*l+1)**2-2*l**2))+H)
    U = q+q**3*(q**2-1)+q*(q+1)*(q**3-1)
    U2 = U-l**5-q*l**4
    U23 = U-l**5-l**3*(q**2-2)
    V = 1+3*(q**3-1)+l**3+2*(q+3)*l**2
    V3 = 1+3*(q**3-1)+6*l**2
    for p in [2,3]:
        K = l**6 if p==3 else q*(l**6-l**3*(l-1)**3)
        N123 = K+3*q*l**3*(4*l-1)+3*q**2*l**2*(q**2+l)+H
        total = (q**9+3*l*N1+3*l**2*N12+l**3*N123+
                 3*q*l*(U+2*l*U2+l**2*U23)+3*(q*l)**2*q*V+(q*l)**3*V3+
                 q**9-q**6+3*l*(q**7-q**6))
        assert expand(total-P-l**3*(K-l**6))==0
        v = [int(k.subs(q,p)) for k in (N1,N12,N123,U,U2,U23,V,V3,total)]
        assert field_counts(p)==v
        print("37: q =",p, "eight strata and total",v)


def reconstruction():
    A = M([[4,2,-1,-1],[-1,4,2,-1],[-1,-1,4,2],[2,-1,-1,4]])
    B = M.hstack(*(v[0] for v in kernels(A)))
    assert residual(A,B)==zeros(4)
    assert list(diagonals(A,B))==[(*A.diagonal(),*B.diagonal())]
    for size in (1,2):
        for subset in combinations(range(4),size):
            data = {j:[(j+1)*B[i,j] for i in range(4) if i!=j] for j in subset}
            a,b = recover(off(A),data)
            assert a==A and residual(a,b)==zeros(4)
    assert diagonals(ones(3),ones(3))==EmptySet
    assert len(next(iter(diagonals(zeros(3),zeros(3)))))==6
    # 附录的四阶相容矩阵和两条消元多项式
    X = M([[0,1,2,3],[2,0,1,3],[2,3,0,1],[3,1,2,0]])
    w = M(symbols("u:4")+symbols("c:1"))
    Z = X*diag(*w[:4])*X
    def h(i,j):
        return w[i]*X[i,j]-Z[i,j]/X[i,j]
    m = M([Z[0,0], Z[1,1], *(h(i,0)-h(i,1)-w[4] for i in (2,3))]).jacobian(w)
    u = M([-30,-25,26,-6,36])
    assert m.rank()==4 and m*u==zeros(4,1)
    t = symbols('t')
    dt = [((h(0,1)-t+w[4])/w[0]).subs(dict(zip(w,u)))]
    dt.extend(((h(i,0)-t)/w[i]).subs(dict(zip(w,u))) for i in range(1,4))
    z = X+diag(*dt)
    assert expand(1500*operator(z,2).det()+69*t**2-826*t+2832)==0
    assert expand(19500*operator(z,3).det()-293*t**2+27512*t-469644)==0
    for p,q in [(2,2),(2,3),(3,4)]:
        a,b = sqrt(q*(q-1)),-sqrt(p*(p-1))
        s = p*a+q*b
        r = sqrt(s*s+(p-1)*(q-1))
        P = M.vstack(M.hstack(a*ones(p),(s+r)*ones(p,q)),
                     M.hstack((s-r)*ones(q,p),b*ones(q)))
        T = diag(r*eye(p),zeros(q))+t*eye(p+q)
        assert residual(P+T,P-T)==zeros(p+q)
    print("38: four single columns, six pairs, diagonal systems and exceptional lines OK")
    return A,B


def two_by_two(A,B):
    R = M([[1,2,1]])
    for t,count in [(-14,2),(-1,0),(2,2)]:
        S = M([2,-1,t])
        sol = mixed(R,S,real=True)
        assert sol['discriminant']==Q(t**2+14*t+1,4)
        assert len(sol['solutions'])==count
        for a,b in sol['solutions']:
            assert residual(a,b)==zeros(3)
            assert a.det()!=0 and b.det()!=0 and all(a) and all(b)
        # 升阶而不改变配对
        for n in (3,4,5):
            rr = M([list(range(1,n+1))])
            tail = M([[-(rr*S[:,i])[0]/(11-rr[i+2]) for i in range(n-2)]])
            S = M.vstack(S,tail).row_join(eye(n+1)[:,n])
            R = M.vstack(R,rr).row_join(11*eye(n-1)[:,n-2])
            grown = mixed(R,S,real=True)
            assert len(grown['solutions'])==count
        R = M([[1,2,1]])
    k = [1,3]
    out = mixed(A[k,:],B[:,k],missing=(0,2))
    assert len(out['solutions'])==2
    try:
        mixed(A[2:,:],B[:,2:])
    except ValueError as e:
        assert '奇异' in str(e)
    else:
        raise AssertionError("singular test must be reported")
    print("39: real cases, complex pair, dimension lift and singular guard OK")
    assert len(mixed([[1,2,1]],[2,-1,-1])['solutions'])==2


if __name__=="__main__":
    monodromy()
    counts()
    two_by_two(*reconstruction())
    print("All exact checks passed.")
