"""Exact identities for note 19. Run with Python 3 and SymPy, without -O."""
from math import comb, factorial
import sympy as sp

if not __debug__:
    raise RuntimeError("Enable assertions")

def convolution(p, q):
    n = len(p)
    return [sum(p[(i-j) % n]*q[j] for j in range(n)) for i in range(n)]

def check_family(p, q, r, alpha, relation, var):
    """Reduce each polynomial residual over Q(t) modulo the given monic quadratic."""
    residuals = [sum(p)-1, sum(q)-1, sum(r)-1, sum(a*b for a,b in zip(p,q))-alpha]
    residuals += [a*b-alpha*c for a,b,c in zip(p,q,r)]
    residuals += [x-y for x,y in zip(convolution(p,q),r)]
    for value in residuals:
        assert sp.rem(sp.expand(value), relation, var) == 0, value

t, a, b, c, d, k = sp.symbols("t a b c d k")
r = [t] + [(1-t)/4]*4
S = 1-4*t+5*t*t
P = lambda z: [z]+[(1-z)/4]*4
check_family(P(a),P(S-a),r,t,a*a-S*a+t*t,a)
C = (1-t)/2-b
check_family([t,b,C,C,b],[t,C,b,b,C],r,t,b*b-(1-t)*b/2+t*(1-t)/4,b)
R = convolution([a,b,c,c,b],[d,k/b,k/c,k/c,k/b])
assert sp.cancel(R[1]-R[2]-(b-c)*(d-a*k/(b*c))) == 0
assert sp.expand(S-2*t-(1-t)*(1-5*t)) == 0
print("Five faces: two symbolic families and exhaustive split identity OK")

s = sp.symbols("s")
p, q = [2]+[1]*5, [s]+[1]*5
for u,v,w in zip(convolution(p,q),p,q):
    assert sp.rem(u-(s+6)*v*w, 2*s*s+10*s-5, s) == 0
assert sp.expand((s+6).subs(s,(sp.sqrt(35)-5)/2)-(7+sp.sqrt(35))/2) == 0
print("Six faces: weights and mean OK")

def check_pair(A,B):
    assert A*B == A.multiply_elementwise(B)

def minors(A):
    return [(A-sp.diag(*A[:,j])).minor(j,j) for j in range(A.rows)]

M = sp.Matrix
check_pair(M([[3,6],[0,1]]),M([[5,4],[0,2]]))
check_pair(M([[15,4,8],[8,15,4],[4,8,15]]),M([[5,4,-8],[-8,5,4],[4,-8,5]]))
A,B = M([[1,-2,0],[0,1,-1],[0,0,1]]),M([[1,sp.Rational(2,3),1],[0,1,sp.Rational(1,2)],[0,0,1]])
check_pair(A,B)
assert all(minors(A)) and minors(B.T)[0] == 0
A,B = M([[198,90,135],[90,350,225],[135,225,225]]),M([[-55,-45,30],[45,27,-18],[-30,18,-2]])
check_pair(A,B)
assert A.is_symmetric() and all(minors(A)) and all(minors(B.T))
assert B+B.T == 2*sp.diag(*B.diagonal()) and all(B.diagonal())
print("Matrix examples and counterexamples OK")

D = [1,0]
for n in range(2,51):
    D.append((n-1)*(D[-1]+D[-2]))
    if n < 3:
        continue
    H = [comb(n,j)*D[n-j] for j in range(n+1)]
    K = [comb(n,j)*(D[n-j]-1) for j in range(n-1)] + [n,2**n-2*n]
    assert sum(K) == sum(H) == factorial(n)
    assert sum(abs(x-y) for x,y in zip(H,K)) == 2*(2**n-n-1)
    if n == 5:
        print("n=5: K =", K, "H =", H)
print("Branch count arithmetic n=3..50 OK (not a proof of geometric multiplicity)")
