"""Check the block family by exact quadratic-field arithmetic for n=4,...,10.
For larger orders check just the two coefficient formulas and nonvanishing.
Run with Python 3 without -O. No modules beyond the standard library.
"""
from fractions import Fraction as F


def pair(x):
    return x if isinstance(x, tuple) else (x, F(0))


def plus(x, y):
    a,b = pair(x)
    c,d = pair(y)
    return (a+c, b+d)


def minus(x, y):
    return plus(x, times(-1,y))


def times(x, y):
    a,b = pair(x)
    c,d = pair(y)
    return a*c-rad*b*d, a*d+b*c


def inv(x):
    a,b = pair(x)
    norm = a*a+rad*b*b
    return a/norm, -b/norm


def nz(x):
    return any(pair(x))


def rank(rows):
    pivots = {}
    for row in rows:
        row = {i:pair(x) for i,x in enumerate(row) if nz(x)}
        while row:
            j = min(row)
            if j not in pivots:
                scale = inv(row[j])
                pivots[j] = {i:times(scale,x) for i,x in row.items()}
                break
            f = row[j]
            for i,x in pivots[j].items():
                y = minus(row.get(i,0), times(f,x))
                if nz(y):
                    row[i] = y
                else:
                    row.pop(i,None)
    return len(pivots)


def verify(k,l,full):
    global rad
    a,b = F(1,2*k),F(1,2*l)
    C,D = (k-1)*a*a,(l-1)*b*b
    H = 1+a*D+b*C
    t = 1-D/k
    s = t*(1-C/l)/H
    assert F(9,10)<s<1
    f = F(l//2,l)
    q = F(k//2,k-k//2)
    alpha, beta = s+f-1, s-f
    prod = (1-s)/(s*q)
    lhs = (q-1)*(1-s)/q
    re = lhs/(2*alpha)
    rad = (4*alpha*beta*prod-lhs*lhs)/(4*alpha*alpha)
    assert rad > 0
    x = (re, F(1))
    y = times(1/beta, minus(lhs, times(alpha,x)))
    assert times(x,y) == pair(prod)

    def w(i,j):
        return times(t,plus(1,times(1 if j<k//2 else -q,x if i<l//2 else y)))

    for i in (0,l-1):
        assert plus(times(k//2,w(i,0)),times(k-k//2,w(i,k-1))) == pair(k-D)
    for j in (0,k-1):
        assert times(H,plus(times(l//2,inv(w(0,j))),
                     times(l-l//2,inv(w(l-1,j))))) == pair(l-C)
    v1,v2 = times(w(0,0),w(l-1,k-1)), times(w(l-1,0),w(0,k-1))
    assert nz(minus(v1,v2)) and nz(plus(v1,v2))
    if not full:
        return
    n = k+l
    A,B = [],[]
    for i in range(n):
        if i<k:
            A.append([F(i==j)-a for j in range(k)]+[1]*l)
            B.append([F(i==j)+a for j in range(k)]+[1]*l)
        else:
            A.append([minus(1,w(i-k,j)) for j in range(k)]
                     +[F(i==j)+b for j in range(k,n)])
            B.append([minus(1,times(H,inv(w(i-k,j)))) for j in range(k)]
                     +[F(i==j)-b for j in range(k,n)])
    assert rank(A)==rank(B)==n and all(nz(u) for row in A+B for u in row)
    jac = []
    for i in range(n):
        for j in range(n):
            row = [0]*(2*n*n)
            val = 0
            for h in range(n):
                val = plus(val,times(A[i][h], B[h][j]))
                row[i*n+h] = minus(B[h][j], B[i][j] if h==j else 0)
                row[n*n+h*n+j] = minus(A[i][h], A[i][j] if h==i else 0)
            assert val==times(A[i][j],B[i][j])
            jac.append(row)
    defect = n*n-rank(jac)
    assert defect==(k-1)*(l-1)
    print(n, "partition", k,l, "Jacobian corank", defect)


for n in range(4, 151):
    splits = range(2,n-1) if n<=10 else sorted({2,n//2,n-2})
    for k in splits:
        verify(k,n-k,n<=10)
print("PASS: all splits through order 10, selected coefficient checks through order 150")
