"""Independent checks for CodeTop ranks 931–940."""


def ranks_931_938_939(check):
    import random
    rng = random.Random(931)
    import itertools
    check(931,(([rng.randint(1,500) for i in range(rng.randint(1,100))],) for _ in range(95)),
          "numPairsDivisibleBy60",lambda a:sum((x+y)%60==0 for x,y in itertools.combinations(a,2)))
    def updates():
        for _ in range(108):
            n=rng.randint(1,32)
            yield n,[sorted(rng.choices(range(n),k=2))+[rng.choice([-2147483648,2147483647,rng.randint(-10,10)])] for _ in range(rng.randint(0,32))]
    check(938,updates(),"getModifiedArray",lambda n,ops:[sum(v for l,r,v in ops if l<=i<=r) for i in range(n)])
    def balance(n):
        a=list(range(1,2*n,2))
        steps=0
        while min(a)!=max(a):
            i,j=a.index(min(a)),a.index(max(a))
            diff=min(n-a[i],a[j]-n)
            a[i]+=diff;a[j]-=diff;steps+=diff
        return steps
    check(939,((n,) for n in range(1,105)),"minOperations",balance)


def ranks_932_934_935_937(check):
    from .support import arrays,spans,subsets
    from itertools import product,combinations
    from functools import lru_cache
    def arrangements(books,w):
        @lru_cache(None)
        def place(i):
            if i==len(books):
                return 0
            return min(max(y for _,y in books[i:j])+place(j) for j in range(i+1,len(books)+1)
                       if sum(x for x,_ in books[i:j])<=w)
        return place(0)
    check(932,(([list(x) for x in picks],w) for picks in product(((1,1),(1,3),(2,2)),repeat=5) for w in range(2,6)),"minHeightShelves",arrangements)
    def turbulent(a):
        return max(len(p) for p in spans(a) if all(x!=y for x,y in zip(p,p[1:]))
                   and all((x-y)*(y-z)<0 for x,y,z in zip(p,p[1:],p[2:])))
    check(934,arrays((0,2,3),7,1),"maxTurbulenceSize",turbulent)
    def costs(h,c,m,n,t):
        bids=[]
        for colors in product(*(range(1,n+1) if x==0 else [x] for x in h)):
            if 1+sum(a!=b for a,b in zip(colors,colors[1:]))==t:
                bids.append(sum(c[i][x-1] for i,x in enumerate(colors) if h[i]==0))
        return min(bids,default=-1)
    def jobs():
        for h in product(range(4),repeat=4):
            for t in range(1,5):
                yield list(h),[[3,1,2],[7,3,5],[4,5,9],[2,1,5]],4,3,t
    check(935,jobs(),"minCost",costs)
    def largest(a):
        for k in range(len(a),0,-1):
            valid={tuple(sorted(c)) for c in combinations(a,k) if all(x%y==0 or y%x==0 for x,y in combinations(c,2))}
            if valid:
                return valid
    check(937,((list(s),) for s in subsets([12,2,1,4,5,3,6,8,16]) if s),"largestDivisibleSubset",largest,equivalent=lambda expected,out:tuple(out) in expected)


def ranks_933_936_940(check):
    from .support import arrays,trees,paths
    import itertools as it
    from collections import deque
    def gifts(c,p):
        out=[0]*p
        tickets=(k%p for k in it.count() for _ in range(k+1))
        for _ in range(c):
            out[next(tickets)]+=1
        return out
    check(933,it.product([*range(1,105),499,500],range(1,10)),"distributeCandies",gifts)
    def picture(t):
        v=paths(t)
        h=1+max(map(len,v),default=-1)
        grid=[[""]*(2**h-1) for _ in range(h)]
        for path,value in v.items():
            i=int("0"+"".join("1" if c=="R" else "0" for c in path),2)
            grid[len(path)][(2*i+1)*2**(h-len(path)-1)-1]=str(value)
        return grid
    check(936,((t,) for t in trees(5)),"printTree",picture)
    def solve(a):
        start=tuple(sorted(a))
        queue=deque([(start,0)])
        seen={start}
        while queue:
            a,d=queue.popleft()
            if a[0]==a[-1]:
                return d
            for skip in range(len(a)):
                b=tuple(sorted(x+(i!=skip) for i,x in enumerate(a)))
                if b not in seen:
                    seen.add(b)
                    queue.append((b,d+1))
    check(940,arrays((-1,0,1),4,1),"minMoves",solve)


def cases(check):
    ranks_931_938_939(check)
    ranks_932_934_935_937(check)
    ranks_933_936_940(check)
