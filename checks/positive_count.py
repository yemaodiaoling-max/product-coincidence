"""Exact rational certificate of four simple positive completions at lambda=1000.
Only SymPy is needed. Run without -O."""
import sympy as sp
from itertools import combinations

CENTERS=[
[4011273844446166625403974970005070009000,5024083797953896464145833366600999143399,15058192591708526208347724288192619199206,5024083798059319871724525363255963813111],
[6109755076537400743755380576392022429428,9051221759683495462364000925189019570264,999991992479902212611042221096438985262755796703,999993994965799888499662370981533454542124269486],
[999991980420802617142199475439106600744369786444,999997665214571810760769991347959602444983339350,4007300826910558743418994206752340024245234886,9055401792278752329304803219454290989840],
[999984863098827398133300035674925251464536499249,999996518991836052681835776236300179227141831940,999983972734614444867823114062038799154395436874,716218878912226692486314596522728155574846237169]]
s=sp.symbols('s1:5')
I=range(4)
t=sp.Rational(1,1000)
C=sp.Matrix([[0,1,1-t**3,2],[1,0,2,2],[12,2,0,1],[2,2,1,0]])
r=sp.Rational(1,10**25)
def system(j):
    d=sp.diag(*(s[i] if i==j else C[i,j]-s[i] for i in I))
    weights=sp.diag(*(t*t/(1-t) if i==j else t for i in I))
    return d-weights*C

def bound(f,order):
    # Maximum absolute row sum of the k-th derivative on |s_i|<=1.
    return sum(abs(a)*sum(e)*(1 if order==1 else (sum(e)-1))
               for e,a in sp.Poly(f,*s).terms())

def check():
    roots=[sp.Matrix(v)/10**48 for v in CENTERS]
    for v,w in combinations(roots,2):
        assert max(map(abs,v-w))>2*r
    M=[system(j) for j in I]
    F=sp.Matrix([a.det(method="domain-ge").expand() for a in M])
    J=F.jacobian(s)
    L=max(bound(f,2) for f in F)
    cols=[a.adjugate()[:,j] for j,a in enumerate(M)]
    norms=[sp.Matrix([bound(p,1) for p in col]) for col in cols]
    for v in roots:
        assert min(v)>r and max(v)+r<1
        sub=dict(zip(s,v))
        Y=J.xreplace(sub).inv()
        assert max(map(abs,Y*F.xreplace(sub)))<r/4
        assert max(sum(map(abs,Y.row(i))) for i in I)*L*r<sp.Rational(1,4)
        for col,norm in zip(cols,norms):
            assert min(col.xreplace(sub)-r*norm)>0
        print("certified s =",[float(z) for z in v])
    print("At least four at 1000. Large-lambda bound =",4*max(sum(C.row(i)) for i in I)/t**3)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Use Python without -O")
    check()
