"""Exact matrix, velocity and finite counting checks for 99. Requires SymPy.
These checks do not certify the induction in 98.
"""
from itertools import product
from sympy import Matrix, symbols, diag, zeros, Rational, simplify

if not __debug__:
    raise RuntimeError('Run without -O')

x, y, u, v, w, a, b, p, q, X, Y, U = symbols('x y u v w a b p q X Y U')
A = Matrix([[-2*(1+x), 1+x, 2+u, 1], [0, 1, 2, 1],
            [0, 0, 3, 1], [0, 0, 0, 1]])
B = Matrix([[1, 1, 1, y+v], [0, 3, 2, 3*y+2*v],
            [0, 0, 1, -1], [0, 0, 0, 2]])
r = 1 + w
C = Matrix([[1+x, -1+x, 1, x], [1, 1, 0, 1],
            [1, 1, 1, 2], [1, 1, 0, 3]])
D = Matrix([[-r, 1, 1, y], [-r, 1, -1, -y],
            [-r, -1, -1, -2*y], [r, -1, 0, -y]])

def residual(P, Q):
    return (P*Q - P.multiply_elementwise(Q)).applyfunc(simplify)

E = zeros(4)
E[0, 3] = 1
assert residual(A, B) == (x*y-u-v)*E
assert residual(C, D) == (-2*x*y)*E
assert (A.det()+6*(1+x)).expand() == 0 and B.det() == 6
assert C.det() == 4 and (D.det()+4*y*r).expand() == 0
assert (C-diag(*C[:, 3])).det() == -2*x
assert residual(A, B).subs({x:Rational(1,2),y:Rational(1,2),u:0,v:Rational(1,2)}) == -E/4
Bs = B.subs(v,x*y-u)
assert [4-(A-diag(*A[:,j])).rank() for j in range(4)] == [1,1,1,2]
assert [4-(Bs-diag(*Bs[i,:])).rank() for i in range(4)] == [2,1,1,1]

R, S = Matrix(4,4,symbols('R:16')), Matrix(4,4,symbols('S:16'))
J = residual(R,S).reshape(16,1).jacobian([*R,*S])
at_origin = {x:0, y:0, u:0, v:0}
assert J.subs(dict(zip([*R,*S],[*A,*B]))).subs(at_origin).rank() == 16

def path(targets):
    i,j,c,d = x,y,u,x*y-u
    for index, z in enumerate(targets):
        if index%2 == 0:
            i, c = z, z*j-d
        else:
            j, d = z, z*i-c
        assert simplify(i*j-c-d) == 0
    return i,j,simplify(c),simplify(d)

assert path([x+a,y+b,x,y]) == (x,y,u-a*b,a*b-u+x*y)
assert path([p,(U-u-y*(p-x))/(X-p),X,Y]) == (X,Y,U,X*Y-U)
incidence = Matrix([[0,1,0,0],[1,0,1,0],[1,0,0,1],[0,1,1,1]])
assert incidence.det()==2
assert abs(Matrix([[1,1,0],[1,0,1],[0,1,1]]).det())==2
assert incidence*Matrix([-a-b,-a-b,b,a]) == Matrix([-a-b,-a,-b,0])

def diagonal(mask):
    return diag(*[(mask>>i)&1 for i in range(4)])

def count(s):
    return bin(s).count('1')

for i,j in product(range(16), repeat=2):
    assert residual(diagonal(i),diagonal(j)) == zeros(4)
    number = 1 + sum((k&m)==m for m in (i,j) for k in range(15))
    assert number == 2**(4-count(i))+2**(4-count(j))-1
same = sum(count(i^j)==1 for i in range(16) for j in range(i))
across = sum(count(i)==count(j)==3 for i,j in product(range(15),repeat=2))
assert same == 32 and across == 16
print('Verified both slices, generic nullities, smoothness, midpoint, area, four moves,')
print('two velocity minors, 256 diagonal pairs and 80 edges in the label graph.')
