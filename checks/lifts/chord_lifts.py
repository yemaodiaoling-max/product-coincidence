"""Exact chord lifts over characteristic zero. p,q are pairs of SymPy matrices.
No evaluation on third-party input. Formulas use the original parameter t.
"""
from sympy import (Matrix, zeros, ones, eye, diag, cancel, together,
                   gcd_list, lcm, factor, expand, simplify)
from .symmetric_pencil import F


def iszero(M):
    return all(cancel(x) == 0 for x in M)


def join(A,L,R,C):
    return A.row_join(L).col_join(R.row_join(C))


def chord(P,Q,t):
    if not iszero(F(*P)) or not iszero(F(*Q)):
        raise ValueError("Both endpoints must be exact")
    C,D = Q[0]-P[0],Q[1]-P[1]
    U,V = F(C,D).rank_decomposition()
    return P[0]+t*C,P[1]+t*D,t*U,(1-t)*V


def ordinary(X,Y,L,W):
    n,k = L.shape
    return join(X,L,zeros(k,n),zeros(k)), join(Y,zeros(n,k),W,zeros(k))


def affine_active(X,Y,L,W):
    # L W = X o Y - X Y. May use a nonminimal factorization.
    n,k = L.shape
    if k < 1: return X,Y
    e = ones(k,1)
    C = Matrix([[2,1],[0,1]]).row_join(ones(2,k)).col_join(ones(k,k+2))
    D = Matrix([[-1,-1],[k,1]]).row_join((-e.T).col_join(e.T))
    D = D.col_join((-e).row_join(zeros(k,k+1)))
    U = (-L*e).row_join(-L*e).row_join(L*(eye(k)-e*e.T))
    V = zeros(1,n).col_join(-e.T*W).col_join(W)
    idx = [0,2,1]+list(range(3,k+2))
    return join(X,U[:,idx],zeros(k+2,n),C.extract(idx,idx)),join(Y,zeros(n,k+2),V[idx,:],D.extract(idx,idx))


def primitive(z,t):
    den = 1
    for x in z:
        den = lcm(den,cancel(x).as_numer_denom()[1],t)
    z = z.applyfunc(lambda x: cancel(x*den))
    g = gcd_list(list(z), t)
    if not g: raise ValueError("Zero vector")
    return z.applyfunc(lambda x:cancel(x/g))


def polynomial_two(X,Y,u,w,t):
    # u,w are a column and a row; u*w=X o Y-X Y.
    n=X.rows
    z=primitive((X-diag(*u)).row_join(u).nullspace()[0],t)
    L=u.row_join(-u)
    W=w.col_join(zeros(1,n))
    C=Matrix([[0,1],[0,1]])
    S=z[:n,:].row_join(zeros(n,1))
    D=Matrix([[z[n],1],[0,1]])
    return join(X,L,zeros(2,n),C),join(Y,S,W,D)


def scale_polynomial(X,Y,u,v,f,s):
    """X o Y - X Y = f u v^T. u,v are columns."""
    return factor((v.T*(s*Y-f*diag(*v)).adjugate()*
                   (X-s*diag(*u)).adjugate()*u)[0])


def polynomial_one(X,Y,u,v,f,s,t):
    """Given a candidate polynomial divisor s of f, construct the active lift.
    Input X,Y must already be active along the parameter domain.
    """
    n=X.rows
    if s==0 or not cancel(s).is_polynomial(t) or not cancel(f/s).is_polynomial(t):
        raise ValueError("Not a polynomial factorization")
    U,W=s*u,cancel(f/s)*v.T
    if not iszero(F(X,Y)+U*W):raise ValueError("Incorrect factorization")
    rows=(Y-diag(*W)).col_join(W).T.nullspace()
    cols=(X-diag(*U)).row_join(U).nullspace()
    P,Q=Matrix.hstack(*rows),Matrix.hstack(*cols)
    H=P[:n,:].T*Q[:n,:]
    if H.cols>1:
        p=P[:,0]
        q=Q*H[0,:].nullspace()[0]
    elif H.rows>1 or iszero(H):
        q=Q[:,0]
        p=P*H.T.nullspace()[0]
    else:raise ValueError("Scale not admissible on this line")
    row,col=primitive(p,t).T,primitive(q,t)
    return X.row_join(U).col_join(row),Y.col_join(W).row_join(col)
