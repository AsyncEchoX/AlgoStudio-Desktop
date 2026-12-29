"""Independent checks for CodeTop ranks 651–660."""


def ranks_651_653_657_658(check):
    from math import prod
    from itertools import combinations, permutations, product
    from collections import Counter
    from .support import arrays


    def missing(a,k):
        return [v for v in range(a[0],a[-1]+k+1) if v not in a][k-1]


    def largest(a):
        values = (int("".join(map(str,s))) for size in range(1,len(a)+1) for s in permutations(a,size))
        return str(max((x for x in values if x%3==0),default=""))

    check(651,arrays((-3,0,2),6),"constructArr",lambda a:[prod(a[:i]+a[i+1:]) for i in range(len(a))])
    tables = {(n,k):Counter(map(sum,product(range(1,k+1),repeat=n)))
              for n in range(1,6) for k in range(1,7)}
    check(653,product(range(1,6),range(1,7),range(1,32)),"numRollsToTarget",
          lambda n,k,target:tables[n,k][target])
    check(657,((list(a),k) for n in range(1,6) for a in combinations(range(1,10),n) for k in range(1,7)),
          "missingElement", missing)
    check(658,arrays((0,1,2,9),5,1),"largestMultipleOfThree",largest)


def ranks_652_655_656(check):
    from .support import paths, trees, traverse
    import random
    rng=random.Random(652)
    abc="abcdefghijklmnopqrstuvwxyz"
    def transform(s,a):
        return "".join(abc[(abc.index(c)+sum(a[i:]))%26] for i,c in enumerate(s))
    check(652, (("".join(rng.choices(abc,k=n)),[rng.randint(0,10**9) for _ in range(n)]) for n in range(1,24) for _ in range(10)), "shiftingLetters", transform)
    def deepest(t):
        m=paths(t)
        return sum(m[k] for k in m if len(k)==max(map(len,m)))
    def samples():
        for t in trees(6):
            for node in traverse(t):
                node.val=rng.randint(1,100)
            yield t,
    check(655, samples(), "deepestLeavesSum", deepest)
    symbols="0123456789"+abc
    def diff(a,b):
        n=int(a,36)-int(b,36)
        v=abs(n)
        result=""
        while v:
            v,d=divmod(v,36)
            result=symbols[d]+result
        return ("-" if n<0 else "")+(result or "0")
    def number():
        return "".join(rng.choices(symbols,k=rng.randint(1,80)))
    check(656, [(number(),number()) for _ in range(200)]+[("0","0000"),("000z","10"),("z"*80,"1"),("0","1"+"0"*79)], "subtract36", diff)


def ranks_654_659_660(check):
    import random
    rng = random.Random(651)
    import math
    def points():
        for _ in range(92):
            a = [[rng.randint(-6,6),rng.randint(-6,6)] for _ in range(rng.randint(1,20))]
            yield a, rng.randint(1,len(a))
    check(654, points(), "kClosest", lambda a,k: sorted(a, key=lambda p: (math.hypot(*p),p))[:k])
    def brute(s):
        n = int(s)
        for d in range(1, n + 1):
            for x in (n - d, n + d):
                t = str(x)
                if t == t[::-1]:
                    return t
    def edges():
        for n in [*range(1, 1001), *(rng.randint(1, 999999) for _ in range(140))]:
            yield str(n), brute(str(n))
        for i in range(2,19):
            yield str(10**i - 1), str(10**i + 1)
            if i < 18:
                yield str(10**i), str(10**i - 1)
                yield str(10**i + 1), str(10**i - 1)
        for _ in range(75):
            left = str(rng.randint(100000000, 999999999))
            p = int(left + left[::-1])
            yield str(p + rng.choice([-1,1])), str(p)
    check(659, edges(), "nearestPalindromic", lambda s, expected: expected, arguments=lambda t: (t[0],))
    def islands(m, n, positions):
        land = set()
        ans = []
        for p in positions:
            land.add(tuple(p))
            conn = {a: {b for b in land if sum(abs(i-j) for i,j in zip(a,b)) <= 1} for a in land}
            for b in land:
                for a in land:
                    if b in conn[a]:
                        conn[a].update(conn[b])
            ans.append(len({frozenset(v) for v in conn.values()}))
        return ans
    def updates():
        for _ in range(100):
            m,n = rng.randint(1,5),rng.randint(1,5)
            yield m,n,[[rng.randrange(m),rng.randrange(n)] for _ in range(rng.randint(1,12))]
    check(660, updates(), "numIslands2", islands)


def cases(check):
    ranks_651_653_657_658(check)
    ranks_652_655_656(check)
    ranks_654_659_660(check)
