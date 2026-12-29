"""Independent checks for CodeTop ranks 781–790."""


def ranks_781_784_786_789_790(check):
    from .support import words,spans
    from collections import deque
    def binary(s):
        return sum(p.count("0")==p.count("1") and sum(a!=b for a,b in zip(p,p[1:]))==1 for p in spans(s))
    check(781,((s,) for s in words("01",9,1)),"countBinarySubstrings",binary)
    def window(s,t,b):
        return max((len(p) for p in spans([abs(ord(a)-ord(b)) for a,b in zip(s,t)]) if sum(p)<=b),default=0)
    check(784,((s,t,b) for s in words("ab",4,1) for t in words("ac",len(s),len(s)) for b in range(5)),"equalSubstring",window)
    def distance(start,target):
        queue=deque([(start,0)])
        seen={start}
        while queue:
            x,d=queue.popleft()
            if x==target:
                return d
            for y in (x-1,x*2):
                if 0<y<=2*max(start,target) and y not in seen:
                    seen.add(y)
                    queue.append((y,d+1))
    check(786,((x,y) for x in range(1,41) for y in range(1,101)),"brokenCalc",distance)
    cut=[0,1]
    for n in range(2,1001):
        cut.append(max(x*max(n-x,cut[n-x]) for x in range(1,n)))
    check(789,((n,) for n in range(2,1001)),"cuttingRope",lambda n:cut[n]%1000000007)
    ways=[1]
    for n in range(1,301):
        ways.append(sum(ways[-3:]))
    check(790,((n,) for n in range(1,301)),"waysToStep",lambda n:ways[n]%1000000007)


def ranks_782_785_787(check):
    import random
    rng = random.Random(781)
    import functools
    between={}
    for a,b,c in [(1,2,3),(4,5,6),(7,8,9),(1,4,7),(2,5,8),(3,6,9),(1,5,9),(3,5,7)]:
        between[a,c]=between[c,a]=b
    @functools.lru_cache(None)
    def patterns(tail,remaining):
        res=[1]+[0]*len(remaining)
        for x in remaining:
            if between.get((tail,x)) not in remaining:
                for i,v in enumerate(patterns(x,remaining-{x})):
                    res[i+1]+=v
        return res
    cnt=patterns(0,frozenset(range(1,10)))
    check(782,[(1,1),(1,3),(3,4),(6,8),(4,9),(9,9)],"numberOfPatterns",lambda m,n:sum(cnt[m:n+1]))
    def exchange(t,k):
        frontier={t}
        for _ in range(k):
            frontier |= {a[:i]+a[i:i+2][::-1]+a[i+2:] for a in frontier for i in range(len(a)-1)}
        return min(frontier)
    check(785,(("1"+"".join(rng.choices("012345",k=rng.randrange(7))),rng.randrange(6)) for _ in range(88)),"minInteger",exchange)
    def merge(labels,counts,pairs):
        links={i:{i} for i in range(len(labels))}
        for i,j in pairs:
            links[i].add(j)
            links[j].add(i)
        result=[]
        left=set(links)
        while left:
            start=min(left)
            q=[start]
            left.remove(start)
            for i in q:
                for j in links[i]&left:
                    left.remove(j)
                    q.append(j)
            total=sum(counts[i] for i in q)
            if total:
                result.append(f"{labels[start]}({total})")
        return result
    check(787,((list("ABCDEFG"),[rng.randint(0,30) for _ in range(7)],[rng.sample(range(7),2) for _ in range(rng.randrange(12))]) for _ in range(90)),
          "trulyMostPopular",merge)


def ranks_783_788(check):
    import random
    import itertools
    from collections import Counter
    from .support import trees,traverse,paths
    rng=random.Random(783)
    def commands():
        counts=Counter()
        ops=["min","max"]
        for _ in range(50):
            key=rng.choice(["a","bb","cat","abc"])
            if counts[key] and rng.random()<.5:
                counts[key]-=1
                ops.append("-"+key)
            elif rng.random()<.6:
                counts[key]+=1
                ops.append("+"+key)
            else:
                ops.append(rng.choice(["min","max"]))
        return ops
    def frequency(ops):
        counts=Counter()
        result=[]
        for op in ops:
            if op[0] in "+-":
                counts[op[1:]]+=1 if op[0]=="+" else -1
                if counts[op[1:]]==0:
                    del counts[op[1:]]
            else:
                limit=(min if op=="min" else max)(counts.values(),default=0)
                result.append({k for k,x in counts.items() if x==limit} or {""})
        return result
    check(783, ((commands(),) for _ in range(240)), "simulate", frequency,
          equivalent=lambda wanted,got:len(wanted)==len(got) and all(x in valid for valid,x in zip(wanted,got)))
    def inputs():
        for t in trees(4):
            for seq in itertools.combinations_with_replacement([-1,0,1],len(paths(t))):
                for node,value in zip(traverse(t,"LNR"),seq):
                    node.val=value
                yield t,
    def modes(t):
        counts=Counter(paths(t).values())
        return sorted(x for x in counts if counts[x]==max(counts.values()))
    check(788, inputs(), "findMode", modes)


def cases(check):
    ranks_781_784_786_789_790(check)
    ranks_782_785_787(check)
    ranks_783_788(check)
