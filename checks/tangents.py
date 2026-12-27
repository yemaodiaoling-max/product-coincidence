"""Exact finite checks for project notes 40-54. Run with Python 3.10+ and SymPy.
These checks neither prove the analytic claims nor certify literature priority.
"""
if not __debug__:
    raise RuntimeError("Run without -O: the checks use assert.")
import sympy as s
from itertools import product, combinations
from sympy import Matrix as M, zeros, eye, diag, ones, expand, simplify
def F(A,B):
 return (A*B-A.multiply_elementwise(B)).applyfunc(s.cancel)
def E(n,i,j):
 return eye(n)[:,i]*eye(n)[j,:]
def off(A):return A-diag(*A.diagonal())
t=s.symbols("t")
for n in range(2,7):
 I=eye(n); X=E(n,0,1); Z=X+X.T
 assert F(I+t*X,I-t*X/(1-t))==zeros(n)
 assert F(I+t*X,I-t*X)==t*t*X
 assert F(I+t*Z,I-t*Z)==t*t*(Z-Z*Z)
 assert (Z-Z*Z).rank()==1
for n in [2,3,4]:
 vals=list(product(range(n),repeat=2))
 rows=[]
 for i,k in vals:
  blocked=0
  for p,(l,j) in enumerate(vals):
   clash=(int(k==l)-int(i==l and k==j))!=0
   if n<=3: assert clash==(F(E(n,i,k),E(n,l,j))!=zeros(n))
   if clash:blocked|=1<<p
  rows.append(blocked)
 N=n*n; best=0
 for mask in range(1,1<<N):
  forbidden=0
  for v in range(N):
   if mask>>v&1:forbidden|=rows[v]
  if forbidden.bit_count()!=N: best=max(best,mask.bit_count()+N-forbidden.bit_count())
 assert best==N-n+2
 print("Maximum free entries",n,best)
P=M([[0,1,0],[0,0,1],[1,0,0]])
A=eye(3)+2*t*(P+t*P**2)/((1+t)*(1+t*t))
assert F(A,A.subs(t,-t))==zeros(3)
a,b,c,d,e,f=s.symbols("a b c d e f")
L=M([[1,a,b],[c,1,d],[e,f,1]])
H=M([[1-e,0,1-c],[1-f,1-a,0],[0,1-b,1-d]])
assert (M([(L-diag(*L[:,i])).det() for i in range(3)])+H*M([a*c,d*f,b*e])-(a*d*e+b*c*f)*ones(3,1)).applyfunc(expand)==zeros(3,1)
Z=M([[0,1,0,-1],[1,0,1,0],[0,-1,0,1],[1,0,1,0]])
T=(Z**3-Z*Z.multiply_elementwise(Z)).diagonal().T
assert T==M([0,-2,0,-2]) and list((Z*Z).diagonal())==[0]*4
e1,e2,e3,e4=[eye(4)[:,i] for i in range(4)]
U=M.hstack(-e1-e3,-e1-e2,e2+e3,-e3-e4)
assert U.det()==-2 and U*M([2,-2,0,-2])+T==zeros(4,1)
for sign in (1,-1):
 R=sign*Z+t*(E(4,0,2)+sign*2*E(4,2,0))-t**2*2*(E(4,0,1)+E(4,2,3))
 X=t**2*R
 Y=-X+off(X*X)-X.multiply_elementwise(X)
 assert all(expand(h).coeff(t,6)==0 for h in (X*Y).diagonal())
for n in range(4,12):
 C=M(n,n,lambda i,j:int((i-j)%n in (1,n-1)))
 P=(n-1)*C-2*(ones(n)-eye(n))
 assert P.rank()==n-1 and P*ones(n,1)==zeros(n,1)
 Z=M(n,n,lambda i,j: 2 if i<j else P[i,j]/2)
 assert (Z**3-Z*Z.multiply_elementwise(Z)).trace()!=0
print("40-43: direct solutions, rank-one defects, three-cycle, 4x4 obstruction, projection examples OK")
def q(A):
    return (A*A).diagonal().T

def cubic(A):
    return (A**3-A*A.multiply_elementwise(A)).diagonal().T

def dq(A):
    n = A.rows
    return M.hstack(*[A[j,i]*(eye(n)[:,i]+eye(n)[:,j])
                      for i in range(n) for j in range(n) if i != j])

