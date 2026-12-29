"""Block Taylor coefficients for joining the two extremal determinants."""
import numpy as np
from doubling import MOD, operator, solve, verify
from self_pair import basis


def check(m):
    V = np.array(basis(m), dtype=np.int64)
    r = len(V)
    n = 2*m
    I = np.eye(m, dtype=np.int64)
    O = np.zeros_like(I)
    P = I+1
    H0 = np.block([[P,O],[P,P]])
    T = np.block([[O,O+1],[O,O]])
    Z = np.block([[I,I],[O,I]])
    A = [np.block([[X,O],[O,O]]) for X in V]
    B = [np.block([[O,O],[O,X]]) for X in V]
    L = operator(H0)
    U = np.array(A+B).reshape(2*r,-1).T
    gram = U.T @ U
    K = np.block([[L,U],[U.T,np.zeros_like(gram)]])
    inverse = solve(K,np.eye(len(K),dtype=np.int64))

    def step(D, X):
        return -(inverse[:, :n*n] @ (D @ X[:n*n])) % MOD

    X0 = inverse[:, n*n:] @ gram % MOD
    assert not np.any(X0[n*n:])
    Dt = step(operator(T),X0)
    Dz = step(operator(Z),X0)
    Dzz = step(operator(Z),Dz)
    # Residual equals the negative of the last block of the bordered solve.
    assert not np.any(Dz[n*n:,:])
    assert not np.any((Dt[n*n:n*n+r,r:]-np.eye(r,dtype=int)) % MOD)
    assert not np.any((Dzz[-r:,:r]-np.eye(r,dtype=int)) % MOD)
    print(f"PASS m={m}, k={r}, mixed coefficient cancels, G=N=-I")
    verify(H0 + 2*T, A, B)


if __name__=="__main__":
    for m in range(4,8):
        check(m)
