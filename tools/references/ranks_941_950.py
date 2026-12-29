"""Independent checks for CodeTop ranks 941–950."""


def ranks_941_943_949_950(check):
    import itertools as it,random
    from .support import words,arrays
    rng=random.Random(941)
    check(941,((list(a),) for n in range(1,4) for a in it.product(words("abc",2,2),repeat=n)),"minDeletionSize",lambda a:sum(list(x)!=sorted(x) for x in zip(*a)))
    def swaps(s,p):
        pool={s}
        queue=[s]
        for x in queue:
            for i,j in p:
                a=list(x)
                a[i],a[j]=a[j],a[i]
                v="".join(a)
                if v not in pool:
                    pool.add(v)
                    queue.append(v)
        return min(pool)
    def edges(s):
        return [[rng.randrange(len(s)),rng.randrange(len(s))] for _ in range(rng.randrange(9))]
    check(943,((s,edges(s)) for s in words("abc",5,1)),"smallestStringWithSwaps",swaps)
    def queries(ops):
        a=[]
        out=[]
        for kind,x in ops:
            if kind==0:
                a.append(x)
            else:
                out.append(any(p+q==x for p,q in it.combinations(a,2)))
        return out
    check(949,(([[rng.randint(0,1),rng.randint(-4,4)] for _ in range(20)],) for _ in range(250)),"simulate",queries)
    def bybit(a,q):
        return [sum(1<<bit for bit in range(30) if sum((x>>bit)&1 for x in a[l:r+1])%2) for l,r in q]
    check(950,((a,[list(p) for p in it.combinations_with_replacement(range(len(a)),2)]) for a, in arrays((1,2,7,1000000000),4,1)),"xorQueries",bybit)


def ranks_942_944_945_946(check):
    import random
    rng = random.Random(941)
    import itertools
    def bricks(a,hits):
        cells={(i,j) for i,row in enumerate(a) for j,x in enumerate(row) if x}
        def grounded():
            s={p for p in cells if p[0]==0}
            while True:
                t=s|{(i,j) for i,j in cells if any(abs(i-r)+abs(j-c)==1 for r,c in s)}
                if s==t:return s
                s=t
        out=[]
        for p in hits:
            stable=grounded()
            cells.discard(tuple(p))
            out.append(len(stable-grounded()-{tuple(p)}))
        return out
    check(942,(([rng.choices([0,1,1],k=n) for _ in range(m)],[[rng.randrange(m),rng.randrange(n)] for _ in range(10)]) for m in range(1,6) for n in range(1,6) for _ in range(5)),"hitBricks",bricks)
    def mst(n,e):
        optimum=None
        trees=[]
        def visit(vertices,chosen,cost):
            nonlocal optimum,trees
            if optimum is not None and cost>optimum:return
            if len(vertices)==n:
                if optimum is None or cost<optimum:
                    optimum=cost
                    trees=[]
                trees.append(chosen)
                return
            best=min(w for u,v,w in e if (u in vertices)!=(v in vertices))
            for i,(u,v,w) in enumerate(e):
                if w==best and (u in vertices)!=(v in vertices):
                    visit(vertices|{u,v},chosen|{i},cost+w)
        visit({0},set(),0)
        common=set.intersection(*trees)
        return [sorted(common),sorted(set.union(*trees)-common)]
    def graphs():
        for _ in range(100):
            n=rng.randint(2,6)
            e=[[i,rng.randrange(i),rng.randint(1,4)] for i in range(1,n)]
            for i in range(rng.randint(0,10-n)):
                e.append(rng.sample(range(n),2)+[rng.randint(1,4)])
            rng.shuffle(e)
            yield n,e
    check(944,graphs(),"findCriticalAndPseudoCriticalEdges",mst)
    def network(n,e):
        if len(e)<n-1:return -1
        sets=[{u} for u in range(n)]
        for u,v in e:
            a=next(c for c in sets if u in c)
            b=next(c for c in sets if v in c)
            if a!=b:
                sets.remove(b)
                a.update(b)
        return len(sets)-1
    check(945,((n,[p for p in itertools.combinations(range(n),2) if rng.randrange(3)==0][:32]) for n in range(1,13) for _ in range(10)),"makeConnected",network)
    def water(a):
        n=len(a)
        group={}
        for level,i,j in sorted((v,i,j) for i,row in enumerate(a) for j,v in enumerate(row)):
            s={(i,j)}
            for x,y in [(i-1,j),(i+1,j),(i,j+1),(i,j-1)]:
                s.update(group.get((x,y),()))
            for p in s:group[p]=s
            if (0,0) in s and (n-1,n-1) in s:return level
    def grids():
        for n in range(1,6):
            for _ in range(24):
                a=rng.sample(range(n*n),n*n)
                yield [a[i:i+n] for i in range(0,n*n,n)],
    check(946,grids(),"swimInWater",water)


def ranks_947_948(check):
    from .support import arrays,spans
    from itertools import combinations
    def flip(a,k):
        windows=range(len(a)-k+1)
        for count in range(len(windows)+1):
            for starts in combinations(windows,count):
                if all((v+sum(j<=i<j+k for j in starts))%2 for i,v in enumerate(a)):
                    return count
        return -1
    check(947,((a,k) for a, in arrays((0,1),7,1) for k in range(1,len(a)+1)),"minKBitFlips",flip)
    check(948,arrays((1,2,4),7,1),"sumOddLengthSubarrays",lambda a:sum(sum(b) for b in spans(a) if len(b)%2))


def cases(check):
    ranks_941_943_949_950(check)
    ranks_942_944_945_946(check)
    ranks_947_948(check)
