from tower import *
from scipy.sparse import coo_matrix
from scipy.optimize import linprog
import json

def build(params):
    t=Tower(*map(int,params));t.run=lambda:None;t.solve();return t

def sparse(t):
    n=len(t.rows)
    return coo_matrix((np.tile([1.,1.,-1.,-1.],n),(np.repeat(np.arange(n),4),np.array(t.rows,dtype=np.int32).ravel())),shape=(n,len(t.keys))).tocsr()

def recover(params,frac):
    t=build(params)
    data=np.load('point'+params+'.npz')
    mask=data['slack']<1e-7
    A=sparse(t)[mask,1:]
    target=np.zeros(A.shape[1]);target[0]=frac.numerator
    for k,v in t.cost.items():target[k-1]=v*frac.denominator
    eq=np.array(t.eqs)[mask]
    bounds=np.column_stack((np.where(eq,-np.inf,0.),np.full(len(eq),np.inf)))
    print('start',A.shape,flush=True)
    r=linprog((~eq).astype(float),A_eq=A.T,b_eq=target,bounds=bounds,method='highs-ds',options={'dual_feasibility_tolerance':1e-9,'primal_feasibility_tolerance':1e-9})
    print(r.message,flush=True)
    if r.success:
        x=np.zeros(len(mask));x[mask]=r.x
        nz=abs(x)>1e-7
        print('nonzero',sum(nz),'min',min(abs(x[nz])),'max',max(abs(x)),flush=True)
        np.save('weights'+params+'.npy',x)
        for d in [1,2,4,8,16,32,64,100,1000,10000]:
            err=abs(A.T@(r.x*d).round()-target*d);print(d,max(err),sum(err>0),flush=True)
            if max(err)==0:break
if __name__=='__main__':recover(sys.argv[1],Fraction(sys.argv[2]))
