"""Independent checks for CodeTop ranks 711–720."""


def ranks_711_713_717_719(check):
    import itertools as it
    import random
    from .support import arrays,linked,paths,trees
    check(711, ((list(x),) for n in range(1,7) for x in it.combinations_with_replacement(range(7),n)),
          "hIndex",lambda a:max(k for k in range(len(a)+1) if sum(x>=k for x in a)>=k))
    rng=random.Random(713)
    def generate(d,env):
        if not d or rng.random()<.2:
            x=rng.choice(list(env)+[str(rng.randint(-3,3))])
            return x,env[x] if x in env else int(x)
        if rng.random()<.5:
            a,x=generate(d-1,env)
            b,y=generate(d-1,env)
            if rng.random()<.5:
                return f"(add {a} {b})",x+y
            return f"(mult {a} {b})",x*y
        key=rng.choice(["a","b","a1"])
        a,x=generate(d-1,env)
        b,y=generate(d-1,{**env,key:x})
        return f"(let {key} {a} {b})",y
    expr=dict(generate(3,{}) for _ in range(260))
    expr["(let x 2 x (add x 1) (add (let x 8 x) x))"]=11
    check(713, ((x,) for x in expr), "evaluate",expr.__getitem__)
    def branches(t):
        m=paths(t)
        return [[m[p[:i]] for i in range(len(p)+1)] for p in m]
    check(717, ((a,t) for t in trees(3,alphabet=(1,2)) for a, in arrays((1,2),4,1)),
          "isSubPath",lambda a,t:any(p[-len(a):]==a for p in branches(t)),arguments=lambda x:(linked(x[0]),x[1]))
    def longest(t):
        return max([0]+[len(p)-i for p in branches(t) for i in range(len(p)) if p[i:]==list(range(p[i],p[i]+len(p)-i))])
    check(719, ((t,) for t in trees(4,alphabet=(-1,0,1))),"longestConsecutive",longest)


def ranks_712_714_716(check):
    import itertools
    from .support import arrays


    def tower(a,b):
        people = list(zip(a,b))
        for n in range(len(a),0,-1):
            if any(all(x<u and y<v for (x,y),(u,v) in itertools.pairwise(t))
                   for t in itertools.permutations(people,n)):
                return n
        return 0

    check(712,((n,) for n in range(6)), "countNumbersWithUniqueDigits",
          lambda n:sum(len(set(str(i)))==len(str(i)) for i in range(10**n)))
    check(714,arrays((0,1,7,1000000000),6,1), "totalHammingDistance",
          lambda a:sum(sum(i!=j for i,j in zip(f"{x:030b}",f"{y:030b}")) for x,y in itertools.combinations(a,2)))
    people = itertools.product(range(1,4),repeat=2)
    check(716,((list(a),list(b)) for t in itertools.combinations_with_replacement(people,5)
               for a,b in [zip(*t)]), "bestSeqAtIndex",tower)


def ranks_715_718_720(check):
    import random
    rng = random.Random(711)
    import itertools
    def triangles(rows):
        return ["Yes" if abs(a-b)<c<a+b else "No" for a,b,c in rows]
    check(715, (([rng.choices([1,2,3,4,5,2**31-2,2**31-1],k=3) for _ in range(rng.randrange(17))],) for _ in range(100)),
          "triangleJudgement", triangles)
    def boxes():
        for _ in range(180):
            a = [*"SBT",*rng.choices("...#",k=13)]
            rng.shuffle(a)
            yield [a[i:i+4] for i in range(0,16,4)],
    def minimum(board):
        import heapq
        grid = {(r,c):ch for r,row in enumerate(board) for c,ch in enumerate(row) if ch!="#"}
        pos,box,goal=[next(p for p in grid if grid[p]==ch) for ch in "SBT"]
        q=[(0,pos,box)]
        seen=set()
        while q:
            d,p,b=heapq.heappop(q)
            if b==goal:
                return d
            if (p,b) in seen:
                continue
            seen.add((p,b))
            for r,c in [(1,0),(0,1),(-1,0),(0,-1)]:
                u=(p[0]+r,p[1]+c)
                v=(b[0]+r,b[1]+c) if u==b else b
                if u in grid and v in grid:
                    heapq.heappush(q,(d+int(u==b),u,v))
        return -1
    check(718, boxes(), "minPushBox", minimum)
    def cost(n,roads):
        def connected(edges):
            seen={1}
            for _ in range(n-1):
                for x,y,_ in edges:
                    if x in seen or y in seen:
                        seen.update((x,y))
            return len(seen)==n
        return min((sum(w for x,y,w in e) for e in itertools.combinations(roads,n-1) if connected(e)), default=-1)
    def roads():
        for _ in range(90):
            n=rng.randint(1,6)
            a=[[i,j,rng.randint(0,100000)] for i,j in itertools.combinations(range(1,n+1),2) if rng.random()<.6]
            if a:
                a.append([a[0][1],a[0][0],0])
            yield n,a
    check(720, roads(), "minimumCost", cost)


def cases(check):
    ranks_711_713_717_719(check)
    ranks_712_714_716(check)
    ranks_715_718_720(check)
