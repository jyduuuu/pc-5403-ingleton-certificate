from lift import *
from math import lcm
params='212';frac=Fraction(599,3928)
t=build(params);x=np.load('weights212.npy'); nz=np.flatnonzero(abs(x)>1e-7)
for d in (1000,10000,100000,1000000):
    v=[Fraction(float(x[i])).limit_denominator(d) for i in nz]; print('max denominator',d, lcm(*(e.denominator for e in v)).bit_length(),Counter(e.denominator for e in v).most_common(10))
p=np.load('point212.npz')['primal']
b=Lift(*map(int,params));b.run=lambda:None;b.solve()
primal=np.array([p[t.col(k)] for k in b.keys]); A=sparse(b)
slack=A@primal
eq=np.array(b.eqs)
target=np.zeros(A.shape[1]);target[1]=frac.numerator
for k,v in b.cost.items():target[k]=v*frac.denominator
inv=np.array([t.col(k) for k in b.keys]);
def key(row):return (*sorted(row[:2]),*sorted(row[2:]))
keep={tuple(t.rows[i]) for i in nz}
sel=np.array([key(inv[list(row)]) in keep for row in b.rows]) | eq
print('support',sum(sel),flush=True)
for rep in range(3):
    C=A[sel,1:]; E=eq[sel]
    bounds=np.column_stack((np.where(E,-np.inf,0.),np.full(len(E),np.inf)))
    r=linprog((~E).astype(float),A_eq=C.T,b_eq=target[1:],bounds=bounds,method='highs-ds',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9,'time_limit':90})
    print(r.message,flush=True)
    if r.success:
        x=np.zeros(len(sel));x[sel]=r.x
        nz=abs(x)>1e-7
        print('nonzero',sum(nz),'min',min(abs(x[nz])),'max',max(abs(x)),flush=True)
        np.save('sparse'+params+'.npy',x)
        for d in [1,2,4,8,16,32,64,100,1000,10000]:
            err=abs(C.T@(r.x*d).round()-target[1:]*d);print(d,max(err),sum(err>0),flush=True)
            if max(err)==0:break
        break
    extra=np.load('lift212.npy');sel |= abs(extra)>1e-7
