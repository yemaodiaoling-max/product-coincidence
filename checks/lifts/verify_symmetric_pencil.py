"""Exact tests with SymPy. Run python -B -m checks.lifts.verify_symmetric_pencil."""
from random import Random
from .symmetric_pencil import Matrix,eye,zeros,F,frame,edge,coefficients,swap,solutions,recover,cancel

EXAMPLE=([([0,1,0],[1,-1,1],1),([0,1],[1,-1],1)],(-1,1,1,1))


def verify(Z):
    (A0,A1,B0,B1,d),p=coefficients(Z,True)
    n=A0.rows
    tail=eye(n)[:,-1]*eye(n)[-1,:]
    factor=p["h"]**2/(4*p["a"])
    assert A1.rank()==B1.rank()==2
    assert F(A0,B0)==-d*factor*tail and F(A1,B1)==factor*tail
    assert F(A1,B0)+F(A0,B1)==zeros(n)
    assert swap(swap(Z))==Z
    assert coefficients(swap(Z))==(B0.T,B1.T,A0.T,A1.T,d)
    for w in [0,2]:
        assert recover(A0+w*A1,B0+w*B1)==(Z,w)
    return d


def sample(n,rng):
    # Construct generic rational visible data with moderate coefficient heights.
    m=n-2
    B=[Matrix([rng.randint(-4,4) for _ in range(n)]) for _ in range(m)]
    A=[frame(n,i,B)*Matrix([rng.choice([-2,-1,1,2]),rng.randint(-4,4)]) for i in range(m)]
    rows=[]
    for i in range(m):
        P,Q=frame(n,i,B[:i]),frame(n,i,A[:i])
        M=edge(P,Q,i,i)
        x=A[i][i:,:]
        rows.append((list(x)[:-1],list(B[i])[i:-1],(x.T*M)[-1]))
    Z=rows,(-2,3,2,-1)
    (A0,A1,B0,B1,d)=coefficients(Z)
    assert A0[:m,:]==Matrix.hstack(*A).T
    assert B0[:,:m]==Matrix.hstack(*B)
    return Z


def main():
    if not __debug__:raise RuntimeError('Assertions required')
    d=verify(EXAMPLE)
    assert 400*d==171
    pair=solutions(EXAMPLE)
    for A,B in pair:
        assert F(A,B).applyfunc(cancel)==zeros(4)
        z,w=recover(A,B)
        assert z==EXAMPLE and w**2==d
    assert F(pair[0][0]-pair[1][0],pair[0][1]-pair[1][1]).rank()==1
    print("PASS both exact endpoints, change of chart, delta=1, inverse")
    rng=Random(314)
    for n in range(4,10):
        for attempt in range(60):
            try: Z=sample(n,rng)
            except (ValueError,ZeroDivisionError):continue
            verify(Z)
            print("PASS order",n,"coefficient identities, symmetry, inversion")
            break
        else:raise RuntimeError("No admissible sample")


if __name__=="__main__": main()
