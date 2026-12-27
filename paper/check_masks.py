"""Order-three deletion checks. Run with Python 3 and NumPy. No network access.
Set a bit 3*i+j to omit the (i,j) equation, using zero-based indices.
The audit tests the proof's rank and support predictions. It does not factor
ideals or establish the geometric theorem by computation.
"""
from itertools import permutations, product
from collections import Counter
from fractions import Fraction as Q
from math import prod
import csv
from pathlib import Path
import numpy as np

I = range(3)
E = list(product(I, repeat=2))
orders = list(permutations(I))
masks = [frozenset(e for h,e in enumerate(E) if m >> h & 1) for m in range(512)]
weights = [((1,1,1),(1,1,1),(1,1,1)), ((1,2,-1),(3,1,5),(7,-2,1)),
           ((1,2,3),(Q(1,2),1,4),(Q(1,3),Q(1,4),1))]

def rank(M):
    a=[list(map(Q,row)) for row in M]
    r=0
    for j in range(len(a[0]) if a else 0):
        p=next((i for i in range(r,len(a)) if a[i][j]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]
        for i in range(r+1,len(a)):
            if a[i][j]:
                h=a[i][j]/a[r][j]
                a[i]=[s-h*t for s,t in zip(a[i],a[r])]
        r+=1
    return r

def transverse(w,pi):
    # Exact triangular point. Differentiate in the six strictly lower variables.
    A=[[Q(i==j) for j in I] for i in I]
    B=[[Q(i==j) for j in I] for i in I]
    upper=[(i,j) for i,j in E if pi.index(i)<pi.index(j)]
    lower=[(j,i) for i,j in upper]
    for i,j in upper: A[i][j]=Q(2+3*i+j,101)
    for j in pi:
        for i in reversed(pi[:pi.index(j)]):
            B[i][j]=-sum(A[i][k]*B[k][j] for k in I if k!=i)/(1-w[i][j]*A[i][j])
    J={}
    for i,j in E:
        assert sum(A[i][k]*B[k][j] for k in I)==w[i][j]*A[i][j]*B[i][j]
        J[i,j]=[int(i==u)*(B[v][j]-int(j==v)*w[i][j]*B[i][j]) for u,v in lower]+[
                int(j==v)*(A[i][u]-int(i==u)*w[i][j]*A[i][j]) for u,v in lower]
    return {e:J[e] for e in E if e not in upper}

def audit():
    counts=[]
    for D in masks:
        r=sum(all((i,j) not in D for j in I) for i in I)
        s=sum(all((i,j) not in D for i in I) for j in I)
        L=sum(all(pi.index(i)<pi.index(j) for i,j in D) for pi in orders)
        G=set(E)-D
        # Enumerate all 64 possible zero-vector strata from their dimensions.
        full=0
        for bits in range(64):
            active=[v for v in range(6) if not (bits >> v & 1)]
            dim=3*len(active)-sum(i in active and j+3 in active for i,j in G)
            assert dim<=9+len(D)
            full+=int(dim==9+len(D))
        assert full==2**r+2**s-1
        counts.append((r,s,L,1+L,full+L))
    for w in weights:
        totals=[0]*512
        for pi in orders:
            J=transverse(w,pi)
            for mask,D in enumerate(masks):
                isolated=rank([J[e] for e in J.keys()-D])==6
                assert isolated==all(pi.index(i)<pi.index(j) for i,j in D)
                totals[mask]+=int(isolated)
        assert totals==[t[2] for t in counts]
    print('512 masks x 64 support strata and 512 x 6 x 3 rational rank tests passed.')
    print('Predicted affine components : number of masks',dict(sorted(Counter(t[-1] for t in counts).items())))
    return counts

def field(q):
    """Direct enumeration of projective rows and linear column fibers for weights 1.
    For each triple of directions, compress each column by the three possible
    zero rows, the three dependent pairs and the zero/nonzero determinant.
    """
    V=np.array([(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)],dtype=np.int32)
    n=len(V)
    pairs=[(0,1),(0,2),(1,2)]
    tables=[]
    for j in I:
        W=[]
        for i in I:
            v=V.copy()
            v[:,i]-=V[:,j]
            W.append(v%q)
        zero=[(~v.any(axis=1)).astype(np.uint32) for v in W]
        cross=[np.cross(W[a][:,None,:],W[b][None,:,:])%q for a,b in pairs]
        dep=[(~c.any(axis=2)).astype(np.uint32) for c in cross]
        flags=(zero[0][:,None,None]+2*zero[1][None,:,None]+4*zero[2][None,None,:]+
               8*dep[0][:,:,None]+16*dep[1][:,None,:]+32*dep[2][None,:,:])
        tables.append((flags,cross[0],W[2].T.copy()))
    hist=Counter()
    for start in range(0,n,16):
        S=slice(start,start+16)
        code=np.zeros_like(tables[0][0][S])
        for j,(flags,cross,last) in enumerate(tables):
            singular=(cross[S]@last)%q==0
            code|=(flags[S]+(singular.astype(np.uint32)<<6))<<(7*j)
        values,freq=np.unique(code,return_counts=True)
        hist.update(dict(zip(map(int,values),map(int,freq))))
    assert sum(hist.values())==n**3
    def count(f,active):
        if not active:return n
        if len(active)==1:return n if f>>active[0]&1 else q+1
        dep=f>>(3+pairs.index(tuple(active)))&1 if len(active)==2 else False
        if len(active)==2:
            return n if all(f>>i&1 for i in active) else q+1 if dep else 1
        if not f&64:return 0
        return n if f&7==7 else q+1 if f&56==56 else 1
    look=[[count(f,[i for i in I if not m>>i&1]) for m in range(8)] for f in range(128)]
    answer=np.zeros((8,8,8),dtype=np.int64)
    for k,mul in hist.items():
        vectors=[np.array(look[k>>(7*j)&127],dtype=np.int64) for j in I]
        answer+=mul*vectors[0][:,None,None]*vectors[1][None,:,None]*vectors[2][None,None,:]
    assert int(answer[7,7,7])==n**6
    return [int(answer[tuple(sum(1<<i for i in I if (i,j) in D) for j in I)]) for D in masks]

if __name__=='__main__':
    results=audit()
    cols={}
    for q in [3,5,7,11,13,17,19]:
        cols[q]=field(q)
        print('q',q,'direction counts, full / omit 11 / omit 12 / omit 12 and 23 / omit 12 and 21',
              *(cols[q][t] for t in [0,1,2,34,10]),flush=True)
    with (Path(__file__).resolve().parents[1]/'data'/'deletion-3.csv').open('w',encoding='utf8',newline='') as out:
        w=csv.writer(out)
        w.writerow(['mask','omitted_cells','r','s','orders','direction_components','affine_components']+['points_P2_F'+str(q) for q in cols])
        for m,D in enumerate(masks):
            w.writerow([m,' '.join(str(i+1)+str(j+1) for i,j in sorted(D)),*results[m],*(vals[m] for vals in cols.values())])
