"""Independent checks for CodeTop ranks 631–640."""


def ranks_631_634_637(check):
    from .support import words
    from collections import Counter
    import random
    rng=random.Random(631)
    def sample(n):
        return ["".join(rng.choices("ab",k=rng.randint(1,4))) for _ in range(n)]
    def query(a,p,q):
        return [max((i for i,w in enumerate(a) if w[:len(x)]==x and w[-len(y):]==y), default=-1) for x,y in zip(p,q)]
    check(631, ((sample(9),sample(6),sample(6)) for _ in range(140)), "search", query)
    check(634, ((sample(10),s) for s in words("ab",7)), "countCharacters",
          lambda a,s:sum(len(w) for w in a if not Counter(w)-Counter(s)))
    def diameter(n,edges):
        d=[[n if i!=j else 0 for j in range(n)] for i in range(n)]
        for i,j in edges:
            d[i][j]=d[j][i]=1
        for k in range(n):
            for i in range(n):
                for j in range(n):
                    d[i][j]=min(d[i][j],d[i][k]+d[k][j])
        return max(map(max,d))
    check(637, ((n,[[i,rng.randrange(i)] for i in range(1,n)]) for n in range(1,14) for _ in range(10)), "treeDiameter", diameter)


def ranks_632_635_638(check):
    from itertools import combinations, product
    from .support import arrays, matrices


    def gifts(a):
        def path(i,j):
            return a[i][j] + max([path(x,y) for x,y in ((i+1,j),(i,j+1))
                                                                  if x < len(a) and y < len(a[0])],default=0)
        return path(0,0)


    def sequences(a,target):
        if target==0:
            return 1
        return sum(sequences(a,target-x) for x in a if x<=target)

    check(632, matrices(((1,1),(2,3),(3,2)), (1,2,5)), "maxValue", gifts)
    sample = [a for a, in arrays((1,3,9),3,1)]
    check(635, product(sample,repeat=2), "findRadius",
          lambda a,b:max(min(abs(x-y) for y in b) for x in a))
    check(638, ((list(a),n) for k in range(1,6) for a in combinations(range(1,7),k) for n in range(1,12)),
          "combinationSum4", sequences)


def ranks_633_636_639_640(check):
    import random
    rng = random.Random(631)
    import itertools
    import collections
    def buildings(h, b, k):
        gaps = [max(y - x, 0) for x, y in zip(h, h[1:])]
        for i in range(len(gaps), -1, -1):
            if any(sum(g) <= b for g in itertools.combinations(gaps[:i], max(i - k, 0))):
                return i
    check(633, ((rng.sample(range(1, 30), rng.randint(1, 10)), rng.randrange(25), rng.randrange(5))
                for _ in range(96)), "furthestBuilding", buildings)
    def jump(f, a, b, x):
        # Combine each backward move with the necessary next forward move.
        from heapq import heappush, heappop
        q = [(0, 0)]
        seen = set()
        best = 10**6
        while q:
            t, i = heappop(q)
            if i > 200 or i in seen or i in f:
                continue
            seen.add(i)
            if i == x:
                best = min(best, t)
            heappush(q, (t + 1, i + a))
            if i >= b and i - b not in f:
                if i - b == x:
                    best = min(best, t + 1)
                heappush(q, (t + 2, i - b + a))
        return best if best < 10**6 else -1
    def jumps():
        for _ in range(400):
            x = rng.randrange(21)
            f = [i for i in range(1, 21) if i != x and rng.random() < .15][:10]
            yield f, rng.randint(1, 10), rng.randint(1, 10), x
    check(636, jumps(), "minimumJumps", jump)
    def fill(a, r, c, color):
        cells = {(i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x == a[r][c]}
        paint = {(r, c)}
        while any(abs(i - x) + abs(j - y) == 1 for i, j in cells - paint for x, y in paint):
            paint |= {(i, j) for i, j in cells if any(abs(i - x) + abs(j - y) == 1 for x, y in paint)}
        return [[color if (i, j) in paint else v for j, v in enumerate(row)] for i, row in enumerate(a)]
    def pixels():
        for _ in range(84):
            m, n = rng.randint(1, 5), rng.randint(1, 5)
            yield [[rng.randrange(3) for _ in range(n)] for _ in range(m)], rng.randrange(m), rng.randrange(n), rng.randrange(4)
    check(639, pixels(), "floodFill", fill)
    def graphs():
        for _ in range(100):
            n = rng.randint(2, 6)
            order = rng.sample(range(n), n)
            yield [[j for j in range(n) if order[i] < order[j] and rng.random() < .6] for i in range(n)],
    def paths(g):
        n = len(g)
        result = []
        for k in range(n - 1):
            for mid in itertools.permutations(range(1, n - 1), k):
                p = [0, *mid, n-1]
                if all(y in g[x] for x, y in zip(p, p[1:])):
                    result.append(p)
        return sorted(result)
    check(640, graphs(), "allPathsSourceTarget", paths)


def cases(check):
    ranks_631_634_637(check)
    ranks_632_635_638(check)
    ranks_633_636_639_640(check)
