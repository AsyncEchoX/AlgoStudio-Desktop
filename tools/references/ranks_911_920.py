"""Independent checks for CodeTop ranks 911–920."""


def ranks_911_912_913(check):
    from .support import arrays
    import itertools as it
    def kids(a,k):
        return [v+k==max(a[:i]+[v+k]+a[i+1:]) for i,v in enumerate(a)]
    check(911,((a,k) for a, in arrays((1,3,10),5,2) for k in (1,2,7)),"kidsWithCandies",kids)
    def peaks(a):
        return [max(sum(l<=t<r for l,r in a[:i]) for t in range(5)) for i in range(1,len(a)+1)]
    events=list(it.combinations(range(5),2))
    check(912,(([list(x) for x in seq],) for n in range(4) for seq in it.product(events,repeat=n)),"simulate",peaks)
    check(913,arrays((-1,0,1),6,1),"frequencySort",lambda a:sorted(sorted(a,reverse=True),key=a.count))


def ranks_914_916_919_920(check):
    from .support import arrays,words,spans
    from itertools import product
    from collections import Counter
    from math import gcd
    check(914,arrays((1,2,3,6,10,15),4,1),"isGoodArray",lambda a:gcd(*a)==1)
    def remove(a,p):
        return min((k for k in range(len(a)) for i in range(len(a)-k+1) if sum(a[:i]+a[i+k:])%p==0),default=-1)
    check(916,((a,p) for a, in arrays((1,3,5),5,1) for p in range(1,10)),"minSubarray",remove)
    def matching(pattern,value):
        options=set(spans(value))|{"","#","!"}
        for a in options:
            for b in options:
                if a!=b and "".join(a if c=="a" else b for c in pattern)==value:
                    return True
        return False
    check(919,((p,s) for p in words("ab",4) for s in words("xy",5)),"patternMatching",matching)
    def balance(s):
        totals=Counter(s)
        excess=totals-Counter({c:len(s)//4 for c in "QWER"})
        if not excess:
            return 0
        return min(len(w) for w in spans(s) if not (excess-Counter(w)))
    check(920,((s,) for s in list(words("QWER",4,4))+[w+"QQWW" for w in words("QWER",4,4)]),"balancedString",balance)


def ranks_915_917_918(check):
    import random
    rng = random.Random(911)
    import itertools
    def rooms(a):
        def distance(r,c):
            if a[r][c]<=0:return a[r][c]
            q=[(r,c,0)]
            seen={(r,c)}
            for i,j,d in q:
                if a[i][j]==0:return d
                for u,v in ((i-1,j),(i+1,j),(i,j-1),(i,j+1)):
                    if 0<=u<len(a) and 0<=v<len(a[0]) and a[u][v]!=-1 and (u,v) not in seen:
                        seen.add((u,v));q.append((u,v,d+1))
            return 2147483647
        return [[distance(i,j) for j in range(len(a[0]))] for i in range(len(a))]
    check(915,(([rng.choices([0,-1,2147483647,2147483647],k=n) for _ in range(m)],) for m in range(1,7) for n in range(1,7) for _ in range(3)),
          "wallsAndGates",rooms)
    def closest(a):
        d=min(abs(x-y) for x,y in itertools.combinations(a,2))
        s=set(a)
        return [[x,x+d] for x in sorted(s) if x+d in s]
    check(917,((rng.sample(range(-70,70),rng.randint(2,36)),) for _ in range(88)),"minimumAbsDifference",closest)
    def puzzles():
        for _ in range(95):
            n=rng.randint(1,7)
            a=rng.sample(range(1,30),n)
            b=a.copy()
            if rng.randrange(2):rng.shuffle(b)
            cuts=sorted({0,n}|{rng.randrange(n) for _ in range(4)})
            parts=[b[x:y] for x,y in zip(cuts,cuts[1:])]
            rng.shuffle(parts)
            yield a,parts
    check(918,puzzles(),"canFormArray",lambda a,p:any(sum(order,[])==a for order in itertools.permutations(p)))


def cases(check):
    ranks_911_912_913(check)
    ranks_914_916_919_920(check)
    ranks_915_917_918(check)
