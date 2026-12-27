"""Compare the rectangle table with AB - lambda * A * B, then test all loci."""
from itertools import product
from fractions import Fraction as Q

def dependent(a, b):
    return all(a[i]*b[j] == a[j]*b[i] for i,j in [(0,1),(0,2),(1,2)])

def check():
    vectors = [v for v in product(range(-1, 2), repeat=3) if any(v)]
    e1,e2,e3 = ((1,0,0),(0,1,0),(0,0,1))
    for a,b,c,d in [(1,1,1,1),(3,-1,-2,7),(Q(1,2),2,3,-1)]:
        weights = ((1,a),(b,1),(c,d))
        for u,v in product(vectors, repeat=2):
            x,y,z = u
            s,t,w = v
            table = [((0,y,z),(s,t-a*s,w)),((x-b*y,y,z),(s,0,w)),
                     ((x-c*z,y,z),(s,t-d*w,w))]
            for i,j,k in product(range(3),range(2),range(3)):
                col = (u,v)[j]
                assert table[i][j][k] == col[k] - (j==k)*weights[i][j]*col[i]
            p,q,r = (dependent(*row) for row in table)
            assert p == (dependent(u,e1) or dependent(v,(0,y,z)))
            assert q == (dependent(v,e2) or dependent(u,(s,0,w)))
            assert r == dependent(v,(x-c*z,y+d*z,z))
            ax = any(dependent(u,e) and dependent(v,e) for e in (e1,e2))
            assert (p and r) == ax == (q and r)
            assert (p and q) == ((dependent(u,e1) and not w) or
                                 (dependent(v,e2) and not z) or
                                 (dependent(u,e3) and dependent(v,e3)))
    print("Rectangle table and dependence loci checked on 2,028 rational pairs.")

if __name__ == "__main__":
    check()
