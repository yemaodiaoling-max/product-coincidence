"""Exact rational checks for the block and comparison formulas. SymPy only."""
from itertools import permutations, product
from random import Random
from sympy import I, Rational, sqrt
from .block_pencil import (block,full,pack,unpack,read_chart,transpose_out,dual,
                         eye,zeros,F,Matrix,cancel)
from .verify_symmetric_pencil import EXAMPLE
from .symmetric_pencil import coefficients

SEED=Matrix([[1,4,0,1],[-1,1,1,3],[1,-1,3,1],[1,3,0,6]])


def perm(res,p):
    return tuple(H.extract(p,p) for H in res[:4])+(res[4],)


def verify(Z,literal=False):
    n=Z.rows
    data,p,q,side=unpack(Z)
    assert pack(data,p,q,side)==Z
    res,details=full(Z,details=True)
    A,X,B,Y,d=res
    unit=eye(n)[:,q]*eye(n)[q,:]
    c=details["gamma"]
    assert F(A,B)==-d*c*unit and F(X,Y)==c*unit and c!=0
    assert F(A,Y)+F(X,B)==zeros(n)
    assert X.rank()==Y.rank()==2
    assert full(Z.T)==transpose_out(res)
    assert block(dual(data))==transpose_out(block(data))
    assert dual(dual(data))==data
    if literal:assert full(Z,giant=True)==res
    for w in (0,2):
        assert read_chart(A+w*X,B+w*Y,p,q,side)==(Z,w)
    return res


def candidate(n,rng):
    return Matrix(n,n,lambda i,j:rng.randint(-18,18))


def main():
    if not __debug__: raise RuntimeError("Assertions required")
    res=verify(SEED,True)
    assert res==coefficients(EXAMPLE)
    for perm4 in permutations(range(4)):
        for Z,reference in [(SEED,res),(SEED.T,transpose_out(res))]:
            assert full(Z.extract(perm4,perm4))==perm(reference,perm4)
    A,X,B,Y,d=res
    assert d==Rational(171,400)
    for w in (sqrt(d),-sqrt(d)):
        assert F(A+w*X,B+w*Y).applyfunc(cancel)==zeros(4)
        assert read_chart(A+w*X,B+w*Y,2,3)==(SEED,w)
    print("PASS: sequential chart, endpoints, literal inverse and 24 permutations x 2 sides")
    data=unpack(SEED)[0]
    for eps in product((1,-1),repeat=3):
        for side in (-1,1):
            new=data[:3]+(eps[0],1,eps[1],eps[2])
            assert unpack(pack(new,1,0,side))==(new,1,0,side)
            complex_data=data[:3]+(eps[0]*I,1,eps[1]*(1+2*I),eps[2]*(2-I))
            assert unpack(pack(complex_data,1,0,side))==(complex_data,1,0,side)
    print("PASS: all coding sectors on ordered real and complex entries")
    rng=Random(852)
    for n in range(4,10):
        for _ in range(50):
            Z=candidate(n,rng)
            try:res=verify(Z,n<=6)
            except (ValueError,ZeroDivisionError): continue
            ix=list(range(n))
            for _ in range(3):
                rng.shuffle(ix)
                assert full(Z.extract(ix,ix))==perm(res,ix)
            print("PASS: order",n,"permutation / transpose / coefficients / inverse")
            break
        else: raise RuntimeError("no valid sample")
    a,x,b,y,d=block((Matrix([[1,1],[3,-3]]),Matrix([[-1,1],[-1,3]]),
                     Matrix([[-1,-1],[-2,3]]),2,3,-2,5))
    assert sqrt(d).is_Rational
    A,B=a+sqrt(d)*x,b+sqrt(d)*y
    assert F(A,B)==zeros(4)
    tables=set()
    for p,q in permutations(range(4),2):
        for s in (-1,1):
            W,w=read_chart(A,B,p,q,s)
            A0,A1,B0,B1,dd=full(W)
            assert cancel(w*w-dd)==0 and (A0+w*A1-A).applyfunc(cancel)==zeros(4) and (B0+w*B1-B).applyfunc(cancel)==zeros(4)
            tables.add(tuple(W))
    assert len(tables)==24
    print("PASS: one exact solution from",len(tables),"distinct marked coordinate tables")

if __name__=="__main__":main()
