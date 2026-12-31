"""Independent finite checks for Sections 2-9. Run with Python 3 and SymPy."""
from itertools import product
from profile_atlas import profile, single_deletion
from math import isqrt
from random import Random
from sympy import Matrix, eye, zeros, diag, symbols, cancel, factor

def sub(mask):
    return [i for i in range(mask+1) if not i & ~mask]

def profiles(r,c):
    # Integer masks index the zero sets. Reconstruct intersections from tests,
    # rather than using the target formula for the number of labels.
    masks = lambda k: range(1<<k)
    P=('P',0)
    result={}
    def put(L,depth,model):
        key=frozenset(L)
        assert key and key not in result
        result[key]=(depth,model)
    for i,j in product(masks(r),masks(c)):
        p,q=i.bit_count(),j.bit_count()
        both={('Y',v) for v in sub(i) if v}|{('X',u) for u in sub(j) if u}
        put(both|{P},p+q if min(p,q)<=1 else p*q,'W' if min(p,q)<=1 else 'R')
        if min(p,q)==1:
            put(both,p*q,'R')
    for side,k in [('X',c),('Y',r)]:
        for j in masks(k):
            for f in sub(j)[1:]:
                put({(side,u) for u in sub(j) if u&f==f},(j^f).bit_count(),'R')
    assert len(result)==2**(r+c)+3**r-2**r+3**c-2**c+r*(2**c-1)+c*(2**r-1)-r*c
    assert sum(m=='W' for d,m in result.values())==(r+1)*2**c+(c+1)*2**r-(r+1)*(c+1)
    edges={L for L,(d,m) in result.items() if d==1}
    assert all(len(e)==2 for e in edges)
    answers={}
    for L,(depth,model) in result.items():
        bits=[i for i in range((len(L)+1).bit_length()) if (len(L)+1)>>i&1]
        if len(bits)==1: bits=[bits[0]-1]*2
        a,b=bits
        assert a<=min(r,c) and b<=max(r,c)
        assert depth==max(a+b,a*b)
        assert len([e for e in edges if e<=L])==a*2**a//2+b*2**b//2+a*b
        assert all(depth<d2 for Q,(d2,_) in result.items() if L<Q)
        answers[len(L)]=depth
    assert len(answers)==(r+1)*(c+1)-min(r,c)*(min(r,c)+1)//2
    if r==c==4:
        assert len(result)==490
        assert sorted(answers.items())==list(zip([1,2,3,4,5,7,8,9,11,15,16,17,19,23,31],
                                                 [0,1,2,2,3,4,3,4,6,9,4,5,8,12,16]))
        print('n=4:',len(result),'profiles;',sorted(answers.items()))
    if r==c==3: assert len(result)==135

def H(n,i,j,w=1):
    M=eye(n)
    M[j,i]-=w
    return M

def nu(M):
    assert M.rows+1==M.cols
    return Matrix([(-1)**k*M[:,[i for i in range(M.cols) if i!=k]].det() for k in range(M.cols)])

def defect(A,B,W):
    return A*B-A.multiply_elementwise(B).multiply_elementwise(W)

def example():
    A=Matrix([[0,0,0,0],[1,0,1,0],[0,0,0,1],[0,1,0,0]])
    B=Matrix([[0,0,-1,-1],[0,0,0,0],[0,0,1,1],[0,0,0,1]])
    for a,b,expect in [(A,B,2),(diag(0,1,1,1),diag(0,0,1,1),0)]:
        assert a*b==a.multiply_elementwise(b)
        forced=[]
        for j in range(4):
            M=(a-diag(*a[:,j]))[1:,:]
            d=nu(M) if j<2 else b[:,j]
            assert M*d==zeros(3,1)
            forced.append(H(4,0,j)*d)
        assert abs(Matrix.hstack(*forced).det())==expect
        expected='B' if expect else 'M'
        assert profile(a,b)['kind']==profile(b.T,a.T)['kind']==expected
    assert profile(eye(4),zeros(4))['count']==16
    assert profile(zeros(4),zeros(4))['count']==31
    assert profile(zeros(4),zeros(4),[(1,1)])['count']==15
    T=eye(4)+2*Matrix.ones(4,4)
    assert profile(T,zeros(4))['kind']=='D_X'
    assert profile(zeros(4),T.T)['kind']=='D_Y'
    print('Section 8: determinants 2 (up to sign) and 0.')

def one_missing(n,i0,j0,rng):
    W=Matrix(n,n,lambda i,j: 1 if i==j else 2+i+2*j)
    B=Matrix(n,n,lambda i,j: rng.randrange(-9,10) if j!=j0 else 0)
    A=zeros(n)
    for i in range(n):
        M=Matrix.vstack(*[(H(n,i,j,W[i,j])*B[:,j]).T for j in range(n) if j!=j0])
        A[i,:]=(i+1)*nu(M).T
        assert A[i,:]!=zeros(1,n)
    L=Matrix.vstack(*[A[i,:]*H(n,i,j0,W[i,j0]) for i in range(n) if i!=i0])
    B[:,j0]=3*nu(L)
    assert B[:,j0]!=zeros(n,1)
    D=defect(A,B,W)
    D[i0,j0]=0
    assert D==zeros(n)
    cell=(i0+1,j0+1)
    visible=B[:,[j for j in range(n) if j!=j0]]
    assert single_deletion(visible,cell,list(range(1,n+1))+[3],W)==(A,B)
    assert profile(A,B,[cell],W)['kind']=='M'

