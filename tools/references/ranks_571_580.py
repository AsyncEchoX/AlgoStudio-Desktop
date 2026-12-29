"""Independent checks for CodeTop ranks 571–580."""


def ranks_571_572_574_579(check):
    from datetime import date
    import itertools
    from .support import words


    def repeat_length(s):
        return max((k for k in range(1, len(s)) if
                    len({s[i:i+k] for i in range(len(s)-k+1)}) < len(s)-k+1), default=0)

    data = ((list(p),) for n in range(2, 8) for p in itertools.permutations(range(1, n+1), n-2))
    check(571, data, "missingTwo", lambda a: sorted(set(range(1, len(a)+3)) - set(a)))
    check(572, ((s,) for s in words("abc", 7, 1)), "longestRepeatingSubstring", repeat_length)
    days = (date.fromordinal(i) for i in range(date(1999,1,1).toordinal(), date(2001,1,1).toordinal()))
    check(574, ((d.isoformat(),) for d in days), "dayOfYear", lambda s:date.fromisoformat(s).timetuple().tm_yday)
    check(579, ((a,b) for a,b in itertools.product(range(41),repeat=2) if a+b and max(a,b)<=2*(min(a,b)+1)),
          "strWithout3a3b", lambda a,b: (a,b),
          equivalent=lambda counts, s: len(s) == sum(counts) and (s.count("a"),s.count("b")) == counts
          and "aaa" not in s and "bbb" not in s)


def ranks_573_578_580(check):
    import itertools
    import random

    def products():
        rng = random.Random(573)
        names = ["".join(p) for n in range(1, 5) for p in itertools.product("abc", repeat=n)]
        for _ in range(1200):
            yield rng.sample(names, rng.randint(1, 24)), rng.choice(names)

    def suggested(products, word):
        return [sorted(x for x in products if x[:i] == word[:i])[:3] for i in range(1, len(word)+1)]

    check(573, products(), "suggestedProducts", suggested)

    def effort(a):
        # Join components in nondecreasing order of step cost.
        m, n = len(a), len(a[0])
        labels = list(range(m*n))
        edges = []
        for r, c in itertools.product(range(m), range(n)):
            for u, v in ((r-1, c), (r, c-1)):
                if u >= 0 and v >= 0:
                    edges.append((abs(a[r][c]-a[u][v]), r*n+c, u*n+v))
        for w, i, j in sorted(edges):
            labels = [labels[i] if x == labels[j] else x for x in labels]
            if labels[0] == labels[-1]:
                return w
        return 0

    check(578, (([list(t[:3]), list(t[3:])],) for t in itertools.product((1, 2, 5, 100), repeat=6)),
          "minimumEffortPath", effort)

    def rotations():
        for n in range(1, 9):
            for a in itertools.combinations_with_replacement(range(4), n):
                for j in range(n):
                    for x in range(-1, 5):
                        yield list(a[j:]+a[:j]), x

    check(580, rotations(), "search", lambda a, target: target in a)


def ranks_575_576_577(check):
    import itertools
    from .support import search_trees, paths, arrays, words
    check(575, ((t,) for t in search_trees(6,2)), "getMinimumDifference",
          lambda t:min(abs(a-b) for a,b in itertools.combinations(paths(t).values(),2)))

    def hints(a,b):
        hits=sum(x==y for x,y in zip(a,b))
        any_order=sum(min(a.count(x),b.count(x)) for x in set(a))
        return f"{hits}A{any_order-hits}B"
    check(576, ((a,b) for n in range(1,5) for a in words('012',n,n) for b in words('012',n,n)),
          "getHint", hints)
    check(577, ((a,k) for a, in arrays((1,3,5),5) for k in range(1,12)), "twoSumLessThanK",
          lambda a,k:max((x+y for x,y in itertools.combinations(a,2) if x+y<k),default=-1))


def cases(check):
    ranks_571_572_574_579(check)
    ranks_573_578_580(check)
    ranks_575_576_577(check)
