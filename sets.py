"""Check the specific nine-step proof by named sets and integer arithmetic."""
import json
from collections import defaultdict
from itertools import product
from pathlib import Path

names='ABCDRSTUVWXYZLM'
recipe=[('BD','AC','RS'),('CD','ABS','TU'),('B','ACRST','V'),('B','CRSTV','W'),
        ('A','BCTVW','X'),('A','BCTVWX','Y'),('C','ABTUVWXY','Z'),
        ('T','ABCDVWXYZ','L'),('T','ABCDVWXYZL','M')]

def need(ok):
    if not ok:raise ArithmeticError('invalid nine-step proof')

def select(word,n):
    need(type(n)==int and n>=0 and n < 2**len(word))
    return frozenset(a for a,b in zip(word,bin(n)[2:][::-1]) if b=='1')

def verify(cert):
    need(len(cert['blocks'])==4)
    total=defaultdict(int)
    for (ab,cd),block in zip(product(['AB','BA'],['CD','DC']),cert['blocks']):
        lab=ab+cd+names[4:]
        need(len(block['copies'])==len(recipe))
        old=set('ABCD');identities=[]
        for desc,(src,cond,new) in zip(block['copies'],recipe):
            need(desc['source']==[lab.index(x) for x in src] and select(lab,desc['given'])==set(cond))
            need(set(src+cond)<=old and not set(new)&old)
            identities.append((src,set(cond),new,old.copy()))
            old.update(new)
        v=defaultdict(int)
        def H(S,m):
            if S:v[frozenset(S)]+=m
        def conditional(S,K,m):
            H(S|K,m)
            H(K,-m)
        def information(S,T,K,m):
            conditional(S,K,m)
            conditional(S,T|K,-m)
        for kind,w,*fields in block['terms']:
            need(type(w)==int)
            if kind in ('independence','exchange'):
                step,*other=fields
                need(0<=step<len(recipe))
                src,K,new,O=identities[step]
                if kind=='independence':
                    need(not other)
                    information(set(new),O-K,K,w)
                else:
                    i,j,q=other
                    Q=select(lab,q)
                    need(Q<=K)
                    for x,y,c in [(src,new,w),(new,src,-w)]:H(Q|select(x,i)|select(y,j),c)
            else:
                need(w>0)
                args=[select(lab,k) for k in fields]
                need(len(set.union(set(),*args))==sum(map(len,args)))
                if kind=='entropy':conditional(*args,w)
                else:
                    need(kind=='mutual')
                    information(*args,w)
        for S,w in v.items():
            if w:
                need(S<=set('ABCD'))
                total[frozenset(lab[names.index(c)] for c in S)]+=w
    v=total
    for s,t,k,w in [('A','B','C',-1),('A','B','D',-1),('C','D','',-1),('A','B','',1)]:
        information(set(s),set(t),set(k),73249344*w)
    H(set('ABCD'),-11170152)
    need(not any(v.values()) and 73249344==3928*18648 and 11170152==599*18648)
    print('PASS | 4 named-set expansions, 9 steps each, zero residual')
    print('PASS | 3928 Ing + 599 H(ABCD) >= 0')
if __name__=='__main__':verify(json.loads(Path(__file__).with_name('submission').joinpath('certificate.json').read_bytes()))
