"""Two rational order-four pencils and their finite-field certificates."""

from itertools import product
from sympy import Matrix, Poly, eye, zeros, symbols

tt = symbols("t")

def unpack(text):
    return Matrix([list(map(int, row)) for row in text.split()])

def quad(vec):
    return vec[0]*vec[3] - vec[1]*vec[2]

def check(pval, qval, prime, order, ftext, gtext, xtext, ytext):
    rr = pval*qval - 1
    rows = Matrix([[-pval, 1, rr, 0], [1, -qval, 0, rr]])
    bases = [
        Matrix([[-rr*(qval+2), -rr], [-rr, 0], [1, 0], [1, 1]]),
        Matrix([[-rr, 0], [-rr*(pval+2), -rr], [1, 1], [1, 0]]),
        Matrix([[1, -qval], [pval, -1], [1, -qval-1], [1, 0]]),
        Matrix([[qval, -1], [1, -pval], [1, 0], [1, -pval-1]])
    ]
    ident = eye(4)

    def edge(row, col):
        return ident - ident[:, col]*ident[:, row].T

    for col, basis in enumerate(bases):
        eq = Matrix.vstack(*(rows[row, :]*edge(row, col)
                             for row in range(2)))
        assert eq*basis == zeros(2, 2)
        assert eq.rank() == basis.rank() == 2

    def form(row):
        result = zeros(4, 4)
        for bits in product(range(2), repeat=4):
            cols = [edge(row, col)*bases[col][:, bit]
                    for col, bit in zip(order, bits)]
            result[bits[0]+2*bits[1], bits[2]+2*bits[3]] = (
                -int(Matrix.hstack(*cols).det()) % prime
            )
        return result

    if prime == 5:
        # Use least nonnegative representatives before taking this integer determinant.
        reduced = Matrix.hstack(*[edge(2, col)*bases[col][:, 0]
                                  for col in order]).applyfunc(lambda x: x % 5)
        assert reduced.det() == -1
    first, second = form(2), form(3)
    assert first == unpack(ftext) and second == unpack(gtext)
    poly = lambda expr: Poly(expr, tt, modulus=prime)
    cubic = poly(tt**3 + 4*tt**2 + 4*tt + 4 if prime == 7
                 else tt**3 - tt**2 - tt - 1)
    full = poly(tt)*cubic
    pencil = first + tt*second
    assert cubic.is_irreducible
    assert int(second.det()) % prime == (1 if prime == 7 else 3)
    assert poly(pencil.det()) == full.mul_ground(int(second.det()))

    def kernel(text, action):
        coeff = unpack(text).T
        assert int(coeff.det()) % prime != 0
        vec = coeff*Matrix([1, tt, tt**2, tt**3])
        assert all(poly(val).rem(full).is_zero for val in action*vec)
        return coeff

    def remainder(coeff):
        base = coeff[:, 0]
        rest = coeff[:, 1:]*Matrix([1, tt, tt**2])
        polar = quad(base+rest) - quad(base) - quad(rest)
        disc = poly(polar**2 - 4*quad(base)*quad(rest)).rem(cubic)
        assert not disc.is_zero
        return tuple(int(disc.nth(deg)) % prime for deg in range(3))

    left = kernel(xtext, pencil.T)
    if prime == 7:
        right = kernel(ytext, pencil)
        assert quad(left[:, 0]) % prime == quad(right[:, 0]) % prime == 0
        assert remainder(second.T*left) == (2, 3, 3)
        assert remainder(second*right) == (6, 5, 3)
    else:
        right0 = Matrix([2, 2, 1, 1])
        assert all(val % prime == 0 for val in first*right0)
        assert all(quad(vec) % prime == 0 for vec in
                   (right0, second*right0, second.T*left[:, 0]))
        assert remainder(left) == (2, 3, 0)

check(2, 3, 7, [0, 1, 2, 3],
      "4143 0064 4312 1364", "4456 3324 2346 1326",
      "1554 1555 3415 4301", "6524 6452 4626 4244")

check(3, 1, 5, [0, 3, 1, 2],
      "1012 3442 2140 3344", "1142 3422 1423 1143",
      "4013 4100 4130 4343", None)
