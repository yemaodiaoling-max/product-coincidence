"""Exact tests for two 5x5 fibers. Run python -m checks.five_real without -O.
NumPy and SymPy for modular linear algebra, mpmath to propose inverses.
All acceptance tests are exact. Input decimal strings are integers."""
from pathlib import Path
from itertools import product, permutations, combinations
import json, math
import numpy as np
import mpmath as mp
import sympy as sp

DATA=[
[[0,-5,-1,-3,3],[1,0,-4,3,5],[3,5,0,-5,4],[2,5,1,0,5],[4,2,2,-3,0]],
[[0,1,-3,2,-5],[-4,0,4,-4,1],[5,-5,0,4,-2],[-5,-4,2,0,2],[-4,-2,-4,4,0]]
]
I=range(5)
Q=10**65
D=10**27  # radius = 1/D
BASE=Path(__file__).resolve().parents[1]/'data'
def system(C):
    def minors(j,S):
        U=[i for i in I if i not in S]
        def entry(i,k):
            return C[i][k] if i!=k else -C[i][j]
        return sum((-1)**sum(a>b for a,b in combinations(P,2))
                   *math.prod(entry(i,k) for i,k in zip(U,P)) for P in permutations(U))
    return [{S:minors(j,S) for r in range(5)
             for S in combinations([i for i in I if i!=j],r)} for j in I]

def mul(u,v):
    a,b=u
    c,d=v
    return (a*c-b*d,a*d+b*c)

def add(u,v): return (u[0]+v[0],u[1]+v[1])
def mag(u): return abs(u[0])+abs(u[1])
def dot(row,col):
    total=(0,0)
    for a,b in zip(row,col):
        total=add(total,mul(a,b))
    return total
def norm(B): return max(sum(mag(u) for u in row) for row in B)
def rounded(z):
    return tuple(int(mp.nint(t*Q)) for t in [z.real,z.imag])
def test_centers(F,points):
    mp.mp.dps=100
    assert len(points)==43
    real=0
    for z,w in combinations(points,2):
        assert max(abs(a-b) for a,b in zip(z[4],w[4]))*D>2*Q
    for z in points:
        assert any(abs(t)*D>Q for t in z[-1])
        if all(b==0 for a,b in z):
            real+=1
        else:
            assert max(abs(b) for a,b in z)*D>Q
        def val(f,k=None):
            acc=(0,0)
            for S,a in f.items():
                if k is not None and k not in S: continue
                tmp=(a*Q**(4-len(S)),0)
                for i in S:
                    if i!=k: tmp=mul(tmp,z[i])
                acc=add(acc,tmp)
            return acc
        V=[val(f) for f in F]                    # Q^4 F
        J=[[val(f,k) for k in I] for f in F]      # Q^3 F'
        approx=mp.matrix([[mp.mpc(a,b) for a,b in row] for row in J])**-1
        B=[[rounded(approx[i,k]*Q**3) for k in I] for i in I] # Q times approx inverse
        residual=max(mag(dot(row,V)) for row in B)
        defect=norm([[add((Q**4*int(i==k),0),mul((-1,0),dot(B[i],col)))
                      for k,col in enumerate(zip(*J))] for i in I])
        R=2+max(mag(t)//Q for t in z)
        L=max(sum(abs(a)*len(S)*(len(S)-1)*R**max(len(S)-2,0)
                  for S,a in f.items()) for f in F)
        assert 4*D*residual < Q**5
        assert 4*defect < Q**4
        assert 4*norm(B)*L < Q*D
    return real

def rref(M,p):
    # p < 1.1e6, products of two residues fit in signed int64
    M=M.copy()%p
    piv=[]
    for c in range(M.shape[1]):
        i=len(piv)
        inds=np.flatnonzero(M[i:,c])
        if not len(inds): continue
        j=i+inds[0]
        if i!=j: M[[i,j]]=M[[j,i]]
        M[i]=M[i]*pow(int(M[i,c]),-1,p)%p
        row=M[i].copy()
        cols=M[:,c].copy()
        cols[i]=0
        M=(M-cols[:,None]*row)%p
        piv.append(c)
        if len(piv)==len(M):break
    return M,piv

def modular(F,p):
    assert 2<p<1100000 and sp.isprime(p)
    d=(1,2,3,4,4)
    mon=list(product(*(range(a+1) for a in d)))
    ix={m:i for i,m in enumerate(mon)}
    rows=[]
    for j,f in enumerate(F):
        for m in product(*(range(d[i]+int(i==j)) for i in I)):
            v=[0]*len(mon)
            for S,b in f.items():
                v[ix[tuple(m[i]+int(i in S) for i in I)]]=b
            rows.append(v)
    M=np.array(rows,dtype=np.int64)
    assert M.shape==(704,600)
    red,piv=rref(M,p)
    free=[i for i in range(len(mon)) if i not in piv]
    assert len(free)==44
    K=np.zeros((600,44),dtype=np.int64)
    K[free]=np.eye(44,dtype=np.int64)
    K[piv]=-red[:556,free]%p
    assert not ((M%p)@K%p).any()
    lo=np.array([i for i,m in enumerate(mon) if m[-1]<4])
    H=K[lo+1]
    L=K[lo]
    R,J=rref(np.hstack((H,L)),p)
    assert J==list(range(44))
    W=R[:44,44:]
    assert not ((H@W-L)%p).any()
    T=sp.Symbol('T')
    poly=sp.Poly.from_list([int(a)%p for a in sp.Matrix(W.tolist()).charpoly().all_coeffs()],T,modulus=p)
    assert poly.degree()==44 and poly.is_sqf and poly.nth(0)==0
    g=poly.exquo(sp.Poly(T,T,modulus=p))
    return sorted(f.degree() for f,e in g.factor_list()[1] for _ in range(e))

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Assertions must be enabled")
    data=json.loads((BASE/'five_centers.json').read_text(encoding='utf8'))
    assert len(data)==2
    for idx,C in enumerate(DATA):
        F=system(C)
        nreal=test_centers(F,data[idx])
        print(f"C{idx}: real={nreal}, nonreal={43-nreal}, 43 disjoint fifth coordinates")
        assert nreal==[11,17][idx]
        for p,degs in ([(1000121,[43]),(1000213,[1,11,31]),(1000081,[4,39])] if idx==0 else [(1000121,None)]):
            out=modular(F,p)
            print(f"  p={p}, rank=556, shifted rank=44, degrees={out}")
            assert degs is None or out==degs
    print("All exact tests passed.")
