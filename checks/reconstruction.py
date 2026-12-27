"""Checks for notes 22–23. Needs Python 3 and NumPy. Exact tests and floating-point tests are separate."""
from itertools import product
from fractions import Fraction as Q
import numpy as np


def rank_mod(rows, p):
    basis = {}
    for row in rows:
        x = [a % p for a in row]
        for k in range(len(x)):
            if not x[k]:
                continue
            if k not in basis:
                inverse = pow(x[k], -1, p)
                basis[k] = [a*inverse % p for a in x]
                break
            x = [(a-x[k]*b) % p for a, b in zip(x, basis[k])]
    return len(basis)


def ranks(n, p, lam):
    # Scalar form <C, AB-lam(A o B)> with row-major A and column-major B.
    cells = list(product(range(n), repeat=2))
    count = 0
    for values in product(range(p), repeat=n*n):
        supp = [(i,j) for i,j in cells if values[n*i+j]]
        mat = [[values[n*i+j]*((a == b)-lam*((a,b) == (j,i)))
                for j,b in cells] for i,a in cells]
        r = rank_mod(mat,p)
        one_line = len({i for i,j in supp}) <= 1 or len({j for i,j in supp}) <= 1
        assert (r <= n) == one_line, (lam,values,r)
        count += r <= n
    assert count == 1 + 2*n*(p**n-1)-n*n*(p-1)
    print(f"exact scalar rank n={n} p={p} lambda={lam}: {count}/{p**(n*n)} low rank")


def binary_reconstruction():
    n = 3
    rows = np.array(list(product((0,1), repeat=n*n)),dtype=np.int16).reshape(-1,n,n)
    rel = np.all((rows[:,None]@rows[None,:]-rows[:,None]*rows[None,:]) % 2 == 0,axis=(2,3))
    sizes = rel.sum(axis=1)
    diag = np.where(sizes == max(sizes[1:]))[0]
    assert len(diag) == n
    assert all((rows[x] == np.diag(np.diag(rows[x]))).all() for x in diag)
    D = np.all(rel[diag,:],axis=0)
    H = {(i,j): np.where(~D & np.all(rel[diag[diag!=i],:],axis=0)
                         & np.all(rel[:,diag[diag!=j]],axis=1))[0]
         for i in diag for j in diag if i!=j}
    for (i,j), cand in H.items():
        recovered = []
        for x in cand:
            if all(rel[x,h].any() for (k,l),h in H.items() if k!=j and (k,l)!=(i,j)) and all(
                    rel[h,x].any() for (k,l),h in H.items() if l!=i and (k,l)!=(i,j)):
                recovered.append(x)
        assert len(recovered)==1
        assert np.array_equal(rows[recovered[0]], np.outer(np.diag(rows[i]),np.diag(rows[j])))
    print("exact 3x3 F2: all 9 matrix units reconstructed from 512 x 512 relation table")


def exception_2():
    def L(X):
        a,b,c,d = X
        return a+b,b,c,d-b
    def dev(X,Y):
        a,b,c,d = X
        u,v,w,z = Y
        return b*w,a*v+b*z-b*v,c*u+d*w-c*w,c*v
    E = np.eye(4,dtype=int).tolist()
    for x,y in product(E, repeat=2):
        a,b,c,d = dev(x,y)
        assert dev(L(x),L(y)) == (a,b,c+d-a,d)
    print("exact 2x2: exceptional shear verified on all basis pairs")


def circ(x):
    n = len(x)
    k = np.arange(n)
    return np.asarray(x)[(k[None,:]-k[:,None])%n]


def exact_3():
    for k in range(2,50):
        x = Q(1,k)
        t = 2*x/((1+x)*(1+x*x))
        y = -(1+x)/(1-x)
        A = circ([Q(1),t,t*x])
        B = circ([Q(1),t*y,-t*x*y])
        assert np.array_equal(A@B,A*B)
        D = np.array([-1,1,1])
        C, E = A*D,D[:,None]*B
        assert np.array_equal(C@E,A@B) and not np.array_equal(C@E,C*E)
    print("exact 3x3 rational circulants and sign flips: 48 pairs")


def weighted():
    # Verify the transform on all pairs of matrix units over the rationals.
    n = 4
    L = np.array([[Q(1) if i == j else Q(1+3*i+j,2+i)
                   for j in range(n)] for i in range(n)])
    p = [2,0,3,1]
    s = np.array([Q(2),Q(-1),Q(3,4),Q(5)])
    d = np.array([Q(1),Q(3),Q(4),Q(-2)])
    e = np.array([Q(4),Q(9),Q(1),Q(2)])
    def permute(A):
        return A[np.ix_(p,p)]
    M = s[:,None]*permute(L)/s
    basis = np.eye(n*n,dtype=int).reshape(-1,n,n)
    for A,B in product(basis,repeat=2):
        X = d[:,None]*permute(A)*s
        Y = permute(B)*e/s[:,None]
        assert np.array_equal(X@Y - M*X*Y,d[:,None]*permute(A@B - L*A*B)*e)
    ratios = M/permute(L)
    assert np.array_equal(ratios,ratios[:,0,None]/ratios[:,0])
    print("exact 4x4 weighted transform: 256 basis pairs, diagonal recovered up to scale")


def dense_pair(n,t=0.001):
    def eval_pair(u):
        x = np.r_[0.,np.ones(n-2),u]
        # The coefficient of y_i in the first-row entry j of X Y is x_(j-i).
        m = np.eye(n)+t*(circ(x).T-np.diag(x))
        y = np.r_[0.,np.linalg.solve(m[1:,1:],-x[1:])]
        return x[1:]@y[:0:-1],np.eye(n)+t*circ(x),np.eye(n)+t*circ(y)
    mid = -(n-3)/2
    a,b = mid-0.3,mid+0.3
    assert eval_pair(a)[0] > 0 > eval_pair(b)[0]
    for _ in range(60):
        c = (a+b)/2
        if eval_pair(c)[0] > 0:
            a = c
        else:
            b = c
    return eval_pair(c)[1:]


def sv(A):
    return np.linalg.svd(A,compute_uv=False)[::-1]


def fit(A,target):
    d = target.copy()
    for _ in range(16):
        d *= target/sv(d[:,None]*A)
    return d[:,None]*A


def check_spectra():
    for n in range(3,13):
        a,b = dense_pair(n)
        s = np.arange(1.,n+1)
        t = np.sqrt(s)+0.3*s
        A,B = fit(a,s),fit(b.T,t).T
        assert (A!=0).all() and (B!=0).all()
        d = np.ones(n)
        d[0] = -1
        X,Y = A*d,d[:,None]*B
        err = max(abs(sv(A)-s).max(),abs(sv(B)-t).max(),abs(A@B-A*B).max(),
                  abs(sv(X*Y)-sv(A*B)).max(),abs(X@Y-A@B).max())
        bad = abs(X@Y-X*Y).max()
        assert err < 1e-10 and bad > 1e-8
        print(f"numerical n={n}: max error {err:.2g}, flipped deviation {bad:.3g}")


if __name__ == "__main__":
    exception_2()
    binary_reconstruction()
    ranks(3,2,1)
    ranks(3,3,1)
    ranks(3,3,2)
    exact_3()
    weighted()
    check_spectra()