def corank(A,B):
    # Flatten C by rows and solve both adjoint equations from the original map.
    n=A.rows
    rows=[]
    for i,j in product(range(n), repeat=2):
        x, y = [0]*(n*n), [0]*(n*n)
        for k in range(n):
            x[k*n+j] += A[k,i]
            y[i*n+k] += B[j,k]
        x[i*n+j] -= A[i,j]
        y[i*n+j] -= B[i,j]
        rows.extend([x,y])
    return n*n-M(rows).rank()

def norm2(A):
    return sum(x*x for x in A)  # all test matrices are real

# 41: the exact change of variables in order three, all orientations.
u=s.symbols("u0:3")
v=s.symbols("v0:3")
g=s.symbols("g0:3")
l=s.symbols("l")
h=s.prod(u)+s.prod(v)
p=[u[i]*v[i] for i in range(3)]
res=[p[i]-g[i]*h for i in range(3)]
for i in range(3):
    j,k = (i+1)%3,(i+2)%3
    left=(l*u[i]-g[i]*v[j]*v[k])*(l*v[i]-g[i]*u[j]*u[k])
    right=l*l*res[i]+g[i]**2*(p[k]*res[j]+g[j]*h*res[k])
    assert expand(left-right-g[i]*h*(l*l-l+s.prod(g)*h))==0

Z4=M([[0,1,0,-1],[1,0,1,0],[0,-1,0,1],[1,0,1,0]])
alt=M([1,-1,1,-1])
assert alt.dot(cubic(Z4))==4 and (alt.T*dq(Z4)).is_zero_matrix
for sign in (-1,1):
    V=s.sqrt(2)*(E(4,0,2)+sign*E(4,2,0))
    assert alt.dot(q(V))==4*sign and norm2(V)*2==8
# 45: a prescribed second coefficient may fail at order four.
X=t*E(3,0,1)+t*t*(E(3,0,2)+E(3,2,0))
Y=-X+off(X*X)-X.multiply_elementwise(X)
assert expand((X*Y)[2,2]).coeff(t,4)==-1

# 46: count supports, including isolated vertices, with an integer graph traversal.
def bipartite_components(n,edges):
    adj=[[] for i in range(n)]
    for i,j in edges:
        adj[i].append(j)
        adj[j].append(i)
    colors=[0]*n
    count=0
    for start in range(n):
        if colors[start]: continue
        colors[start]=1
        stack=[start]
        ok=True
        while stack:
            i=stack.pop()
            for j in adj[i]:
                if not colors[j]:
                    colors[j]=-colors[i]
                    stack.append(j)
                elif colors[j]==colors[i]:
                    ok=False
        count+=int(ok)
    return count

for n in (4,5,6):
    edges=list(combinations(range(n),2))
    best,nb=10**6,0
    for mask in range(1<<len(edges)):
        active=[e for i,e in enumerate(edges) if mask>>i & 1]
        b=bipartite_components(n,active)
        if not b: continue
        codim=2*(len(edges)-len(active))-b
        if codim<best: best,nb=codim,0
        if codim==best: nb+=1
    assert (best,nb)=={4:(3,3),5:(7,15),6:(9,6)}[n]
    print("46: cone singular codim and number of maximizing supports", n,best,nb)
    for z in range(n+1):
        assert sum(2**(n-z+m.bit_count()) for m in range(1<<z))==2**(n-z)*3**z
        for m in range(1<<z):
            assert sum((m^j).bit_count()==1 for j in range(1<<z))==z

# 47: the example and the optimal scaled coefficient.
R=E(3,0,1)
X=E(3,0,2)+E(3,2,0)
Y=R-X
D=F(X,Y)
C=E(3,2,1)-E(3,0,2)
assert off(X+Y)==R and D[2,2]==-1
assert (C*R.T*C)[2,2]==D[2,2] and norm2(C)/2==1
assert (R+t*C-t*t*E(3,2,2)).rank()==1

# 48: enumerate tournaments and count transitive orientations.
from math import factorial
for n in range(2,7):
    edges=list(combinations(range(n),2))
    count=0
    for mask in range(1<<len(edges)):
        out=[0]*n
        for v,(i,j) in enumerate(edges):
            if mask>>v&1: i,j=j,i
            out[i]|=1<<j
        if all(not (out[i]>>j&1) or not out[j]&~out[i]
               for i in range(n) for j in range(n)):
            count+=1
    assert count==factorial(n)
    print("48: maximal direction spaces and triangular ones",n,1<<len(edges),count)

