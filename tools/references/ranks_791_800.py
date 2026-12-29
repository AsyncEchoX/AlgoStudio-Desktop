"""Independent checks for CodeTop ranks 791–800."""


def ranks_791_792_793_799(check):
    from .support import arrays,spans
    from itertools import combinations
    check(791,((a,b) for a, in arrays(stop=6) for b in range(-2,3)),"threeSumSmaller",lambda a,b:sum(sum(c)<b for c in combinations(a,3)))
    grammar="0"
    table=[]
    for row in range(1,12):
        table.append(grammar)
        grammar="".join("01" if c=="0" else "10" for c in grammar)
    check(792,((i+1,j+1) for i,s in enumerate(table) for j in range(len(s))),"kthGrammar",lambda i,j:int(table[i-1][j-1]))
    def count(a):
        return sum(len(p)>=3 and len(set(x-y for x,y in zip(p,p[1:])))==1 for p in spans(a))
    check(793,arrays(stop=7,start=1),"numberOfArithmeticSlices",count)
    def rotations(a):
        scores=[]
        for _ in a[:]:
            a=a[1:]+a[:1]
            scores.append(sum(i*x for i,x in enumerate(a)))
        return max(scores)
    check(799,arrays(stop=7,start=1),"maxRotateFunction",rotations)


def ranks_794_797_800(check):
    import itertools as it
    from .support import subsets,trees,traverse,paths,words,arrays
    def forest(t,cut):
        p=paths(t)
        keep={k for k,v in p.items() if v not in cut}
        roots=sorted((k for k in keep if not k or k[:-1] not in keep),key=p.get)
        return [{k[len(r):]:p[k] for k in keep if k.startswith(r) and all(k[:i] in keep for i in range(len(r),len(k)))} for r in roots]
    def observed(name,fn,args):
        orig=set(traverse(args[0]))
        out=fn(*args)
        nodes=[x for t in out for x in traverse(t)]
        assert len(set(nodes))==len(nodes) and set(nodes)<=orig
        return [paths(t) for t in sorted(out,key=lambda x:x.val)]
    def data():
        for t in trees(4):
            for node in traverse(t):
                node.val+=1
            for cut in subsets(paths(t).values()):
                yield t,list(cut)
    check(794,data(),"delNodes",forest,invoke=observed)
    def fmt(s,k):
        a=s.upper().replace("-","")[::-1]
        return "-".join(a[i:i+k] for i in range(0,len(a),k))[::-1]
    check(797,it.product(words("x4-",5,1),range(1,6)),"licenseKeyFormatting",fmt)
    check(800,arrays((0,1),9,1),"findMaxConsecutiveOnes",lambda a:max(map(len,"".join(map(str,a)).split("0"))))


def ranks_795_796_798(check):
    import random
    rng = random.Random(791)
    import itertools, re
    def knight(n,k,r,c):
        hops=[(a,b) for a,b in itertools.product(range(-2,3),repeat=2) if a*a+b*b==5]
        def survives(route):
            x,y=r,c
            for dx,dy in route:
                x+=dx
                y+=dy
                if not (0<=x<n and 0<=y<n):
                    return False
            return True
        return sum(map(survives,itertools.product(hops,repeat=k)))/(8**k)
    check(795,((n,k,i,j) for n in range(1,7) for k in range(4) for i in range(n) for j in range(n)),
          "knightProbability",knight,equivalent=lambda ans,out: abs(ans-out)<1e-12)
    def calendar(n,e,k):
        for t in range(1,n+1):
            for sched in itertools.product(range(t),repeat=n):
                if max(sched.count(i) for i in sched)<=k and all(sched[x-1]<sched[y-1] for x,y in e):
                    return t
        return -1
    check(796,((n,[rng.choices(range(1,n+1),k=2) for i in range(rng.randrange(8))],rng.randint(1,n)) for n in range(1,6) for _ in range(15)),
          "minNumberOfSemesters",calendar)
    texts=["","  ","0e-2 ","-1.E+5","1 2","12E","  +.5  ","+0","e3","1e+.3","-.","  -1.0E-0  "]+["".join(rng.choices("01eE+-a. ",k=rng.randrange(1,8))) for _ in range(320)]
    check(798,((t,) for t in texts),"isNumber",lambda t: re.fullmatch(r" *[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[Ee][+-]?[0-9]+)? *",t) is not None)


def cases(check):
    ranks_791_792_793_799(check)
    ranks_794_797_800(check)
    ranks_795_796_798(check)
