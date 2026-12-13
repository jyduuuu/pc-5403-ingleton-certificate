import highspy as hp, numpy as np, time, sys, itertools
from fractions import Fraction
from collections import Counter
from functools import lru_cache

def bits(s):return [1<<i for i in range(s.bit_length()) if s>>i&1]
def subsets(s):
    full=s
    while s:
        yield s
        s=(s-1)&full
    yield 0

def sym(s):
    return (s&~15)|min((s&3),((s&1)<<1)+((s&2)>>1))|min(s&12,((s&4)<<1)+((s&8)>>1))

def program(nx,nz,nt,variant=0):
    p=[(10,5),(12,35),(2,117),(2,372)]
    for _ in range(nx):p.append((1,838+((1<<(len(p)+6))-1024)))
    for _ in range(nz):p.append((4,(963 if variant!=1 else 707)+((1<<(len(p)+6))-1024)))
    for _ in range(nt):p.append((64,(783 if variant!=2 else 527)+((1<<(len(p)+6))-1024)))
    return p

class Tower:
    def __init__(self,nx,nz,nt,variant=0):
        self.start=time.monotonic()
        self.p=program(nx,nz,nt,variant)
        self.s=hp.Highs()
        for name,val in [('output_flag',False),('presolve','on'),('solver','ipm'),('run_crossover','on'),('primal_feasibility_tolerance',1e-9),('dual_feasibility_tolerance',1e-9),('ipm_optimality_tolerance',1e-10),('threads',1),('time_limit',150.0)]:self.s.setOptionValue(name,val)
        self.terms=[]
        self.rows=[]
        self.keys={}
        self.n=0
        self.blocks=[]
        a=1024
        for count in (nx,nz,nt):
            self.blocks.append((a,a*((1<<count)-1)))
            a<<=count
        self.col(0)
        self.col(15)
        self.cost=Counter()
        for k in (3,5,6,9,10):self.cost[self.col(k)]+=1
        for k in (1,2,7,11,12):self.cost[self.col(k)]-=1
        self.eqs=[]
        self.seen=set()
    @lru_cache(None)
    def col(self,k):
        v=k if k>=16 else sym(k)
        if k>=1024:
            for low,mask in self.blocks:
                v=(v&~mask)+low*((1<<(v&mask).bit_count())-1)
        return self.keys.setdefault(v,len(self.keys))
    def add(self,term,x,y,z,w,eq=False):
        c=self.col
        pos=sorted([c(x),c(y)])
        neg=sorted([c(z),c(w)])
        if pos==neg:return
        key=(*pos,*neg,eq)
        if key in self.seen:return
        self.seen.add(key)
        self.terms.append(term)
        self.eqs.append(eq)
        self.rows.append((*pos,*neg))
    def copies(self,i,old):
        src,k=self.p[i]
        fresh=(old+1)*((1<<src.bit_count())-1)
        self.add(('independence',i),k|fresh,old,k,old|fresh,True)
        parts=[0]
        for b in bits(src):parts += [x|b for x in parts]
        for a,j in itertools.combinations(range(len(parts)),2):
            for sub in subsets(k):self.add(('exchange',i,j,a,sub),parts[j]|(a*(old+1))|sub,0,parts[a]|(j*(old+1))|sub,0,True)
        if i>=4:self.add(('mutual',fresh,48,old^48),fresh|(old^48),old,old^48,fresh|old)
        return old|fresh
    def shannon(self,margin,new=0):
        for x in bits(margin):self.add(('entropy',x,margin^x),margin,0,margin^x,0)
        for a,b in itertools.combinations(bits(margin),2):
            include=0 if (a|b)&new else new
            for k in subsets(margin^a^b^include):
                t=k|include
                self.add(('mutual',a,b,t),t|a,t|b,t,t|a|b)
    def run(self):
        from scipy.sparse import coo_matrix
        offset=self.s.getNumRow()
        nrow=len(self.terms)-offset
        cols=len(self.keys)-self.s.getNumCol()
        self.s.addVars(cols,np.full(cols,-np.inf),np.full(cols,np.inf))
        if offset==0:
            self.s.changeColBounds(0,0,0)
            self.s.changeColBounds(1,1,1)
            for i,v in self.cost.items():self.s.changeColCost(i,v)
        A=coo_matrix((np.tile([1.,1.,-1.,-1.],nrow),(np.repeat(np.arange(nrow),4),np.array(self.rows[offset:],dtype=np.int32).ravel())),shape=(nrow,len(self.keys))).tocsr()
        A.eliminate_zeros()
        self.s.addRows(nrow,np.zeros(nrow),np.where(self.eqs[offset:],0.,np.inf),A.nnz,A.indptr,A.indices,A.data)
        self.s.run()
        if self.s.getModelStatus()!=hp.HighsModelStatus.kOptimal:raise RuntimeError(self.s.getModelStatus())
        opt=-self.s.getObjectiveValue()
        np.savez_compressed("point"+"".join(sys.argv[1:])+".npz",primal=self.s.getSolution().col_value,dual=self.s.getSolution().row_dual,slack=self.s.getSolution().row_value)
        print('t',round(time.monotonic()-self.start,2),'size',len(self.keys),len(self.rows),'score',opt,Fraction(opt).limit_denominator(10**6),'iterations',self.s.getInfo().simplex_iteration_count,flush=True)
        return opt
    def solve(self):
        old=15
        for i in range(4):old=self.copies(i,old)
        self.shannon(old)
        for i in range(4,len(self.p)):
            new=old+1
            old=self.copies(i,old)
            self.shannon(old^48,new)
        self.run()
if __name__=='__main__':
    t=Tower(*map(int,sys.argv[1:]))
    t.solve()
