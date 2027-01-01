"""Check the corrected zero-frequency identities and Euclidean divisions over F_11."""

from sympy import Matrix, Poly, rem, symbols

zz, yy, th, gg, mm, nn, dd, ee, ff, hh = symbols("z y q g m n d e f h")

def poly(expr, var):
    return Poly(expr, var, modulus=11)

def verify(expr):
    reduced = rem(expr, th**2 + th + 1, th)
    assert Poly(reduced, th, gg, mm, nn, dd, ee, ff, hh, yy,
                modulus=11).is_zero

kap, num, rr = 4*zz - 8, 2*zz + 1, 7*zz
ll = kap**2
base = ll - rr
delta = base**2 - 8*num**2
raw = (8*num**2 + rr*base)*delta - 8*ll*num**2*(2*base - num)
seventh = poly(zz**7 + 3*zz**6 + zz**5 + 6*zz**4
               + 2*zz**3 + 4*zz**2 + 10*zz + 7, zz)
assert poly(raw, zz) == 6*seventh
left, right = seventh, seventh.diff().monic()
for scale in (3, 6, 2, 5, 8, 9):
    residue = left.rem(right)
    assert int(residue.LC()) % 11 == scale
    left, right = right, residue.monic()
assert right.is_one and seventh.gcd(seventh.diff()).is_one

def wave(const, pos, neg):
    return [const + pos*th**idx + neg*th**((-idx) % 3)
            for idx in range(3)]

def lift(coords, sign, center=0):
    first, second, third = coords
    return [center, first, second, sign*third, third,
            sign*second, sign*first]

odd = lift(wave(gg, mm, nn), -1)
weight = lift(wave(dd, ee, ff), -1)
even = lift([gg, mm, nn], 1, hh)
shift = lift([2*mm-hh, 2*nn-hh, 2*gg-hh], -1)

def conv(row, pos):
    return (sum(weight[col]*row[(pos-col) % 7] for col in range(7))
            - weight[pos]*row[-pos])

alpha, beta = 6*(3*th-1), 6*(3*th**2-1)
table = Matrix([[gg, nn, mm], [mm, gg, alpha*nn],
                [nn, beta*mm, gg]])
const, pos, neg = table*Matrix([dd, ee, ff])
expected = wave(2*const, 2*th**2*pos, 2*th*neg)
verify(conv(odd, 0) + 6*const)
for idx, dist in enumerate((1, 2, 4)):
    verify(conv(odd, dist) - expected[idx])
    verify(conv(shift, 2*dist % 7) + 2*conv(even, dist))
verify(table.det() - (gg**3 + beta*mm**3 + alpha*nn**3 - 8*gg*mm*nn))

pp, qq = 1-th**2, 1-th
ap, aq = 1+pp*yy, 1+qq*yy
bp, bq = 1+(9-5*pp)*yy, 1+(9-5*qq)*yy
prod_a, prod_b = 1+3*yy+3*yy**2, 1+3*yy-yy**2
verify(ap*aq - prod_a)
verify(bp*bq - prod_b)
verify(4*alpha*ap*bq + 4*beta*aq*bp - 1 - 4*yy)

cube = poly(prod_b**2 + 5*prod_a*(1+4*yy-8*prod_b), yy)
last = poly(4*(prod_b-(1+yy)*prod_a)**2
            + 3*yy*prod_b*(prod_b-(1+3*yy)*prod_a), yy)
quartic = poly(8*yy**4 + 5*yy**3 + 8*yy**2 + yy + 6, yy)
quadratic = poly(yy**2 - yy + 1, yy)
assert cube == poly(yy**3 + 5*yy**2 - yy - 1, yy)
assert last == poly(yy**2, yy)*quartic
assert quartic.rem(cube) == 4*quadratic
assert cube.rem(quadratic) == poly(4*(yy+1), yy)
assert cube.gcd(last).is_one
