"""Independent checks for CodeTop ranks 771–780."""


def ranks_771_772_779(check):
    import random
    rng = random.Random(771)
    import itertools
    def jumps(a):
        n=len(a)
        d=[[0 if i==j else 1 if abs(i-j)==1 or a[i]==a[j] else n for j in range(n)] for i in range(n)]
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j]=min(d[i][j],d[i][k]+d[k][j])
        return d[0][-1]
    check(771,((rng.choices(range(5),k=rng.randint(1,12)),) for _ in range(72)),"minJumps",jumps)
    check(772,((list(p),) for n in range(1,7) for p in itertools.permutations(range(1,n+1))),"numTimesAllBlue",
          lambda a:sum(sorted(a[:i])==list(range(1,i+1)) for i in range(1,len(a)+1)))
    check(779,((list(p),) for p in itertools.product(range(3),repeat=6)),"duplicateZeros",
          lambda a:[v for x in a for v in ([0,0] if x==0 else [x])][:len(a)],in_place=True)


def ranks_773_776_777(check):
    from .support import paths,trees
    from .ranks_001_050 import ancestor,targets
    import random,itertools,re
    rng=random.Random(773)
    def generate(n):
        a=[-1]+[rng.randrange(i) for i in range(1,n)]
        order=[0]+rng.sample(range(1,n),n-1)
        parent=[-1]*n
        for i in range(1,n):
            parent[order[i]]=order[a[i]]
        return parent,[[rng.randrange(n),rng.randint(1,n)] for _ in range(12)]
    def lookup(a,q):
        items={0:[]}
        def row(i):
            if i not in items:
                items[i]=[a[i]]+row(a[i])
            return items[i]
        return [row(i)[k-1] if k<=len(row(i)) else -1 for i,k in q]
    check(773, (generate(n) for n in range(1,30) for _ in range(4)), "ancestors",lookup)
    check(776, ((t,a,b) for t in trees(5,2) for a,b in itertools.permutations(paths(t).values(),2)),
          "lowestCommonAncestor",ancestor,arguments=targets,normalize=lambda n:n.val)
    def query(ops):
        words=set()
        answers=[]
        for op in ops:
            if op[0]=="+":
                words.add(op[1:])
            else:
                answers.append(int(any(re.fullmatch(op[1:],s) for s in words)))
        return answers
    tokens=["+a","+ab","+ba","+aaa","+baa","?a","?a.","?.a","?a..","?...","?bb","?ab","?."]
    check(777, ((rng.choices(tokens,k=22),) for _ in range(180)),"simulate",query)


def ranks_774_775_778_780(check):
    from itertools import combinations
    from functools import lru_cache
    frontier={0}
    reach={}
    for d in range(1,32):
        frontier={x+y for x in frontier for y in (d,-d)}
        for x in frontier:
            reach.setdefault(x,d)
    check(774, ((x,) for x in range(-400,401) if x), "reachNumber", reach.get)
    def security(s):
        symbols=set(s+'abAB01')
        def kind(x):
            return 1 if x.islower() else 2 if x.isupper() else 4 if x.isdigit() else 0
        @lru_cache(None)
        def dp(i,length,kinds,last,repeat):
            if length==20:
                return len(s)-i if kinds==7 else 100
            if i==len(s) and length>=6 and kinds==7:
                return 0
            best=100
            if i<len(s):
                best=1+dp(i+1,length,kinds,last,repeat)
            for x in symbols:
                count=repeat+1 if x==last else 1
                if count>2:
                    continue
                state=(length+1,kinds|kind(x),x,count)
                if length<6:
                    best=min(best,1+dp(i,*state))
                if i<len(s):
                    best=min(best,(s[i]!=x)+dp(i+1,*state))
            return best
        answer=dp(0,0,0,"",0)
        dp.cache_clear()
        return answer
    passwords=['a'*j for j in (1,3,5,6,19,20,21,22,25,50)]+['aAb1','aA1.a!','aaA.1','bbABAAA','aabbAABB1','AB'*13+'a','aaaBBBB.....11111abAAA','aA1'*7,'a'*4+'B'*8+'0'*13,'...!!!']
    check(775, ((x,) for x in passwords),"strongPasswordChecker",security)
    def jump(stones):
        def visit(i,last):
            return i==len(stones)-1 or any(visit(j,stones[j]-stones[i]) for j in range(i+1,len(stones)) if abs(stones[j]-stones[i]-last)<=1)
        return visit(0,0)
    check(778, (([0,*v],) for n in range(1,11) for v in combinations(range(1,11),n)),"canCross",jump)
    large={(11,13):6,(13,11):6,(12,13):7,(13,13):1}
    def tiles(n,m):
        if (n,m) in large:
            return large[n,m]
        options=[[sum(1<<(x*m+y) for x in range(i,i+side) for y in range(j,j+side)) for side in range(1,min(n-i,m-j)+1)] for i in range(n) for j in range(m)]
        @lru_cache(None)
        def cover(todo):
            if not todo:
                return 0
            i=(todo&-todo).bit_length()-1
            return 1+min(cover(todo^mask) for mask in options[i] if mask&todo==mask)
        return cover((1<<(n*m))-1)
    check(780, [(i,j) for i in range(1,8) for j in range(1,8)]+list(large),"tilingRectangle",tiles)


def cases(check):
    ranks_771_772_779(check)
    ranks_773_776_777(check)
    ranks_774_775_778_780(check)
