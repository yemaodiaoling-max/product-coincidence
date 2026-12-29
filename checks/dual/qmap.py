"""Finite rank certificates for the quadratic-map test."""
from itertools import combinations_with_replacement as cwr
from self_pair import basis


def data(n):
    W=basis(n)
    r=len(W)
    edges=list(cwr(range(r),2))
    forms=[]
    for i,j in cwr(range(n-1),2):
        def val(a,b):
            A,B=W[a],W[b]
            return sum(x*y for x,y in zip(A[i],B[j]))-A[i][j]*B[j][i]
        terms=[(val(a,b)+(val(b,a) if a != b else 0))%7 for a,b in edges]
        forms.append(terms)
    return r,edges,forms


def test(n,d,x=None):
    r,edges,forms=data(n)
    if x:
        v=[x[i]*x[j] for i,j in edges]
        y=[sum(a*b for a,b in zip(v,q))%7 for q in forms]
        k=next(i for i in range(len(y)) if y[i])
        forms=[[(y[k]*a-yi*b)%7 for a,b in zip(q,forms[k])] for q,yi in zip(forms,y)]
    terms=[[(k,a) for k,a in enumerate(q) if a] for q in forms]
    lookup={t:j for j,t in enumerate(cwr(range(r),d))}
    N=len(lookup)
    U = ((1<<(8*N))-1)//255
    low, high = U*7, U*248

    def reduce(x):
        # Each lane now lies in [0,42].
        x = (x&low)+((x&high)>>3)
        x = (x&low)+((x&high)>>3)
        x = (x&low)+((x&high)>>3)
        return x & ~((((x+U)&(8*U))>>3)*7)


    pivots={}
    for h in cwr(range(r),d-2):
        m=[8*lookup[tuple(sorted(h+e))] for e in edges]
        for q in terms:
            value=sum(a<<m[i] for i,a in q)
            while value:
                k=(value.bit_length()-1)//8
                a=value>>(8*k)
                if k in pivots:
                    value=reduce(value+(7-a)*pivots[k])
                else:
                    pivots[k]=reduce(value*pow(a,-1,7))
                    break

    print("n",n,"degree",d,"point",x,"rank",len(pivots),"of",N)
    return N-len(pivots)

if __name__=="__main__":
    x=[1,3,4,2,5,2,1,3,0]
    assert test(6,4)==0
    assert test(6,4,x)==1
