from lift import *
from flint import fmpq
from math import lcm,gcd
import heapq

def eliminate(A,rhs):
    n,m=A.shape
    rows=[];cols=[set() for _ in range(m)];heap=[]
    for i in range(n):
        row={int(j):fmpq(int(x)) for j,x in zip(A.indices[A.indptr[i]:A.indptr[i+1]],A.data[A.indptr[i]:A.indptr[i+1]]) if x}
        for j in row:cols[j].add(i)
        if row:heap.append((len(row),i))
        rows.append(row)
    rhs=list(map(lambda x:fmpq(int(x)),rhs));heapq.heapify(heap);history=[]
    while heap:
        size,i=heapq.heappop(heap);row=rows[i]
        if size!=len(row):continue
        j=min(row,key=lambda k:len(cols[k]))
        history.append((i,j))
        for k in row:cols[k].remove(i)
        for u in list(cols[j]):
            r=rows[u]; factor=r[j]/row[j];rhs[u]-=rhs[i]*factor
            for k,x in row.items():
                if k not in r:cols[k].add(u);r[k]=-factor*x
                else:
                    r[k]-=factor*x
                    if not r[k]:del r[k];cols[k].remove(u)
            if r:heapq.heappush(heap,(len(r),u))
            elif rhs[u]:raise ArithmeticError('inconsistent')
        rows[i]={};history[-1]=(row,j,rhs[i])
    print('rank',len(history),m,flush=True)
    x=[fmpq(0)]*m
    for row,j,v in reversed(history):x[j]=(v-sum(a*x[k] for k,a in row.items()))/row[j]
    return x

def make(params,frac,file):
    b=Lift(*map(int,params));b.run=lambda:None;b.solve();A=sparse(b);A.eliminate_zeros()
    x=np.load(file);nz=np.flatnonzero(abs(x)>1e-7)
    target=np.zeros(A.shape[1]);target[1]=frac.numerator
    for k,v in b.cost.items():target[k]=v*frac.denominator
    sub=A[nz,1:].T.tocsr()
    sol=eliminate(sub,target[1:]); d=lcm(*(int(e.q) for e in sol))
    print('den',d,'delta',max(abs(float(e)-x[i]) for i,e in zip(nz,sol)),flush=True)
    terms=[]
    for i,e in zip(nz,sol):
        kind,*args=b.terms[i];w=int(e*d)
        if not b.eqs[i] and w<0:raise ArithmeticError((w,kind))
        if w:terms.append([kind,w,*args])
    blocks=[]
    for ab,cd in itertools.product(range(2),repeat=2):
        def perm(j):return j^ab if j<2 else j^cd if j<4 else j
        def mask(s):return sum(1<<perm(i) for i in range(s.bit_length()) if s>>i&1)
        copies=[dict(source=[perm(a.bit_length()-1) for a in bits(src)],given=mask(k)) for src,k in b.p]
        def transform(t):
            if t[0]=='independence':return t
            if t[0]=='exchange':return [*t[:-1],mask(t[-1])]
            return [*t[:2],*map(mask,t[2:])]
        blocks.append(dict(copies=copies,terms=list(map(transform,terms))))
    with open('candidate'+params+'.json','w') as out:json.dump(dict(blocks=blocks),out,separators=(',',':'))
if __name__=='__main__':make(sys.argv[1],Fraction(sys.argv[2]),sys.argv[3])
