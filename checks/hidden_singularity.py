"""Exact witness. Python 3 + SymPy. No random search during verification."""
from itertools import combinations, product, permutations
import sympy as s
DSET = [
    [2,-2,-1,8,0,4,-6,2,-1],
    [9,7,7,-1,1,3,-1,2,-9],
    [-1,-3,-4,-2,-7,-4,8,8,3],
    [-3,3,-8,-6,-3,-8,-4,-9,6],
    [-8,-1,1,1,0,-4,4,-7,-1],
    [-9,0,7,-7,5,-7,-6,2,5],
    [6,-7,3,-3,0,4,0,6,-6],
    [-2,5,3,-8,5,4,6,-4,-7],
    [2,-4,-4,5,1,-8,-8,-1,-7],
    [3,-6,5,-5,-3,6,-4,3,7],
    [-4,-2,-6,6,4,7,3,-9,-4],
    [0,-2,1,-9,8,-2,-6,0,3],
    [1,-3,4,-1,7,-5,1,-1,9],
    [6,-2,3,-5,-2,-4,3,-9,1],
    [-7,8,-1,3,-4,5,1,8,0],
    [4,3,7,-3,5,-5,-1,-1,5],
]

def check():
    n=4
    E=s.eye(3)
    N=range(4)
    v=[E[:,0],E[:,1],-E[:,0]-E[:,1],E[:,2]]
    z=[E[:,0],E[:,1],E[:,2],s.ones(3,1)]
    H={}
    J=s.zeros(16,24)
    Hess=s.zeros(24)
    for i,j in product(N,repeat=2):
        b=v[j] if i<3 else z[j]
        a=v[i] if j<3 else z[i]
        D=s.Matrix(3,3,DSET[4*i+j])
        H[i,j]=s.Matrix([[0]]).row_join(a.T).col_join(b.row_join(D))
        assert H[i,j].det()!=0
        row=4*i+j
        I=slice(3*i,3*i+3)
        K=slice(12+3*j,15+3*j)
        J[row,I]=b.T
        J[row,K]=a.T
        if i<3 and j<3:
            Hess[I,K]=D
            Hess[K,I]=D.T
    relation=s.Matrix([int(i<3 and j<3) for i,j in product(N,repeat=2)])
    assert J.T*relation==s.zeros(24,1) and J.rank()==15
    L=s.Matrix.hstack(*J.nullspace())
    T=L.T*Hess*L
    assert T.rank()>=3
    print("rank J",J.rank(),"tangent dimension",L.cols,"restricted rank",T.rank(),"det",T.det())
    count=0
    for (i,k),(j,l) in product(combinations(N,2),repeat=2):
        M=H[k,j].inv()*H[k,l]*H[i,l].inv()*H[i,j]
        poly=M.charpoly().as_poly()
        assert poly.gcd(poly.diff()).degree()==0
        count+=1
    print("invertible edges",len(H),"squarefree 4-cycles",count)
    for k in (3,4):
        count=0
        for rows,cols in product(permutations(N,k),repeat=2):
            if rows[0]!=min(rows) or cols[0]>cols[1]:
                continue
            M=s.eye(n)
            for h,i in enumerate(rows):
                M=H[i,cols[(h+1)%k]].inv()*H[i,cols[h]]*M
            poly=M.charpoly().as_poly()
            assert poly.gcd(poly.diff()).degree()==0
            count+=1
        print("squarefree cycles of length",2*k,count)
    # Every moving direction is different from e_0. Constraint ranks
    # give dimensions in the ambient incidence space minus base dimension.
    worst=-100
    for aa,bb in product(range(16),repeat=2):
        I={i for i in N if aa>>i&1}
        K={j for j in N if bb>>j&1}
        if not (I or K) or (len(I)==4 and len(K)==4): continue
        dims=[]
        for i in set(N)-I:
            dims.append(3-s.Matrix.hstack(*[H[i,j][1:,0] for j in K]).rank())
        for j in set(N)-K:
            dims.append(3-s.Matrix.hstack(*[H[i,j][0,1:].T for i in I]).rank())
        if 0 in dims: continue
        worst=max(worst,sum(dims)-(4-len(I))*(4-len(K)))
    assert worst==5
    print("largest incidence dimension bound away from the open stratum and marked point",worst)
if __name__=="__main__": check()
