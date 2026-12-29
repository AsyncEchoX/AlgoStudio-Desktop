"""Independent checks for CodeTop ranks 1131–1140."""


def ranks_1131_1135_1138_1139(check):
    import random
    rng = random.Random(1131)
    def water(n,wells,pipes):
        # For a chosen set of pipes each resulting component needs exactly one cheapest well.
        best=sum(wells)
        for mask in range(1<<len(pipes)):
            price=0
            graph=[set() for _ in wells]
            for i,(x,y,c) in enumerate(pipes):
                if mask>>i&1:
                    price+=c
                    graph[x-1].add(y-1)
                    graph[y-1].add(x-1)
            todo=set(range(n))
            while todo:
                v=todo.pop()
                component={v}
                for _ in range(n):
                    component|=set().union(*(graph[x] for x in component))
                todo-=component
                price+=min(wells[j] for j in component)
            best=min(best,price)
        return best
    check(1131,[(n,[rng.randint(0,15) for i in range(n)],[rng.sample(range(1,n+1),2)+[rng.randrange(15)] for _ in range(rng.randrange(8))] if n>1 else []) for n in range(1,8) for _ in range(12)],"minCostToSupplyWater",water)
    import itertools,collections
    def rank(n,roads):
        return max(sum(x in pair or y in pair for x,y in roads) for pair in itertools.combinations(range(n),2))
    road_tests=[]
    for n in range(2,17):
        a=list(itertools.combinations(range(n),2))
        for _ in range(6):
            road_tests.append((n,list(map(list,rng.sample(a,rng.randint(0,min(40,len(a))))))))
    check(1135,road_tests,"maximalNetworkRank",rank)
    def highest(m,n,ops):
        board=[[sum(i<a and j<b for a,b in ops) for j in range(n)] for i in range(m)]
        values=sum(board,[])
        return values.count(max(values))
    check(1138,[(m,n,[[rng.randint(1,m),rng.randint(1,n)] for _ in range(rng.randint(0,10))]) for m in range(1,12) for n in range(1,12)],"maxCount",highest)
    def swaps(row):
        queue=collections.deque([(tuple(row),0)])
        seen={tuple(row)}
        while queue:
            state,d=queue.popleft()
            if all(state[i]^state[i+1]==1 for i in range(0,len(row),2)):return d
            for i,j in itertools.combinations(range(len(row)),2):
                nxt=list(state)
                nxt[i],nxt[j]=nxt[j],nxt[i]
                key=tuple(nxt)
                if key not in seen:
                    seen.add(key)
                    queue.append((key,d+1))
    check(1139,[(rng.sample(range(n),n),) for n in (2,4,6,8) for _ in range(15)],"minSwapsCouples",swaps)


def ranks_1132_1134(check):
    import itertools,random
    from collections import Counter
    from fractions import Fraction
    from .support import arrays
    def tables():
        rng=random.Random(1132)
        for _ in range(400):
            titles=rng.sample(["Amy","Ice","Zebra","Green"],rng.randint(1,4))
            users=rng.sample(["Bob","Daniel","Ann","Ali"],rng.randint(1,4))
            pairs=list(itertools.product(range(1,len(titles)+1),range(1,len(users)+1)))
            rng.shuffle(pairs)
            rows=[[m,u,rng.randint(1,5),rng.choice([20200103,20200220,20200229,20200301])] for m,u in pairs[:rng.randint(1,len(pairs))]]
            rows[0][-1]=20200201
            yield titles,users,rows
    def leaders(titles,users,rows):
        counts=Counter(users[u-1] for m,u,score,d in rows)
        feb={}
        for m,u,score,d in rows:
            if str(d).startswith("202002"):
                feb.setdefault(titles[m-1],[]).append(score)
        return [min(counts,key=lambda s:(-counts[s],s)),min(feb,key=lambda s:(-Fraction(sum(feb[s]),len(feb[s])),s))]
    check(1132,tables(),"movieRating",leaders)
    def vectors():
        for n in range(1,5):
            vals=[a for a, in arrays((-1,0,2),n,n)]
            yield from itertools.product(vals,repeat=2)
    def sparse(name,compute,args):
        a,b=[compute.__self__.SparseVector(row) for row in args]
        result=a.dotProduct(b)
        assert result==b.dotProduct(a)==compute(*args)
        return result
    check(1134,vectors(),"compute",lambda a,b:sum(x*y for x,y in zip(a,b)),invoke=sparse)


def ranks_1133_1136_1137_1140(check):
    from .support import words,arrays
    from collections import deque
    from itertools import chain
    def freedom(r,k):
        q=deque([(0,0,0)])
        seen=set()
        while q:
            i,j,t=q.popleft()
            if j==len(k):return t
            if (i,j) in seen:continue
            seen.add((i,j))
            if r[i]==k[j]:q.append((i,j+1,t+1))
            q.append(((i+1)%len(r),j,t+1))
            q.append(((i-1)%len(r),j,t+1))
    check(1133,((r,k) for r in words("ab",5,1) for k in words("ab",4,1) if set(k)<=set(r)),"findRotateSteps",freedom)
    def average(a,k):return max(sum(a[i:i+k]) for i in range(len(a)-k+1))/k
    check(1136,chain(((a,k) for a, in arrays((-2,0,3),5,1) for k in range(1,len(a)+1)),[([2**31-1]*128,128),([-2**31]*128,128),([-2**31,2**31-1],2)]),"findMaxAverage",average)
    def root(n):
        s=str(n)
        while len(s)>1:s=str(sum(map(int,s)))
        return int(s)
    check(1137,((n,) for n in [*range(300),2147483647,1000000000]),"addDigits",root)
    def selfdiv(l,r):
        return [i for i in range(l,r+1) if all(x!="0" and i%int(x)==0 for x in set(str(i)))]
    check(1140,((l,l+k) for l in [*range(1,120,4),521,9980] for k in [0,3,17]),"selfDividingNumbers",selfdiv)


def cases(check):
    ranks_1131_1135_1138_1139(check)
    ranks_1132_1134(check)
    ranks_1133_1136_1137_1140(check)
