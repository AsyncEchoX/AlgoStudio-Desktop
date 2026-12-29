"""Independent checks for CodeTop ranks 641–650."""


def ranks_641_642_648_649(check):
    import math
    from itertools import product, permutations
    from collections import Counter
    from .support import arrays, subsets, matrices


    def arithmetic(a):
        return sum(len(s)>=3 and len({y-x for x,y in zip(s,s[1:])})==1 for s in subsets(a))


    def requests():
        for a, in matrices():
            m,n = len(a),len(a[0])
            yield a,[[i,j,x,y] for i in range(m) for j in range(n) for x in range(i,m) for y in range(j,n)]
        yield [[1]],[]


    def sums(a,queries):
        return [sum(sum(row[j:y+1]) for row in a[i:x+1]) for i,j,x,y in queries]

    check(641,arrays(stop=7,start=1),"numberOfArithmeticSlices",arithmetic)
    check(642,product((-2.1,-1.,-.5,.1,.5,1.,1.01,2.,3.14),range(-30,31)), "myPow",
          lambda x,n:x**n, equivalent=lambda a,b:math.isclose(a,b,rel_tol=1e-12))
    check(648,requests(),"sumRegions",sums)
    check(649,((list(a),) for a in sorted(set(permutations((-2147483648,)*3+(1,)*3+(-7,))))),
          "singleNumber",lambda a:next(x for x,n in Counter(a).items() if n==1))


def ranks_643_644_646(check):
    import random
    rng = random.Random(641)
    def queues():
        for _ in range(100):
            h = rng.choices(range(6), k=rng.randint(1, 16))
            a = [[x, sum(y >= x for y in h[:i])] for i, x in enumerate(h)]
            copy = a.copy()
            rng.shuffle(copy)
            yield copy, a
    check(643, queues(), "reconstructQueue", lambda a, ordered: ordered, arguments=lambda t: (t[0],))
    def sample(name, fn, args):
        import math
        r, cx, cy = args
        seeds = random.Random(20261229)
        counts = [0] * 32
        points = set()
        for i in range(8192):
            seed = seeds.randint(1, 2147483646)
            x, y = fn(r, cx, cy, seed)
            if i < 40 and [x, y] != list(fn(r, cx, cy, seed)):
                return False
            points.add((x, y))
            u, v = (x - cx) / r, (y - cy) / r
            d = u * u + v * v
            if not 0 <= d <= 1 + 1e-12:
                return False
            # Equal-area annular sectors. Uniform radius fails this check.
            ring = min(int(4 * d), 3)
            sector = int((math.atan2(v, u) % math.tau) * 8 / math.tau) % 8
            counts[8 * ring + sector] += 1
        return len(points) > 8100 and sum((n - 256) ** 2 / 256 for n in counts) < 80
    check(644, [(1, 0, 0), (100, 99, -100)], "randPoint", lambda *args: True, invoke=sample)
    def free(a):
        busy = {i for _, x, y in a for i in range(x, y)}
        slots = sorted(set(range(min(busy), max(busy) + 1)) - busy)
        gaps = []
        for t in slots:
            if gaps and gaps[-1][1] == t:
                gaps[-1][1] += 1
            else:
                gaps.append([t, t + 1])
        return gaps
    def schedules():
        for _ in range(100):
            a = []
            for i in range(1, rng.randint(2, 5)):
                p = sorted(rng.sample(range(41), 2 * rng.randint(1, 4)))
                a.extend([i, x, y] for x, y in zip(p[::2], p[1::2]))
            yield sorted(a, key=lambda t: t[1]),
    check(646, schedules(), "employeeFreeTime", free)


def ranks_645_647_650(check):
    import itertools
    from .support import paths, arrays
    def expected(a):
        def path(i):
            left=next((j for j in range(i-1,-1,-1) if a[j]>a[i]),None)
            right=next((j for j in range(i+1,len(a)) if a[j]>a[i]),None)
            candidates=[j for j in (left,right) if j is not None]
            if not candidates:
                return ""
            parent=min(candidates,key=a.__getitem__)
            return path(parent)+("L" if i<parent else "R")
        return {path(i):x for i,x in enumerate(a)}
    check(645, ((list(a),) for n in range(7) for a in itertools.permutations(range(n))),
          "constructMaximumBinaryTree",expected,normalize=paths)
    check(647, ((list(map(int,str(n))),) for n in [*range(1001),10**80-1]), "plusOne",
          lambda a:list(map(int,str(int("".join(map(str,a)))+1))))
    def possible(a,k):
        return not a or any((a[0]+a[j])%k==0 and possible(a[1:j]+a[j+1:],k) for j in range(1,len(a)))
    check(650, ((a,k) for a, in arrays((-2,-1,0,1,2),4,2) if len(a)%2==0 for k in range(1,6)), "canArrange",possible)


def cases(check):
    ranks_641_642_648_649(check)
    ranks_643_644_646(check)
    ranks_645_647_650(check)
