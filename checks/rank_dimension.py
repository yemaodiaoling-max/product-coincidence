"""Exhaustive checks distinct from verify_partner_criteria.py. Python 3 + SymPy.

Matrices are encoded as row-major tuples in fields of prime order.
The first test starts with all subspaces, without using any partner equation.
"""
from collections import Counter
from itertools import product


def audit_spaces(p):
    matrices = list(product(range(p), repeat=4))
    ids = {x: i for i, x in enumerate(matrices)}
    universe = range(len(matrices))
    I = ids[1, 0, 0, 1]
    e = (ids[1, 0, 0, 0], ids[0, 0, 0, 1])

    def multiply(x, y):
        a, b, c, d = x
        u, v, w, z = y
        return ids[(a*u+b*w) % p, (a*v+b*z) % p, (c*u+d*w) % p, (c*v+d*z) % p]

    def rank2(x):
        a, b, c, d = x
        return 2 if (a*d-b*c) % p else int(any(x))

    ranks = list(map(rank2, matrices))
    mul = [[multiply(x, y) for y in matrices] for x in matrices]
    add = [[ids[tuple((a+b) % p for a, b in zip(x, y))] for y in matrices] for x in matrices]
    multiples = [[ids[tuple(a*t % p for a in x)] for t in range(p)] for x in matrices]

    def extend(S, x):
        return frozenset(add[y][z] for y in S for z in multiples[x])

    zero = frozenset({0})
    bases = {zero: ()}
    queue = [zero]
    for S in queue:
        for x in universe:
            if x not in S:
                T = extend(S, x)
                if T not in bases:
                    bases[T] = bases[S] + (x,)
                    queue.append(T)
    assert len(bases) == {2: 67, 3: 212}[p]

    def exists_unit(S, basis, h):
        # Direct search on both sides. Testing a basis suffices by linearity.
        return any(all(mul[mul[b][h]][x] == x == mul[mul[x][h]][b] for x in basis)
                   for b in S if b != 0)

    def inclusion(K, h):
        a, b, c, d = matrices[h]
        rows = ((a, b), (c, d))
        for i, (u, v) in enumerate(rows):
            for L in K:
                if not K[i] <= L and any((u*x + v*y) % p for x, y in L):
                    return False
        return True

    def dim(L):
        return {1: 0, p: 1, p*p: 2}[len(L)]

    def vecsum(parts):
        out = {(0, 0)}
        for L in parts:
            out = {((a+x) % p, (b+y) % p) for a, b in out for x, y in L}
        return out

    def unit_dimensions(K):
        unique = set(K)
        m = sum(len(L) > 1 for L in K)
        return dim(vecsum(K)) == m and all(
            dim(V) - dim(vecsum(L for L in unique if L < V)) == K.count(V)
            for V in unique if len(V) > 1)

    count = Counter()
    for S, basis in bases.items():
        d = len(basis)
        r = max(ranks[x] for x in S)
        r1 = zero
        for x in S:
            if ranks[x] == 1 and x not in r1:
                r1 = extend(r1, x)
        generated = r1 == S
        column = all(mul[x][t] in S for x in S for t in e)
        K = [frozenset(matrices[x][j::2] for x in S) for j in range(2)]
        # A rank-one scalar equation on X has coefficients f g^T.
        # Use the entrywise pairing to test whether these equations cut out S.
        def vanish(y, x):
            return sum(a*b for a, b in zip(matrices[y], matrices[x])) % p == 0
        equations = [y for y in universe if ranks[y] == 1 and all(vanish(y, x) for x in basis)]
        cut_out = all(x in S or any(not vanish(y, x) for y in equations) for x in universe)
        if column:
            assert generated and cut_out and len(S) == len(K[0]) * len(K[1])
            count['column_spaces'] += 1
        if generated and cut_out:
            count['r1_both_sides'] += 1
        any_unit = any_comm_unit = False
        num_closed = num_units = 0
        for h in universe:
            # Directly evaluate squares on all elements and products on all pairs.
            square = all(mul[mul[x][h]][x] in S for x in S)
            closed = all(mul[mul[x][h]][y] in S for x in S for y in S)
            if generated and cut_out:
                assert square == closed
            if column:
                assert square == closed == inclusion(K, h)
                count['column_pairs'] += 1
                count['column_fail'] += int(not square)
            if square and not closed:
                count['square_only'] += 1
                count['square_only_r1'] += int(generated)
                assert not column
            if not closed or not d:
                continue
            num_closed += 1
            if not exists_unit(S, basis, h):
                continue
            num_units += 1
            any_unit = True
            if all(mul[mul[x][h]][y] == mul[mul[y][h]][x] for x in basis for y in basis):
                any_comm_unit = True
        if not d:
            continue
        if generated:
            count['nonzero_r1'] += 1
            count['r1_equal'] += int(r == d)
            assert (r == d) == any_comm_unit
            if r == d:
                assert num_closed == p**(4-d*(d-1))
                assert num_units == (p-1)**d * p**(4-d*d)
        if column:
            assert any_unit == unit_dimensions(K)
        if any_comm_unit and r != d:
            count['comm_unit_without_equal'] += 1
        if r == d:
            assert any_comm_unit  # 2 by 2 only, by Cayley-Hamilton

    # The support test with P and Q independent, S = {X : P X = Q o X}.
    spaces = {}
    for S in queue:
        spaces[S] = all(mul[mul[x][I]][y] in S for x in S for y in S)
    for left, right in product(universe, repeat=2):
        q = matrices[right]
        S = frozenset(x for x in universe
                      if matrices[mul[left][x]] == tuple(a*b % p for a, b in zip(q, matrices[x])))
        support = {k for x in S for k, a in enumerate(matrices[x]) if a}
        condition = all(q[2*t+i] == q[2*t+j] for t, i, j in product(range(2), repeat=3)
                        if 2*t+i in support and 2*i+j in support)
        assert spaces[S] == condition
        count['P_Q'] += 1
    print("F%d, M2, %d subspaces:" % (p, len(bases)), dict(count))


