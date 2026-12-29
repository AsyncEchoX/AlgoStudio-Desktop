"""Independent checks for CodeTop ranks 521–530."""


def ranks_521_526_529(check):
    import itertools
    from .support import shapes, build, linked, nodes
    from .ranks_201_250 import shared, intersection_position

    def merges():
        for n in range(3, 11):
            for i in range(1, n-1):
                for j in range(i,n-1):
                    yield linked(range(n)), i, j, linked([i,0,j])

    def merge_refs(a, i, j, b):
        return [node.val for node in nodes(a)[:i] + nodes(b) + nodes(a)[j+1:]]

    def verify_splice(name, method, args):
        a, i, j, b = args
        expected = nodes(a)[:i] + nodes(b) + nodes(a)[j+1:]
        result = nodes(method(*args))
        assert result == expected
        return [node.val for node in result]

    check(521, merges(), "mergeInBetween", merge_refs, invoke=verify_splice)

    def pairs():
        for n in range(6):
            for shape in shapes(n):
                a = build(shape, iter(range(n)))
                for other in shapes(n):
                    yield a, build(other, iter(range(n)))
                    yield a, build(other, iter(reversed(range(n))))
    def signature(root):
        if root is None:
            return ()
        return root.val, sorted((signature(root.left), signature(root.right)))
    check(526, pairs(), "flipEquiv", lambda a, b: signature(a) == signature(b))
    check(529, itertools.product(range(6), repeat=3), "getIntersectionNode",
          lambda a,b,t: a if t else -1, arguments=shared, observe=intersection_position)


def ranks_522_525_527(check):
    import re
    from itertools import combinations, product

    def jump_count(a):
        reachable = {0}
        for step in range(1, len(a)+1):
            for i in tuple(reachable):
                if i+a[i] >= len(a):
                    return step
                reachable.add(i+a[i])
                reachable.update(range(i))

    check(522, ((list(a),) for n in range(1, 7) for a in product(range(1, 5), repeat=n)),
          "minJump", jump_count)

    grammar = re.compile(r"[+-]?(?:[0-9]+(?:[.][0-9]*)?|[.][0-9]+)(?:[eE][+-]?[0-9]+)?")
    check(525, (("".join(a),) for n in range(1, 6) for a in product("0.+-eE x", repeat=n)),
          "isNumber", lambda s: grammar.fullmatch(s) is not None)

    def graphs():
        for n in range(1, 6):
            edges = list(combinations(range(1, n+1), 2))
            for mask in range(1 << len(edges)):
                yield n, [list(e) for j, e in enumerate(edges) if mask >> j & 1]

    check(527, graphs(), "possibleBipartition",
          lambda n, edges: any(all(colors[u-1] != colors[v-1] for u, v in edges)
                               for colors in product((0, 1), repeat=n)))


def ranks_523_524_528_530(check):
    import itertools
    from .support import arrays


    def best_time(a):
        valid = [f"{h:02d}:{m:02d}" for h in range(24) for m in range(60)
                 if sorted(map(int, f"{h:02d}{m:02d}")) == sorted(a)]
        return max(valid, default="")


    def stairs(cost):
        def walk(i):
            if i >= len(cost):
                return 0
            return cost[i] + min(walk(i + 1), walk(i + 2))
        return min(walk(0), walk(1))

    check(523, arrays((-2**31, -3, 0, 1, 2**31 - 1), 5, 1), "thirdMax",
          lambda a: sorted(set(a))[-3] if len(set(a)) >= 3 else max(a))
    check(524, ((list(a), k) for n in range(1, 9) for a in itertools.combinations(range(1, 9), n)
                for k in range(1, 10)), "findKthPositive",
          lambda a, k: [x for x in range(1, len(a) + k + 1) if x not in a][k - 1])
    check(528, ((list(a),) for a in itertools.combinations_with_replacement(range(10), 4)),
          "largestTimeFromDigits", best_time)
    check(530, arrays((0, 1, 5), 6), "minCostClimbingStairs", stairs)


def cases(check):
    ranks_521_526_529(check)
    ranks_522_525_527(check)
    ranks_523_524_528_530(check)
