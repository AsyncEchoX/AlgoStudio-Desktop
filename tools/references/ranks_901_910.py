"""Independent checks for CodeTop ranks 901–910."""


def ranks_901_905_909(check):
    import random,itertools as it
    from collections import Counter
    from types import SimpleNamespace
    rng=random.Random(901)
    def ops():
        for _ in range(160):
            s="".join(rng.choices("abc",k=16))
            indices=rng.sample(range(0,16,2),rng.randrange(8))
            src=[s[i:i+2] if rng.randrange(2) else "a" for i in indices]
            dst=[rng.choice(["a","cc","bba"]) for i in indices]
            yield s,indices,src,dst
    def submit(s,indices,src,dst):
        cells=list(s)
        for i,x,y in zip(indices,src,dst):
            if s[i:i+len(x)]==x:
                cells[i]=y
                for k in range(1,len(x)):
                    cells[i+k]=""
        return "".join(cells)
    check(901,ops(),"findReplaceString",submit)
    def d(a,b):
        return sum((x-y)**2 for x,y in zip(a,b))
    points=list(it.product(range(-1,2),repeat=2))
    check(905,(([list(x) for x in group],) for n in range(1,6) for group in it.combinations(points,n)),"numberOfBoomerangs",lambda a:sum(d(x,y)==d(x,z) for x,y,z in it.permutations(a,3)))
    def lattice(boxes):
        return [[x,y] for a,b,c,d in boxes for y in range(b,d+1) for x in range(a,c+1)]
    def tickets():
        for _ in range(120):
            boxes=[[x,-1,x+rng.randrange(3),rng.randrange(-1,2)] for x in rng.sample([-8,-3,2,7],rng.randint(1,3))]
            pool=lattice(boxes)
            order=list(range(1,len(pool)+1))
            rng.shuffle(order)
            yield boxes,order
    def uniform(name,fn,args):
        boxes,order=args
        points=lattice(boxes)
        actual=fn(boxes,order)
        assert Counter(map(tuple,actual))==Counter(map(tuple,points))
        live=type(fn.__self__)(boxes)
        draws=iter(order)
        def sample(lo,hi):
            assert lo==1 and hi==len(points)+1
            return next(draws)
        env=live.pick.__globals__
        original=env["random"]
        try:
            env["random"]=SimpleNamespace(randrange=sample)
            assert [live.pick() for _ in order]==actual
            assert next(draws,None) is None
        finally:
            env["random"]=original
        return actual
    check(909,tickets(),"simulate",lambda b,t:[lattice(b)[k-1] for k in t],invoke=uniform)


def ranks_902_904_906_910(check):
    from .support import subsets,words
    from itertools import product,permutations,accumulate
    from functools import lru_cache
    def trees(a):
        @lru_cache(None)
        def forms(root):
            return 1+sum(forms(x)*forms(y) for x in a for y in a if x*y==root)
        return sum(map(forms,a))%1000000007
    check(902,((list(t),) for t in subsets([2,3,4,6,8,9,12,16,24,36]) if t),"numFactoredBinaryTrees",trees)
    good={"","0","1","8"}
    for length in range(2,6):
        good|={a+s+b for a,b in ["00","11","69","96","88"] for s in good if len(s)==length-2}
    check(904,((str(i),) for i in range(3000)),"isStrobogrammatic",lambda s:s in good)
    def classes(courses):
        for n in range(len(courses),0,-1):
            for p in permutations(courses,n):
                if all(x<=d for x,(_,d) in zip(accumulate(a for a,b in p),p)):
                    return n
        return 0
    check(906,(([list(pair) for pair in p],) for p in product(((1,2),(2,1),(3,6),(2,5),(4,5)),repeat=4)),"scheduleCourse",classes)
    def common(x,y):
        return max((x[:i] for i in range(1,len(x)+1) if x[:i]*(len(x)//i)==x and x[:i]*(len(y)//i)==y),key=len,default="")
    check(910,((a,b) for a in words("AB",5,1) for b in words("AB",5,1)),"gcdOfStrings",common)


def ranks_903_907_908(check):
    import random
    rng = random.Random(901)
    from fractions import Fraction
    def pages(urls,edges,start):
        host=urls[start].split("/")[2]
        visited={start}
        for i in urls:
            visited|={v for u,v in edges if u in visited and urls[v].split("/")[2]==host}
        return [urls[i] for i in sorted(visited)]
    addresses=["http://a.io","http://a.io/b","http://a.io/c","http://a.io/x","http://a.io.dev","http://b.io"]
    graph=[[0,1],[0,2],[1,3],[2,3],[3,0],[3,4],[4,5]]
    trials=[(addresses,graph,0)]*8+[(addresses,[rng.choices(range(6),k=2) for _ in range(rng.randint(0,24))],rng.randrange(6)) for _ in range(46)]
    check(903,trials,"crawl",pages)
    def active(ids,types,values):
        groups={t:[v for u,v in zip(types,values) if t==u] for t in types}
        mean={k:Fraction(sum(v),len(v)) for k,v in groups.items()}
        return sorted(i for i in set(ids) if sum(v>mean[t] for j,t,v in zip(ids,types,values) if i==j)>=2)
    def activity():
        for _ in range(112):
            pairs=[(i,t) for i in range(8) for t in "ABCd" if rng.randrange(3)]
            rng.shuffle(pairs)
            yield [i for i,t in pairs],[t for i,t in pairs],[rng.choice([0,2,3,2147483647]) for _ in pairs]
    check(907,activity(),"activeBusinesses",active)
    def products(dates,names):
        rows=[]
        for d in sorted(set(dates)):
            sold=sorted({v for t,v in zip(dates,names) if d==t})
            rows.append(f"{d} {len(sold)} "+",".join(sold))
        return rows
    check(908,((rng.choices(["2020-02-29","2020-01-31","2021-05-04"],k=n),rng.choices(["T-Shirt","Apple","apple","Bag"],k=n)) for n in range(33)),"groupProducts",products)


def cases(check):
    ranks_901_905_909(check)
    ranks_902_904_906_910(check)
    ranks_903_907_908(check)
