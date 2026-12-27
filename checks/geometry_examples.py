"""Symbolic checks for episodes 3 and 4. Run python -B -m checks.geometry_examples."""
from collections import Counter
from itertools import combinations, product

from sympy import Matrix, cancel, diag, eye, symbols, zeros, expand, ones


def residual(a, b):
    return (a * b - a.multiply_elementwise(b)).applyfunc(expand)


def unit(n, i, j):
    e = zeros(n)
    e[i-1, j-1] = 1
    return e


def saddle(x, u, y, v):
    return (Matrix([[-2*(1+x),1+x,2+u,1],[0,1,2,1],[0,0,3,1],[0,0,0,1]]),
            Matrix([[1,1,1,y+v],[0,3,2,3*y+2*v],[0,0,1,-1],[0,0,0,2]]))


def bipartite(c, split):
    n = len(c)
    p = Matrix(n, n, lambda i, j: int((i < split) != (j < split)))
    d = diag(*c)
    u = d * p
    return eye(n) + d + u, eye(n) - u


def missed(t, d):
    return (diag(Matrix([[1,t,-t],[t,1,-t],[t,t,1-2*t]]),1),
            diag(Matrix([[1-2*t,-t,d*t],[-t,1-2*t,d*t],[-t,-t,d*(1+2*t)]]),1))


def kernel_matrix(a, j):
    return a - diag(*list(a[:, j-1]))


def geometry():
    x,y,u,v,t,d,s = symbols("x y u v t d s")
    # D041, Section 3. The tangent line and the arc agree only to first order.
    cycle = Matrix([[0,1,0],[0,0,1],[1,0,0]])
    for p in (cycle, cycle.T):
        arc = eye(3) + 2*t/((1+t)*(1+t**2)) * (p+t*p**2)
        assert arc.diff(t).subs(t, 0) == 2*p
        assert residual(arc, arc.subs(t, -t)).applyfunc(cancel) == zeros(3)
        a, b = eye(3)+2*t*p, eye(3)-2*t*p
        assert a*b == eye(3)-4*t**2*p**2
        assert a.multiply_elementwise(b) == eye(3)-4*t**2*p
        assert residual(a, b) == 4*t**2*(p-p**2)
    assert residual(*saddle(x,u,y,v)) == (x*y-u-v)*unit(4,1,4)
    left, right = saddle(0,0,0,0), saddle(1,0,1,1)
    assert 4*residual(*[(a+b)/2 for a,b in zip(left,right)]) == -unit(4,1,4)
    assert residual(*saddle(t,0,t,t*t)) == zeros(4)
    print("01  Saddle, two straight rulings, parabola, chord midpoint OK")

    a,b = bipartite([x,-x,y,-y],2)
    c,e = bipartite([x,-x,y],2)
    assert c == a[:3,:3] and e == b[:3,:3]
    assert residual(c,e) == Matrix([[-x*y,-x*y,0],[x*y,x*y,0],[0,0,0]])
    assert residual(a,b) == zeros(4)
    assert expand(c.det() - (1-x*x+y+x*x*y)) == 0
    assert expand(a.det() - (1-x*x-y*y-3*x*x*y*y)) == 0
    assert e.det().expand() == b.det().expand() == 1
    cases = 0
    for n in range(2,10):
        for p in range(1,n):
            w = symbols(f"w0:{n}")
            q = n-p
            f = residual(*bipartite(w,p))
            assert f == -diag(Matrix(w[:p])*ones(1,p)*sum(w[p:]),
                              Matrix(w[p:])*ones(1,q)*sum(w[:p])).applyfunc(expand)
            cases += 1
    print("02  Preserved blocks, determinants and",cases,"bipartite splittings OK")

    for n in range(3,13):
        es = list(combinations(range(n), 2))
        inc = Matrix(n,len(es),lambda i,j: int(i in es[j]))
        assert inc.rank() == n
        if n==4:
            assert inc*Matrix([s,t,-s-t,-s-t,t,s]) == zeros(4,1)
            assert abs(inc[:,2:].det()) == 2
            X=a.subs({x:t,y:t}).diff(t)
            assert [X[i,j]*X[j,i] for i,j in es] == [0,1,-1,-1,1,0]
    print("03  Edge weights, ranks n=3..12, implicit-function minor OK")

    c,e = missed(t,d)
    assert residual(c,e) == 2*d*t*t*unit(4,3,3)
    assert expand(c.det()-(t-1)**2)==0
    assert expand(kernel_matrix(c,3).det()-2*t*t)==0
    assert c.subs(t,0) == eye(4) and e.subs({t:0,d:0}) == diag(1,1,0,1)
    assert residual(c[:3,:3],e[:3,:3]) == 2*d*t*t*unit(3,3,3)
    X = c.diff(t)
    assert [X[i,j]*X[j,i] for i,j in combinations(range(3),2)] == [1,-1,-1]
    print("04  One wrong cell, determinant, exact intersection OK")

    from coincidence.branches import branch_info
    for mask,expected in [(15,1),(11,2),(3,4)]:
        b = diag(*[(mask>>j)&1 for j in range(4)])
        r = branch_info(eye(4),b)
        assert r["main"] and r["number"]==expected
    assert branch_info(zeros(4),zeros(4))["number"]==31
    from sympy import Rational
    r = branch_info(*missed(Rational(1,5),0))
    assert not r["main"] and r["number"]==1
    print("05  Branch labels for the illustrated points OK")


def labels():
    from sympy import Rational
    for n in range(3,10):
        x = symbols(f"x0:{n-1}")
        z = symbols(f"z0:{n-1}")
        r = Matrix([1+p for p in x]+[2-n-sum(x)])
        A = 2*eye(n) + ones(n,1)*r.T
        B = (2*eye(n)-ones(n))*diag(*z,0)
        assert residual(A,B) == (3*ones(n)-2*eye(n))*diag(*(p*q for p,q in zip(x,z)),0)
    print("07  Independent crossing slices n=3..9 OK")
    cases = 0
    for n in range(3,9):
        I, one = eye(n), ones(n,1)
        for bits in product([0,1], repeat=n):
            s = sum(bits)
            if s == n:
                continue
            off = iter([3]*(n-2)+[-3*(n-2)] if s==1
                       else [Rational(1-s,n-s)]*(n-s))
            r = Matrix([1 if on else next(off) for on in bits])
            assert sum(r)==1 and all(x not in (0,2) for x in r)
            a = 2*I + one*r.T
            b = (2*I-ones(n))*diag(*bits)
            assert residual(a,b)==zeros(n) and a.det()==3*2**(n-1)
            for j,on in enumerate(bits):
                k = kernel_matrix(a,j+1)
                assert k.det() == -r[j]*(2-r[j])**(n-2)*(1-r[j])
                if on:
                    assert k.rank()==n-1
            for i in range(n):
                assert (b-diag(*list(b[i,:]))).rank()==s
            cases += 1
    print("08  Prescribed column supports, kernels and row ranks:",cases,"cases OK")


def count_solutions():
    pairs=list(map(frozenset,combinations(range(4),2)))
    c=Counter()
    for a,b,p,q in product(pairs,repeat=4):
        if all(sum(j in r for r in [a,b,p,q])==2 for j in range(4)):
            c[(a, b)] += 1
    assert sum(c.values())==90
    for a,b in product(pairs,repeat=2):
        assert c[(a,b)]=={0:6,1:2,2:1}[len(a & b)]
    print("06  4 by 4 tables:",sum(c.values()),"= 6*(1+6+4*2) OK")


if __name__ == "__main__":
    geometry()
    count_solutions()
    labels()
