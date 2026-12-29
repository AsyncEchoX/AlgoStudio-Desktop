"""Independent checks for CodeTop ranks 1101–1110."""


def ranks_1101_1102_1104_1109(check):
    from itertools import combinations, combinations_with_replacement,permutations
    from .support import arrays,words
    def valid(n,a):
        return sorted(a)==list(range(1,n+1)) and all(x+z!=2*y for x,y,z in combinations(a,3))
    check(1101,((i,) for i in range(1,41)),"beautifulArray",lambda n:n,equivalent=valid)
    def windows(a,k):
        return list(min((p for p in combinations(range(len(a)-k+1),3) if p[0]+k<=p[1] and p[1]+k<=p[2]),key=lambda p:(-sum(sum(a[i:i+k]) for i in p),p)))
    check(1102,((a,k) for a, in arrays((1,3),8,3) for k in range(1,len(a)//3+1)),"maxSumOfThreeSubarrays",windows)
    check(1104,((s,k) for s in words("ab",7,1) for k in range(1,len(s)+1)),"maxVowels",lambda s,k:max(sum(x in "aeiou" for x in s[i:i+k]) for i in range(len(s)-k+1)))
    def chain(a):
        return max(n for n in range(1,len(a)+1) if any(all(x[1]<y[0] for x,y in zip(p,p[1:])) for p in permutations(a,n)))
    check(1109,(([list(x) for x in reversed(a)],) for n in range(1,5) for a in combinations_with_replacement(tuple(combinations(range(-2,3),2)),n)),"findLongestChain",chain)


def ranks_1103_1106_1108_1110(check):
    import random
    rng = random.Random(1101)
    import itertools,collections
    def ladder(a,b,words):
        best=[len(words)+2]
        result=[]
        def visit(path,unused):
            if len(path)>best[0]:
                return
            u=path[-1]
            if u==b:
                if len(path)<best[0]:
                    result.clear()
                    best[0]=len(path)
                result.append(path)
                return
            for v in sorted(unused):
                if sum(x!=y for x,y in zip(u,v))==1:
                    visit(path+[v],unused-{v})
        visit([a],set(words)-{a})
        return result
    ws=["".join(t) for t in itertools.product("ab",repeat=3)]
    check(1103,[("aaa","bbb",rng.sample(ws,rng.randrange(9))) for _ in range(80)]+[("aaa","bbb",ws)],"findLadders",ladder)
    def pigs(b,d,t):
        rounds=t//d
        # Explicitly count observation tuples, truncating at the requested capacity.
        for p in range(11):
            observations=itertools.product(range(rounds+1),repeat=p)
            if sum(1 for _ in itertools.islice(observations,b))==b:return p
    check(1106,[(b,d,t) for b in (1,2,3,4,5,8,9,16,27,64,125,625,1000) for d,t in [(1,1),(1,100),(5,13),(3,13),(10,89)]],"poorPigs",pigs)
    def meet(a):
        p=[(i,j) for i,row in enumerate(a) for j,v in enumerate(row) if v]
        return min(sum(abs(i-r)+abs(j-c) for i,j in p) for r in range(len(a)) for c in range(len(a[0])))
    boards=[]
    for m in range(1,9):
        for n in range(1,9):
            a=[[rng.randrange(2) for _ in range(n)] for _ in range(m)]
            a[rng.randrange(m)][rng.randrange(n)]=1
            boards.append((a,))
    check(1108,boards,"minTotalDistance",meet)
    def swaps(a,b):
        # Match occurrences with the same letter, maximize cycles, then subtract from length.
        alphabet=sorted(set(a))
        groups=[[i for i,x in enumerate(a) if x==c] for c in alphabet]
        perm=[list(itertools.permutations(i for i,x in enumerate(b) if x==c)) for c in alphabet]
        best=len(a)
        for images in itertools.product(*perm):
            nxt={i:j for g,t in zip(groups,images) for i,j in zip(g,t)}
            seen=set()
            cost=len(a)
            for i in range(len(a)):
                if i in seen:continue
                cost-=1
                while i not in seen:
                    seen.add(i)
                    i=nxt[i]
            best=min(best,cost)
        return best
    samples=[]
    for n in range(1,9):
        for _ in range(20):
            a="".join(rng.choices("abcdef",k=n))
            samples.append((a,"".join(rng.sample(a,n))))
    check(1110,samples,"kSimilarity",swaps)


def ranks_1105_1107(check):
    from .support import words
    from functools import lru_cache
    import itertools
    @lru_cache(None)
    def reachable(s):
        out={s}
        for i in range(len(s)-1):
            if s[i:i+2] in ("XL","RX"):
                out.update(reachable(s[:i]+s[i:i+2][::-1]+s[i+2:]))
        return out
    check(1105,(t for n in range(1,5) for t in itertools.product(words("LRX",n,n),repeat=2)),"canTransform",lambda a,b:b in reachable(a))
    def distances(n):
        seen={w+w:0 for w in words("xy",n,n)}
        queue=list(seen)
        for s in queue:
            for i in range(n):
                for j in range(n,2*n):
                    a=list(s)
                    a[i],a[j]=a[j],a[i]
                    v="".join(a)
                    if v not in seen:
                        seen[v]=seen[s]+1
                        queue.append(v)
        return seen
    d=[distances(n) for n in range(6)]
    check(1107,(t for n in range(1,6) for t in itertools.product(words("xy",n,n),repeat=2)),"minimumSwap",lambda a,b:d[len(a)].get(a+b,-1))


def cases(check):
    ranks_1101_1102_1104_1109(check)
    ranks_1103_1106_1108_1110(check)
    ranks_1105_1107(check)
