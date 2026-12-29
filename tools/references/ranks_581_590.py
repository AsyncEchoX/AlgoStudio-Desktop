"""Independent checks for CodeTop ranks 581–590."""


def ranks_581_583_588_589(check):
    import itertools
    import random

    def boards(m, n):
        for a in itertools.product((0, 1), repeat=m*n):
            yield [list(a[i:i+n]) for i in range(0, m*n, n)]

    def cells(a, target):
        return [(i, j) for i, row in enumerate(a) for j, x in enumerate(row) if x == target]

    def nearest(a):
        zeros = cells(a, 0)
        return [[min(abs(i-u) + abs(j-v) for u, v in zeros)
                 for j in range(len(row))] for i, row in enumerate(a)]

    check(581, ((a,) for m, n in ((1, 3), (2, 3), (3, 3)) for a in boards(m, n) if cells(a, 0)),
          "updateMatrix", nearest)

    def accounts():
        rng = random.Random(583)
        for _ in range(800):
            rows = []
            for i in range(rng.randint(1, 12)):
                name = rng.choice(["Ann", "Bob"])
                rows.append([name] + [name[0].lower() + str(rng.randrange(10)) + "@x.com"
                                      for j in range(rng.randint(1, 5))])
            yield (rows,)

    def merged(a):
        pending = [(row[0], set(row[1:])) for row in a]
        result = []
        while pending:
            name, emails = pending.pop(0)
            while True:
                match = next((i for i, (_, other) in enumerate(pending) if other & emails), None)
                if match is None:
                    break
                emails.update(pending.pop(match)[1])
            result.append([name, *sorted(emails)])
        return result

    check(583, accounts(), "accountsMerge", merged)

    def connected(rooms):
        visited = set()

        def visit(i):
            if i not in visited:
                visited.add(i)
                for key in rooms[i]:
                    visit(key)

        visit(0)
        return len(visited) == len(rooms)

    check(588, (([[j for j, x in enumerate(row) if x] for row in a],)
                for n in range(1, 4) for a in boards(n, n)), "canVisitAllRooms", connected)

    def sea(a):
        land = cells(a, 1)
        if not land:
            return -1
        return max((min(abs(i-u)+abs(j-v) for u, v in land) for i, j in cells(a, 0)), default=-1)

    check(589, ((a,) for n in range(1, 4) for a in boards(n, n)), "maxDistance", sea)


def ranks_582_585_587_590(check):
    import itertools
    from collections import Counter
    from functools import lru_cache
    from .support import arrays


    @lru_cache(None)
    def merges(a, k):
        if len(a)==1:
            return 0
        best = []
        for i in range(len(a) - k + 1):
            cost = sum(a[i:i+k])
            suffix = merges(a[:i] + (cost,) + a[i+k:], k)
            if suffix >= 0:
                best.append(cost + suffix)
        return min(best, default=-1)


    def stack_boxes(boxes):
        return max(sum(box[-1] for box in order)
                   for size in range(1, len(boxes)+1)
                   for order in itertools.permutations(boxes, size)
                   if all(all(u < v for u, v in zip(a, b)) for a,b in itertools.pairwise(order)))


    def products(grid):
        def paths(i, j, value):
            value *= grid[i][j]
            if i == len(grid)-1 and j == len(grid[0])-1:
                yield value
            if i+1<len(grid):
                yield from paths(i+1,j,value)
            if j+1<len(grid[0]):
                yield from paths(i,j+1,value)
        value = max(paths(0,0,1))
        return -1 if value < 0 else value % 1000000007

    check(582, ((a,k) for a, in arrays((1,2,4),6,1) for k in (2,3,4)),
          "mergeStones", lambda a,k:merges(tuple(a),k))
    shapes = list(itertools.product(range(1,4),repeat=3))
    check(585, ((list(map(list,b)),) for b in itertools.combinations_with_replacement(shapes,3)),
          "pileBox", stack_boxes)
    check(587, (([a[:3],a[3:]],) for a, in arrays((-2,0,1,3),6,6)), "maxProductPath", products)
    counts = {}
    for n in range(1,8):
        counts[n] = Counter(sum(a>b for a,b in itertools.combinations(p,2))
                            for p in itertools.permutations(range(n)))
    check(590, itertools.product(range(1,8),range(24)), "kInversePairs", lambda n,k:counts[n][k])


def ranks_584_586(check):
    from .support import words
    import itertools
    def permutations(s):
        return sorted("".join(chars) for chars in itertools.product(
            *(set(c.lower()+c.upper()) for c in s)))
    check(584, ((s,) for s in words("aZ1",6,1)), "letterCasePermutation", permutations)
    def bulbs(n):
        on = [False]*(n+1)
        for step in range(1,n+1):
            for i in range(step,n+1,step):
                on[i] = not on[i]
        return sum(on)
    check(586, ((i,) for i in range(501)), "bulbSwitch", bulbs)


def cases(check):
    ranks_581_583_588_589(check)
    ranks_582_585_587_590(check)
    ranks_584_586(check)
