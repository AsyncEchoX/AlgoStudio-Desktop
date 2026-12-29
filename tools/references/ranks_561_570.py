"""Independent checks for CodeTop ranks 561–570."""


def ranks_561_563_569(check):
    from fractions import Fraction
    from itertools import product
    from heapq import heappop, heappush
    import random

    def inside(points):
        (x, y), (u, v), (w, z), (p, q) = points
        det = (u-x)*(z-y) - (w-x)*(v-y)
        if not det:
            return False
        a = Fraction((p-x)*(z-y) - (w-x)*(q-y), det)
        b = Fraction((u-x)*(q-y) - (p-x)*(v-y), det)
        return a >= 0 and b >= 0 and a+b <= 1

    points = list(product(range(-1, 2), repeat=2))
    check(561, (([list(p) for p in a],) for a in product(points, repeat=4)), "containsPoint", inside)

    def graphs():
        rng = random.Random(563)
        for n in range(1, 13):
            for _ in range(60):
                pairs = [(i, j) for i in range(1, n+1) for j in range(1, n+1) if i != j]
                times = [[i, j, rng.randint(0, 100)]
                         for i, j in rng.sample(pairs, rng.randint(0, min(36, len(pairs))))]
                yield times, n, rng.randint(1, n)

    def delay(times, n, k):
        pending = [(0, k)]
        seen = {}
        while pending:
            cost, u = heappop(pending)
            if u in seen:
                continue
            seen[u] = cost
            for a, b, w in times:
                if u == a and b not in seen:
                    heappush(pending, (cost + w, b))
        return max(seen.values()) if len(seen) == n else -1

    check(563, graphs(), "networkDelayTime", delay)

    def islands(a):
        n = len(a)
        best = 0
        for extra in range(n*n):
            groups = []
            for v in range(n*n):
                if v != extra and not a[v//n][v%n]:
                    continue
                near = {v - n}
                if v % n:
                    near.add(v-1)
                connected = [g for g in groups if g & near]
                groups = [g for g in groups if not g & near] + [{v}.union(*connected)]
            best = max(best, max(map(len, groups)))
        return best

    check(569, (([list(bits[i:i+n]) for i in range(0, n*n, n)],)
                for n in range(1, 4) for bits in product((0, 1), repeat=n*n)), "largestIsland", islands)


def ranks_562_565_568_570(check):
    from datetime import date
    import itertools
    from .support import words, arrays


    def wave(strict):
        def valid(before, after):
            if sorted(before) != sorted(after):
                return False
            for i, (a, b) in enumerate(itertools.pairwise(after)):
                low, high = (a, b) if i % 2 == 0 else (b, a)
                if low > high or (strict and low == high):
                    return False
            return True
        return valid

    check(562, arrays((-1, 0, 1), 6, 1), "wiggleSort", sorted, in_place=True, equivalent=wave(False))
    strict = ((a,) for a, in arrays((0, 1, 2), 6, 1)
              if any(wave(True)(a, p) for p in set(itertools.permutations(a))))
    check(565, strict, "wiggleSort", sorted, in_place=True, equivalent=wave(True))
    check(568, ((s,) for s in words("abc", 6)), "removeDuplicateLetters",
          lambda s: min("".join(p) for p in itertools.combinations(s, len(set(s))) if set(p) == set(s)))
    days = [f"{y}-{md}" for y in (1971, 1999, 2000, 2004, 2099, 2100)
            for md in ("01-01", "02-28", "03-01", "12-31")] + ["2000-02-29"]
    check(570, itertools.product(days, repeat=2), "daysBetweenDates",
          lambda a, b: abs((date.fromisoformat(a) - date.fromisoformat(b)).days))


def ranks_564_566_567(check):
    from .support import arrays, search_trees, traverse, linked, nodes
    def search(root,key):
        return next((p for p in traverse(root) if p.val==key),None)
    def lookup(name,fn,args):
        old=list(traverse(args[0]))
        ans=fn(*args)
        assert old==list(traverse(args[0])) and ans is search(*args)
        return ans.val if ans else None
    check(564, ((tree,k) for tree in search_trees(6) for k in range(-3,6)), "searchBST",
          lambda t,k: k if search(t,k) else None, invoke=lookup)
    def delete(name,fn,args):
        keep=[p for p in nodes(args[0]) if p.val!=args[1]]
        assert nodes(fn(*args))==keep
        return [p.val for p in keep]
    for rank,method in ((566,"removeElements"),(567,"deleteNode")):
        check(rank, ((a,k) for a, in arrays(stop=6) if rank==566 or len(set(a))==len(a)
                     for k in (-1,0,1,2)), method, lambda a,k:[x for x in a if x!=k],
              arguments=lambda t:(linked(t[0]),t[1]),invoke=delete)


def cases(check):
    ranks_561_563_569(check)
    ranks_562_565_568_570(check)
    ranks_564_566_567(check)
