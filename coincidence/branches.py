"""Global complex component membership for AB = A hadamard B, n >= 4.

Uses the weighted classification and the direction-completion test (see docs/global/membership.md).
Example: branch_info(eye(4), diag(1,1,1,0)).
Labels are 1-based. No exponential list is constructed.
Input should be exact numerical matrices, e.g. integers or SymPy rationals.
"""
from sympy import Matrix, eye, diag, zeros, Float, simplify

def branch_info(A, B):
    A, B = Matrix(A), Matrix(B)
    n = A.rows
    if n < 4 or A.shape != (n,n) or B.shape != (n,n):
        raise ValueError('Expected two square matrices of the same size n >= 4.')
    if any(t.has(Float) or t.free_symbols or t.is_finite is not True
           for t in list(A)+list(B)):
        raise ValueError('Use finite exact numbers without symbols or floats.')
    if (A*B-A.multiply_elementwise(B)).applyfunc(simplify) != zeros(n):
        raise ValueError('Not a solution of the matrix equation.')

    def missing(P):
        return [i for i in range(n) if P.row(i).applyfunc(simplify)==zeros(1,n)]
    def colkernel(P,j):
        return (P-diag(*P.col(j))).nullspace()
    def single(P,Q,i,holes):
        # Only row i of P is missing. For each one-dimensional
        # column kernel use the unique direction, up to scaling.
        N = Q-diag(*Q.row(i))
        for j in holes:
            V=colkernel(P,j)
            if not V:
                return False
            if len(V)==1:
                t=V[0].copy()
                t[j] -= V[0][i]
                N=N.row_join(t)
        return N.rank()<n

    rows,cols=missing(A),missing(B.T)
    p,q=len(rows),len(cols)
    def labels(P,holes):
        allowed=[j for j in holes if colkernel(P,j)]
        count=2**len(allowed)-int(len(allowed)==len(holes))
        return {'required': tuple(j+1 for j in range(n) if j not in holes),
                'optional': tuple(j+1 for j in allowed),
                'proper_labels': count}
    col=labels(A,cols)
    row=labels(B.T,rows)
    if not p or not q:
        main=(len(col['optional'])==q and len(row['optional'])==p)
    elif p==1:
        main=single(A,B,rows[0],cols)
    elif q==1:
        main=single(B.T,A.T,cols[0],rows)
    else:
        main=True
    return {'main': main, 'A_rows':row, 'B_columns':col,
            'number':int(main)+col['proper_labels']+row['proper_labels']}

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run without -O.')
    for n in (4,5,13):
        assert branch_info(eye(n),eye(n))['number']==1
        assert branch_info(zeros(n),zeros(n))['number']==2**(n+1)-1
        assert branch_info(eye(n),zeros(n))['number']==2**n
    for i in range(16):
        for j in range(16):
            D=lambda m:diag(*[(m>>k)&1 for k in range(4)])
            t=branch_info(D(i),D(j))
            assert t['main'] and t['number']==2**(4-i.bit_count())+2**(4-j.bit_count())-1
    # Non-diagonal example with one missing row and column, note 59.
    T=branch_info([[-1,0,1,0],[1,0,0,0],[-1,1,0,-1],[0,0,0,0]],
                  [[1,0,0,0],[1,1,1,0],[0,0,0,0],[0,1,1,0]])
    assert T['number']==2 and not T['main']
    for a,b,num in [(0,1,1),(0,0,2),(1,0,1)]:
        T=branch_info([[1+a,-1+a,1,a],[1,1,0,1],[1,1,1,2],[1,1,0,3]],
                      [[-1,1,1,b],[-1,1,-1,-b],[-1,-1,-1,-2*b],[1,-1,0,-b]])
        assert T['number']==num and T['main']==(a==0)
    print('All component membership checks passed.')
    print(branch_info(eye(4),diag(1,1,1,0)))
