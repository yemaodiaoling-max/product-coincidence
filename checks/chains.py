"""精确复算《三连反例与均匀分界》。依赖 sympy；无浮点判定。"""
from fractions import Fraction as Fr
import sympy as sp

a, b, c, L = sp.symbols("a b c L")
v4 = lambda p: sp.Matrix(4, 4, lambda i, j: p[i ^ j])
had = lambda X, Y: X.multiply_elementwise(Y)

def zero(M, G):
    return all(sp.reduced(sp.numer(sp.together(e)), G.exprs, *G.gens, order=G.order)[1] == 0 for e in M)

# 定理 1：lambda = 1
G = sp.groebner([a + b + c, a*b + b*c + c*a + 1, 3*a*b*c - 2], a, b, c, order="grevlex")
A = v4([1, a, b, c]); B = v4([1] + [-t/(1 + t) for t in (a, b, c)])
assert zero(A*B - had(A, B), G) and zero(B*A - had(A, B), G)
assert zero(A*B*A + had(had(A, B), A), G)
assert zero([A.det() - sp.Rational(7, 3), B.det() + 1], G)
print("4 阶：AB=A∘B，ABA=-A∘B∘A，det A=7/3，det B=-1  通过")

# 整族
G = sp.groebner([a + b + c - (L - 1), a*b + b*c + c*a + 1, sp.expand((L + 2)*a*b*c - (L**2 - L + 2))],
                a, b, c, L, order="grevlex")
B = v4([1] + [L/(1 + t) - 1 for t in (a, b, c)])
assert zero(A*B - L*had(A, B), G) and zero(A*B*A + L**2*had(had(A, B), A), G)
print("一般 lambda 整族  通过")

# 定理 2：Q8 x C3
cyc = {(1, 2): 3, (2, 3): 1, (3, 1): 2}
def unit(u, v):
    if u == 0: return 1, v
    if v == 0: return 1, u
    if u == v: return -1, 0
    return (1, cyc[u, v]) if (u, v) in cyc else (-1, cyc[v, u])
def mul(g, h):
    s, w = unit(g[1], h[1]); return g[0]*h[0]*s, w, (g[2] + h[2]) % 3
E = [(s, u, k) for s in (1, -1) for u in range(4) for k in range(3)]
cos = [Fr(1), Fr(-1, 2), Fr(-1, 2)]
for r in (Fr(1, 2), Fr(-1, 3), Fr(9, 10)):
    p = {g: Fr(1) + (0 if g[1] == 0 else g[0]*r*cos[(g[2] + g[1] - 1) % 3]) for g in E}
    q = {g: 1/p[g] for g in E}
    out = dict.fromkeys(E, Fr(0))
    for g in E:
        for h in E: out[mul(g, h)] += p[g]*q[h]
    assert len(set(out.values())) == 1 and len(set(p.values())) > 1 and min(p.values()) > 0
    print("Q8xC3, r =", r, " 卷积恒定，lambda =", sum(p.values())*sum(q.values())/24)