def audit_triangular(n, p):
    """Check the extension of CHS Thm 1 and the common-partner calculation."""
    indices = range(n)
    positions = [(i, j) for i in indices for j in range(i, n)]
    vectors = list(product(range(p), repeat=n))
    zero = vectors[0]

    def span(vs):
        S = {zero}
        for v in vs:
            S = {tuple((a+t*b) % p for a, b in zip(x, v)) for x in S for t in range(p)}
        return S

    def times(A, v):
        return tuple(sum(a*x for a, x in zip(row, v)) % p for row in A)

    def transpose(A):
        return list(zip(*A))

    def columns(A):
        return [[v for v in vectors if times(A, v) == tuple(a*x % p for a, x in zip(col, v))]
                for col in transpose(A)]

    tested = rigid = two_sided = 0
    for entries in product(range(p), repeat=len(positions)):
        A = [[0]*n for _ in indices]
        for (i, j), a in zip(positions, entries):
            A[i][j] = a
        K = columns(A)
        nonres = all(A[i][i] != A[i][j] for i, j in positions if i < j)
        sizes = [len(span([tuple([0]*j + list(col[j:])) for col in transpose(A)[j+1:]]))
                 for j in indices]
        tails = all(sizes[j] == p**(n-j-1) for j in indices)
        if nonres:
            assert all(len(K[j])*sizes[j] == p**(n-j) for j in indices)
            assert all(any(v[j] == 1 and not any(v[j+1:]) for v in K[j]) for j in indices)
        actual = all(len(L) == p for L in K) and len(span(L[1] for L in K)) == p**n
        assert actual == (nonres and tails)
        tested += 1
        if not actual:
            continue
        rigid += 1
        Bcols = [L[1] for L in K]
        B = transpose(Bcols)
        coord = {times(B, v): v for v in vectors}
        C = transpose([coord[times(A, v)] for v in Bcols])
        left = columns(transpose(A))
        for t in vectors:
            rows = [tuple(a*b % p for a, b in zip(row, t)) for row in B]
            direct = all(row in L for row, L in zip(rows, left))
            predicted = all((A[i][j]*t[i] - C[i][j]*t[j]) % p == 0 for i in indices for j in indices)
            assert direct == predicted
            two_sided += int(direct and t != zero)
    print("F%d triangular n=%d: tested %d, r=d=n %d, nonzero common partners %d" %
          (p, n, tested, rigid, two_sided))


