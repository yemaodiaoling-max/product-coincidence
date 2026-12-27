"""Exact companion checks for notes 54-81. Python 3.10+, SymPy.
Only tests examples, series and finite counts. The geometric arguments are in the notes.
"""
from collections import Counter
from itertools import permutations, combinations
from math import comb
from sympy import Matrix, eye, diag, symbols, zeros, expand, Rational


def directed():
    I=range(4)
    edges=list(permutations(I,2))
    planes=set()
    n=Counter()
    chains=[set(),set()]
    classes=Counter()
    for mask in range(1<<12):
        E=[e for k,e in enumerate(edges) if (mask>>k)&1]
        if len(E) not in (3,4) or any((v,u) in E for u,v in E):
            continue
        inc=Matrix(4,len(E),lambda i,j:int(i in E[j]))
        if inc.rank()!=3:
            continue
        k=len(E)
        orders=[p for p in permutations(I) if all(p.index(i)<p.index(j) for i,j in E)]
        n[k,len(orders)]+=1
        if len(orders)==1:chains[k-3].add(orders[0])
        if k==3:
            plane=Matrix([list(eye(12).row(edges.index(e))) for e in E])
            deg=[sum(i in e for e in E) for i in I]
            classes['isolated' if 0 in deg else 'chain' if len(orders)==1 else 'other_tree']+=1
        else:
            plane=zeros(4,12)
            for i,j in E:
                col=edges.index((i,j))
                plane[i,col],plane[j,col]=-1,1
        key=tuple(plane.rref()[0][:3,:])
        assert key not in planes
        planes.add(key)
    assert len(planes)==208 and chains[0]==chains[1] and len(chains[1])==24
    assert classes=={'isolated':32,'chain':24,'other_tree':104}
    assert {k:v for (m,k),v in n.items() if m==4}=={0:6,1:24,2:12,4:6}
    actual=len(planes)-n[4,0]
    assert actual==202 and actual-len(chains[0])==178
    print("54-55: supports/planes",sorted(n.items()),classes)
    print("208 candidates, 202 top tangent planes, 178 top germs.")


def fifth():
    # Expand the implicit off-diagonal equations recursively; do not
    # substitute the asymptotic solution for any y entry by hand.
    I=range(4)
    u,v,b=(symbols(s+'0:4') for s in 'uvb')
    X=[zeros(4) for _ in range(6)]
    Y=[zeros(4) for _ in range(6)]
    for i in I:
        X[1][i,(i+1)%4]=u[i]
        X[2][i,(i+2)%4]=u[i]*u[(i+1)%4]/2
        X[3][i,(i+2)%4]=v[i]
        X[3][i,(i-1)%4]=b[i]
    coeff=[]
    for d in range(1,6):
        T=sum((X[k]*Y[d-k] for k in range(1,d)),zeros(4))
        H=sum((X[k].multiply_elementwise(Y[d-k]) for k in range(1,d)),zeros(4))
        Y[d]=H-X[d]-T+diag(*T.diagonal())
        coeff.append(expand(sum((-1)**i*T[i,i] for i in I)))
    assert all(q==0 for q in coeff[:4])
    assert expand(coeff[-1]+sum((-1)**i*u[i-1]**2*b[i] for i in I))==0
    a=symbols('a',nonzero=True)
    val={u[i]:(-1)**i*a for i in I}
    val.update({b[i]:a**4/(8*val[u[i-1]]) for i in I})
    assert expand(coeff[-1].subs(val))==a**5/2
    print("55: alternating coefficient",coeff[-1].subs(val))


def check(A,B):
    assert A*B==A.multiply_elementwise(B)


def examples():
    C=Matrix([[1,1,-1],[1,-1,1],[-1,-1,-1],[1,1,1]])
    A=Matrix([[3,1,3,2],[-1,-1,1,2],[1,-1,3,2],[-3,-1,3,4]])
    check(A,C.row_join(zeros(4,1)))
    assert A.det()==-24
    assert [(C[:3,:]-diag(*C.row(i))).det() for i in range(4)]==[2,2,2,4]
    K=[A-diag(*A.col(j)) for j in range(4)]
    assert [k.rank() for k in K]==[3,3,3,4] and K[3].det()==-8
    A=Matrix([[-1,0,1,0],[1,0,0,0],[-1,1,0,-1],[0,0,0,0]])
    B=Matrix([[1,0,0,0],[1,1,1,0],[0,0,0,0],[0,1,1,0]])
    for X,Y,w in [(A,B,1),(diag(1,1,1,0),Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[2,3,4,0]]),0)]:
        check(X,Y)
        L=(Y-diag(*Y.row(3))).T.nullspace()
        R=(X-diag(*X.col(3))).nullspace()
        assert len(L)==len(R)==1
        test=(L[0].T*diag(1,1,1,0)*R[0])[0]
        assert test==w
    A=Matrix([[4,2,-1,-1],[-1,4,2,-1],[-1,-1,4,2],[2,-1,-1,4]])
    B=Matrix([[-6,-5,-3,-1],[1,6,5,3],[-3,-1,-6,-5],[5,3,1,6]])
    check(A,B)
    assert (A.det(),B.det())==(272,1125)
    print("56,59,66: determinants, compatibility and missing directions verified.")


def degrees():
    for n in range(4,10):
        t=2**n-1
        delta=2*t**n-2**(n*n)
        assert delta+2*sum(comb(n,j)*t**j for j in range(n))==2**(n*n)
        print("n, components, edges, degree, main degree:",n,2*t+1,n*2**n+n*n,2**(n*n),delta)


if __name__=='__main__':
    if not __debug__:raise RuntimeError("Run with Python assertions enabled.")
    directed()
    fifth()
    examples()
    degrees()
    # Integer cases left after the two estimates of notes 79 and 81.
    for m,expected in [(7,6),(8,2)]:
        cases=[]
        for z in range(2,m-2):
            r=m-z
            for u in range(z+1):
                for g in ([0] if u==0 else range(1,min(u,r-1)+1)):
                    B=z*z+u-z*(u-g)-2*m
                    for a in range(r+1):
                        for b in range(1 if u==g else z+1):
                            lo=B+2*a+b+r
                            hi=B+r*r-3*r+4+2*z-(r-2)*a-b
                            if max(lo,hi)>1: continue
                            cases.append((z,r,u,g,a,b,lo,hi))
                            assert (z==2 and a>0) or (u==z and g==1)
                            extra=max(0,(m-a-b-2)*(r-1)-r)
                            if lo+extra<2:
                                assert u==z and lo+max(extra,min(1,(r-a-2)*(z-1)))>=2
        print("m =",m," (z,r,u,g,a,b,lower1,lower2)",cases)
        assert len(cases)==expected
