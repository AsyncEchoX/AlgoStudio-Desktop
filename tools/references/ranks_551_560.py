"""Independent checks for CodeTop ranks 551–560."""


def ranks_551_552_553(check):
    import itertools
    from .support import words


    def stitch(clips, time):
        for size in range(1, len(clips) + 1):
            for group in itertools.combinations(clips, size):
                if all(any(a <= x < b for a, b in group) for x in range(time)):
                    return size
        return -1


    def coins(n):
        return sum(1 for x in range(n//25+1) for y in range(n//10+1) for z in range(n//5+1)
                   if 25*x+10*y+5*z <= n)


    def swap_longest(s):
        best = 0
        for i, j in itertools.combinations_with_replacement(range(len(s)), 2):
            a = list(s)
            a[i], a[j] = a[j], a[i]
            best = max(best, max(len(list(part)) for _, part in itertools.groupby(a)))
        return best

    pairs = list(itertools.combinations_with_replacement(range(5), 2))
    check(551, ((list(map(list, c)), t) for n in range(1, 4) for c in itertools.combinations(pairs, n)
                for t in range(1, 5)), "videoStitching", stitch)
    check(552, ((n,) for n in range(160)), "waysToChange", coins)
    check(553, ((s,) for s in words("abc", 6, 1)), "maxRepOpt1", swap_longest)


def ranks_554_555_556_560(check):
    import itertools
    import random

    check(554, ((list(a),) for n in range(1, 8) for a in itertools.product((-1, 0, 1), repeat=n)),
          "containsDuplicate", lambda a: any(x == y for x, y in itertools.combinations(a, 2)))

    def skyline(a):
        def profile(g):
            return list(map(max, g)), list(map(max, zip(*g)))
        original = profile(a)
        total = 0
        for i, row in enumerate(a):
            for j, h in enumerate(row):
                while True:
                    a[i][j] += 1
                    if profile(a) != original:
                        a[i][j] = h
                        break
                    total += 1
        return total

    check(555, (([list(a[:2]), list(a[2:])],) for a in itertools.product(range(6), repeat=4)),
          "maxIncreaseKeepingSkyline", skyline)

    def boards():
        for n, m in ((1, 4), (2, 3)):
            for start, end in itertools.permutations(range(n*m), 2):
                for bits in itertools.product((-1, 0), repeat=n*m-2):
                    it = iter(bits)
                    flat = [1 if i == start else 2 if i == end else next(it) for i in range(m*n)]
                    yield ([flat[i:i+n] for i in range(0, n*m, n)],)

    def routes(a):
        at = {x: (r, c) for r, row in enumerate(a) for c, x in enumerate(row)}
        free = [(r, c) for r, row in enumerate(a) for c, x in enumerate(row) if x == 0]
        return sum(all(abs(r-u)+abs(c-v) == 1
                       for (r, c), (u, v) in itertools.pairwise((at[1], *path, at[2])))
                   for path in itertools.permutations(free))

    check(556, boards(), "uniquePathsIII", routes)

    def trees():
        rng = random.Random(560)
        for n in range(1, 17):
            for _ in range(40):
                ids = rng.sample(range(1, 101), n)
                parents = {x: rng.choice(ids[:i]) if i else 0 for i, x in enumerate(ids)}
                rng.shuffle(ids)
                yield ids, [parents[x] for x in ids], rng.choice(ids)

    def victims(pid, ppid, kill):
        affected = {kill}
        while True:
            more = {v for v, p in zip(pid, ppid) if p in affected}
            if more <= affected:
                return [v for v in pid if v in affected]
            affected.update(more)

    check(560, trees(), "killProcess", victims)


def ranks_557_558_559(check):
    import itertools
    from .support import arrays, trees, paths, subsets
    def sub(a):
        if a == sorted(a):
            return [-1,-1]
        for length in range(2,len(a)+1):
            for i in range(len(a)-length+1):
                if a[:i]+sorted(a[i:i+length])+a[i+length:]==sorted(a):
                    return [i,i+length-1]
    check(557, arrays(stop=6), "subSort", sub)
    def cams(t):
        nodes=set(paths(t))
        return next(len(cs) for cs in subsets(nodes)
                    if all(x in cs or x[:-1] in cs or x+'L' in cs or x+'R' in cs for x in nodes))
    check(558, ((t,) for t in trees(7,alphabet=[0])), "minCameraCover", cams)
    def stable(a):
        return [x for pair in zip([x for x in a if not x%2],[x for x in a if x%2]) for x in pair]
    check(559, ((a,) for a, in arrays(range(4),6) if sum(v%2 for v in a)*2==len(a)),
          "sortArrayByParityII",stable)


def cases(check):
    ranks_551_552_553(check)
    ranks_554_555_556_560(check)
    ranks_557_558_559(check)
