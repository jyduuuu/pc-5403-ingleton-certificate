from lift import *
import sys
params='212';frac=Fraction(599,3928)
t=build(params);b=Lift(2,1,2);b.run=lambda:None;b.solve(); A=sparse(b);eq=np.array(b.eqs)
p=np.load('point212.npz')['primal'];slack=A@np.array([p[t.col(k)] for k in b.keys])
sel=slack<1e-7
C=A[sel,1:];E=eq[sel];target=np.zeros(A.shape[1]);target[1]=frac.numerator
for k,v in b.cost.items():target[k]=v*frac.denominator
bounds=np.column_stack((np.where(E,-np.inf,0.),np.full(len(E),np.inf)))
x=np.load('sparse212.npy');x=x[sel]
for j in range(7):
    costs=(~E).astype(float)/(abs(x)+[10.,4.,1.,1.,0.5,0.2,0.1][j])
    r=linprog(costs,A_eq=C.T,b_eq=target[1:],bounds=bounds,method='highs-ipm',options={'primal_feasibility_tolerance':1e-8,'time_limit':120})
    if not r.success:print(r.message);break
    x=r.x;full=np.zeros(len(sel));full[sel]=x
    np.save('thin'+str(j)+'.npy',full)
    print(j,sum(abs(x)>1e-7),sum(abs(x-x.round())>1e-6),min(abs(x[abs(x)>1e-7])),flush=True)
