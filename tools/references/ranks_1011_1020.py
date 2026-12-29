"""Independent checks for CodeTop ranks 1011–1020."""


def ranks_1011_1015_1016_1017(check):
    import itertools
    import json
    from .support import arrays, stack_sequences, words
    from .ranks_051_100 import minimums
    check(1011,((a,m,k) for a, in arrays((1,2),7,2) for m in range(1,5) for k in range(2,5)),"containsPattern",
          lambda a,m,k:any(a[i:i+m]*k==a[i:i+m*k] for i in range(len(a)-m*k+1)))
    ops=stack_sequences([("2",),("-3",)],[("min",),("top",)],[("pop",)],[],5)
    check(1015,((a,) for a in ops),"simulate",minimums)
    check(1016,((s,i) for s in words("a %",5) for i in range(len(s)+1)),"replaceSpaces",lambda s,i:s[:i].replace(" ","%20"))
    atoms=[-1000000,-1,0,292,1000000,[],[1],[[],[-23,3]]]
    def expressions():
        for z in atoms:
            yield (json.dumps(z,separators=(",",":")),)
        for count in range(4):
            for tup in itertools.product(atoms,repeat=count):
                yield (json.dumps(tup,separators=(",",":")),)
        yield ("["*39+"-1"+"]"*39,)
    def unwrap(node):
        if node.isInteger():
            assert type(node.getInteger()) is int
            return node.getInteger()
        return [unwrap(child) for child in node.getList()]
    check(1017,expressions(),"deserialize",json.loads,normalize=unwrap)


def ranks_1012_1014_1019(check):
    import random
    rng = random.Random(1011)
    def fifo(cap,ops):
        queue,answer = [],[]
        pending = None
        for kind, value in ops:
            if pending is not None:
                if pending[0] == 0:
                    assert kind == 1
                    answer.append(queue.pop(0))
                    queue.append(pending[1])
                else:
                    assert kind == 0
                    answer.append(value)
                pending = None
            elif kind == 2:
                answer.append(len(queue))
            elif (kind == 0 and len(queue) == cap) or (kind == 1 and not queue):
                pending = (kind,value)
            elif kind == 0:
                queue.append(value)
            else:
                answer.append(queue.pop(0))
        assert pending is None
        return answer
    runs = [(1,[]),(1,[[1,0],[0,-2147483648],[0,2147483647],[0,-1],[1,0],[2,0],[1,0]])]
    for cap in range(1,7):
        for _ in range(6):
            ops = []
            level = 0
            for _ in range(9):
                t = rng.randrange(3)
                ops.append([t, rng.randint(-20,20) if t==0 else 0])
                if t == 0 and level == cap:
                    ops.append([1,0])
                elif t == 1 and level == 0:
                    ops.append([0,rng.randint(-20,20)])
                else:
                    level += (t==0) - (t==1)
            runs.append((cap,ops))
    check(1012, runs, "replay", fifo)
    def prison(cells,days):
        # Homogeneous coordinate 8 represents the constant one. Work over GF(2).
        a = [0] + [(1 << (i-1)) | (1 << (i+1)) | 256 for i in range(1,7)] + [0,256]
        state = sum(x << i for i,x in enumerate(cells)) + 256
        while days:
            if days % 2:
                state = sum((((row & state).bit_count() % 2) << i) for i,row in enumerate(a))
            square = []
            for row in a:
                nxt = 0
                for j,r in enumerate(a):
                    if row & (1 << j):
                        nxt ^= r
                square.append(nxt)
            a = square
            days //= 2
        return [(state >> i) & 1 for i in range(8)]
    check(1014, [([(i >> j)&1 for j in range(8)],d) for i in range(256) for d in (1,14,15,10**9,rng.randint(1,10**9))], "prisonAfterNDays", prison)
    def changes(board):
        import heapq
        rows,cols = len(board),len(board[0])
        work = [(0,0,0)]
        done = set()
        while work:
            cost,i,j = heapq.heappop(work)
            if (i,j) in done:
                continue
            if (i,j)==(rows-1,cols-1):
                return cost
            done.add((i,j))
            for k,(u,v) in enumerate([(i,j+1),(i,j-1),(i+1,j),(i-1,j)],1):
                if 0 <= u < rows and 0 <= v < cols:
                    heapq.heappush(work,(cost+(k!=board[i][j]),u,v))
    import itertools
    paths = [([[a,b],[c,d]],) for a,b,c,d in itertools.product(range(1,5), repeat=4)]
    paths += [([[rng.randint(1,4) for _ in range(w)] for _ in range(h)],) for h in range(1,6) for w in range(1,6) for _ in range(6)]
    check(1019, paths, "minCost", changes)


def ranks_1013_1018_1020(check):
    from itertools import combinations_with_replacement,product
    from collections import deque
    def split(nums):
        chains=[]
        def visit(i):
            if i==len(nums):return all(len(c)>=3 for c in chains)
            x=nums[i]
            for c in chains:
                if c[-1]+1==x:
                    c.append(x)
                    if visit(i+1):return True
                    c.pop()
            chains.append([x])
            if visit(i+1):return True
            chains.pop()
            return False
        return visit(0)
    check(1013,((list(a),) for n in range(1,9) for a in combinations_with_replacement(range(-2,4),n)),"isPossible",split)
    def swap(a,b):
        best=len(a)+1
        for mask in range(1<<len(a)):
            x,y=a.copy(),b.copy()
            for i in range(len(a)):
                if (mask>>i)&1:x[i],y[i]=y[i],x[i]
            if all(u<v for row in (x,y) for u,v in zip(row,row[1:])):best=min(best,mask.bit_count())
        return best if best<=len(a) else -1
    def pairs():
        for n in range(1,4):
            for a,b in product(product(range(3),repeat=n),repeat=2):yield list(a),list(b)
        for n in range(4,9):
            for mask in range(1<<n):
                yield [2*i+3*((mask>>i)&1) for i in range(n)],[2*i+3*(1-((mask>>i)&1)) for i in range(n)]
    check(1018,pairs(),"minSwap",swap)
    def bfs(n):
        q=deque([(1,0,0)])
        seen={(1,0)}
        while q:
            a,b,d=q.popleft()
            if a==n:return d
            for x,y in ((a,a),(a+b,b)):
                if x<=n and (x,y) not in seen:
                    seen.add((x,y))
                    q.append((x,y,d+1))
    check(1020,((n,) for n in [*range(1,101),144,997,1000]),"minSteps",bfs)


def cases(check):
    ranks_1011_1015_1016_1017(check)
    ranks_1012_1014_1019(check)
    ranks_1013_1018_1020(check)