# 48-49: solve the least squares equations symbolically for arbitrary positive eps.
ep=s.symbols("eps",positive=True)
Z0=diag(Z4,0)
K=E(5,0,4)+E(5,1,4)
Z=Z0+ep*K
H=off(Z*Z)-Z.multiply_elementwise(Z)
T=cubic(Z)
P=dq(Z)
assert T==M([0,-2,0,-2,0]) and q(Z)==zeros(5,1)
h=M([H[i,j] for i,j in product(range(5),repeat=2) if i!=j])
w=(h/2+P.T*(P*P.T).inv()*(T-P*h/2)).applyfunc(s.cancel)
assert w[16]==2/ep and w[17]==-2/ep
assert s.cancel(norm2(w)+norm2(h-w)-(ep**4-2*ep**3+2*ep**2+6+16/ep**2))==0
r,kappa=s.symbols("r kappa",positive=True)
g1=8-r**2+4*(r-kappa)**2
g2=4*(r-kappa)**2+16/r**2
assert expand(g1.subs(r,4*kappa/3)-(8-4*kappa**2/3))==0
assert s.cancel(g2.diff(r)/8-(r-kappa-4/r**3))==0
assert (g1-g2).subs(r,2)==0 and (g1-g2).diff(r).subs(r,2)==0
for sign in (-1,1):
    for r0 in [0,1,2,3]:
        v=min(s.Rational(r0**2,2),2)
        a=0 if not r0 else s.Rational(v,r0)
        C=r0*K+sign*a*(E(5,4,0)-E(5,4,1))+s.sqrt(2-v)*(E(5,0,2)+sign*E(5,2,0))
        assert q(C)[4]==0 and alt.dot(q(C)[:4,:])==4*sign
        assert q(Z0+C)==q(C)
        assert expand(2*norm2(C-kappa*K)-(g1 if r0<=2 else g2).subs(r,r0))==0
print("45,47,49: fractional orders and exact coefficients OK")

# 50: exact dimensions by taking two representative end blocks.
def block_rank(n,m,j):
    I=eye(n)
    H=[[I-E(n,b,a) for b in range(n)] for a in range(n)]
    rows=[]
    for middle in product(range(n),repeat=m-1):
        path=(0,*middle,j)
        word=I
        for a,b in zip(path,path[1:]): word=word*H[a][b]
        rows.append(list(word))
    return M(rows).rank()

