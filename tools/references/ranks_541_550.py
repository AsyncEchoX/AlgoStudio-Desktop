"""Independent checks for CodeTop ranks 541–550."""


def ranks_541_542_546(check):
    import itertools
    from functools import lru_cache
    from fractions import Fraction
    from .support import arrays


    def compound(words):
        @lru_cache(None)
        def pieces(s):
            return not s or any(s.startswith(x) and pieces(s[len(x):]) for x in words)
        valid = [s for s in words if any(s.startswith(x) and len(x) < len(s)
                                          and pieces(s[len(x):]) for x in words)]
        return min(valid, key=lambda s: (-len(s), s), default="")


    def seating(n):
        @lru_cache(None)
        def step(i, free):
            if i == n:
                return Fraction(n in free)
            choices = free if i == 1 or i not in free else {i}
            return sum(step(i + 1, free - {x}) for x in choices) / len(choices)
        return float(step(1, frozenset(range(1, n + 1))))


    def equal_groups(a):
        full = sum(a)
        for k in range(1, len(a)):
            for group in itertools.combinations(a, k):
                subtotal = sum(group)
                if subtotal * (len(a) - k) == (full - subtotal) * k:
                    return True
        return False

    lex = ("a", "b", "ab", "ba", "aba", "bbb", "aa")
    check(541, ((list(t),) for n in range(1, 6) for t in itertools.combinations_with_replacement(lex, n)),
          "longestWord", compound)
    check(542, ((n,) for n in range(1, 15)), "nthPersonGetsNthSeat", seating)
    check(546, arrays((0, 1, 3), 7, 1), "splitArraySameAverage", equal_groups)


def ranks_543_545_548(check):
    from collections import Counter
    from itertools import product, permutations

    check(543, (("".join(order), "".join(text)) for m in range(1, 4)
                for order in permutations("abc", m)
                for n in range(1, 6) for text in product("abcd", repeat=n)),
          "customSortString",
          lambda order, text: "".join(sorted(text, key=lambda c: order.index(c) if c in order else ord(c))))

    def shortest(a):
        degree = max(Counter(a).values())
        return next(length for length in range(1, len(a)+1)
                    if any(max(Counter(a[i:i+length]).values()) == degree
                           for i in range(len(a)-length+1)))

    check(545, ((list(a),) for n in range(1, 8) for a in product(range(3), repeat=n)),
          "findShortestSubArray", shortest)

    def reachable(m, n, k):
        remaining = {(i, j) for i in range(m) for j in range(n)
                     if sum(map(int, str(i)+str(j))) <= k}
        stack = [(0, 0)]
        total = 0
        while stack:
            i, j = stack.pop()
            if (i, j) in remaining:
                remaining.remove((i, j))
                total += 1
                stack.extend(((i-1, j), (i+1, j), (i, j-1), (i, j+1)))
        return total

    check(548, product(range(1, 13), range(1, 13), range(21)), "movingCount", reachable)


def ranks_544_547_549_550(check):
    import itertools
    from .support import Node, search_trees, paths, traverse
    from .ranks_301_350 import next_links, levels

    def perfect(h, i=1):
        if h == 0:
            return None
        node = Node(i % 4)
        node.left = perfect(h - 1, 2*i)
        node.right = perfect(h - 1, 2*i + 1)
        return node
    check(544, ((perfect(h),) for h in range(7)), "connect", levels, observe=next_links)

    def sums(root):
        p = paths(root)
        return {k:sum(v for v in p.values() if v >= x) for k,x in p.items()}

    def change(name, method, data):
        old = list(traverse(data[0]))
        out = method(*data)
        assert out is data[0] and old == list(traverse(out))
        return paths(out)

    check(547, ((t,) for t in search_trees(7)), "convertBST", sums, invoke=change)

    def adjacent(n, k):
        return [x for x in range(10**(n-1), 10**n)
                if all(abs(int(a) - int(b)) == k for a, b in zip(str(x), str(x)[1:]))]

    check(549, itertools.product(range(2,5), range(10)), "numsSameConsecDiff", adjacent)
    powers = {3**i for i in range(20)}
    check(550, ((n,) for n in [*range(-10,1000), *powers, 2**31-1, -2**31]),
          "isPowerOfThree", lambda n: n in powers)


def cases(check):
    ranks_541_542_546(check)
    ranks_543_545_548(check)
    ranks_544_547_549_550(check)
