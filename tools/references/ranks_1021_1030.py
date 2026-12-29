"""Independent checks for CodeTop ranks 1021–1030."""


def ranks_1021_1023_1028_1030(check):
    from .support import trees, linked, nodes, traverse, paths, arrays
    from functools import lru_cache
    def cut(root,limit):
        p=paths(root)
        leaves=[k for k in p if k+"L" not in p and k+"R" not in p]
        good=[k for k in leaves if sum(p[k[:i]] for i in range(len(k)+1))>=limit]
        return {k:v for k,v in p.items() if any(end.startswith(k) for end in good)}
    check(1021,((t,limit) for t in trees(4,alphabet=(-2,0,2)) for limit in (-2,0,1,3)),"sufficientSubset",cut,normalize=paths)
    def games():
        for t in trees(5,1):
            n=len(paths(t))
            if n%2:
                for node in traverse(t):
                    node.val+=1
                for x in range(1,n+1):
                    yield t,n,x
    def blue_wins(t,n,x):
        graph=[set() for _ in range(n+1)]
        for node in traverse(t):
            for child in (node.left,node.right):
                if child:
                    graph[node.val].add(child.val)
                    graph[child.val].add(node.val)
        @lru_cache(None)
        def play(r,b,red,passed):
            moves=set().union(*(graph[i] for i in (r if red else b)))-r-b
            if not moves:
                return len(b)>len(r) if passed else play(r,b,not red,True)
            if red:
                return all(play(r|{m},b,False,False) for m in moves)
            return any(play(r,b|{m},True,False) for m in moves)
        return any(play(frozenset({x}),frozenset({y}),True,False) for y in range(1,n+1) if x!=y)
    check(1023,games(),"btreeGameWinningMove",blue_wins)
    def slices(a,k):
        parts=[[] for _ in range(k)]
        for i in range(len(a)):
            parts[i%k].append(None)
        out=[]
        for part in parts:
            out.append(a[:len(part)])
            a=a[len(part):]
        return out
    def identity(name,solve,args):
        old=nodes(args[0])
        res=[nodes(part) for part in solve(*args)]
        assert old==sum(res,[]),name
        return [[v.val for v in row] for row in res]
    check(1028,((a,k) for a, in arrays((0,1),6) for k in range(1,9)),"splitListToParts",slices,arguments=lambda t:(linked(t[0]),t[1]),invoke=identity)
    def clean(t,targets):
        p={key:int("1"+key.replace("L","0").replace("R","1"),2)-1 for key in paths(t)}
        return p,[v in p.values() for v in targets]
    check(1030,((t,list(range(32))) for t in trees(6,1,(-1,))),"simulate",clean,observe=lambda res,data:(paths(data[0]),res))


def ranks_1022_1025_1027(check):
    from .support import arrays,words
    from math import comb
    check(1022,((2*n,) for n in range(1,81)),"numberOfWays",lambda n:comb(n,n//2)//(n//2+1)%1000000007)
    def coin(a,k):
        paths=[]
        def walk(path,cost):
            i=path[-1]
            if i==len(a):paths.append((cost,path))
            for j in range(i+1,min(i+k,len(a))+1):
                if a[j-1]>=0:walk(path+[j],cost+a[j-1])
        walk([1],a[0])
        return min(paths)[1] if paths else []
    check(1025,((a,k) for a, in arrays((-1,0,2),6,1) if a[0]>=0 for k in range(1,4)),"cheapestJump",coin)
    def pal(s):
        vals={""}
        for x in s:vals|={p+x for p in vals}
        return sum(p==p[::-1] for p in vals)-1
    check(1027,((s,) for s in words("abc",6,1)),"countPalindromicSubsequences",pal)


def ranks_1024_1026_1029(check):
    import random
    rng = random.Random(1021)
    def right(pairs):
        return [min(((a,i) for i,(a,b) in enumerate(pairs) if a>=end),default=(None,-1))[1] for start,end in pairs]
    check(1024, [([[v,v+rng.randrange(12)] for v in rng.sample(range(-35,35),rng.randint(1,32))],) for _ in range(100)], "findRightInterval", right)
    def mst(p):
        # Cheapest tree for each possible set of connected vertices containing 0.
        table = {1:0}
        for _ in range(1,len(p)):
            nxt = {}
            for mask,cost in table.items():
                for i,(x,y) in enumerate(p):
                    if mask>>i & 1:
                        continue
                    edge=min(abs(x-X)+abs(y-Y) for j,(X,Y) in enumerate(p) if mask>>j&1)
                    s=mask | (1<<i)
                    nxt[s]=min(nxt.get(s,10**18),cost+edge)
            table=nxt
        return min(table.values())
    check(1026, [([[v//11-5,v%11-5] for v in rng.sample(range(121),rng.randint(1,8))],) for _ in range(80)],"minCostConnectPoints",mst)
    def nth(n,a,b):
        if n==10**9:
            return n*a%1000000007
        return sorted({d*i for d in (a,b) for i in range(1,n+1)})[n-1]%1000000007
    check(1029, [(10**9,40000,40000),(10**9,2,6)] + [(rng.randint(1,200),rng.randint(2,40000),rng.randint(2,40000)) for _ in range(160)],"nthMagicalNumber",nth)


def cases(check):
    ranks_1021_1023_1028_1030(check)
    ranks_1022_1025_1027(check)
    ranks_1024_1026_1029(check)
