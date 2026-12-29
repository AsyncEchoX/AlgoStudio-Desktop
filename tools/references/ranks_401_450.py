"""Additional checks for CodeTop 401 through 450."""
from collections import Counter
from functools import lru_cache
import itertools as it
import math
import operator
import statistics

from .support import (arrays, linked, matrices, nodes, operations, paths, search_trees, spans,
                     subsets, traverse, trees, values, words)
from .ranks_101_150 import possible_words
from .ranks_151_200 import inorder
from .ranks_351_400 import forests, levels


def shortest(s):
    for i in range(len(s) + 1):
        t = s[len(s) - i:][::-1] + s
        if t == t[::-1]:
            return t


def iterations(t):
    result, ops = [], []
    for x in inorder(t):
        ops.extend(["hasNext", "next"])
        result.extend(["true", str(x)])
    return ops + ["hasNext"], result + ["false"]


def square(points):
    for (x, y), (r, s), (u, v), (a, b) in it.permutations(points):
        dx, dy = r - x, s - y
        if (dx or dy) and (u, v) == (x - dy, y + dx) and (a, b) == (r - dy, s + dx):
            return True
    return False


def load(a, d):
    for capacity in range(max(a), sum(a) + 1):
        days, total = 1, 0
        for x in a:
            if total + x > capacity:
                days += 1
                total = 0
            total += x
        if days <= d:
            return capacity


@lru_cache(None)
def reduce_stones(a):
    if len(a) < 2:
        return a[0] if a else 0
    best = sum(a)
    for i, j in it.combinations(range(len(a)), 2):
        left = list(a)
        d = abs(left.pop(j) - left.pop(i))
        if d:
            left.append(d)
        best = min(best, reduce_stones(tuple(sorted(left))))
    return best


def fee(prices, cost):
    return max(sum(prices[v] - prices[u] - cost for u, v in zip(t[::2], t[1::2]))
               for t in subsets(range(len(prices))) if len(t)%2 == 0)


def node_to_delete(t):
    first = linked(t[0])
    node = nodes(first)[t[1]]
    node.start = first
    return node,


def successor_cases():
    for t in trees(5, 1):
        t.parent = None
        for n in traverse(t):
            for c in (n.left, n.right):
                if c:
                    c.parent=n
        ordered = list(traverse(t, "LNR"))
        for x, y in zip(ordered, ordered[1:] + [None]):
            yield x, y.val if y else None


def islands(a, land=1):
    cells = {(i, j) for i, r in enumerate(a) for j, x in enumerate(r) if x == land}
    while cells:
        part = {cells.pop()}
        while True:
            adjacent = {(x, y) for x, y in cells if any(abs(i - x) + abs(j - y) == 1 for i, j in part)}
            if not adjacent:
                break
            part |= adjacent
            cells -= adjacent
        yield part


def distinct(a):
    shapes = set()
    for part in islands(a):
        x, y = min(part)
        shapes.add(frozenset((i - x, j - y) for i, j in part))
    return len(shapes)


def schedule(tasks, n):
    best = math.inf
    for order in set(it.permutations(tasks)):
        last = {}
        t = 0
        for c in order:
            t = max(t, last.get(c, -n - 1) + n + 1)
            last[c] = t
            t += 1
        best = min(best, t)
    return best


def after_deletion(a):
    return max((len(list(g)) for i in range(len(a)) for k, g in it.groupby(a[:i] + a[i + 1:]) if k), default=0)


def gray(n):
    out = [0]
    for i in range(n):
        out += [(1<<i) + x for x in out[::-1]]
    return out


def product(t):
    p = paths(t)
    total = sum(p.values())
    choices = [sum(v for k, v in p.items() if k.startswith(q)) for q in p if q]
    return max(v*(total - v) for v in choices)%1000000007


def calculate(s):
    funcs = {"+":operator.add, "-":operator.sub, "*":operator.mul}
    if len(s) == 1:
        return [int(s)]
    return [funcs[s[i]](a, b) for i in range(1, len(s), 2)
            for a in calculate(s[:i]) for b in calculate(s[i + 1:])]


def serialized(s):
    pending = s.split(",")[::-1]
    def tree():
        return bool(pending) and (pending.pop() == "#" or tree() and tree())
    return tree() and not pending


def fib_len(a):
    return max((len(t) for t in subsets(a) if len(t) >= 3 and
                all(t[j] == t[j - 1] + t[j - 2] for j in range(2, len(t)))), default=0)