def cyclic():
    t=list(symbols("x y z",nonzero=True))
    def rows(v):
        R=zeros(3)
        for i in range(3):
            u=v[(i+1)%3]
            R[i,i]=(1+v[i])*(1+u+1/v[i-1]-u/v[i-1])/2
            R[i,(i+1)%3],R[i,(i-1)%3]=1,v[i]
        return R
    A=rows(t)
    B=rows([-1/x for x in t]).T
    assert (A*B-A.multiply_elementwise(B)).applyfunc(cancel)==zeros(3)
    print('Section 9: cyclic chart, 9 symbolic identities.')

def cycle(rng,weighted):
    # Build a four-cycle over Q. Check its return polynomial by elimination.
    J=Matrix([[0,-1],[1,0]])
    W=Matrix(4,4,lambda i,j: 1 if not weighted or i==j else 2+i+2*j)
    h=lambda i,j:H(4,i,j,W[i,j])
    for trial in range(50):
        b=[Matrix([rng.randrange(-4,5) for _ in range(4)]) for _ in range(2)]
        U=[Matrix.hstack(*Matrix.vstack(*[(h(i,j)*b[j]).T for j in range(2)]).nullspace()) for i in range(4)]
        if any(m.cols!=2 for m in U): continue
        a=[U[i]*Matrix([i+2,1]) for i in range(2)]
        V=[Matrix.hstack(*Matrix.vstack(*[a[i].T*h(i,j) for i in range(2)]).nullspace()) for j in [2,3]]
        if any(m.cols!=2 for m in V): continue
        m=lambda i,j: U[i].T*h(i,j)*V[j-2]
        steps=[J*m(2,2).T,J*m(3,2),J*m(3,3).T,J*m(2,3)]
        if not all(s.det() for s in steps): continue
        T=steps[3]*steps[2]*steps[1]*steps[0]
        disc=T.trace()**2-4*T.det()
        if disc>=0 and isqrt(int(disc.p))**2==disc.p and isqrt(int(disc.q))**2==disc.q: continue
        z=symbols('z')
        f=T[1,0]*z**2+(T[1,1]-T[0,0])*z-T[0,1]
        u=Matrix([z,1])
        v=steps[0]*u
        w=steps[1]*v
        y=steps[2]*w
        A=Matrix.hstack(*a,U[2]*u,U[3]*w).T
        B=Matrix.hstack(*b,V[0]*v,V[1]*y)
        from sympy import rem
        assert defect(A,B,W).applyfunc(lambda p:rem(p,f,z))==zeros(4)
        print('Section 4: weighted =',weighted,'; return polynomial =',factor(f))
        return
    raise AssertionError('No regular four-cycle found')


def all_witnesses(weighted):
    """Realize every predicted order-four profile by an exact rational pair."""
    n=4
    rng=Random(194982+int(weighted))
    W=Matrix(n,n,lambda i,j: 1 if i==j or not weighted else 2+i+2*j)
    masks=range(16)
    def ids(mask):return [k for k in range(n) if mask>>k & 1]
    def erase(A,B,i,j):
        a,b=A.copy(),B.copy()
        for k in ids(i):a[k,:]=zeros(1,n)
        for k in ids(j):b[:,k]=zeros(n,1)
        return a,b
    seen=set()
    def test(a,b,i,j,kind,f=0):
        assert defect(a,b,W)==zeros(n)
        out=profile(a,b,weights=W)
        assert (out['kind'],out['I'],out['J'],out['F'])==(kind,[x+1 for x in ids(i)],[x+1 for x in ids(j)],[x+1 for x in ids(f)])
        seen.add((kind,i,j,f))
    def random_matrix():return Matrix(n,n,lambda i,j:rng.randrange(-17,18))
    for i,j in product(masks,repeat=2):
        test(*erase(eye(n),eye(n),i,j),i,j,'M')
    for flip in [False,True]:
        w=W.T if flip else W
        def h(i,j):return H(n,i,j,w[i,j])
        def K(A,j):return Matrix.vstack(*[A[i,:]*h(i,j) for i in range(n)])
        for i in range(n):
            for trial in range(30):
                a=random_matrix()
                a[i,:]=zeros(1,n)
                b=Matrix.hstack(*[nu(K(a,j)[[k for k in range(n) if k!=i],:]) for j in range(n)])
                if Matrix.hstack(*[h(i,j)*b[:,j] for j in range(n)]).det()!=0: break
            else:raise AssertionError("No mixed witness")
            for j in masks:
                if j==0 or (flip and j.bit_count()==1):continue
                x,y=erase(a,b,0,j)
                if flip:test(y.T,x.T,j,1<<i,'B')
                else:test(x,y,1<<i,j,'B')
        for f in range(1,16):
            active=ids(15^f)
            for trial in range(30):
                b=random_matrix()
                a=zeros(4)
                for i in range(n):
                    rows=[(h(i,j)*b[:,j]).T for j in active]
                    rows.extend([random_matrix()[0,:] for _ in range(3-len(rows))])
                    a[i,:]=nu(Matrix.vstack(*rows)).T
                if all(K(a,j).det()!=0 for j in ids(f)): break
            else:raise AssertionError("No interval witness")
            for j in masks:
                if j&f!=f:continue
                x,y=erase(a,b,0,j)
                if flip:test(y.T,x.T,j,0,'D_Y',f)
                else:test(x,y,0,j,'D_X',f)
    assert len(seen)==490
    print('Rational witnesses, weighted =',weighted,':',len(seen),'distinct profiles')


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Please run without -O.')
    for r,c in product(range(5),repeat=2): profiles(r,c)
    example()
    for w in (False,True): all_witnesses(w)
    rng=Random(371)
    for w in (False,True): cycle(rng,w)
    for n in (4,5,6):
        for i,j in product(range(n),repeat=2): one_missing(n,i,j,rng)
    print('Section 9: 77 weighted single-deletion samples.')
    cyclic()
    print('All checks passed.')
