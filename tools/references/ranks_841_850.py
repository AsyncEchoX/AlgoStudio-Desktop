"""Independent checks for CodeTop ranks 841–850."""


def ranks_841_846_847_849(check):
    from .support import arrays,subsets
    from itertools import product,combinations
    def paint(n):
        from functools import lru_cache
        @lru_cache(None)
        def extend(i,prev):
            if i==3*n:
                return 1
            return sum(extend(i+1,prev[1:]+(x,)) for x in range(3)
                       if x!=prev[0] and (i%3==0 or x!=prev[-1]))%1000000007
        return extend(0,(-1,-1,-1))
    check(841,((n,) for n in range(1,31)),"numOfWays",paint)
    def multiples(n,a,b,c):
        return sorted({x*k for x in [a,b,c] for k in range(1,n+1)})[n-1]
    check(846,((n,a,b,c) for a,b,c in product(range(1,9),repeat=3) for n in (1,4,5,15,60)),"nthUglyNumber",multiples)
    def diff(a):
        return min(max(t)-min(t) for t in combinations(a,max(1,len(a)-3)))
    check(847,arrays(stop=7,start=1),"minDifference",diff)
    def teams():
        required=list("abc")
        options=list(map(list,subsets(required)))
        for p in product(options,repeat=3):
            if set().union(*p)==set(required):
                yield required,list(p)
    def smallest(skills,people):
        for k in range(1,len(people)+1):
            valid={team for team in combinations(range(len(people)),k) if set().union(*(people[i] for i in team))==set(skills)}
            if valid:
                return valid
    check(849,teams(),"smallestSufficientTeam",smallest,equivalent=lambda expected,out:tuple(out) in expected)


def ranks_842_845_848(check):
    import random
    from .support import words
    rng=random.Random(842)
    def stream():
        t=1
        a=[]
        for _ in range(40):
            t+=rng.choice([0,0,1,2,299,300,301])
            a.append(t*rng.choice([-1,1]))
        return a
    check(842,((stream(),) for _ in range(200)), "simulate",lambda a:[sum(x>0 and x>-t-300 for x in a[:i]) for i,t in enumerate(a) if t<0])
    def spin(s,k):
        for _ in range(k):
            s=s[1:]+s[0]
        return s
    check(845,((s,k) for s in words("ab",6,1) for k in range(len(s)+1)),"reverseLeftWords",spin)
    check(848,((n,) for n in [*range(1,1025),1431655765,2**31-1]),"hasAlternatingBits",lambda n:"11" not in bin(n) and "00" not in bin(n))


def ranks_843_844_850(check):
    import random
    rng = random.Random(841)
    from fractions import Fraction
    import datetime
    def intersection(p):
        a,b,c,d=p
        def contains(x,y,u,v):
            return (min(u[0],v[0])<=x<=max(u[0],v[0]) and min(u[1],v[1])<=y<=max(u[1],v[1]) and
                    (x-u[0])*(v[1]-u[1])==(y-u[1])*(v[0]-u[0]))
        for x,y in sorted(p):
            if contains(x,y,a,b) and contains(x,y,c,d):return [x,y]
        def side(t):
            return (t[0]-a[0])*(b[1]-a[1])-(t[1]-a[1])*(b[0]-a[0])
        if side(c)*side(d)>=0:return []
        t=Fraction(abs(side(c)),abs(side(c))+abs(side(d)))
        x,y=[c[i]+t*(d[i]-c[i]) for i in range(2)]
        return [x,y] if contains(x,y,a,b) else []
    pts=[[[rng.randint(-k,k),rng.randint(-k,k)] for i in range(4)] for k in (1,8,10000) for _ in range(133)]
    check(843,((p,) for p in pts),"intersection",intersection,equivalent=lambda a,b:len(a)==len(b) and all(abs(x-y)<=1e-6 for x,y in zip(a,b)))
    choices=[-2**31,-2**31+1,-1,0,1,2,2**31-1]
    check(844,((rng.choices(choices,k=rng.randint(1,16)),rng.randint(0,8),rng.choice([0,1,4,2147483647])) for _ in range(115)),
          "containsNearbyAlmostDuplicate",lambda a,k,t:any(abs(x-y)<=t and i-j<=k for i,x in enumerate(a) for j,y in enumerate(a[:i])))
    dates=[datetime.date(y,m,d) for y in range(1971,2101) for m,d in ((1,1),(2,28),(3,1),(12,31))]
    check(850,((t.day,t.month,t.year) for t in dates),"dayOfTheWeek",lambda d,m,y:"Monday Tuesday Wednesday Thursday Friday Saturday Sunday".split()[datetime.date(y,m,d).weekday()])


def cases(check):
    ranks_841_846_847_849(check)
    ranks_842_845_848(check)
    ranks_843_844_850(check)
