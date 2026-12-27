"""Finite checks for the weighted classification and its recognition algorithm."""
from itertools import product, combinations
import random
import sympy as s

from coincidence.recognition import recognize, gauge_equal, normal

def test_recognition():
    rng=random.Random(114)
    def basis(n):
        Z=s.eye(n)
        for _ in range(4*n):
            i,j=rng.sample(range(n),2)
            Z[i,:]=Z[i,:]+rng.choice([-1,1])*Z[j,:]
        return Z
    cases=0
    for n in range(3,8):
        N=range(n)
        for trial in range(3):
            L=s.ones(n,n)
            if trial:
                for i,j in product(N,repeat=2):
                    if i!=j: L[i,j]=rng.choice([-3,-1,1,2,3])
            if trial==2: L[0,1]=s.I
            P,Q=[basis(n) for _ in N],[basis(n) for _ in N]
            H=[[rng.choice([-2,1,3])*P[i]*normal(L,i,j)*Q[j] for j in N] for i in N]
            R,F,G,C=recognize(H)
            assert gauge_equal(R,L)
            for i,j in product(N,repeat=2):
                assert F[i]*H[i][j]*G[j]==C[i,j]*normal(R,i,j)
            cases+=1
    print("weighted arrays recovered, certificate and gauge checked:", cases)
    n=4
    for kind in range(3):
        H=[[normal(s.ones(n,n),i,j) for j in range(n)] for i in range(n)]
        if kind==0: H[0][1]=s.eye(n)
        if kind==1: H[0][1][2,2]=2
        if kind==2: H[0][1][2,3]=2
        try: recognize(H)
        except ValueError as exc: print("negative test rejected:",exc)
        else: raise AssertionError("invalid input accepted")

def test_determinants():
    x,y,z,a,b,c,d,e,f=s.symbols("x y z a b c d e f")
    A=s.Matrix([[x,a,b],[c,y,d],[e,f,z]])
    L=s.Matrix(3,3,lambda i,j:1 if i==j else s.Symbol("l%d%d"%(i,j)))
    u,v,w,h=a*c,b*e,d*f,b*c*f+a*d*e
    F=s.Matrix([h-v*(y-L[1,0]*c)-u*(z-L[2,0]*e),
                h-w*(x-L[0,1]*a)-u*(z-L[2,1]*f),
                h-w*(x-L[0,2]*b)-v*(y-L[1,2]*d)])
    for j in range(3):
        assert s.expand((A-s.diag(*[L[i,j]*A[i,j] for i in range(3)])).det()-F[j])==0
    assert s.expand(F.jacobian([x,y,z]).det()+2*u*v*w)==0
    assert s.expand((F[0]+F[1]-F[2]).subs(a,0)-b*(c*f+L[1,0]*c*e-L[1,2]*d*e-L[0,2]*d*f))==0
    print("3x3 symbolic determinant, rank and boundary identities OK")

def test_count():
    count=0
    for m in range(4,121):
        for h in range(2,m//2+1):
            for z in [h-1,h]:
                k=m-z
                for loss in range(z+1):
                    budget=k*z+z*z-loss*(z-2)+2*k-2
                    gap=m*m-budget-(m*(h-1)+1)
                    assert gap==(m-2)*k-m*(h-1)+1+loss*(z-2)>0
                    count+=1
    for k in range(1,8):
        # Exceptional last-step map, weights -k, remaining weights 1.
        M=-k*s.eye(k)+s.ones(k,k)
        assert M.rank()==k-1
        for r in range(k):
            for subset in combinations(range(k),r):
                assert M[list(subset),:].rank()==r
    print("last-step budgets and deliberately singular cases OK:",count)

def test_cycles():
    for k in range(2,5):
        n=2*k
        for t in [1,2,-1,s.I]:
            L=s.ones(n,n)
            L[0,k]=t
            M=s.eye(n)
            for i in range(k):
                M=normal(L,i,k+(i+1)%k).inv()*normal(L,i,k+i)*M
            Q=M-s.eye(n)
            assert Q*Q==s.zeros(n) and Q.rank()==k-int(t==1)
            if k==2: print("4-cycle weight",t,"Euler",(n-1)**(2*k)+n-Q.rank()-1)

def test_chow():
    for n in [3,4]:
        counts={}
        for bits in product([0,1],repeat=n*n):
            d=[0]*(2*n)
            for t,bit in enumerate(bits):
                i,j=divmod(t,n)
                d[i if bit else n+j]+=1
            if max(d)<n:
                d=tuple(d)
                counts[d]=counts.get(d,0)+1
        assert {2,3}.issubset(set(counts.values()))
        print("full orientation census n =",n,"number of surviving multidegrees",len(counts))

if __name__=="__main__":
    test_determinants()
    test_count()
    test_chow()
    test_cycles()
    test_recognition()
