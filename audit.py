"""Independent integer checker for a restricted family of PC-5403 proofs.

Only accepts finite copy programs with disjoint source and conditioning sets.
No LP package, no network, no execution of supplied code. Python 3.10+.
"""
import argparse, json, hashlib
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from pathlib import Path

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def unique(items):
    require(len(dict(items))==len(items),'duplicate JSON key')
    return dict(items)

def expand(block):
    require(type(block) is dict and set(block)=={'copies','terms'},'block fields')
    size=4
    steps=[]
    for item in block['copies']:
        require(type(item) is dict and set(item)=={'source','given'},'copy fields')
        s,k=item['source'],item['given']
        require(type(s) is list and s and all(type(i) is int and 0<=i<size for i in s)
                and len(set(s))==len(s),'invalid source')
        p=[1<<i for i in s]
        require(type(k) is int and 0<=k<1<<size and not k&sum(p),'invalid conditioning')
        f=[1<<(size+i) for i in range(len(s))]
        steps.append((p,k,f,(1<<size)-1))
        size+=len(s)
    v=Counter()
    def cmi(a,b,c):
        v[a|c]+=w
        v[b|c]+=w
        v[c]-=w
        v[a|b|c]-=w
    for term in block['terms']:
        require(type(term) is list and len(term)>=3 and all(type(i) is int for i in term[1:]),'term syntax')
        op,w,*arg=term
        if op in ('mutual','entropy'):
            require(w>=0,'negative Shannon weight')
            require(all(0<=i<1<<size for i in arg),'outside block')
            if op=='entropy':
                a,k=arg
                require(a and not a&k,'entropy sets')
                v[a|k]+=w
                v[k]-=w
            else:
                a,b,k=arg
                require(a and b and not (a&b or (a|b)&k),'CMI sets')
                cmi(a,b,k)
        else:
            i=arg[0]
            require(0<=i<len(steps),'unknown step')
            p,k,f,old=steps[i]
            if op=='independence':
                require(len(arg)==1,'independence arity')
                cmi(sum(f),old^k,k)
            else:
                require(op=='exchange','unknown term')
                _,j,l,q=arg
                require(0<=j<1<<len(p) and 0<=l<1<<len(p) and q>=0 and q&k==q,'invalid exchange')
                left=right=q
                for r,(a,b) in enumerate(zip(p,f)):
                    if j>>r&1:
                        left|=a
                        right|=b
                    if l>>r&1:
                        left|=b
                        right|=a
                v[left]+=w
                v[right]-=w
    v.pop(0,None)
    require(all(i<=15 or not x for i,x in v.items()),'uncancelled auxiliary entropy')
    return [v[i] for i in range(1,16)]

def check(data, expected=None):
    require(type(data) is dict and set(data)=={'blocks'} and type(data['blocks']) is list and data['blocks'],'blocks')
    blocks=data['blocks']
    reduced=list(map(expand,blocks))
    total=list(map(sum,zip(*reduced)))
    # AC, BC, AD, BD and AB enter positively. A, B, ABC, ABD and CD negatively.
    ing=[int(i in (5,6,9,10,3))-int(i in (1,2,7,11,12)) for i in range(1,16)]
    scale=total[2]
    require(scale>0 and total[:-1]==[scale*x for x in ing[:-1]],'wrong target')
    bound=Fraction(total[-1],scale)
    require(expected is None or bound==expected,'unexpected bound')
    return dict(bound=str(bound),scale=scale,entropy=total[-1],terms=dict(Counter(t[0] for b in blocks for t in b['terms'])),vectors=reduced)

def negative(data):
    verdicts={}
    def test(name,mutate,reason):
        d=deepcopy(data)
        mutate(d['blocks'][0])
        try:
            check(d)
        except ValueError as e:
            require(reason==str(e),'unexpected failure '+str(e))
            verdicts[name]=reason
        else:
            raise RuntimeError('mutation survived '+name)
    def term(b,kind):
        return next(t for t in b['terms'] if t[0]==kind)
    test('flip_sign',lambda b:term(b,'mutual').__setitem__(1,-1),'negative Shannon weight')
    test('forward_reference',lambda b:b['copies'][0]['source'].__setitem__(0,4),'invalid source')
    test('bad_position',lambda b:term(b,'exchange').__setitem__(3,1<<20),'invalid exchange')
    test('bad_step',lambda b:term(b,'independence').__setitem__(2,-1),'unknown step')
    test('future_mask',lambda b:term(b,'mutual').__setitem__(2,1<<60),'outside block')
    test('lost_equality',lambda b:b['terms'].remove(term(b,'independence')),'uncancelled auxiliary entropy')
    test('extra_entropy',lambda b:b['terms'].append(['entropy',1,1,0]),'wrong target')
    test('boolean_weight',lambda b:term(b,'mutual').__setitem__(1,True),'term syntax')
    return verdicts

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    parser.add_argument('--expected',required=True,type=Fraction)
    parser.add_argument('--sha256')
    parser.add_argument('--negative',action='store_true')
    args=parser.parse_args()
    raw=args.certificate.read_bytes()
    digest=hashlib.sha256(raw).hexdigest()
    require(not args.sha256 or args.sha256==digest,'digest mismatch')
    data=json.loads(raw,object_pairs_hook=unique)
    report=check(data,args.expected)
    report['sha256']=digest
    if args.negative:
        report['rejected']=negative(data)
    print(json.dumps(report,indent=2))
