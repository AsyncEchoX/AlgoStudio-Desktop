"""Independent checks for CodeTop ranks 981–990."""


def ranks_981_986_988(check):
    import random
    rng = random.Random(981)
    def groups(w):
        labels=list(range(len(w)))
        for _ in range(len(w)):
            for i,a in enumerate(w):
                for j,b in enumerate(w):
                    if sum(x!=y for x,y in zip(a,b))==2 or a==b:
                        labels[i]=min(labels[i],labels[j])
        return len(set(labels))
    check(981,((["".join(rng.sample("aabcd",5)) for _ in range(rng.randint(1,14))],) for _ in range(89)),"numSimilarGroups",groups)
    def boards():
        for _ in range(96):
            a=[list("........") for _ in range(8)]
            for _ in range(30):
                x,y=rng.randrange(8),rng.randrange(8)
                dx=rng.randrange(2)
                cells={(x+i*dx,y+i*(1-dx)) for i in range(rng.randint(1,5))}
                if all(i<8 and j<8 and all(a[u][v]=="." for u,v in ((i,j),(i-1,j),(i+1,j),(i,j-1),(i,j+1)) if 0<=u<8 and 0<=v<8) for i,j in cells):
                    for i,j in cells:a[i][j]="X"
            yield a,
    def ships(a):
        cells={(i,j) for i,r in enumerate(a) for j,x in enumerate(r) if x=="X"}
        return len(cells)-sum((i+1,j) in cells for i,j in cells)-sum((i,j+1) in cells for i,j in cells)
    check(986,boards(),"countBattleships",ships)
    def progressions():
        for _ in range(125):
            x,d,n=rng.randint(-500,500),rng.randint(-100,100),rng.randint(3,40)
            a=[x+i*d for i in range(n+1)]
            a.pop(rng.randrange(1,n))
            yield a,
    def missing(a):
        for i,j in zip(a,a[1:]):
            if abs(i-j)>abs(a[0]-a[-1])//len(a):return (i+j)//2
        return a[0]
    check(988,progressions(),"missingNumber",missing)


def ranks_982_989_990(check):
    from .support import words, arrays
    from itertools import combinations,combinations_with_replacement
    def flips(s):
        return min(sum(x!=y for x,y in zip(s,"0"*i+"1"*(len(s)-i))) for i in range(len(s)+1))
    check(982,((s,) for s in words("01",9,1)),"minFlipsMonoIncr",flips)
    def partition(a,k):
        bins=[[] for _ in range(k)]
        def fill(i):
            if i==len(a):return sum(max(b)-min(b) for b in bins)
            ans=999
            for b in bins:
                if a[i] not in b and len(b)<len(a)//k:
                    b.append(a[i])
                    ans=min(ans,fill(i+1))
                    b.pop()
                    if not b:break
            return ans
        x=fill(0)
        return -1 if x==999 else x
    check(989,((list(a),k) for n in range(1,7) for a in combinations_with_replacement(range(1,n+1),n) for k in range(1,n+1) if n%k==0),"minimumIncompatibility",partition)
    def points(a):
        for k in range(2,6):
            for p in combinations(range(5),k):
                if all(sum(l<=x<=r for x in p)>=2 for l,r in a):return k
    check(990,(([list(pair) for pair in pairs],) for n in range(1,5) for pairs in combinations_with_replacement(tuple(combinations(range(5),2)),n)),"intersectionSizeTwo",points)


def ranks_983_984_985_987(check):
    import random,itertools as it
    from .support import arrays,trees,paths
    def encode(t):
        if not t:
            return ""
        return str(t.val)+("("+encode(t.left)+")" if t.left or t.right else "")+("("+encode(t.right)+")" if t.right else "")
    check(983,((t,) for t in trees(4,alphabet=(-10,0,13))),"str2tree",paths,arguments=lambda args:(encode(args[0]),),normalize=paths)
    def optimal(a,k):
        pool={tuple(a)}
        for _ in range(k):
            pool={state[:i]+(-x,)+state[i+1:] for state in pool for i,x in enumerate(state)}
        return max(map(sum,pool))
    check(984,((a,k) for a, in arrays((-3,-1,0,2),4,1) for k in range(1,5)),"largestSumAfterKNegations",optimal)
    words=["a","b","ab","ac","aa","abc","cba","aaa"]
    def query(book,asks):
        possible={x[:i]+c+x[i+1:] for x in book for i in range(len(x)) for c in "abc" if c!=x[i]}
        return [x in possible for x in asks]
    def both(name,fn,args):
        book,asks=args
        obj=fn.__self__
        obj.buildDict(book)
        api=[obj.search(x) for x in asks]
        out=fn(*args)
        assert out==api
        return out
    check(985,((list(a),words) for n in range(1,6) for a in it.combinations(words,n)),"queries",query,invoke=both)
    def accepted(a):
        busy=set()
        out=[]
        for l,r in a:
            ok=busy.isdisjoint(range(l,r))
            if ok:busy.update(range(l,r))
            out.append(ok)
        return out
    rng=random.Random(987)
    check(987,(( [sorted(rng.sample(range(15),2)) for _ in range(18)],) for _ in range(360)),"simulate",accepted)


def cases(check):
    ranks_981_986_988(check)
    ranks_982_989_990(check)
    ranks_983_984_985_987(check)
