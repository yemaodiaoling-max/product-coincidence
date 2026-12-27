"""Numerical examples for note 31, using mpmath only.

Run e.g. python -m coincidence.rank_pairs 5 2 5 --digits 35
The analytic proof, not the rounded output or solver convergence, proves existence.
The function generate(n,r,s) returns two mp.matrix objects at working precision.
"""
from argparse import ArgumentParser
from mpmath import mp


def check(A, B, r, s):
    n = A.rows
    C = A*B
    scale = max(abs(A[i,j]*B[i,j]) for i in range(n) for j in range(n))
    residual = max(abs(C[i,j]-A[i,j]*B[i,j]) for i in range(n) for j in range(n))/scale
    cutoff = mp.mpf(10)**(-int(mp.dps*0.48))

    def rank(M):
        sig = mp.svd(M,compute_uv=False)
        return sum(t > sig[0]*cutoff for t in sig)

    found = (rank(A),rank(B),rank(C))
    if found != (r,s,min(r,s)) or residual >= cutoff or min(abs(v) for v in list(A)+list(B)) <= cutoff:
        raise ArithmeticError("Ill-conditioned numerical test. Try more precision or a smaller order.")
    return found,residual


def block_lift(P, Q, w):
    ids = [i for i,m in enumerate(w) for _ in range(m)]
    return tuple(mp.matrix([[M[i,j] for j in ids] for i in ids]) for M in (P,Q))


def two(n):
    p,q = n-2,2
    t = p*q
    u,v = p*(q-1),q*(p-1)
    L = t*(u+v)+(p-1)*(q-1)
    h = (L-mp.sqrt(L*L-4*t*t*u*v))/(2*t)
    b,c = p-h/(q-1),q-h/(p-1)
    return block_lift(mp.matrix([[1,b],[c,1]]),mp.matrix([[q*b,q*b],[1-p,b-p]]),[p,q])


def lifted(n, r, k):
    p,M = k-1,n-1
    w = [n-k+1]+[1]*(k-1)
    h = [1+mp.mpf(i)/p for i in range(p-1)]
    h.append(-mp.fdot(w[:p-1],h))
    z = [u/(2*M) for u in h]
    y = [1-u/M for u in z]+[mp.mpf(0)]
    t = mp.mpf(10)**(-4*k)
    rho = [mp.mpf(1)]*p+[t]
    # To keep the proof's perturbation small even when the Jacobian is ill-conditioned.
    bump = mp.mpf(10)**(-10*k) if r>2 else mp.mpf(0)
    perturb = [bump if 1 <= i <= r-2 else mp.mpf(0) for i in range(k)]

    def evaluate(params, want_pair=False):
        u = list(params[:p])+[mp.mpf(1)]
        v = [mp.mpf(1)]*p+[params[-1]]
        f = []
        if want_pair:
            A,B = mp.matrix(k,k),mp.matrix(k,k)
        for j in range(k):
            den = [(u[i]-rho[i]*y[j])*v[j]+perturb[i]*((i==j)-w[i]) for i in range(k)]
            a = [w[i]*v[i]/den[i] for i in range(k)]
            ay = [a[i]*y[i] for i in range(k)]
            # diag(den) minus a rank-two matrix. Its small determinant is f[j].
            e,g = 1-mp.fdot(a,u),mp.fdot(a,rho)
            l,d = -mp.fdot(ay,u),1+mp.fdot(ay,rho)
            f.append(e*d-g*l)
            if want_pair:
                s0,s1 = (-g,e) if abs(e)+abs(g) >= abs(l)+abs(d) else (d,-l)
                bcol = [(u[i]*s0-rho[i]*s1)/den[i] for i in range(k)]
                size = max(abs(c) for c in bcol)
                for i in range(k):
                    A[i,j] = (u[i]-rho[i]*y[j])*v[j]+(i==j)*perturb[i]
                    B[i,j] = bcol[i]/size
        return (A,B) if want_pair else f

    seed = tuple(z+[mp.mpf(1)])
    root = mp.findroot(lambda *p: evaluate(p), seed, tol=mp.mpf(10)**(-int(0.72*mp.dps)),
                       maxsteps=22,verify=True)
    pair = evaluate(list(root),True)
    return block_lift(*pair,w)


def generate(n, r, s, dps=None):
    if n<3 or min(r,s)<2 or max(r,s)>n or (n,r,s)==(3,2,2):
        raise ValueError("Admissible: n>=3, 2<=r,s<=n, excluding n=3, r=s=2.")
    lo,k = sorted([r,s])
    mp.dps = max(140+38*k, dps or 0)
    if n==3:
        if lo==2:
            A,B = mp.matrix([[6,1,-4],[10,7,4],[5,1,-3]]),mp.matrix([[4,2,4],[20,-30,-20],[5,-5,5]])
        else:
            A,B = mp.matrix([[15,4,8],[8,15,4],[4,8,15]]),mp.matrix([[5,4,-8],[-8,5,4],[4,-8,5]])
    elif k==2:
        A,B = two(n)
    else:
        A,B = lifted(n,lo,k)
    if r>s:
        A,B = B.T,A.T
    return A,B


if __name__ == '__main__':
    ap = ArgumentParser(description=__doc__)
    for key in ['n','r','s']:
        ap.add_argument(key,type=int)
    ap.add_argument('--digits',type=int,default=None,
                    help='Digits to display, default enough to show the small diagonal perturbation')
    ap.add_argument('--precision',type=int,default=None)
    args = ap.parse_args()
    A,B = generate(args.n,args.r,args.s,args.precision)
    found,residual = check(A,B,args.r,args.s)
    print('Ranks before rounding (A, B, AB):',found)
    print('Relative maximum entry error before rounding:',mp.nstr(residual,7))
    digits = args.digits or (10*max(args.r,args.s)+15)
    print('A =\n'+mp.nstr(A,digits))
    print('B =\n'+mp.nstr(B,digits))
