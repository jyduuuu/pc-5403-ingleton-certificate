from recover import *
class Lift(Tower):
    @lru_cache(None)
    def col(self,k):
        return self.keys.setdefault(k if k>=16 else sym(k),len(self.keys))

def solve(params,frac):
    t=build(params)
    p=np.load('point'+params+'.npz')['primal']
    b=Lift(*map(int,params));b.run=lambda:None;b.solve()
    primal=np.array([p[t.col(k)] for k in b.keys]); A=sparse(b)
    slack=A@primal
    eq=np.array(b.eqs)
    print('full',A.shape,'min',slack.min(),'eq',max(abs(slack[eq])),flush=True)
    target=np.zeros(A.shape[1]);target[1]=frac.numerator
    for k,v in b.cost.items():target[k]=v*frac.denominator
    tight=slack<1e-7
    C=A[tight,1:]; E=eq[tight]
    print('tight',C.shape,flush=True)
    bounds=np.column_stack((np.where(E,-np.inf,0.),np.full(len(E),np.inf)))
    r=linprog((~E).astype(float),A_eq=C.T,b_eq=target[1:],bounds=bounds,method='highs-ipm',options={'dual_feasibility_tolerance':1e-8,'primal_feasibility_tolerance':1e-8,'time_limit':350})
    print(r.message,flush=True)
    if r.success:
        x=np.zeros(len(tight));x[tight]=r.x
        nz=abs(x)>1e-7
        print('nonzero',sum(nz),'min',min(abs(x[nz])),'max',max(abs(x)),flush=True)
        np.save('lift'+params+'.npy',x)
        for d in [1,2,4,8,16,32,64,100,1000,10000]:
            err=abs(C.T@(r.x*d).round()-target[1:]*d);print(d,max(err),sum(err>0),flush=True)
            if max(err)==0:break
if __name__=='__main__':solve(sys.argv[1],Fraction(sys.argv[2]))
