"""Check C4 by direct projective summation and over C by Chern classes.
Python 3, standard library. No symbolic algebra dependencies.
"""
from itertools import product, combinations
from collections import defaultdict

def projective(n,q):
    for i in range(n):
        for tail in product(range(q),repeat=n-i-1):
            yield (0,)*i+(1,)+tail
def line(x,q):
    b=next(v for v in x if v%q)
    return tuple(v*pow(b,-1,q)%q for v in x)
def H(i,j,x,q):
    return tuple((v-(k==j)*x[i])%q for k,v in enumerate(x))
def count(n,q,edges):
    pts=list(projective(n,q))
    # For fixed columns sum choices of each of the two independent rows.
    counts=[(q**(n-2)-1)//(q-1),(q**(n-1)-1)//(q-1)]
    imgs=[[[line(edges(i,j,x),q) for x in pts] for j in range(2)] for i in range(2)]
    return sum(counts[a==b]*counts[c==d] for a,c in zip(*[z[0] for z in imgs])
               for b,d in zip(*[z[1] for z in imgs]))
def generic_euler(n):
    # Integrate c(T ambient) times product of h_edge / (1+h_edge) by coefficient extraction.
    from math import comb
    def mul(poly,terms):
        out=defaultdict(int)
        for a,c in poly.items():
            for b,d in terms.items():
                new=tuple(x+y for x,y in zip(a,b))
                if max(new)<n:out[new]+=c*d
        return out
    p={(0,)*4:1}
    for i in range(4):
        p=mul(p,{tuple(k*(j==i) for j in range(4)):comb(n,k) for k in range(n)})
    for i,j in product(range(2),range(2,4)):
        p=mul(p,{tuple(a*(k==i)+b*(k==j) for k in range(4)):(-1)**(a+b-1)*comb(a+b,a)
                 for a,b in product(range(n),repeat=2) if a+b})
    return p[(n-1,)*4]
def core_count(n,a,b):
    # All edges between 2 rows and b columns form a sink. Other edges point into it.
    # Sum over orientations of this small core explicitly.
    return sum(1 for bits in product(range(2),repeat=b) if sum(bits)==a)
if __name__=='__main__':
    for n in range(3,8):
        assert core_count(n,1,2)==2 and core_count(n,1,3)==3
        c=generic_euler(n)
        assert c==(n-1)**4+n-1
        print('n =',n,'smooth C4 Euler characteristic',c)
    for n,q in [(4,5),(4,7),(5,7)]:
        S=lambda d:(q**(d+1)-1)//(q-1)
        a=count(n,q,lambda i,j,x:H(i,j+2,x,q))
        b=count(n,q,lambda i,j,x:tuple((k+1)*v%q for k,v in enumerate(x)) if i==j==1 else x)
        assert a==S(n-2)**4+q**(2*(n-2))*(S(n-2)-1)
        assert b==S(n-2)**4+q**(2*(n-2))*(n-1)
        print('n,q =',n,q,'original',a,'split diagonal cycle',b)
