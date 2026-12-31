"""Exact regression checks for the square and cube preprint. Python 3.11+, no dependencies."""
from fractions import Fraction as Q
from itertools import product
from math import factorial

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)

def graph_ok(a):
    for i,row in enumerate(a):
        for j,v in enumerate(row):
            mid=[k for k,x in enumerate(row) if x and a[k][j]]
            if len(mid)!=int(v!=0): return False
            if mid:
                k=mid[0]
                if not (row[k]==a[k][k]==a[k][j]==v): return False
    return True

def real(n,alphabet):
    total=pair=only=0
    for f in product(alphabet,repeat=n*n):
        total+=1
        a=tuple(f[k:k+n] for k in range(0,n*n,n))
        power=mul(a,a)
        if power!=tuple(tuple(x*x for x in row) for row in a): continue
        cube=mul(power,a)
        if cube!=tuple(tuple(x**3 for x in row) for row in a):
            only+=1
            continue
        pair+=1
        assert graph_ok(a)
        power=cube
        for r in range(4,n+4):
            power=mul(power,a)
            assert power==tuple(tuple(x**r for x in row) for row in a)
    print(n,total,pair,only)

def complex_case(n):
    # Newton identities, independent of the formal logarithm in the proof.
    m=n-2
    u=-(m+1)
    e=[Q(1)]+[Q(u**(k-1)*(u+k),factorial(k)) for k in range(1,m+1)]
    p=[Q(0)]
    for k in range(1,n+1):
        p.append(sum((-1)**(j-1)*e[j]*p[k-j] for j in range(1,min(k-1,m)+1))
                 +((-1)**(k-1)*k*e[k] if k<=m else 0))
    assert all(x==1 for x in p[2:n])
    assert p[n]==1-Q((n-1)**(n-1),factorial(n-1))!=1

if __name__=='__main__':
    if not __debug__: raise SystemExit('Run without -O')
    real(2,range(-4,5))
    real(3,(-1,0,1))
    real(4,(0,1))
    for n in range(3,81): complex_case(n)
    print("Exact complex power sums passed for orders 3 through 80.")

