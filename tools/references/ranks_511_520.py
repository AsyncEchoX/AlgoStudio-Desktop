"""Independent checks for CodeTop ranks 511–520."""


def ranks_511_513_514(check):
    import itertools

    from .support import arrays, words
    from .ranks_051_100 import parse


    def swaps_to_group(bits):
        # BFS over states reachable by swapping any pair of different bits.
        initial = tuple(bits)
        seen = frontier = {initial}
        for distance in range(len(bits) + 1):
            nxt = set()
            for state in frontier:
                if "1" * sum(state) in "".join(map(str, state)):
                    return distance
                for i, j in itertools.combinations(range(len(state)), 2):
                    if state[i] != state[j]:
                        other = list(state)
                        other[i], other[j] = other[j], other[i]
                        nxt.add(tuple(other))
            frontier = nxt - seen
            seen = seen | frontier
        raise AssertionError(bits)


    def distinct_nonempty(s):
        return len({part for n in range(1, len(s) + 1) for part in itertools.combinations(s, n)})

    check(511, arrays((0, 1), 8, 1), "minSwaps", swaps_to_group)
    limits = ["  +2147483648x", "-2147483648", "-2147483649", "9" * 200, " " * 192 + "-00042xx"]
    check(513, ((s,) for s in itertools.chain(words("+- x02", 4), limits)), "myAtoi", parse)
    check(514, ((s,) for s in words("abc", 7, 1)), "distinctSubseqII", distinct_nonempty)


def ranks_512_516_517(check):
    from fractions import Fraction
    from functools import lru_cache
    import itertools
    import random

    def cars():
        yield 1000000, [0, 1, 2], [1000000, 999999, 999998]
        rng = random.Random(512)
        for _ in range(1200):
            target = rng.randint(10, 100)
            size = rng.randint(1, 10)
            yield target, rng.sample(range(target), size), [rng.randint(1, 12) for _ in range(size)]

    def fleets(target, position, speed):
        # A car's actual arrival time is the latest free arrival
        # among itself and all vehicles starting ahead.
        times = [Fraction(target - p, v) for p, v in zip(position, speed)]
        return len({max(t for q, t in zip(position, times) if q >= p) for p in position})

    check(512, cars(), "carFleet", fleets)

    @lru_cache(None)
    def boats(a, limit):
        if not a:
            return 0
        options = [boats(a[1:], limit)]
        for j in range(1, len(a)):
            if a[0] + a[j] <= limit:
                options.append(boats(a[1:j] + a[j+1:], limit))
        return 1 + min(options)

    check(516, ((list(a), limit) for limit in range(1, 7) for n in range(1, 8)
                for a in itertools.combinations_with_replacement(range(1, limit+1), n)),
          "numRescueBoats", lambda a, limit: boats(tuple(a), limit))

    @lru_cache(None)
    def earnings(a):
        return max((x + earnings(tuple(y for j, y in enumerate(a) if i != j and abs(y-x) != 1))
                    for i, x in enumerate(a)), default=0)

    check(517, ((list(a),) for n in range(1, 8)
                for a in itertools.combinations_with_replacement((1, 2, 3, 4, 6, 99, 100), n)),
          "deleteAndEarn", lambda a: earnings(tuple(a)))


def ranks_515_518_519_520(check):
    import random
    def samples():
        r=random.Random(515)
        def make(d):
            if not d or r.randrange(2):
                return r.randint(-999,999)
            return [make(d-1) for _ in range(r.randrange(4))]
        for _ in range(500):
            x=[make(4) for _ in range(r.randrange(5))]
            ops=['hasNext','hasNext']
            for _ in flatten(x):
                ops.extend(['next','hasNext'])
            yield x,ops
    def flatten(l):
        for x in l:
            if isinstance(x,int):
                yield x
            else:
                yield from flatten(x)
    def answer(l,ops):
        arr=list(flatten(l))
        return [str(bool(arr)).lower() if op=='hasNext' else str(arr.pop(0)) for op in ops]
    check(515,samples(),'iterate',answer)

    import itertools
    import re
    from functools import lru_cache

    def pairs(letters, limit):
        words = [list(a) for n in range(1, limit + 1) for a in itertools.product(letters, repeat=n)]
        return itertools.product(words, repeat=2)

    def subsequences(a):
        return {x for n in range(len(a) + 1) for x in itertools.combinations(a, n)}

    check(518, pairs([1, 2, 3], 4), "maxUncrossedLines",
          lambda a, b: max(map(len, subsequences(a) & subsequences(b))))

    def assignments(g, s):
        @lru_cache(None)
        def best(k, available):
            if k == len(g):
                return 0
            result = best(k + 1, available)
            for j, size in enumerate(s):
                if size >= g[k] and (available >> j) & 1:
                    result = max(result, 1 + best(k + 1, available ^ (1 << j)))
            return result
        return best(0, (1 << len(s)) - 1)

    short = [list(a) for n in range(5) for a in itertools.combinations_with_replacement([1, 2, 3, 4], n)]
    check(519, itertools.chain(itertools.product(short, repeat=2), pairs([1, 2, 4], 3)),
          "findContentChildren", assignments)

    def strings():
        rng = random.Random(520)
        def make(d):
            if not d or rng.randrange(3) == 0:
                return rng.choice(["xyz", "ab", "c", ""])
            return make(d - 1) + "(" + make(d - 1) + ")" + make(d - 1)
        for _ in range(3000):
            yield (make(4) or "()",)

    def rewritten(s):
        while "(" in s:
            s = re.sub(r'\(([a-z]*)\)', lambda m: m[1][::-1], s)
        return s
    check(520, strings(), "reverseParentheses", rewritten)


def cases(check):
    ranks_511_513_514(check)
    ranks_512_516_517(check)
    ranks_515_518_519_520(check)
