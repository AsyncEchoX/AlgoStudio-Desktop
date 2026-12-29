"""Independent checks for CodeTop ranks 1041–1050."""


def ranks_1041_1045_1049(check):
    from .support import trees, paths, traverse, arrays
    import itertools
    def distributions():
        for t in trees(4):
            vertices=list(traverse(t))
            n=len(vertices)
            for places in itertools.combinations_with_replacement(range(n),n):
                for i,node in enumerate(vertices):
                    node.val=places.count(i)
                yield (t,)
    def transport(t):
        p=paths(t)
        excess=[k for k,v in p.items() for _ in range(v-1)]
        missing=[k for k,v in p.items() if v==0]
        def distance(x,y):
            same=0
            for a,b in zip(x,y):
                if a!=b:
                    break
                same+=1
            return len(x)+len(y)-2*same
        return min(sum(distance(x,y) for x,y in zip(excess,order)) for order in itertools.permutations(missing))
    check(1041,distributions(),"distributeCoins",transport)
    lists=[a for a, in arrays((0,1),4)]
    def stream(name,solve,args):
        it=solve.__self__.ZigzagIterator(*args)
        out=[]
        for _ in range(sum(map(len,args))):
            assert it.hasNext() and it.hasNext(),name
            out.append(it.next())
        assert not it.hasNext(),name
        assert solve(*args)==out,name
        return out
    check(1045,itertools.product(lists,repeat=2),"simulate",lambda a,b:[v for pair in itertools.zip_longest(a,b) for v in pair if v is not None],invoke=stream)
    def family():
        for t in trees(6,2):
            for v in traverse(t):
                v.val+=1
            for x,y in itertools.combinations(paths(t).values(),2):
                yield t,x,y
    def cousins(t,x,y):
        p={v:k for k,v in paths(t).items()}
        return len(p[x])==len(p[y]) and p[x][:-1]!=p[y][:-1]
    check(1049,family(),"isCousins",cousins)


def ranks_1042_1046_1050(check):
    import random
    rng = random.Random(1041)
    from fractions import Fraction
    def gas(a,k):
        dp=[Fraction(0)]*(k+1)
        for x,y in zip(a,a[1:]):
            dp=[min(max(dp[i-j],Fraction(y-x,j+1)) for j in range(i+1)) for i in range(k+1)]
        return float(dp[k])
    gas_cases=[([0,100000000],60),([0,1,99999999,100000000],3)]
    gas_cases += [(sorted(rng.sample(range(200),rng.randint(2,10))),rng.randint(1,12)) for _ in range(95)]
    check(1042,gas_cases,"minmaxGasDist",gas,equivalent=lambda e,a:abs(e-a)<=1e-6)
    def can(a):
        if not a:
            return True
        x=a[0]
        return any(can(a[1:i]+a[i+1:]) for i in range(1,len(a)) if a[i]==2*x or x==2*a[i])
    pairs=[([rng.randint(-8,8) for _ in range(2*rng.randint(1,6))],) for _ in range(110)]
    for _ in range(40):
        vals=[v for x in rng.choices(range(-8,9),k=5) for v in [2*x,x]]
        rng.shuffle(vals)
        pairs.append((vals,))
    check(1046,pairs,"canReorderDoubled",can)
    def remove(ids,emails):
        seen=set()
        rows=[]
        for i,e in sorted(zip(ids,emails)):
            if e not in seen:
                rows.append(f"{i} {e}")
                seen.add(e)
        return rows
    addresses=["a@b.cc","a+1@b.cc","alpha@x.y","b@e.cn"]
    check(1050,[(rng.sample(range(1,60),n),rng.choices(addresses,k=n)) for n in range(33) for _ in range(3)],"deleteDuplicateEmails",remove)


def ranks_1043_1044_1047_1048(check):
    from itertools import combinations,combinations_with_replacement,product
    from .support import arrays, words
    def trans(a,x,y,z):return sorted(x*t*t+y*t+z for t in a)
    check(1043,((list(a),x,y,3) for a in combinations_with_replacement(range(-2,3),4) for x,y in product(range(-1,2),range(-2,3))),"sortTransformedArray",trans)
    def price(prices,k):
        raw=[int(s.replace(".","")) for s in prices]
        opts=[{x//1000,(x+999)//1000} for x in raw]
        e=min((sum(abs(x-1000*y) for x,y in zip(raw,v)) for v in product(*opts) if sum(v)==k),default=None)
        return "-1" if e is None else f"{e//1000}.{e%1000:03d}"
    check(1044,((list(a),k) for a in product(["0.001","1.000","0.500","1.850"],repeat=3) for k in range(7)),"minimizeError",price)
    def deletion(a):
        m=len(a[0])
        for k in range(m+1):
            for cols in combinations(range(m),k):
                b=["".join(x for i,x in enumerate(w) if i not in cols) for w in a]
                if b==sorted(b):return k
    check(1047,((list(a),) for a in product(words("ab",3,3),repeat=3)),"minDeletionSize",deletion)
    def seq(a,d):
        for k in range(len(a),0,-1):
            if any(all(y-x==d for x,y in zip(p,p[1:])) for p in combinations(a,k)):return k
    check(1048,((a,d) for a, in arrays((-1,0,1),5,1) for d in range(-2,3)),"longestSubsequence",seq)


def cases(check):
    ranks_1041_1045_1049(check)
    ranks_1042_1046_1050(check)
    ranks_1043_1044_1047_1048(check)
