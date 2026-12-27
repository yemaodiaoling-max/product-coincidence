"""Numerical checks and examples for notes 14-16. Requires numpy.
Matrices are positive entry by entry, except for C's unspecified diagonal."""
import math
import numpy as np
from itertools import product


def perron(T):
    values, vectors = np.linalg.eig(T)
    k = values.real.argmax()
    v = vectors[:, k].real
    v = v / v.sum()
    r = values[k].real
    assert v.min() > 0 and np.max(abs(T @ v - r*v)) < 1e-8 * max(1, r)
    return r, v


def dice(p):
    p = np.asarray(p, float)
    p = p/p.sum()
    i = np.arange(len(p))
    circulant = p[(i[:, None]-i[None, :]) % len(p)]
    lam, q = perron(circulant/p[:, None])
    assert np.max(abs(circulant @ q - p*q/(p @ q))) < 1e-10
    assert abs((p @ q)*lam-1) < 1e-10
    return q, lam, circulant @ q


def row_normal(A):
    return A / A.sum(1, keepdims=True)


def balance(A, tol=1e-13):
    """Right diagonal calibration, then turn the partners into row probabilities."""
    n = len(A)
    u = np.ones(n)/n
    for it in range(10000):
        rv = [perron((A*u)/A[:, j, None]) for j in range(n)]
        r = np.array([pair[0] for pair in rv])
        if np.ptp(np.log(r/u)) < tol:
            return row_normal(A*u), np.array([pair[1] for pair in rv]), float(r.sum())
        u = r/r.sum()
    raise RuntimeError("No convergence")


def moving_ratios(P, Q):
    return (P @ Q.T)/(P*Q.T)


def ratios(h):
    """Given H=log(A/B)/2, recover A,B by solving the log-sum equations."""
    h=np.asarray(h, float)
    z=np.zeros_like(h)
    for it in range(10000):
        A,B = np.exp(z+h),np.exp(z-h)
        diff = np.log(A@B)-2*z
        if np.ptp(diff) < 2e-13:
            return A, B, np.exp(np.mean(diff))
        z += (diff-diff.mean())/2
    raise RuntimeError("No convergence")


def centered(H):
    return H-H.mean(0)-H.mean(1,keepdims=True)+H.mean()

def check_groupoid(rng):
    # Two objects; labels are all six permutations of three symbols.
    from itertools import permutations
    group=list(permutations(range(3)))
    omega=list(product(range(2),group,range(2)))
    idx={p:i for i,p in enumerate(omega)}
    factors=[[] for x in omega]
    star=[]
    for v,(i,a,k) in enumerate(omega):
        star.append(idx[k,tuple(a.index(t) for t in range(3)),i])
        for w,(l,b,j) in enumerate(omega):
            if k==l:
                factors[idx[i,tuple(a[t] for t in b),j]].append((v,w))
    left,right=np.array(factors).transpose(2,0,1)
    def solve(H):
        z=np.zeros_like(H)
        for _ in range(10000):
            A,B=np.exp(z+H),np.exp(z-H)
            r=(A[left]*B[right]).sum(1)/(A*B)
            if np.ptp(np.log(r))<1e-13: return A,B,r.mean()
            s=np.log(r)
            z+=(s-s.mean())/2
        raise RuntimeError("groupoid iteration failed")
    H=rng.uniform(-.5,.5,len(omega))
    A,B,r=solve(H)
    assert r>12
    X,Y,s=solve(-H[star])
    assert abs(r-s)+np.max(abs(X-B[star]))+np.max(abs(Y-A[star]))<1e-10
    a,b=rng.normal(size=(2,2))
    _,_,t=solve(H+np.array([a[i]+b[j] for i,g,j in omega]))
    assert abs(t-r)<1e-10


def check_inverse():
    for t in np.linspace(.002,.199,198):
        S=1-4*t+5*t*t
        a=(S+math.sqrt(S*S-4*t*t))/2
        d=t*t/a
        b=(1-t+math.sqrt((1-t)*(1-5*t)))/4
        c=t*(1-t)/(4*b)
        P=lambda x: np.array([x]+[(1-x)/4]*4)
        for p,q in [(P(a),P(d)),(np.array([t,b,c,c,b]),np.array([t,c,b,b,c]))]:
            assert max(abs(p.sum()-1), abs(q.sum()-1),abs(p@q-t))<1e-12
            u,lam,r=dice(p)
            assert np.max(abs(q-u))+np.max(abs(r-P(t)))<1e-10


