"""Cyclic Fourier certification of a seven-label self-reciprocal block."""
from itertools import combinations_with_replacement as cwr

p = 127
n = 7
# 2 has exact order 7 in F_127.


def basis():
    matrices = []
    for a in range(n):
        weights = [1+pow(2,-a*d,p) for d in (1,2,3)]
        for j in (0,1):
            coeff = [int(j==k) for k in range(2)]+[-weights[j]*pow(weights[2],-1,p)]
            X = [[0]*n for _ in range(n)]
            for i in range(n):
                for d,c in enumerate(coeff,1):
                    X[i][(i+d)%n] = X[(i+d)%n][i] = c*pow(2,a*i,p)%p
            assert not any(sum(row)%p for row in X)
            matrices.append(X)
    return matrices


def weight(a):
    return sum(i//2 for i in a)%n


def forms():
    W = basis()
    for d in (1,2,3):
        Q=[{} for _ in range(n)]
        for i,A in enumerate(W):
            for j,B in enumerate(W):
                v=(sum(a*b for a,b in zip(A[0],B[d]))-A[0][d]*B[d][0])%p
                q=Q[(i//2+j//2)%n]
                key=tuple(sorted([i,j]))
                q[key]=(q.get(key,0)+v)%p
        yield from enumerate(Q)


def test(d,g,x=None):
    rows=list(forms())
    if x is not None:
        def value(q):
            return (q.get((0,0),0)+q.get((0,1),0)*x+q.get((1,1),0)*x*x)%p
        q=next(Q for k,Q in rows if k==0 and value(Q))
        rows=[(k,Q if k else {t:(Q.get(t,0)*value(q)-q.get(t,0)*value(Q))%p
                                  for t in q.keys()|Q.keys()}) for k,Q in rows]

    mon=[m for m in cwr(range(14),d) if weight(m)==g]
    cols={m:i for i,m in enumerate(mon)}
    M=len(mon)
    assert M == 1224
    # A 16-bit lane holds one multiply and add over F_127.
    U=((1<<(16*M))-1)//65535
    low,high,car=127*U,65408*U,128*U
    def reduce(x):
        x=(x&low)+((x&high)>>7)
        x=(x&low)+((x&high)>>7)
        x=(x&low)+((x&high)>>7)
        return x&~((((x+U)&car)>>7)*127)
    pivots={}
    for h in cwr(range(14),d-2):
        rem=(g-weight(h))%n
        for a,t in rows:
            if a!=rem:
                continue
            row=sum(v<<(16*cols[tuple(sorted(h+k))]) for k,v in t.items())
            while row:
                b=(row.bit_length()-1)//16
                c=row>>(16*b)
                if b in pivots:
                    row=reduce(row+(127-c)*pivots[b])
                else:
                    pivots[b]=reduce(row*pow(c,-1,p))
                    break

    free = [i for i in range(M) if i not in pivots]
    # Back substitution sums as many as M products in one lane.
    stride = 32
    digits=((1<<(stride*len(free)))-1)//((1<<stride)-1)
    lo,hi=digits*127,digits*((1<<stride)-128)
    def clean(z):
        for _ in range(5):
            z=(z&lo)+((z&hi)>>7)
        return z&~((((z+digits)&(128*digits))>>7)*127)
    answer=[]
    for i in range(M):
        if i in pivots:
            raw=pivots[i].to_bytes(2*M,'little')
            result=clean(sum((p-raw[2*j])*answer[j] for j in range(i) if raw[2*j]))
        else:
            result=1<<(stride*free.index(i))
        answer.append(result)
    return {m:a for m,a in zip(mon,answer)},len(free)


def next_degree(d,x):
    bases, dims = zip(*(test(d,g,x) for g in range(7)))
    print("degree",d,"fiber",x,"dimensions",dims)
    offsets={}
    pivots=[]
    stride=32
    for g in range(7):
        k=0
        for i in range(14):
            offsets[g,i]=stride*k
            k+=dims[(g-i//2)%7]
        pivots.append([{},k])

    # Quotient by all differences of lifts of a common monomial.
    for m in cwr(range(14),d+1):
        g=weight(m)
        P,D=pivots[g]
        if len(P)==D:
            continue
        U=((1<<(32*D))-1)//((1<<32)-1)
        low,high,car=127*U,((1<<32)-128)*U,128*U
        def red(z):
            for _ in range(3):
                z=(z&low)+((z&high)>>7)
            return z&~((((z+U)&car)>>7)*127)
        lifts=[]
        for i in set(m):
            h=list(m)
            h.remove(i)
            lifts.append(bases[weight(h)][tuple(h)]<<offsets[g,i])
        for v in lifts[1:]:
            row=red(v+126*lifts[0])
            while row:
                b=(row.bit_length()-1)//32
                c=row>>(32*b)
                if b in P:
                    row=red(row+(p-c)*P[b])
                else:
                    P[b]=red(row*pow(c,-1,p))
                    break
    losses=[D-len(P) for P,D in pivots]
    print("degree",d+1,"fiber",x,"dimensions",losses)
    return sum(losses)


if __name__=="__main__":
    baseline = next_degree(5, None)
    pointed = next_degree(5, 3)
    assert baseline == 0 and pointed == 1
