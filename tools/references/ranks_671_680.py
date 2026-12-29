"""Independent checks for CodeTop ranks 671–680."""


def ranks_671_675_680(check):
    from .support import arrays


    def flips(a):
        def score(x):
            return sum(abs(p-q) for p,q in zip(x,x[1:]))
        return max(score(a[:i]+a[i:j][::-1]+a[j:]) for j in range(1,len(a)+1) for i in range(j))

    check(671,((a,list(map(int,str(n)))) for a in (1,2,7,191,1337,2147483647) for n in range(1,301)),
          "superPow",lambda a,b:pow(a,int("".join(map(str,b))),1337))
    check(675,((n,) for n in range(1,2001)),"checkPerfectNumber",
          lambda n:sum(x for x in range(1,n) if n%x==0)==n)
    check(680,arrays((-3,0,1,5),6,1),"maxValueAfterReverse",flips)


def ranks_672_673_674_676(check):
    import itertools as it
    import random
    from .support import arrays
    rng=random.Random(672)
    def sample():
        return ["".join(rng.choices("azb",k=rng.randint(1,10))) for _ in range(10)]
    def freq(a,b):
        return [sum(w.count(min(w))>v.count(min(v)) for w in b) for v in a]
    check(672, ((sample(),sample()) for _ in range(100)), "numSmallerByFrequency",freq)
    check(673, ((a,k) for a, in arrays((0,1,2),6,1) for k in range(1,len(a)+1)), "mostCompetitive",
          lambda a,k:list(min(it.combinations(a,k))))
    check(674, ((sorted(a),sorted(b)) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "merge",
          lambda a,b:sorted(a+b),arguments=lambda t:(t[0]+[0]*len(t[1]),len(t[0]),t[1],len(t[1])),in_place=True)
    def drink(n,k):
        empty=0
        total=0
        while n:
            n-=1
            empty+=1
            total+=1
            if empty==k:
                empty=0
                n+=1
        return total
    check(676,it.product(range(1,101),range(2,20)),"numWaterBottles",drink)


def ranks_677_678_679(check):
    import random
    rng = random.Random(671)
    def cost(n, flights, src, dst, k):
        def visit(city, left, price):
            if city == dst:
                return price
            if left == 0:
                return 10**6
            return min((visit(v,left-1,price+w) for u,v,w in flights if u == city), default=10**6)
        price = visit(src,k+1,0)
        return price if price < 10**6 else -1
    def flights():
        for _ in range(80):
            n = rng.randint(2,6)
            edges = [[i,j,rng.randint(1,100)] for i in range(n) for j in range(n) if i!=j and rng.random()<.35][:12]
            yield (n,edges,*rng.sample(range(n),2),rng.randrange(n))
    check(677, flights(), "findCheapestPrice", cost)
    def hunt(a):
        import collections
        grid = {(r,c):x for r,row in enumerate(a) for c,x in enumerate(row) if x != "#"}
        src = next(p for p,c in grid.items() if c == "S")
        missing = frozenset(p for p,c in grid.items() if c == "M")
        q = collections.deque([(src,missing,False,0)])
        seen = set()
        while q:
            p, missing, held, d = q.popleft()
            if (p,missing,held) in seen:
                continue
            seen.add((p,missing,held))
            if grid[p] == "T" and not missing:
                return d
            if grid[p] == "O" and not held:
                q.appendleft((p,missing,True,d))
            if held and p in missing:
                q.appendleft((p,missing-{p},False,d))
            for u in grid:
                if abs(u[0]-p[0])+abs(u[1]-p[1]) == 1:
                    q.append((u,missing,held,d+1))
        return -1
    def games():
        for _ in range(150):
            a = list("ST" + "M"*rng.randrange(3))
            a += rng.choices("O..#",k=12-len(a))
            rng.shuffle(a)
            yield [a[:4],a[4:8],a[8:]],
    check(678, games(), "minimalSteps", hunt)
    check(679, ((rng.choices(range(-6,7),k=rng.randint(1,20)),rng.randrange(8)) for _ in range(90)), "containsNearbyDuplicate",
          lambda a,k: any(a[i] == a[j] and i-j <= k for i in range(len(a)) for j in range(i)))


def cases(check):
    ranks_671_675_680(check)
    ranks_672_673_674_676(check)
    ranks_677_678_679(check)
