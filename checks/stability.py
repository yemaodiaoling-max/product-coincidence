"""Rational a-posteriori bounds for a fixed 4-user IA pencil. Requires numpy and sympy.
The floating-point SVD is illustrative. Every asserted bound is checked over Q."""
from pathlib import Path
import json
import numpy as np
import sympy as sp
from itertools import combinations
D=json.loads((Path(__file__).resolve().parents[1]/"data"/"checked108.json").read_text(encoding="utf-8-sig"))
Q=sp.Rational
I=sp.eye(4)
E=[(i,j) for i in range(4) for j in range(4) if i!=j]
H={(i,j):I-I[:,j]*I[i,:] for i,j in E}
def exact(X):
    A=np.asarray(X)
    return sp.Matrix([[Q(str(round(float(t),14))) for t in row] for row in A])
def charts(r):
    s,t=r["parameter"]
    A=[sp.Matrix([D["u"],[s*x+t*y for x,y in zip(D["v"],D["w"])]]).T]
    A += [sp.Matrix(m).T for m in D["U234"]]
    A += [sp.Matrix(m) for m in D["V1234"]]
    return [m*(m.T*m).inv()*m.T for m in A]
def frame(P,v):
    p=P*exact(np.array(v)[:,None])
    h=sp.Matrix((p.T*p))[0]
    D0=P-p*p.T/h
    d=P.rank()-1
    B=sp.Matrix(D0*exact(np.linalg.eigh(np.array(D0,float))[1][:,-d:]))
    assert max(abs(f) for f in B.T*B-sp.eye(d)) < Q(1,10**10)
    assert (B.T*p).is_zero_matrix and P*B==B and P*p==p
    assert Q(99,100)**2<h<Q(101,100)**2
    return p,B
def ceil_root(q,scale):
    from math import isqrt
    return Q(isqrt(int(q*scale**2))+1,scale)
def check(projs,row):
    pp,bb=zip(*(frame(P,v) for P,v in zip(projs,row['rx']+row['tx'])))
    J=sp.zeros(12)
    res=0
    for h,(i,j) in enumerate(E):
        A=H[i,j]
        x,y=pp[i],pp[4+j]
        res+=(x.T*A*y)[0]**2
        J[h,i]=(bb[i].T*A*y)[0]
        J[h,4+2*j:6+2*j]=x.T*A*bb[4+j]
    assert res<Q(1,10**11)**2
    h=min(abs(pp[i].dot(pp[4+i])) for i in range(4))
    assert h>Q(1,10000)
    K=exact(np.linalg.inv(np.array(J,float)))
    err=ceil_root(sum(v*v for v in (I12-K*J)),10**8)
    assert err<Q(1,10)
    beta=ceil_root(sum(v*v for v in K)/(1-err)**2,100)
    # R <= 1/10, weak link nonzero. e is a guaranteed lower bound on tolerance.
    R=min(Q(1,10),h/6,1/(6*beta))
    eps=min(Q(1,100), R/(12*beta))
    assert beta*(Q(1,10**11)+4*eps+3*eps*R+Q(11,10)*R**2)<R
    assert beta*(3*eps+Q(22,10)*R)<1
    assert h>3*R+2*eps
    return pp,R,eps,beta,np.linalg.svd(np.array(J,float),compute_uv=False)[-1]
def disjoint(a,b):
    P,R=a[:2];Q1,R1=b[:2]
    return any(1-p.dot(q)**2/(p.dot(p)*q.dot(q))>(sp.Rational(103,100)*(R+R1))**2
               for p,q in zip(P,Q1))
I12=sp.eye(12)
print('real_count,rank_by_gain,smin_est,beta_upper,R,epsilon_lower_rounded_down')
for r in D['runs']:
    pr=charts(r)
    cert=[check(pr,z) for z in r['solutions']]
    for a,b in combinations(cert,2):assert disjoint(a,b)
    for k,(_,R,e,B,sv) in enumerate(cert):
        lo=int(e*10**14)
        assert lo>0
        print(f"{r['real']},{k+1},{sv:.9g},{float(B):.2f},{float(R):.9g},{lo}e-14")