def advantage(q, observed):
    out, other = observed
    a, b = q
    if other != b:
        raise AssertionError("Order of second input changed")
    def score(t):
        return sum(x > y for x, y in zip(t, b))
    return sorted(a) == sorted(out) and score(out) == max(map(score, it.permutations(a)))


def duplicates(t):
    count = Counter()
    result = []
    for v in traverse(t, "LRN"):
        signature = tuple(paths(v).items())
        count[signature] += 1
        if count[signature] == 2:
            result.append(paths(v))
    return result


def wiggle(a):
    def valid(t):
        return all(x != y for x, y in it.pairwise(t)) and all(
            (t[i - 2] - t[i - 1])*(t[i - 1] - t[i]) < 0 for i in range(2, len(t)))
    return max(len(t) for t in subsets(a) if valid(t))


def splits(a):
    return [i for i in range(1, len(a)) if max(a[:i]) <= min(a[i:])]


def cases(check):
    reals = (*range(-210, 210), 1e-21, -1e-12, 0.3, -0.4, 1e9, -1e9)
    check(401, ((float(x),) for x in reals), "cubeRoot", math.cbrt,
          equivalent=lambda a, b:math.isclose(a, b, rel_tol=1e-11, abs_tol=1e-12))
    check(402, ((s,) for s in words("abc", 6)), "shortestPalindrome", shortest)
    check(403, forests(), "maxDepth", lambda t:len(levels(t)))
    check(404, ((t, *iterations(t)) for t in search_trees(6)), "iterate", lambda t, ops, output:output, arguments=lambda t:t[:2])
    check(405, arrays(stop=6), "sortStack", lambda a:sorted(a, reverse=True), in_place=True)
    check(406, ((a, k) for a, in arrays(start=1) for k in range(1, len(a) + 1)), "maxSlidingWindow",
          lambda a, k:[max(a[i:i + k]) for i in range(len(a) - k + 1)])
    points = list(it.product(range(3), repeat=2))
    check(407, ((list(map(list, p)),) for p in it.combinations_with_replacement(points, 4)), "validSquare", square)
    check(408, ((a, k) for a, in arrays() for k in (-1, 0, 2)), "maxSubArrayLen",
          lambda a, k:max((len(b) for b in spans(a) if sum(b) == k), default=0))
    check(409, ((a, k) for a, in arrays((1, 2, 3), 5, 1) for k in range(1, len(a) + 1)), "shipWithinDays", load)
    check(410, arrays((1, 2, 3), 6, 1), "lastStoneWeightII", lambda a:reduce_stones(tuple(sorted(a))))
    slots = list(map(list, it.combinations(range(5), 2)))
    check(411, ((list(q),) for q in subsets(slots) if q), "removeCoveredIntervals",
          lambda q:sum(not any(a <= i and j <= b and (a, b) != (i, j) for a, b in q) for i, j in q))
    check(412, ((a, k) for a, in arrays((1, 2, 4), 5, 1) for k in range(3)), "maxProfit", fee)
    check(413, ((list(range(n)), j) for n in range(2, 16) for j in range(n - 1)), "deleteNode",
          lambda a, i:a[:i] + a[i + 1:], arguments=node_to_delete, observe=lambda r, t:values(t[0].start))
    check(414, ((a, b) for (a,), (b,) in it.product(arrays((-2**31, 0, 2**31 - 1), 3, 1), repeat=2)), "smallestDifference",
          lambda a, b:min(abs(x - y) for x, y in it.product(a, b)))
    check(416, ((n,) for n in range(1, 4)), "printNumbers", lambda n:list(range(1, 10**n)))
    check(417, arrays((0, 1, 5, 2**31 - 1), 4, 1), "findMaximumXOR", lambda a:max(x^y for x, y in it.product(a, repeat=2)))
    options = ("/a", "/a/b", "/ab", "/a/b/c", "/b", "/b/b", "/aba")
    check(419, ((list(a[::-1]),) for a in subsets(options)), "removeSubfolders",
          lambda a:sorted(x for x in a if not any(x.startswith(s + "/") for s in a)), normalize=sorted)
    check(420, ((a, k) for a, in arrays() for k in range(1, len(a) + 1)), "kthToLast", lambda a, k:a[-k],
          arguments=lambda t:(linked(t[0]), t[1]))
    check(422, ((a, b) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)), "intersect",
          lambda a, b:sorted((Counter(a) & Counter(b)).elements()), normalize=sorted)
    check(423, ((n,) for n in range(30)), "getRow", lambda n:[math.comb(n, i) for i in range(n + 1)])
    check(425, ((k, a, b) for a, in arrays(stop=2) for b, in arrays(stop=3) for k in range(1, len(a) + 2)),
          "kthLargest", lambda k, a, b:[sorted(a + b[:j])[-k] for j in range(1, len(b) + 1)])
    check(426, ((sorted(a), sorted(b)) for (a,), (b,) in it.product(arrays(stop=3), repeat=2)),
          "mergeTwoLists", lambda a, b:sorted(a + b), arguments=lambda t:tuple(map(linked, t)), normalize=values)
    data = [[i, j, (i + 1)*j] for i, j in it.combinations_with_replacement(range(1, 5), 2)]
    check(427, ((list(q), 4) for q in operations(data, 3)), "corpFlightBookings",
          lambda q, n:[sum(v for a, b, v in q if a <= i <= b) for i in range(1, n + 1)])
    check(428, arrays((-2**31, -3, 2**31 - 1)), "medians",
          lambda a:[statistics.median(a[:k]) for k in range(1, len(a) + 1)])
    check(429, ((a, k) for a, in arrays((1, 2, 4), 5, 1) for k in range(4)), "longestSubarray",
          lambda a, k:max(len(b) for b in spans(a) if max(b) - min(b) <= k))
    check(430, successor_cases(), "inorderSuccessor", lambda p, x:x, arguments=lambda t:t[:1],
          normalize=lambda v:v.val if v else None)
    check(432, matrices(((2, 3), (3, 3)), (0, 1)), "numDistinctIslands", distinct)
    check(433, it.product(words("ABC", 5, 1), range(4)), "leastInterval", schedule)
    check(434, arrays(stop=6), "insertionSortList", sorted, arguments=lambda t:(linked(t[0]),), normalize=values)
    dictionary = ["aa", "ab", "ba", "aaa", "a", "b", "abba", "ababa"]
    check(435, ((a, dictionary) for a, in matrices(((1, 1), (2, 2)), "ab")), "findWords",
          lambda a, b:[w for w in b if w in possible_words(a)])
    check(436, arrays(range(2), 8, 1), "longestSubarray", after_deletion)
    check(438, ((n,) for n in range(1, 8)), "grayCode", gray)
    check(439, ((t,) for t in trees(4, 2, (1, 2, 10000))), "maxProduct", product)
    dna = [s*n for s in words("AC", 5, 1) for n in (3, 5)] + ["", "AAAAC"*3 + "C"*12 + "A"*11]
    check(440, ((s,) for s in dna), "findRepeatedDnaSequences",
          lambda s:sorted(x for x, n in Counter(s[i:i + 10] for i in range(len(s) - 9)).items() if n > 1), normalize=sorted)
    check(441, (("".join(q),) for q in it.product("15", "+-*", "03", "+-*", "18", "+-*", "21")),
          "diffWaysToCompute", calculate)
    check(442, ((",".join(seq),) for seq in operations(("#", "-1", "3"), 6, minimum=1)), "isValidSerialization", serialized)
    check(443, ((list(s),) for s in subsets(range(1, 10)) if len(s) > 2), "lenLongestFibSubseq", fib_len)
    check(444, ((list(range(n)), list(p)) for n in range(1, 7) for p in it.product(*(range(1 + i) for i in range(n)))),
          "getRandom", lambda a, p:a[max(i for i, x in enumerate(p) if not x)], arguments=lambda t:(linked(t[0]), t[1]))
    check(445, ((a, b.copy()) for (a,), (b,) in it.product(arrays(range(3), 3, 3), repeat=2)), "advantageCount",
          lambda a, b:(a, b), equivalent=advantage, observe=lambda out, t:(out, t[1]))
    check(446, ((t,) for t in trees(5, alphabet=(0, 1))), "findDuplicateSubtrees", duplicates,
          normalize=lambda q:list(map(paths, q)))
    check(447, arrays(stop=6, start=1), "wiggleMaxLength", wiggle)
    check(450, ((a,) for a, in arrays(stop=6, start=2) if splits(a)), "partitionDisjoint", lambda a:splits(a)[0])
