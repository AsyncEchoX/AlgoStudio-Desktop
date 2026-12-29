"""Independent checks for CodeTop ranks 1081–1090."""


def ranks_1081_1087_1089(check):
    from .support import words, matrices
    from itertools import product
    from collections import Counter
    def ring(a):
        candidates=[]
        for p in product(*[(x,x[::-1]) for x in a]):
            s="".join(p)
            candidates.extend(s[i:]+s[:i] for i in range(len(s)))
        return max(candidates)
    check(1081,((list(a),) for n in range(1,4) for a in product(["a","ba","acb","xx","cac"],repeat=n)),"splitLoopedString",ring)
    def ones(a):
        m,n=len(a),len(a[0])
        return sum(all(a[r][c] for r in range(i,j) for c in range(l,h)) for i in range(m) for j in range(i+1,m+1) for l in range(n) for h in range(l+1,n+1))
    check(1087,matrices(((1,1),(2,3),(3,3)),(0,1)),"numSubmat",ones)
    def unique(s):
        return len(s)-max(sum(p) for p in product(*(range(c+1) for c in Counter(s).values())) if len(set(p)-{0})==sum(x>0 for x in p))
    check(1089,((s,) for s in words("abc",6,1)),"minDeletions",unique)


def ranks_1082_1083_1084(check):
    from .support import arrays
    import itertools,random
    def verify(ans,args):
        a=args[0]
        assert all(group and all(0<=v<len(a) and a[v]==len(group) for v in group) for group in ans)
        return sorted(i for group in ans for i in group)
    check(1082,((a,) for a, in arrays((1,2,3),7,1) if all(a.count(x)%x==0 for x in set(a))),"groupThePeople",lambda a:list(range(len(a))),observe=verify)
    def levels():
        prev=[[]]
        for d in range(1,11):
            nums=list(range(1<<(d-1),1<<d))
            if d%2==0:
                nums.reverse()
            layer=[prev[i//2]+[lab] for i,lab in enumerate(nums)]
            for i,lab in enumerate(nums):
                yield lab,layer[i]
            prev=layer
    expected=dict(levels())
    check(1083,((k,) for k in expected),"pathInZigZagTree",expected.get)
    def people():
        rng=random.Random(1084)
        for _ in range(500):
            life=[sorted(rng.choices(range(1900,2001),k=2)) for _ in range(rng.randint(1,12))]
            yield tuple(map(list,zip(*life)))
    check(1084,people(),"maxAliveYear",lambda a,b:max(range(1900,2001),key=lambda y:sum(x<=y<=z for x,z in zip(a,b))))


def ranks_1085_1086_1088_1090(check):
    import random
    rng = random.Random(1081)
    import itertools,math
    def magnets(a,m):
        return max(min(y-x for x,y in zip(p,p[1:])) for p in itertools.combinations(sorted(a),m))
    check(1085,[(rng.sample(range(1,100),n),rng.randint(2,n)) for n in range(2,11) for _ in range(12)],"maxDistance",magnets)
    def near(a):
        return f"{min(math.dist(x,y) for x,y in itertools.combinations(a,2)):.2f}"
    points=[([list(divmod(x,20)) for x in rng.sample(range(400),rng.randint(2,15))],) for _ in range(100)]
    check(1086,points,"closestDistance",near)
    def queens(a,k):
        out=[]
        for x,y in a:
            i,j=k
            dx,dy=x-i,y-j
            if dx and dy and abs(dx)!=abs(dy):
                continue
            d=max(abs(dx),abs(dy))
            if not any([i+dx*t//d,j+dy*t//d] in a for t in range(1,d)):
                out.append([x,y])
        return sorted(out)
    boards=[]
    for _ in range(100):
        k,*a=[list(divmod(x,8)) for x in rng.sample(range(64),rng.randint(2,64))]
        boards.append((a,k))
    check(1088,boards,"queensAttacktheKing",queens)
    def draw(_,fn,t):
        n,b,tickets=t
        decoded=fn(n,b,tickets)
        assert len(decoded)==len(tickets)
        mapped=dict(zip(tickets,decoded))
        assert len(set(mapped.values()))==len(mapped)
        assert [mapped[x] for x in tickets]==decoded
        picker=type(fn.__self__)(n,b)
        assert all(picker.pick() in mapped.values() for _ in range(20))
        return sorted(mapped.values())
    picks=[]
    for n in range(1,10):
        for size in range(n):
            for b in itertools.combinations(range(n),size):
                tickets=list(range(n-size))+[0,0]
                rng.shuffle(tickets)
                picks.append((n,list(b),tickets))
    check(1090,picks,"simulate",lambda n,b,t:sorted(set(range(n))-set(b)),invoke=draw)


def cases(check):
    ranks_1081_1087_1089(check)
    ranks_1082_1083_1084(check)
    ranks_1085_1086_1088_1090(check)