def cycles(C):
    a=C.copy()
    np.fill_diagonal(a,np.inf)
    j=np.argmin(a,axis=1)
    b=np.sort(a,axis=1)
    g=min(b[:,0].min(),(b[:,1]-b[:,0]).min())
    assert g>0
    found=set()
    for i in range(len(j)):
        path=[]
        while i not in path:
            path.append(i)
            i=j[i]
        found.add(frozenset(path[path.index(i):]))
    return j, sorted(found,key=min), 4*C.sum(1).max()/g


def completions(C,lam):
    """All positive solutions within the sufficient large-lambda regime of Thm B."""
    C=np.asarray(C, float)
    n=len(C)
    assert np.all(np.diag(C)==0) and np.all(C[~np.eye(n,dtype=bool)]>0)
    dest, rings, bound=cycles(C)
    if lam<bound:
        raise ValueError(f"Theorem requires lambda >= {bound}")
    t=1/lam
    for choose in product([0,1], repeat=len(rings)):
        perm=np.arange(n)
        for yes,ring in zip(choose,rings):
            if yes:
                for i in ring: perm[i]=dest[i]
        target=C[np.arange(n),perm]
        s=target.copy()
        for it in range(100):
            B=np.zeros_like(C)
            new=target.copy()
            for i,j in enumerate(perm):
                eta=np.full(n,t)
                eta[j]=t*t/(1-t)
                d=C[:,j]-s
                d[j]=s[j]
                M=np.diag(d)-eta[:,None]*C
                rest=np.arange(n)!=i
                B[i,j]=1.
                B[rest,j]=np.linalg.solve(M[np.ix_(rest,rest)],-M[rest,i])
                new[i]+=(1 if i==j else -1)*eta[i]*(C[i]@B[:,j])
            if np.max(abs(new-s)) < 1e-14*max(1.,np.max(s)):break
            s=new
        else:
            raise RuntimeError("iteration failed")
        x=lam*new
        A=C+np.diag(x)
        assert x.min()>0 and B.min()>0
        P,Q=row_normal(A),row_normal(B.T)
        err=np.max(abs(moving_ratios(P,Q)/lam-1))
        assert err<1e-10
        yield perm,x,P,Q,err


def main():
    rng=np.random.default_rng(1618)
    print("4x4 examples at lambda=20")
    for row in ([1,2,3,0],[1,0,3,2]):
        C=2.*(np.ones((4,4))-np.eye(4))
        C[np.arange(4),row]=1.
        sols=list(completions(C,20))
        assert len(sols)==(2 if row[1]==2 else 4)
        for pi,x,_,_,err in sols:
            print(" permutation",pi+1," x=",np.round(x,8)," max relative error",f"{err:.2g}")
    for n in range(2,9):
        for rep in range(5):
            C=rng.uniform(0.35,2,(n,n))
            np.fill_diagonal(C,0.)
            _,rings,bound=cycles(C)
            assert sum(1 for _ in completions(C,bound*1.01))==2**len(rings)
    print("35 additional positive completion tests passed")
    for n in range(2,9):
        for rep in range(4):
            H=centered(rng.normal(0,.45,(n,n)))
            A,B,lam=ratios(H)
            assert abs(lam-n)>1e-7 and lam>n
            assert np.max(abs(np.log(A/B)/2-H))<1e-11
            A2,B2,l2=ratios(-H.T)
            assert np.max(abs(A2-B.T))<1e-10 and np.max(abs(B2-A.T))<1e-10
            assert abs(l2-lam)<1e-10
            _,_,lmid=ratios(H/2)
            assert lmid*lmid<lam*n
            P,Q,l3=balance(A*np.exp(rng.uniform(-1,1,n)))
            assert abs(l3-lam)<1e-10
            assert np.max(abs(P-row_normal(A)))<1e-11
            assert np.max(abs(Q-row_normal(B.T)))<1e-11
            Q2,P2,l4=balance(Q)
            assert np.max(abs(P-P2))+np.max(abs(Q-Q2))+abs(l4-lam)<1e-9
            AA,BB,_=ratios((H-H.T)/2)
            assert np.max(abs(AA-BB.T))<1e-10
    print("28 matrix balance, ratio, fixed-point and involution tests passed")
    p=[2,1,1,1,1,1]
    q,lam,r=dice(p)
    print("q=",q," mean waiting time=",lam," output=",r)
    assert abs(lam-(7+math.sqrt(35))/2)<1e-11
    for n in range(2,16):
        for rep in range(8):
            p=rng.uniform(.1,1,n)
            p/=p.sum()
            q,lam,r=dice(p)
            assert np.max(abs(dice(q)[0]-p))<1e-10
            assert 1/lam < min(np.exp(np.log(p).mean()),np.exp(np.log(q).mean()))
    print("112 dice tests passed")
    check_inverse()
    check_groupoid(rng)
    print("198 five-face inverse targets and a noncommutative groupoid test passed")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use Python without -O")
    main()
