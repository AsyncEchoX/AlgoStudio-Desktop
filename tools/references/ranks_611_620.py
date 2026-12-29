"""Independent checks for CodeTop ranks 611–620."""


def ranks_611_612_617_619(check):
    from .support import arrays, spans, trees, paths, words
    from collections import defaultdict
    import re
    check(611, arrays((0,1,2),6), "totalFruit", lambda a:max((len(x) for x in spans(a) if len(set(x))<=2),default=0))
    def vertical(t):
        m=paths(t)
        d=defaultdict(list)
        for path in sorted(m,key=lambda p:(len(p),p)):
            d[path.count("R")-path.count("L")].append(m[path])
        return [d[k] for k in sorted(d)]
    check(612, ((x,) for x in trees(6)), "verticalOrder", vertical)
    def choose(s,a):
        def valid(w):
            source=iter(s)
            return all(c in source for c in w)
        return min(filter(valid,a),key=lambda w:(-len(w),w),default="")
    check(617, ((s,a) for s in words("ab",6) for a in (["ba","ab","aaa","b"],["bbb","ba","bb","bb"],["a","b","aa","bba"])), "findLongestWord", choose)
    d=dict(zip(["&apos;","&quot;","&lt;","&gt;","&frasl;","&amp;"],map(chr,[39,34,60,62,47,38])))
    tokens=[*d,"&",";","lt;","&amp;lt;","&&gt;","&test;","abc"]
    check(619, ((x+y,) for x in tokens for y in tokens), "entityParser",
          lambda s:re.sub(r"&[a-z]+;",lambda m:d.get(m[0],m[0]),s))


def ranks_613_614_616(check):
    import random
    rng = random.Random(611)
    def cover(rects):
        x1, y1, x2, y2 = zip(*rects)
        return all(sum(a <= i < c and b <= j < d for a, b, c, d in rects) == 1
                   for i in range(min(x1), max(x2)) for j in range(min(y1), max(y2)))
    def tiles():
        for _ in range(64):
            a = []
            for i in range(rng.randint(1, 6)):
                x, u = sorted(rng.sample(range(-3, 4), 2))
                y, v = sorted(rng.sample(range(-3, 4), 2))
                a.append([x, y, u, v])
            yield a,
            a = [[i, j, i + 1, j + 1] for i in range(3) for j in range(3)]
            rng.shuffle(a)
            yield a,
            a[0] = a[1]
            yield a,
    check(613, tiles(), "isRectangleCover", cover)
    def shortest(a, s, t):
        # At each unit step the ball has a heading, or is stationary.
        import collections
        q = collections.deque([(*s, 0, 0, 0)])
        seen = set()
        def empty(i, j):
            return 0 <= i < len(a) and 0 <= j < len(a[0]) and a[i][j] == 0
        while q:
            r, c, u, v, cost = q.popleft()
            if (r, c, u, v) in seen:
                continue
            seen.add((r, c, u, v))
            if (u or v) and empty(r + u, c + v):
                q.append((r + u, c + v, u, v, cost + 1))
            else:
                if [r, c] == t:
                    return cost
                for x, y in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
                    if empty(r + x, c + y):
                        q.append((r + x, c + y, x, y, cost + 1))
        return -1
    inputs = []
    for _ in range(120):
        h, w = rng.randint(1, 5), rng.randint(1, 5)
        a = [[int(rng.random() < .25) for _ in range(w)] for _ in range(h)]
        b, e = [[rng.randrange(h), rng.randrange(w)] for _ in range(2)]
        a[b[0]][b[1]] = a[e[0]][e[1]] = 0
        inputs.append((a, b, e))
    check(614, inputs, "hasPath", lambda *args: shortest(*args) >= 0)
    check(616, inputs, "shortestDistance", shortest)


def ranks_615_618_620(check):
    from itertools import product, combinations_with_replacement
    from .support import subsets, words, spans


    def pack(a,m,n):
        return max(len(s) for s in subsets(a) if "".join(s).count("0")<=m and "".join(s).count("1")<=n)


    def chain(a):
        def dfs(w):
            return 1+max((dfs(v) for v in set(a) if len(v)==len(w)+1 and
                          any(v[:k]+v[k+1:]==w for k in range(len(v)))),default=0)
        return max(map(dfs,a))

    check(615, ((list(a),m,n) for a in combinations_with_replacement(list(words("01",2,1)),5)
                for m,n in product(range(1,4),repeat=2)), "findMaxForm", pack)
    check(618, ((list(a),) for a in combinations_with_replacement(list(words("ab",3,1)),4)), "longestStrChain", chain)
    check(620, ((s,) for s in words("abc",7,3)), "numberOfSubstrings",
          lambda s:sum(len(set(w))==3 for w in spans(s)))


def cases(check):
    ranks_611_612_617_619(check)
    ranks_613_614_616(check)
    ranks_615_618_620(check)