def binary_common():
    """Independently compare the component count and the actual common solutions.

    All 512 matrices A over F2, order 3, including inactive columns. Matrices
    here are tuples of bit-encoded columns. A product of ratios is always 1 in
    this field. The ternary triangular test also checks nontrivial weights.
    """
    idx = range(3)
    vectors = range(8)
    def times(A, x):
        return (A[0] if x & 1 else 0) ^ (A[1] if x & 2 else 0) ^ (A[2] if x & 4 else 0)

    def extend(B, U, j, v):
        B[j] = v
        return U | {u ^ v for u in U}

    def connected(A):
        for i in idx:
            seen = {i}
            for _ in idx:
                seen |= {j for j in idx for h in seen if A[j] & (1 << h)}
            if len(seen) < 3:
                return False
        return True

    cases = Counter()
    for A in product(vectors, repeat=3):
        K = [[x for x in vectors if times(A, x) == (col & x)] for col in A]
        J = [i for i in idx if len(K[i]) == 2]
        if not J or max(map(len, K)) > 2:
            continue
        U = {0}
        B = [0, 0, 0]
        for j in J:
            U = extend(B, U, j, K[j][1])
        if len(U) != 2**len(J):
            continue
        cases['r=d>0'] += 1
        cases['inactive'] += int(len(J) < 3)
        for j in idx:
            if j not in J:
                U = extend(B, U, j, next(v for v in vectors if v not in U))
        coords = {times(B, v): v for v in vectors}
        C = [coords[times(A, b)] for b in B]
        forced = set(idx)-set(J)
        linked = [{i} for i in idx]
        for i, j in product(idx, repeat=2):
            a, c = (A[j] >> i) & 1, (C[j] >> i) & 1
            if a and c:
                union = linked[i] | linked[j]
                for h in union:
                    linked[h] = union
            elif a:
                forced.add(i)
            elif c:
                forced.add(j)
        free = {frozenset(L) for L in linked if not (L & forced)}
        common = [X for X in product(*K) if all(times(X, A[j]) == A[j] & X[j] for j in idx)]
        assert len(common) == 2**len(free)
        if connected(A):
            cases['strongly_connected'] += 1
            assert len(common) <= 2
            if len(common) == 2:
                cases['connected_nontrivial'] += 1
                assert len({times(common[1], v) for v in vectors}) == 8
    print("F2, M3, common partners:", dict(cases))


def exact_examples():
    from sympy import Matrix, diag, eye, zeros, symbols, simplify, factor

    def kernels(A):
        return [(A-diag(*A[:, j])).nullspace() for j in range(A.cols)]

    def equal(A, B):
        return all(simplify(x) == 0 for x in A-B)

    def common_dimension(A):
        n = A.rows
        X = Matrix(n, n, symbols("x0:%d" % (n*n)))
        defect = (A*X-A.multiply_elementwise(X)).col_join(X*A-A.multiply_elementwise(X))
        return n*n - defect.reshape(2*n*n, 1).jacobian(list(X)).rank()

    A = Matrix([[3,1,1],[1,3,1],[1,1,1]])
    B = Matrix([[1,-1,0],[-1,1,0],[1,1,0]])
    H = Matrix([[1,0,1],[-1,0,1],[0,0,0]]) / 2
    assert [len(v) for v in kernels(A)] == [1,1,0]
    assert A*B == A.multiply_elementwise(B) and H*B == diag(1,1,0)
    s,t,u,v = symbols('s t u v')
    assert (B*diag(s,t,0)*B*diag(u,v,0)).rank() == 1  # generic internal H and B'
    assert B[:,0]+B[:,1] == 2*eye(3)[:,2]
    A0 = diag(1,Matrix.ones(2,2))
    assert [len(v) for v in kernels(A0)] == [2,0,0]

    z = symbols('z')
    A = Matrix([[6*(z+4)/5,z,4],[9,7*z-12,7],[2,-5,-(8*z+4)/(3*z)]])
    B = Matrix([[7*(4-z)/3,7,-5],[4,(12-7*z)/(5*z),-2],[-z,-9,2*z+1]])
    assert equal(A*B, A.multiply_elementwise(B))
    assert factor(B.det()-14*(z-4)*(z-1)*(7*z+6)/(15*z)) == 0
    A, B = A.subs(z,1), B.subs(z,1)
    assert A.det() == 240 and all(A) and all(B)
    assert B*Matrix([3,2,7]) == zeros(3,1) and B.rank() == 2
    assert [len(L) for L in kernels(A)] == [1,1,1]
    assert all(B[:,i].row_join(B[:,j]).rank() == 2 for i in range(3) for j in range(i))
    assert common_dimension(diag(1,2)) == 2
    A1 = Matrix([[15,4,8],[8,15,4],[4,8,15]])
    B1 = Matrix([[5,4,-8],[-8,5,4],[4,-8,5]])
    assert [len(L) for L in kernels(A1)] == [1,1,1]
    assert A1*B1 == B1*A1 == A1.multiply_elementwise(B1)
    assert B1.det() != 0 and common_dimension(A1) == 1
    T = Matrix([[1,3,5],[0,2,4],[0,0,6]])
    assert common_dimension(T) == 0 and common_dimension(diag(T,1)) == 1
    for n in range(3,9):
        U = diag(T,eye(n-3)) if n > 3 else T
        for i in range(2,n-1):
            U[i,i+1] = 2
        assert common_dimension(U) == 0
    print("Q: external H, singular family, CHS counterexamples and repairs through n=8: passed")


if __name__ == "__main__":
    for prime in (2,3):
        audit_spaces(prime)
    audit_triangular(4,2)
    audit_triangular(3,3)
    binary_common()
    exact_examples()
