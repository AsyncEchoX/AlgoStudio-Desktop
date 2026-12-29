"""Independent checks for CodeTop ranks 681–690."""


def ranks_681_684_686_689(check):
    import random
    rng = random.Random(681)
    import itertools
    def circles():
        for _ in range(180):
            a,b = sorted(rng.sample(range(-6,7),2))
            c,d = sorted(rng.sample(range(-6,7),2))
            yield rng.randint(1,6), rng.randint(-9,9), rng.randint(-9,9), a,c,b,d
    check(681, circles(), "checkOverlap",
          lambda r,x,y,a,b,c,d: any((i-x)**2+(j-y)**2<=r*r for i in range(a,c+1) for j in range(b,d+1)))
    def binary():
        for _ in range(100):
            n = rng.randint(1,7)
            yield [[rng.randrange(2) for _ in range(n)] for _ in range(rng.randint(1,7))],
    check(684, binary(), "countCornerRectangles",
          lambda g: sum(a[i]*b[i]*a[j]*b[j] for a,b in itertools.combinations(g,2) for i,j in itertools.combinations(range(len(a)),2)))
    def cities():
        for _ in range(80):
            n = rng.randint(2,6)
            yield n, [[i,j,rng.randint(1,15)] for i,j in itertools.combinations(range(n),2) if rng.random()<.55], rng.randint(1,30)
    def city(n, edges, limit):
        def count(src):
            reached = set()
            q = [(src,limit,{src})]
            while q:
                u,budget,seen = q.pop()
                reached.add(u)
                for a,b,w in edges:
                    if u in (a,b) and a+b-u not in seen and w<=budget:
                        q.append((a+b-u,budget-w,seen|{a,b}))
            return len(reached),-src
        return min(range(n),key=count)
    check(686, cities(), "findTheCity", city)
    def swaps():
        for _ in range(120):
            x,y = rng.sample(range(1,15),2)
            z = rng.randint(15,35)
            extra = rng.choices(range(1,15),k=rng.randint(1,7))
            a,b = [*extra,x,z-y],[*extra,y,z-x]
            rng.shuffle(a)
            rng.shuffle(b)
            yield a,b
    def feasible(a,b):
        pairs = set()
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                if sum(a[:i]+[y]+a[i+1:]) == sum(b[:j]+[x]+b[j+1:]):
                    pairs.add((x,y))
        return pairs
    check(689, swaps(), "fairCandySwap", feasible,
          equivalent=lambda pairs, got: tuple(got) in pairs and got[0] == min(x for x,y in pairs))


def ranks_682_687_688(check):
    from .support import trees, paths
    import random
    def largest(t):
        d=paths(t)
        return [max(v for p,v in d.items() if len(p)==i) for i in sorted(set(map(len,d)))]
    check(682, ((t,) for t in trees(4,alphabet=(-1,1))),"largestValues",largest)
    def encode(t):
        d=paths(t)
        return [(len(p)+1)*100+(int("0"+p.replace("L","0").replace("R","1"),2)+1)*10+d[p] for p in sorted(d,key=lambda x:(len(x),x))]
    def expected(a):
        m={x//10:x%10 for x in a}
        def visit(d,p):
            x=d*10+p
            if x in m:
                lower=list(visit(d+1,2*p-1))+list(visit(d+1,2*p))
                for y in lower or [0]:
                    yield m[x]+y
        return sum(visit(1,1))
    check(687, ((encode(t),) for t in trees(7,1) if max(map(len,paths(t)))<=3),"pathSum",expected)
    def model(n,ops):
        a=[]
        out=[]
        for op,k,v in ops:
            if op==1 and len(a)<n:
                a.append(k)
            if op==0:
                out.append(a.pop() if a else -1)
            if op==2:
                a=[x+v if i<k else x for i,x in enumerate(a)]
        return out
    rng=random.Random(688)
    actions=[[1,2,0],[1,3,0],[0,0,0],[2,1,7],[2,4,8]]
    check(688, ((rng.randint(1,4),rng.choices(actions,k=25)) for _ in range(200)), "simulate",model)


def ranks_683_685_690(check):
    from itertools import product, combinations_with_replacement
    from functools import lru_cache
    from .support import words, subsets


    @lru_cache(None)
    def changes(a,b):
        if a==b:
            return True
        if sorted(a)!=sorted(b):
            return False
        return any(changes(a[:i],b[:i]) and changes(a[i:],b[i:]) or
                   changes(a[:i],b[-i:]) and changes(a[i:],b[:-i]) for i in range(1,len(a)))

    check(683,((a,b) for n in range(1,6) for a,b in product(words("ab",n,n),repeat=2)),"isScramble",changes)
    check(685,((list(a),target) for n in range(1,7) for a in combinations_with_replacement((1,2,4,7),n)
               for target in range(1,15)), "numSubseq",
          lambda a,target:sum(min(s)+max(s)<=target for s in subsets(a) if s))
    check(690,((list(a),) for n in range(1,14) for a in combinations_with_replacement(range(5),n)
               if sum(4*a.count(x)>n for x in set(a))==1),"findSpecialInteger",lambda a:max(a,key=a.count))


def cases(check):
    ranks_681_684_686_689(check)
    ranks_682_687_688(check)
    ranks_683_685_690(check)
