"""Independent checks for CodeTop ranks 1121–1130."""


def ranks_1121_1122_1124_1129(check):
    import random
    from .support import arrays, words
    rng=random.Random(1121)
    def feeds():
        for _ in range(300):
            ops=[]
            for i in range(39):
                u,v=rng.sample([1,2,3,4],2)
                t=rng.choice([1,1,1,2,3,4])
                ops.append([t,u,100-i if t==1 else 0 if t==2 else v])
            yield (ops+[[2,1,0]],)
    def news(ops):
        out=[]
        for i,(t,u,x) in enumerate(ops):
            if t!=2:
                continue
            vis={u}
            for action,who,v in ops[:i]:
                if who==u and action==3:
                    vis.add(v)
                if who==u and action==4:
                    vis.discard(v)
            out.append([tweet for action,who,tweet in reversed(ops[:i]) if action==1 and who in vis][:10])
        return out
    check(1121,feeds(),"simulate",news)
    check(1122,arrays((1,2,3),6,1),"finalPrices",lambda a:[x-next((y for y in a[i+1:] if y<=x),0) for i,x in enumerate(a)])
    def calc(s):
        a,b=1,0
        for c in s:
            a,b={"A":(2*a+b,b),"B":(a,a+2*b)}[c]
        return a+b
    check(1124,((s,) for s in words("AB",10)),"calculate",calc)
    def stacks():
        for cap in range(5):
            for _ in range(80):
                yield cap,[rng.choice([[1,j+1],[1,-j],[2,0],[3,rng.randrange(6)]]) for j in range(40)]
    def simulate(cap,ops):
        stacks={}
        count=0
        out=[]
        for op,x in ops:
            if op==1:
                if not cap:
                    continue
                if not stacks or len(stacks[max(stacks)])==cap:
                    count+=1
                    stacks[count]=[]
                stacks[max(stacks)].append(x)
            elif not stacks or (op==3 and x>=len(stacks)):
                out.append(-1)
            else:
                k=sorted(stacks)[-1 if op==2 else x]
                out.append(stacks[k].pop())
                if not stacks[k]:
                    del stacks[k]
        return out
    check(1129,stacks(),"simulate",simulate)


def ranks_1123_1125_1126(check):
    from .support import arrays
    from functools import lru_cache
    from itertools import product
    check(1123,arrays((-2**31,-1,0,2**31-1),5,1),"reversePairs",lambda a:sum(x>2*y for i,x in enumerate(a) for y in a[i+1:]))
    def pieces(a):
        s="".join(map(str,a))
        return {(i,j) for i in range(len(a)-2) for j in range(i+2,len(a)) if int(s[:i+1],2)==int(s[i+1:j],2)==int(s[j:],2)} or {(-1,-1)}
    check(1125,arrays((0,1),9,3),"threeEqualParts",pieces,equivalent=lambda ref,p:tuple(p) in ref)
    @lru_cache(None)
    def exhaustive(q,end):
        options=[0]
        for i,c in enumerate("abc"):
            if q[i]>0 and end!=c+c:
                t=list(q)
                t[i]-=1
                options.append(1+exhaustive(tuple(t),(end+c)[-2:]))
        return max(options)
    def optimum(*q):
        return q,exhaustive(q,"")
    def valid(ref,s):
        q,n=ref
        return len(s)==n and set(s)<=set("abc") and all(s.count(c)<=q[i] and c*3 not in s for i,c in enumerate("abc"))
    check(1126,(q for q in product(range(6),repeat=3) if sum(q)),"longestDiverseString",optimum,equivalent=valid)


def ranks_1127_1128_1130(check):
    import random
    rng = random.Random(1121)
    def jump(a,s):
        reach={s}
        for _ in range(len(a)):
            reach|={j for i in reach for j in [i-a[i],i+a[i]] if 0<=j<len(a)}
        return any(a[i]==0 for i in reach)
    check(1127,[([rng.randrange(n) for i in range(n)],rng.randrange(n)) for n in range(1,41) for _ in range(4)],"canReach",jump)
    import math
    nums=[rng.randint(1,2**31-1) for _ in range(100)]+[i*i+j for i in range(2,46341,613) for j in (-1,0,1)]
    check(1128,[(n,) for n in nums],"isPerfectSquare",lambda n:math.isqrt(n)**2==n)
    import functools
    def domino(m,n,broken):
        @functools.cache
        def search(free):
            if not free:return 0
            i,j=min(free)
            rest=free-{(i,j)}
            return max([search(rest)]+[1+search(rest-{v}) for v in [(i+1,j),(i,j+1)] if v in rest])
        return search(frozenset((i,j) for i in range(m) for j in range(n))-set(map(tuple,broken)))
    boards=[]
    for m in range(1,7):
        for n in range(1,7):
            points=[[i,j] for i in range(m) for j in range(n)]
            for size in [0,m*n,rng.randrange(m*n),rng.randrange(m*n)]:
                boards.append((m,n,rng.sample(points,size)))
    check(1130,boards,"domino",domino)


def cases(check):
    ranks_1121_1122_1124_1129(check)
    ranks_1123_1125_1126(check)
    ranks_1127_1128_1130(check)
