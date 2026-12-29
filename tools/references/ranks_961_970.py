"""Independent checks for CodeTop ranks 961–970."""


def ranks_961_962_964_965(check):
    from .support import matrices
    from itertools import product, permutations
    from functools import lru_cache
    from math import factorial
    def escape(m,n,k,i,j):
        current={(i,j):1}
        ans=0
        for _ in range(k):
            nxt={}
            for (r,c),v in current.items():
                for a,b in [(r,c+1),(r,c-1),(r+1,c),(r-1,c)]:
                    if 0<=a<m and 0<=b<n:
                        nxt[a,b]=nxt.get((a,b),0)+v
                    else:
                        ans+=v
            current=nxt
        return ans%1000000007
    check(961,((m,n,k,i,j) for m,n,k in product(range(1,5),range(1,5),range(8)) for i in range(m) for j in range(n)), "findPaths", escape)
    def fall(grid):
        n=len(grid)
        return min(sum(grid[i][j] for i,j in enumerate(cols)) for cols in product(range(n),repeat=n) if all(a!=b for a,b in zip(cols,cols[1:])))
    check(962,matrices(((1,1),(2,2),(3,3)),(-1,2)), "minFallingPathSum",fall)
    def numeric(cost,t):
        @lru_cache(None)
        def visit(t):
            if t==0:return 0
            return max((10*prefix+i for i,v in enumerate(cost,1) if v<=t and (prefix:=visit(t-v))>=0),default=-1)
        return str(max(0,visit(t)))
    check(964,(([1+(j*k+j*j)%8 for j in range(1,10)],t) for k in range(8) for t in range(1,21)), "largestNumber",numeric)
    def fixed(n):
        if n<=8:return sum(all(i!=j for i,j in enumerate(p)) for p in permutations(range(n)))
        return sum((-1)**k*(factorial(n)//factorial(k)) for k in range(n+1))%1000000007
    check(965,((n,) for n in range(1,55)), "findDerangement",fixed)


def ranks_963_968_969(check):
    import random
    rng = random.Random(961)
    def paths(a):
        totals=[]
        def walk(i,j,cost):
            if i<0 or j<0 or a[i][j]=="X":return
            if i==0 and j==0:
                totals.append(cost);return
            cost+=int(a[i][j]) if a[i][j].isdigit() else 0
            walk(i-1,j,cost);walk(i,j-1,cost);walk(i-1,j-1,cost)
        walk(len(a)-1,len(a)-1,0)
        best=max(totals,default=0)
        return [best,totals.count(best)%1000000007]
    def boards():
        for n in range(2,7):
            for _ in range(16):
                a=[rng.choices("111234X",k=n) for _ in range(n)]
                a[0][0]="E";a[-1][-1]="S"
                yield a,
    check(963,boards(),"pathsWithMaxScore",paths)
    def errors():
        for n in range(2,49):
            a=list(range(1,n+1))
            i,j=rng.sample(range(n),2)
            a[i]=a[j]
            rng.shuffle(a)
            yield a,
    check(968,errors(),"findErrorNums",lambda a:[next(x for x in a if a.count(x)>1),next(x for x in range(1,len(a)+1) if x not in a)])
    def capital(k,w,p,c):
        if k==0:return w
        return max((capital(k-1,w+gain,p[:i]+p[i+1:],c[:i]+c[i+1:]) for i,gain in enumerate(p) if c[i]<=w),default=w)
    check(969,((rng.randint(0,6),rng.randint(0,8),rng.choices(range(9),k=6),rng.choices(range(12),k=6)) for _ in range(100)),"findMaximizedCapital",capital)


def ranks_966_967_970(check):
    import itertools as it
    from collections import Counter
    from .support import words,trees,traverse,paths
    check(966,((s,) for s in words("ABC",6,1)),"uniqueLetterString",lambda s:sum(list(Counter(s[i:j]).values()).count(1) for i in range(len(s)) for j in range(i+1,len(s)+1)))
    check(967,it.product(words("ab",5),repeat=2),"isFlipedString",lambda a,b:any(a[k:]+a[:k]==b for k in range(len(a)+1)))
    def legal(t):
        vals=[v.val for v in traverse(t,"LNR")]
        return vals==sorted(set(vals))
    def restored(name,fn,args):
        before=paths(args[0])
        answer=fn(*args)
        assert paths(args[0])==before
        return answer
    check(970,((t,) for t in trees(4,alphabet=(-1,0,1))),"isValidBST",legal,invoke=restored)


def cases(check):
    ranks_961_962_964_965(check)
    ranks_963_968_969(check)
    ranks_966_967_970(check)