for n in range(2,6):
    dims=[n*block_rank(n,m,0)+n*(n-1)*block_rank(n,m,1) for m in range(1,5)]
    assert dims==[n*n,n**3,n**4-3*n*(n-1)*(n-2)//2,n**4]
    print("50: dimensions of operator powers",n,dims)

# 51: compute corank without using the support graph criterion.
for vals,nu in [([1,1,1,1],1),([1,1,1,2],0),([0,1,1,1],1),([0,1,1,0],2)]:
    X=zeros(4)
    for (i,j),a in zip(product([0,1],[2,3]),vals):
        X[i,j]=s.Rational(a,100)
    Y=X.applyfunc(lambda x:-x/(1-x))
    A=eye(4)+X
    B=eye(4)+Y
    assert F(A,B)==zeros(4) and corank(A,B)==nu

for p,q0 in [(2,2),(2,3),(3,3),(3,4)]:
    n=p+q0+1
    r=(p-1)*(q0-1)
    for c,nu in [(1,r),(s.Rational(101,100),0),(-s.Rational(2,3),1)]:
        A=eye(n)
        B=eye(n)
        A[:p,p]=B[:p,p]=2*ones(p,1)
        A[p,p+1:]=ones(1,q0)/3
        B[p,p+1:]=-ones(1,q0)/2
        A[:p,p+1:]=c*ones(p,q0)
        B[:p,p+1:]=ones(p,q0)
        assert F(A,B)==zeros(n) and corank(A,B)==nu
    # Row- and column-sum equations used to describe the annihilator.
    G=M(p+q0,p*q0,lambda i,j:int(i==j//q0 or i==p+j%q0))
    assert p*q0-G.rank()==r
    print("51: exact corank jump",n,0,r)

# 51: four-dimensional star, path, four-cycle and isolated vertex supports.
supports=set()
def check_support(edges):
    assert tuple(sorted(edges)) not in supports
    supports.add(tuple(sorted(edges)))
    X=zeros(4)
    for i,j in edges:
        X[i,j]=s.Rational(1,20)
    Y=X.applyfunc(lambda x:-x/(1-x))
    assert F(eye(4)+X,eye(4)+Y)==zeros(4)
    assert corank(eye(4)+X,eye(4)+Y)>0

for source in range(4):
    star=[(source,j) for j in range(4) if source!=j]
    check_support(star)
    check_support([(j,i) for i,j in star])
for sources in combinations(range(4),2):
    edges=[(i,j) for i in sources for j in range(4) if j not in sources]
    check_support(edges)
    for edge in edges:
        check_support([e for e in edges if e!=edge])
assert len(supports)==38
# The eight isolated-vertex cases for each remaining 3x3 block are
# distinguished by their tangent orientations, not by generic support.
tangents=set()
for iso in range(4):
    order=[i for i in range(4) if i!=iso]
    edges=list(combinations(order,2))
    for mask in range(8):
        directed=[(j,i) if mask>>k&1 else (i,j) for k,(i,j) in enumerate(edges)]
        tangents.add(tuple(sorted(directed)))
assert len(tangents)==32 and not supports.intersection(tangents)

# 53: homogeneous determinants near infinity and the two projected quadrics.
x,a,b=s.symbols("x a b",nonzero=True)
plus=M([1,0,1,0])
minus=M([0,1,0,1])
C=Z4.copy()
C[0,1]=x
C[1,0]=1/x
P=C.multiply_elementwise(C.T)
assert P.rank()==2 and P*plus==P*minus==zeros(4,1)
assert plus.dot(cubic(C))==1-1/x and minus.dot(cubic(C))==-x-3
u=a*plus+b*minus
v=s.symbols("w0:4")
W=diag(*v)
B=eye(4)+t*W*C
Q=[]
for j in range(4):
    f=expand((B-diag(*B[:,j])).det())
    assert f.coeff(t,0)==0 and f.coeff(t,1)==0
    assert simplify(f.coeff(t,2)+v[j]*(P*M(v))[j])==0
    Q.append(s.cancel((f.coeff(t,3)/v[j]).subs(dict(zip(v,u)))))
assert s.cancel(plus.dot(M(Q))-(1-1/x)*b**2)==0
assert s.cancel(minus.dot(M(Q))+(x+3)*a**2)==0
L=plus.dot(cubic(C))-minus.dot(cubic(C))
assert simplify(L.subs(x,s.sqrt(5)-2))==0 and L.subs(x,2)==s.Rational(11,2)
print("51,53: distinct support patterns, determinant jets and cubic comparisons OK")

# 54: enumerate all possible maximal direction planes and verify the
# fourth-degree obstruction to splitting a chain into two analytic branches.
from collections import Counter
counts=Counter()
V4=range(4)
chains=set()
shortcuts=set()
for size in [3,4]:
    for support in combinations(combinations(V4,2),size):
        degrees=[sum(i in e for e in support) for i in V4]
        if size==4 and degrees!=[2,2,2,2]:
            continue
        for mask in range(2**size):
            arr=frozenset((j,i) if mask>>k&1 else (i,j)
                          for k,(i,j) in enumerate(support))
            sources=[i for i in V4 if all(j!=i for _,j in arr)]
            sinks=[i for i in V4 if all(j!=i for j,_ in arr)]
            if size==3:
                if not min(degrees): counts["triangle"]+=1
                elif max(degrees)==3: counts["star"]+=1
                elif len(sources)==len(sinks)==1:
                    counts["chain"]+=1
                    chains.add(arr)
                else: counts["short_path"]+=1
            elif len(sources)==2: counts["two_sources"]+=1
            elif not sources: counts["cycle"]+=1
            elif (sources[0],sinks[0]) not in arr: counts["diamond"]+=1
            else:
                counts["shortcut"]+=1
                shortcuts.add(arr-{(sources[0],sinks[0])})
assert chains==shortcuts
assert counts==dict(triangle=32,star=32,short_path=72,chain=24,
                    two_sources=6,diamond=12,shortcut=24,cycle=6)
assert sum(counts.values())==208
assert sum(counts.values())-counts["cycle"]-len(chains)==178
a,b,c=s.symbols("a b c")
def two_step(x,y):
    return x*y/2+x*y*(x+3*y)/4
r=a*two_step(b,c)-(1-a)*(1-b)*two_step(a,b)*c*(1+c)
r=expand(r.subs({a:a*t,b:b*t,c:c*t}))
assert r.coeff(t,3)==0 and expand(r.coeff(t,4)-a*b*c*(a+c)/4)==0
assert expand(r.coeff(t,4).subs(c,-a-b))!=0
print("54: supports, chain pairing, discriminant OK",dict(counts))
print("Passed. Only finite examples and symbolic identities are checked.")
