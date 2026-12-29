"""Independent checks for CodeTop ranks 861–870."""


def ranks_861_864_867_869(check):
    import itertools as it
    import re
    from .support import words,arrays
    def best(a):
        return max((min(a[0],a[i])+best(a[1:i]+a[i+1:]) for i in range(1,len(a))),default=0)
    check(861,((list(a),) for n in [2,4,6] for a in it.product((-1,0,2),repeat=n)),"arrayPairSum",best)
    check(864,((list(a),) for n in range(1,7) for a in it.combinations_with_replacement((-2,0,1,2,4,6),n)),"findMagicIndex",lambda a:next((i for i,v in enumerate(a) if i==v),-1))
    check(867,it.product(words("ab",4,1),words("ab",5,1)),"isLongPressedName",lambda s,t:bool(re.fullmatch(''.join(c+'+' for c in s),t)))
    from collections import Counter
    check(869,arrays((1,2,100),6,1),"numIdenticalPairs",lambda a:sum(n*(n-1)//2 for n in Counter(a).values()))


def ranks_862_863_868(check):
    import random
    rng = random.Random(861)
    import heapq
    from decimal import Decimal, ROUND_HALF_UP
    def maze(a,start,end):
        dirs={"d":(1,0),"l":(0,-1),"r":(0,1),"u":(-1,0)}
        def free(x,y):
            return 0<=x<len(a) and 0<=y<len(a[0]) and not a[x][y]
        active=[(0,"",*start,"")]
        seen=set()
        while active:
            count,word,r,c,last=heapq.heappop(active)
            if (r,c,last) in seen:continue
            seen.add((r,c,last))
            if [r,c]==end:return word
            options=dirs
            if last:
                dr,dc=dirs[last]
                if free(r+dr,c+dc):options={last:(dr,dc)}
            for d,(dr,dc) in options.items():
                if free(r+dr,c+dc):
                    heapq.heappush(active,(count+1,word+(d if d!=last else ""),r+dr,c+dc,d))
        return "impossible"
    def puzzles():
        for _ in range(114):
            n=rng.randint(2,5)
            a=[rng.choices([0,0,0,1],k=n) for _ in range(n)]
            p,q=rng.sample(range(n*n),2)
            a[p//n][p%n]=a[q//n][q%n]=0
            yield a,[p//n,p%n],[q//n,q%n]
    check(862,puzzles(),"findShortestWay",maze)
    def events():
        for _ in range(81):
            a=[]
            for i in range(rng.randrange(17)):
                m=rng.randrange(4)
                t=rng.randrange(2000000000)
                a.extend([[m,i,0,t],[m,i,1,rng.randint(t+1,2147483647)]])
            rng.shuffle(a)
            yield a,
    def times(a):
        out=[]
        for m in sorted({r[0] for r in a}):
            pairs={p:[t for x,y,k,t in sorted(a) if (x,y)==(m,p)] for x,p,k,t in a if x==m}
            seconds=Decimal(sum(b-a for a,b in pairs.values()))/(1000*len(pairs))
            out.append(f"{m} {seconds.quantize(Decimal('0.001'),rounding=ROUND_HALF_UP)}")
        return out
    check(863,events(),"processingTime",times)
    def ant(k):
        pos,heading=0j,1+0j
        log=[]
        for _ in range(k):
            heading*=(1j if log.count(pos)%2==0 else -1j)
            log.append(pos)
            pos+=heading
        xs=[int(z.real) for z in log+[pos]]
        ys=[int(z.imag) for z in log+[pos]]
        def show(z):
            if z==pos:return {1:"R",1j:"D",-1:"L",-1j:"U"}[heading]
            return "_X"[log.count(z)%2]
        return ["".join(show(x+y*1j) for x in range(min(xs),max(xs)+1)) for y in range(min(ys),max(ys)+1)]
    check(868,((i,) for i in range(33)),"printKMoves",ant)


def ranks_865_866_870(check):
    from .support import arrays
    from itertools import product,combinations
    from collections import deque
    distances={}
    for n in range(1,6):
        start=(0,)*n
        queue=deque([start])
        distances[start]=0
        while queue:
            a=queue.popleft()
            for l,r in combinations(range(n+1),2):
                if max(a[l:r])<3:
                    b=a[:l]+tuple(x+1 for x in a[l:r])+a[r:]
                    if b not in distances:
                        queue.append(b)
                        distances[b]=distances[a]+1
    check(865,arrays((1,2,3),5,1),"minNumberOperations",lambda a:distances[tuple(a)])
    choices=[[-2],[-1,0],[1],[0,1,2],[-3,5]]
    def distance(a):
        return max(abs(x-y) for first,second in combinations(a,2) for x in first for y in second)
    check(866,((list(p),) for n in range(2,5) for p in product(choices,repeat=n)),"maxDistance",distance)
    def plans():
        for a,b in product((0,1),repeat=2):
            for days in product((0,5,7),repeat=6):
                yield [[0,a],[b,0]],[list(days[:3]),list(days[3:])]
    def leave(f,d):
        return max(sum(d[j][w] for w,j in enumerate(path)) for path in product(range(len(d)),repeat=len(d[0]))
                   if all(i==j or f[i][j] for i,j in zip((0,)+path,path)))
    check(870,plans(),"maxVacationDays",leave)


def cases(check):
    ranks_861_864_867_869(check)
    ranks_862_863_868(check)
    ranks_865_866_870(check)
